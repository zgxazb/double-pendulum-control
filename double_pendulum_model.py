import numpy as np

class DoublePendulum:
    def __init__(self):
        # 系统参数
        self.m1 = 1.0  # 第一个摆杆的质量 (kg)
        self.m2 = 1.0  # 第二个摆杆的质量 (kg)
        self.M = 10.0  # 小车的质量 (kg) - 增加质量减小速度
        self.L1 = 1.0  # 第一个摆杆的长度 (m)
        self.L2 = 1.0  # 第二个摆杆的长度 (m)
        self.g = 9.81  # 重力加速度 (m/s^2)
        
        # 初始状态 [x, x_dot, theta1, theta1_dot, theta2, theta2_dot]
        self.state = np.array([0.0, 0.0, np.pi, 0.0, np.pi, 0.0])
        
        # 时间步长
        self.dt = 0.005  # 减小时间步长提高精度
    
    def derivatives(self, state, u):
        """
        计算系统的状态导数
        state: 当前状态 [x, x_dot, theta1, theta1_dot, theta2, theta2_dot]
        u: 控制力 (作用在小车上的力)
        返回: 状态导数 [x_ddot, theta1_ddot, theta2_ddot, ...]
        """
        x, x_dot, theta1, theta1_dot, theta2, theta2_dot = state
        
        # 简化计算的中间变量
        sin_theta1 = np.sin(theta1)
        cos_theta1 = np.cos(theta1)
        sin_theta2 = np.sin(theta2)
        cos_theta2 = np.cos(theta2)
        sin_theta_diff = np.sin(theta1 - theta2)
        cos_theta_diff = np.cos(theta1 - theta2)
        
        # 质量矩阵的行列式
        D = (self.M + self.m1 + self.m2) * self.L1 * self.L2 - \
            (self.m1 * self.L1**2 + self.m2 * self.L1**2 * cos_theta_diff**2)
        
        # 计算角加速度
        # theta1_ddot的分子
        N1 = -self.m2 * self.L1 * theta1_dot**2 * sin_theta_diff * cos_theta_diff \
             + self.m2 * self.g * np.sin(theta2) * cos_theta_diff \
             + self.m2 * self.L2 * theta2_dot**2 * sin_theta_diff \
             - (self.M + self.m1 + self.m2) * self.g * np.sin(theta1) \
             + u * cos_theta1
        
        # theta2_ddot的分子
        N2 = -self.m2 * self.L2 * theta2_dot**2 * sin_theta_diff * cos_theta_diff \
             + (self.M + self.m1 + self.m2) * (self.g * np.sin(theta1) * cos_theta_diff \
             - self.L1 * theta1_dot**2 * sin_theta_diff - self.g * np.sin(theta2)) \
             + u * cos_theta2
        
        # 计算角加速度
        theta1_ddot = N1 / D * self.L1
        theta2_ddot = N2 / D * self.L2
        
        # 计算小车加速度
        x_ddot = (u - self.m1 * self.L1 * theta1_ddot * cos_theta1 \
                 + self.m1 * self.L1 * theta1_dot**2 * sin_theta1 \
                 - self.m2 * self.L1 * theta1_ddot * cos_theta1 \
                 + self.m2 * self.L1 * theta1_dot**2 * sin_theta1 \
                 - self.m2 * self.L2 * theta2_ddot * cos_theta2 \
                 + self.m2 * self.L2 * theta2_dot**2 * sin_theta2) \
                 / (self.M + self.m1 + self.m2)
        
        # 返回状态导数
        return np.array([
            x_dot,          # x的导数是x_dot
            x_ddot,         # x_dot的导数是x_ddot
            theta1_dot,     # theta1的导数是theta1_dot
            theta1_ddot,    # theta1_dot的导数是theta1_ddot
            theta2_dot,     # theta2的导数是theta2_dot
            theta2_ddot     # theta2_dot的导数是theta2_ddot
        ])
    
    def update(self, u):
        """
        使用四阶龙格-库塔方法更新系统状态
        u: 控制力
        """
        # 四阶龙格-库塔方法
        k1 = self.derivatives(self.state, u)
        k2 = self.derivatives(self.state + 0.5 * self.dt * k1, u)
        k3 = self.derivatives(self.state + 0.5 * self.dt * k2, u)
        k4 = self.derivatives(self.state + self.dt * k3, u)
        
        # 更新状态
        self.state += (self.dt / 6.0) * (k1 + 2*k2 + 2*k3 + k4)
        
        # 角度归一化到[-pi, pi]范围
        self.state[2] = ((self.state[2] + np.pi) % (2 * np.pi)) - np.pi
        self.state[4] = ((self.state[4] + np.pi) % (2 * np.pi)) - np.pi
    
    def get_cart_position(self):
        """
        获取小车的位置
        """
        return self.state[0]
    
    def get_pendulum_angles(self):
        """
        获取两个摆杆的角度
        """
        return self.state[2], self.state[4]
    
    def get_state(self):
        """
        获取完整的系统状态
        """
        return self.state.copy()
    
    def set_state(self, state):
        """
        设置系统状态
        """
        self.state = np.array(state)

# 简单的测试代码
if __name__ == "__main__":
    pendulum = DoublePendulum()
    print("初始状态:", pendulum.get_state())
    
    # 应用一个小的控制力并更新系统
    u = 1.0
    pendulum.update(u)
    print("更新后的状态:", pendulum.get_state())
    print("小车位置:", pendulum.get_cart_position())
    print("摆杆角度:", pendulum.get_pendulum_angles())