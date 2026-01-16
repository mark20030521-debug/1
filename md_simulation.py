
import numpy as np
import matplotlib.pyplot as plt

def run_simulation(n_particles, box_size, n_steps, dt):
    """
    运行分子动力学模拟。

    参数:
    n_particles (int): 粒子数量。
    box_size (float): 2D 盒子的大小。
    n_steps (int): 模拟步数。
    dt (float): 时间步长。

    返回:
    numpy.ndarray: 粒子的运动轨迹。
    """
    # --- 初始化 ---
    np.random.seed(42)
    positions = np.random.rand(n_particles, 2) * box_size
    velocities = np.random.randn(n_particles, 2)
    trajectories = np.zeros((n_steps, n_particles, 2))

    # --- 主模拟循环 ---
    for i in range(n_steps):
        trajectories[i] = positions
        positions += velocities * dt

        # --- 边界条件 (弹性碰撞) ---
        hit_left_wall = positions[:, 0] < 0
        hit_right_wall = positions[:, 0] > box_size
        velocities[hit_left_wall | hit_right_wall, 0] *= -1
        positions[hit_left_wall, 0] = 0
        positions[hit_right_wall, 0] = box_size

        hit_bottom_wall = positions[:, 1] < 0
        hit_top_wall = positions[:, 1] > box_size
        velocities[hit_bottom_wall | hit_top_wall, 1] *= -1
        positions[hit_bottom_wall, 1] = 0
        positions[hit_top_wall, 1] = box_size

    print("模拟完成。")
    return trajectories

def plot_trajectories(trajectories, box_size, output_filename="md_simulation.png"):
    """
    绘制并保存粒子轨迹图。

    参数:
    trajectories (numpy.ndarray): 粒子的运动轨迹。
    box_size (float): 2D 盒子的大小。
    output_filename (str): 输出图像文件名。
    """
    # --- 可视化 ---
    plt.rcParams['font.sans-serif'] = ['WenQuanYi Zen Hei']
    plt.rcParams['axes.unicode_minus'] = False

    plt.figure(figsize=(6, 6))
    n_particles = trajectories.shape[1]
    for i in range(n_particles):
        plt.plot(trajectories[:, i, 0], trajectories[:, i, 1], alpha=0.6)

    plt.xlim(0, box_size)
    plt.ylim(0, box_size)
    plt.xlabel("X 位置")
    plt.ylabel("Y 位置")
    plt.title("二维理想气体分子动力学模拟")
    plt.gca().set_aspect('equal', adjustable='box')
    plt.grid(True)
    plt.savefig(output_filename)
    print(f"轨迹图已保存至 {output_filename}")

if __name__ == "__main__":
    # --- 模拟参数 ---
    N_PARTICLES = 20
    BOX_SIZE = 10.0
    N_STEPS = 5000
    DT = 0.01

    # --- 运行模拟和可视化 ---
    trajectories = run_simulation(N_PARTICLES, BOX_SIZE, N_STEPS, DT)
    plot_trajectories(trajectories, BOX_SIZE)
