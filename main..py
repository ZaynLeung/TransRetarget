import pybullet as p
import pybullet_data
import os

# 建立连接（使用 GUI 模式，如果没显示器可改用 p.DIRECT）
p.connect(p.GUI)  # 或 p.DIRECT

# 测试 1：加载 pybullet 自带的 r2d2
test_path = os.path.join(pybullet_data.getDataPath(), "r2d2.urdf")
print(f"尝试加载 r2d2: {test_path}")
uid1 = p.loadURDF(test_path, [0, 0, 0])
print(f"r2d2 uid = {uid1}")

# 测试 2：加载你的 left.urdf
robot_path = r"D:\\2026\\code\\TransRetarget\\dataset\\robot\\wuji_hand\\urdf\\left.urdf"
print(f"尝试加载 left.urdf: {robot_path}")
uid2 = p.loadURDF(robot_path, [0, 0, 0.05], useFixedBase=True)
print(f"left.urdf uid = {uid2}")

p.disconnect()