import numpy as np
from scipy.linalg import solve_continuous_are

class LQRController:
    def __init__(self):
        # 系统参数（应与模型中的参数一致）
        self.m1 = 1.0  # 第一个摆杆的质量 (kg)
        self.m2 = 1.0  # 第二个摆杆的质量 (kg)
        self.M = 10.0  # 小车的质量 (kg) - 与物理模型保持一致
        self.L1 = 1.0  # 第一个摆杆的长度 (m)
        self.L2 = 1.0  # 第二个摆杆的长度 (m)
        self.g = 9.81  # 重力加速度 (m/s^2)
        
        # 计算LQR增益矩阵K
        self.K = self.compute_lqr_gains()
        
        # 控制量限制
        self.max_force = 40.0  # 最大控制力 (N) - 减小控制力以降低速度
    
    def linearize_model(self):
        """
        在平衡点（小车位置为0，两个摆杆向上垂直）线性化系统
        返回: 状态矩阵A和输入矩阵B
        """
        # 平衡点处的参数
        # theta1 = theta2 = pi (向上垂直)
        # theta1_dot = theta2_dot = 0
        
        # 计算线性化后的状态矩阵A
        # 状态变量: [x, x_dot, theta1, theta1_dot, theta2, theta2_dot]
        # 其中theta1和theta2是相对于垂直向上位置的小偏差
        
        A = np.zeros((6, 6))
        
        # 第一行: x的导数 = x_dot
        A[0, 1] = 1.0
        
        # 第二行: x_dot的导数（从线性化后的方程得到）
        den = self.M + self.m1 + self.m2
        A[1, 2] = (self.m1 + self.m2) * self.g / den
        A[1, 4] = self.m2 * self.g / den
        
        # 第三行: theta1的导数 = theta1_dot
        A[2, 3] = 1.0
        
        # 第四行: theta1_dot的导数（从线性化后的方程得到）
        term1 = -(self.m1 + self.m2) * self.g / (self.M * self.L1)
        term2 = -self.m2 * self.g / (self.M * self.L1)
        A[3, 2] = term1 - term2
        A[3, 4] = -term2
        
        # 第五行: theta2的导数 = theta2_dot
        A[4, 5] = 1.0
        
        # 第六行: theta2_dot的导数（从线性化后的方程得到）
        term3 = -(self.M + self.m1 + self.m2) * self.g / (self.M * self.L2)
        term4 = (self.m1 + self.m2) * self.g / (self.M * self.L2)
        A[5, 2] = term3
        A[5, 4] = term3 + term4
        
        # 输入矩阵B
        B = np.zeros((6, 1))
        B[1, 0] = 1.0 / den
        B[3, 0] = 1.0 / (self.M * self.L1)
        B[5, 0] = 1.0 / (self.M * self.L2)
        
        return A, B
    
    def compute_lqr_gains(self):
        """
        计算LQR控制器增益
        使用scipy的solve_continuous_are求解代数Riccati方程
        """
        A, B = self.linearize_model()
        
        # 状态代价矩阵Q
        # 增加位置和角度的权重以确保更好的稳定性
        Q = np.diag([1.0, 1.0, 1000.0, 100.0, 1000.0, 100.0])
        
        # 输入代价矩阵R
        R = np.array([[1.0]])  # 控制量的代价
        
        # 求解连续时间代数Riccati方程
        P = solve_continuous_are(A, B, Q, R)
        
        # 计算LQR增益
        K = np.linalg.inv(R) @ B.T @ P
        
        return K
    
    def get_control_action(self, state):
        """
        计算控制作用
        state: 当前状态 [x, x_dot, theta1, theta1_dot, theta2, theta2_dot]
        返回: 控制力u
        """
        # 将角度转换为相对于垂直向上位置的偏差
        # 垂直向上位置为pi（从模型定义）
        theta1_error = state[2] - np.pi
        theta2_error = state[4] - np.pi
        
        # 构建误差状态向量
        error_state = np.array([
            state[0],         # x位置误差
            state[1],         # x速度
            theta1_error,     # theta1角度误差
            state[3],         # theta1角速度
            theta2_error,     # theta2角度误差
            state[5]          # theta2角速度
        ])
        
        # 计算控制力
        u = -self.K @ error_state
        
        # 限制控制力在最大范围内
        u = np.clip(u, -self.max_force, self.max_force)
        
        return u.item()  # 转换为标量

class PIDController:
    def __init__(self):
        # PID参数
        # 注意：两级倒立摆很难用单独的PID控制器稳定控制
        # 这里提供一个基本的PID实现，主要用于小车位置控制
        self.Kp = 10.0
        self.Ki = 0.1
        self.Kd = 5.0
        
        # 积分误差和上次误差
        self.integral_error = 0.0
        self.last_error = 0.0
        
        # 控制量限制
        self.max_force = 50.0
    
    def get_control_action(self, state, target_position=0.0):
        """
        计算PID控制作用
        state: 当前状态
        target_position: 目标位置
        """
        # 计算位置误差
        error = target_position - state[0]
        
        # 计算积分项
        self.integral_error += error * 0.01  # 假设时间步长为0.01
        
        # 计算微分项
        derivative_error = (error - self.last_error) / 0.01
        
        # 更新上次误差
        self.last_error = error
        
        # 计算PID控制作用
        u = self.Kp * error + self.Ki * self.integral_error + self.Kd * derivative_error
        
        # 限制控制作用
        u = np.clip(u, -self.max_force, self.max_force)
        
        return u

# 测试代码
if __name__ == "__main__":
    # 创建LQR控制器
    lqr_controller = LQRController()
    print("LQR增益矩阵K:", lqr_controller.K)
    
    # 测试平衡点附近的控制作用
    equilibrium_state = np.array([0.0, 0.0, np.pi, 0.0, np.pi, 0.0])
    u = lqr_controller.get_control_action(equilibrium_state)
    print("平衡点处的控制力:", u)
    
    # 测试小偏差时的控制作用
    perturbed_state = np.array([0.0, 0.0, np.pi + 0.1, 0.0, np.pi + 0.1, 0.0])
    u = lqr_controller.get_control_action(perturbed_state)
    print("小偏差时的控制力:", u)