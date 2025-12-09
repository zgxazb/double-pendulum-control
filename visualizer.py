import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib.animation import FuncAnimation

# 设置matplotlib支持中文显示
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False    # 用来正常显示负号

class DoublePendulumVisualizer:
    def __init__(self, pendulum_model):
        self.pendulum = pendulum_model
        self.fig = plt.figure(figsize=(10, 8))
        self.ax = self.fig.add_subplot(111, projection='3d')
        
        # 设置3D坐标轴范围 - 扩大范围以显示更大的运动
        self.ax.set_xlim(-8, 8)
        self.ax.set_ylim(-5, 5)
        self.ax.set_zlim(-1, 3)
        
        # 设置坐标轴标签
        self.ax.set_xlabel('X (m)')
        self.ax.set_ylabel('Y (m)')
        self.ax.set_zlabel('Z (m)')
        
        # 设置标题
        self.ax.set_title('两级倒立摆3D可视化')
        
        # 初始化小车和摆杆的绘图对象
        self.cart, = self.ax.plot([], [], [], 'ks-', linewidth=3, markersize=10)
        self.pendulum1, = self.ax.plot([], [], [], 'ro-', linewidth=2, markersize=6)
        self.pendulum2, = self.ax.plot([], [], [], 'bo-', linewidth=2, markersize=6)
        
        # 轨迹跟踪
        self.trajectory1, = self.ax.plot([], [], [], 'r--', alpha=0.5)
        self.trajectory2, = self.ax.plot([], [], [], 'b--', alpha=0.5)
        
        # 用于存储轨迹点
        self.traj_points1 = []
        self.traj_points2 = []
        
        # 添加图例
        self.ax.legend(['小车', '第一个摆杆', '第二个摆杆', '摆杆1轨迹', '摆杆2轨迹'])
        
        # 添加网格线
        self.ax.grid(True)
        
        # 初始化动画
        self.animation = None
        self.is_running = False
    
    def calculate_positions(self, state=None):
        """
        根据当前状态计算各个部分的位置
        state: 如果提供则使用提供的状态，否则使用模型当前状态
        返回: 位置坐标
        """
        if state is None:
            state = self.pendulum.get_state()
        
        x, _, theta1, _, theta2, _ = state
        
        # 计算各个点的位置
        # 小车位置 (在X轴上移动，Y和Z固定)
        cart_x = x
        cart_y = 0
        cart_z = 0
        
        # 第一个摆杆末端位置
        # 注意：这里的角度定义是相对于垂直方向的，需要转换为相对于水平方向
        # theta1 = pi 对应垂直向上
        pendulum1_x = cart_x + self.pendulum.L1 * np.sin(theta1)
        pendulum1_y = cart_y
        pendulum1_z = cart_z + self.pendulum.L1 * np.cos(theta1)
        
        # 第二个摆杆末端位置
        pendulum2_x = pendulum1_x + self.pendulum.L2 * np.sin(theta2)
        pendulum2_y = pendulum1_y
        pendulum2_z = pendulum1_z + self.pendulum.L2 * np.cos(theta2)
        
        return (
            (cart_x, cart_y, cart_z),
            (pendulum1_x, pendulum1_y, pendulum1_z),
            (pendulum2_x, pendulum2_y, pendulum2_z)
        )
    
    def update_plot(self, frame):
        """
        更新绘图函数，用于动画
        """
        # 计算位置
        cart_pos, pendulum1_pos, pendulum2_pos = self.calculate_positions()
        
        # 更新小车位置
        self.cart.set_data_3d(
            [cart_pos[0] - 0.5, cart_pos[0] + 0.5],  # 小车长度为1m
            [cart_pos[1], cart_pos[1]],
            [cart_pos[2], cart_pos[2]]
        )
        
        # 更新第一个摆杆
        self.pendulum1.set_data_3d(
            [cart_pos[0], pendulum1_pos[0]],
            [cart_pos[1], pendulum1_pos[1]],
            [cart_pos[2], pendulum1_pos[2]]
        )
        
        # 更新第二个摆杆
        self.pendulum2.set_data_3d(
            [pendulum1_pos[0], pendulum2_pos[0]],
            [pendulum1_pos[1], pendulum2_pos[1]],
            [pendulum1_pos[2], pendulum2_pos[2]]
        )
        
        # 更新轨迹
        self.traj_points1.append(pendulum1_pos)
        self.traj_points2.append(pendulum2_pos)
        
        # 限制轨迹点数，避免内存占用过多
        max_points = 200
        if len(self.traj_points1) > max_points:
            self.traj_points1.pop(0)
        if len(self.traj_points2) > max_points:
            self.traj_points2.pop(0)
        
        # 绘制轨迹
        if len(self.traj_points1) > 1:
            traj_x1, traj_y1, traj_z1 = zip(*self.traj_points1)
            self.trajectory1.set_data_3d(traj_x1, traj_y1, traj_z1)
        
        if len(self.traj_points2) > 1:
            traj_x2, traj_y2, traj_z2 = zip(*self.traj_points2)
            self.trajectory2.set_data_3d(traj_x2, traj_y2, traj_z2)
        
        # 更新视角（可选，使动画更生动）
        # self.ax.view_init(30, frame * 0.5)
        
        return self.cart, self.pendulum1, self.pendulum2, self.trajectory1, self.trajectory2
    
    def start_animation(self, interval=50):
        """
        开始动画
        interval: 更新间隔（毫秒）
        """
        if not self.is_running:
            self.animation = FuncAnimation(
                self.fig,
                self.update_plot,
                blit=True,
                interval=interval
            )
            self.is_running = True
    
    def stop_animation(self):
        """
        停止动画
        """
        if self.is_running and self.animation:
            self.animation.event_source.stop()
            self.is_running = False
    
    def show(self):
        """
        显示图形
        """
        plt.tight_layout()
        plt.show()
    
    def clear_trajectories(self):
        """
        清除轨迹
        """
        self.traj_points1 = []
        self.traj_points2 = []
        self.trajectory1.set_data_3d([], [], [])
        self.trajectory2.set_data_3d([], [], [])

# 简单的测试代码
if __name__ == "__main__":
    # 导入模型（如果直接运行此文件）
    from double_pendulum_model import DoublePendulum
    
    # 创建摆杆模型
    pendulum = DoublePendulum()
    
    # 创建可视化器
    visualizer = DoublePendulumVisualizer(pendulum)
    
    # 开始动画
    visualizer.start_animation()
    
    # 显示
    visualizer.show()
