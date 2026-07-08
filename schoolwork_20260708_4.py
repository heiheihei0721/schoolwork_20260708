import numpy as np

# 1. 生成一个长度为 10 的随机浮点数组（范围 0~1），将其归一化到 [0, 100] 区间
np.random.seed(42)  # 固定随机种子以便结果可复现
arr = np.random.random(10)  # 生成 10 个 [0,1) 均匀分布的浮点数
print("原始随机数组 (0~1):")
print(arr)

# 归一化公式： (arr - min) / (max - min) * 100
min_val = np.min(arr)
max_val = np.max(arr)
normalized = (arr - min_val) / (max_val - min_val) * 100
print("\n归一化到 [0, 100] 后的数组:")
print(normalized)

# 验证：最小值应为0，最大值应为100
print(f"归一化后的最小值: {np.min(normalized):.2f}")
print(f"归一化后的最大值: {np.max(normalized):.2f}")

# 2. 计算该数组的累计和（cumsum）和累计最大值（cummax）
cumsum_arr = np.cumsum(normalized)  # 累计和
cummax_arr = np.maximum.accumulate(normalized)   # 使用提示中的方法

print("\n累计和 (cumsum):")
print(cumsum_arr)
print("\n累计最大值 (maximum.accumulate):")
print(cummax_arr)