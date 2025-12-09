import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from double_pendulum_model import DoublePendulum
from controller import LQRController, PIDController
from visualizer import DoublePendulumVisualizer
import threading
import time

# 设置matplotlib支持中文显示
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False    # 用来正常显示负号

class DoublePendulumSimulation:
    def __init__(self):
        # 创建物理模型
        self.pendulum = DoublePendulum()
        
        # 创建控制器（默认使用LQR控制器）
        self.controller = LQRController()
        
        # 创建可视化器
        self.visualizer = DoublePendulumVisualizer(self.pendulum)
        
        # 模拟状态
        self.is_running = False
        self.simulation_thread = None
        
        # 添加控制按钮
        self.add_control_buttons()
    
    def add_control_buttons(self):
        """
        添加控制按钮到图形界面
        """
        # 在图形底部添加按钮
        self.fig = self.visualizer.fig
        self.fig.subplots_adjust(bottom=0.1)
        
        # 创建按钮轴
        button_ax = self.fig.add_axes([0.1, 0.01, 0.8, 0.05])
        
        # 添加开始/停止按钮
        self.start_stop_button = plt.Button(button_ax, '开始模拟')
        self.start_stop_button.on_clicked(self.toggle_simulation)
        
        # 添加重置按钮
        reset_ax = self.fig.add_axes([0.1, 0.06, 0.2, 0.03])
        self.reset_button = plt.Button(reset_ax, '重置')
        self.reset_button.on_clicked(self.reset_simulation)
        
        # 添加控制器选择按钮
        lqr_ax = self.fig.add_axes([0.35, 0.06, 0.2, 0.03])
        self.lqr_button = plt.Button(lqr_ax, 'LQR控制')
        self.lqr_button.on_clicked(self.select_lqr_controller)
        
        pid_ax = self.fig.add_axes([0.6, 0.06, 0.2, 0.03])
        self.pid_button = plt.Button(pid_ax, 'PID控制')
        self.pid_button.on_clicked(self.select_pid_controller)
    
    def simulation_loop(self):
        """
        模拟主循环
        """
        while self.is_running:
            # 获取当前状态
            state = self.pendulum.get_state()
            
            # 计算控制作用
            control_force = self.controller.get_control_action(state)
            
            # 更新物理模型
            self.pendulum.update(control_force)
            
            # 短暂休眠，控制模拟速度
            time.sleep(self.pendulum.dt)
    
    def toggle_simulation(self, event):
        """
        切换模拟的开始/停止状态
        """
        if not self.is_running:
            # 开始模拟
            self.is_running = True
            self.simulation_thread = threading.Thread(target=self.simulation_loop)
            self.simulation_thread.daemon = True
            self.simulation_thread.start()
            self.start_stop_button.label.set_text('停止模拟')
        else:
            # 停止模拟
            self.is_running = False
            if self.simulation_thread:
                self.simulation_thread.join(timeout=1.0)
            self.start_stop_button.label.set_text('开始模拟')
    
    def reset_simulation(self, event):
        """
        重置模拟到初始状态
        """
        # 停止当前模拟
        self.is_running = False
        if self.simulation_thread:
            self.simulation_thread.join(timeout=1.0)
        
        # 重置物理模型状态
        self.pendulum.set_state([0.0, 0.0, np.pi, 0.0, np.pi, 0.0])
        
        # 清除轨迹
        self.visualizer.clear_trajectories()
        
        # 更新按钮状态
        self.start_stop_button.label.set_text('开始模拟')
        
        # 刷新图形
        self.fig.canvas.draw_idle()
    
    def select_lqr_controller(self, event):
        """
        选择LQR控制器
        """
        self.controller = LQRController()
        print("已切换到LQR控制器")
    
    def select_pid_controller(self, event):
        """
        选择PID控制器
        """
        self.controller = PIDController()
        print("已切换到PID控制器")
    
    def run(self):
        """
        运行模拟
        """
        # 开始可视化动画
        self.visualizer.start_animation(interval=50)
        
        # 显示图形
        self.visualizer.show()
    
    def set_initial_state(self, state):
        """
        设置初始状态
        state: [x, x_dot, theta1, theta1_dot, theta2, theta2_dot]
        """
        self.pendulum.set_state(state)
    
    def apply_disturbance(self, force, duration=0.1):
        """
        对系统施加一个短暂的干扰力
        force: 干扰力大小
        duration: 持续时间
        """
        # 保存当前控制器
        original_controller = self.controller
        
        # 创建一个临时控制器，只输出干扰力
        class DisturbanceController:
            def __init__(self, f):
                self.force = f
            def get_control_action(self, state):
                return self.force
        
        # 应用干扰
        self.controller = DisturbanceController(force)
        time.sleep(duration)
        
        # 恢复原控制器
        self.controller = original_controller

# 运行模拟
if __name__ == "__main__":
    print("两级倒立摆模拟程序开始运行...")
    print("控制说明:")
    print("1. 点击'开始模拟'开始仿真")
    print("2. 点击'LQR控制'或'PID控制'切换控制器")
    print("3. 点击'重置'重置系统到初始状态")
    
    # 创建并运行模拟
    simulation = DoublePendulumSimulation()
    
    # 设置初始状态，给摆杆一个微小扰动来测试控制效果
    # 稍微偏离垂直位置，这样控制器会尝试将其恢复平衡
    initial_state = [0.0, 0.0, np.pi + 0.05, 0.0, np.pi + 0.03, 0.0]
    simulation.set_initial_state(initial_state)
    print("已设置初始状态：给摆杆一个微小扰动，控制器将尝试恢复垂直平衡")
    
    simulation.run()
