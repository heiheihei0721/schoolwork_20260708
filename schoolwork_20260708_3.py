import numpy as np

# 任务1：计算两个随机数组 A(2,3) 和 B(2,3) 的逐元素乘法和矩阵乘法
np.random.seed(42)  # 固定随机种子以便结果可复现
A = np.random.randint(1, 10, size=(2, 3))  # 2行3列整数
B = np.random.randint(1, 10, size=(2, 3))
print("数组 A (2x3):")
print(A)
print("\n数组 B (2x3):")
print(B)

# 逐元素乘法（Hadamard积）：对应位置相乘，要求形状相同
element_wise = A * B
print("\n逐元素乘法 A * B:")
print(element_wise)

# 矩阵乘法：A 是 (2,3)，B 是 (2,3) 不能直接相乘，需转置 B 成为 (3,2)
# 结果形状为 (2,2)，也可以 A @ B.T
matrix_product = A @ B.T   # 或 np.dot(A, B.T)
print("\n矩阵乘法 A @ B.T (结果 2x2):")
print(matrix_product)

# 任务2：对数组 [[1, 2], [3, 4]] 分别按行和列求和
arr_sum = np.array([[1, 2], [3, 4]])
print("\n用于求和测试的数组:")
print(arr_sum)

row_sum = np.sum(arr_sum, axis=1)  # 按行求和（axis=1 表示行内求和）
col_sum = np.sum(arr_sum, axis=0)  # 按列求和（axis=0 表示列内求和）
print("\n按行求和 (axis=1):", row_sum)   # 输出 [3, 7]
print("按列求和 (axis=0):", col_sum)     # 输出 [4, 6]

# 任务3：计算数组 [1.2, 3.5, 2.8] 的均值、标准差和四舍五入结果
data = np.array([1.2, 3.5, 2.8])
mean_val = np.mean(data)
std_val = np.std(data)
rounded = np.round(data)  # 默认四舍五入到整数
print("\n数组 [1.2, 3.5, 2.8] 的统计结果:")
print("均值:", mean_val)
print("标准差:", std_val)
print("四舍五入 (到整数):", rounded)