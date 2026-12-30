import numpy as np
import matplotlib.pyplot as plt
# 輸入參數
print("Parallel Reaction Simulator")
print("A - B and A - C")
k1 = float(input("Enter k1 (1/s): "))
k2 = float(input("Enter k2 (1/s): "))
A0 = float(input("Enter initial concentration A0 (mol/L): "))
t_end = float(input("Enter simulation time (s): "))
while k1 <= 0 or k2 <= 0 or A0 < 0 or t_end <= 0:
    print("Invalid input, try again.")
    k1 = float(input("Enter k1 (1/s): "))
    k2 = float(input("Enter k2 (1/s): "))
    A0 = float(input("Enter initial concentration A0 (mol/L): "))
    t_end = float(input("Enter simulation time (s): "))

# 計算反應濃度
t = np.linspace(0, t_end, 500) 
K = k1 + k2
A = A0 * np.exp(-K * t)
B = A0 * (k1 / K) * (1 - np.exp(-K * t))
C = A0 * (k2 / K) * (1 - np.exp(-K * t))

# 計算生成物
B_ratio = k1 / K * 100
C_ratio = k2 / K * 100
print(f"Final concentration of A: {A[-1]:.4f} mol/L")
print(f"Final concentration of B: {B[-1]:.4f} mol/L")
print(f"Final concentration of C: {C[-1]:.4f} mol/L")
print(f"Product B ratio: {B_ratio:.2f}%")
print(f"Product C ratio: {C_ratio:.2f}%")

# 繪製濃度圖
plt.figure(figsize=(9, 5))
plt.plot(t, A, label="Reactant A", linewidth=2)
plt.plot(t, B, label="Product B", linewidth=2)
plt.plot(t, C, label="Product C", linewidth=2)
plt.xlabel("Time (s)")
plt.ylabel("Concentration (mol/L)")
plt.title("Parallel Reaction: A -> B and A -> C")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()