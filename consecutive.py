import numpy as np
import matplotlib.pyplot as plt
# 輸入反應參數
print("Consecutive Reaction Simulator")
print("A - B - C")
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

# 設定時間與初始濃度
steps = 1000
dt = t_end / steps
t = np.linspace(0, t_end, steps + 1)
A = np.zeros(steps + 1)
B = np.zeros(steps + 1)
C = np.zeros(steps + 1)
A[0] = A0

# 數值計算
for i in range(steps):
    dA = -k1 * A[i]
    dB = k1 * A[i] - k2 * B[i]
    dC = k2 * B[i]
    A[i + 1] = A[i] + dA * dt
    B[i + 1] = B[i] + dB * dt
    C[i + 1] = C[i] + dC * dt

# 找出 B 的最大濃度
B_max = B[0]
t_max = t[0]
for i in range(len(B)):
    if B[i] > B_max:
        B_max = B[i]
        t_max = t[i]
print(f"Maximum concentration of B: {B_max:.4f} mol/L")
print(f"Time of maximum B: {t_max:.4f} s")
print(f"Final concentration of A: {A[-1]:.4f} mol/L")
print(f"Final concentration of B: {B[-1]:.4f} mol/L")
print(f"Final concentration of C: {C[-1]:.4f} mol/L")

# 繪製濃度變化圖
plt.figure(figsize=(9, 5))
plt.plot(t, A, label="Reactant A", linewidth=2)
plt.plot(t, B, label="Intermediate B", linewidth=2)
plt.plot(t, C, label="Product C", linewidth=2)
plt.scatter(t_max, B_max, color="red", label="Maximum B")
plt.xlabel("Time (s)")
plt.ylabel("Concentration (mol/L)")
plt.title("Consecutive Reaction: A -> B -> C")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()