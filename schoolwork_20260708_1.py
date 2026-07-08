import numpy as np

# 1. 创建一个形状为 (3, 4) 的二维随机整数数组（范围 0~9）
arr = np.random.randint(0, 10, size=(3, 4))
print("原始数组 (3x4):")
print(arr)

# 2. 将该数组重塑为 (4, 3) 并转置

reshaped_arr = arr.reshape(4, 3)          # 先变成 4x3
transposed_arr = reshaped_arr.T           # 再转置得到 3x4 
print("\n重塑为 (4,3) 并转置后的数组 (3x4):")
print(transposed_arr)

# 3. 提取数组中所有大于 5 的元素，生成一个新数组
filtered_arr = arr[arr > 5]
print("\n原始数组中大于 5 的元素:")
print(filtered_arr)

# 额外验证：显示形状变化
print("\n形状变化:")
print(f"原始形状: {arr.shape}")
print(f"重塑后形状: {reshaped_arr.shape}")
print(f"转置后形状: {transposed_arr.shape}")
print(f"过滤后数组形状: {filtered_arr.shape} (一维)")