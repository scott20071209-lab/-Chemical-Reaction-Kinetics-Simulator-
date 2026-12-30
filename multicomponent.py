import numpy as np
import matplotlib.pyplot as plt
# 輸入反應參數
print("Multicomponent Reaction Simulator")
print("A + B -> C")
k = float(input("Enter k (L/mol/s): "))
A0 = float(input("Enter initial concentration A0 (mol/L): "))
B0 = float(input("Enter initial concentration B0 (mol/L): "))
t_end = float(input("Enter simulation time (s): "))
while k <= 0 or A0 <= 0 or B0 <= 0 or t_end <= 0:
    print("Invalid input! Please try again.")
    k = float(input("Enter k (L/mol/s): "))
    A0 = float(input("Enter initial concentration A0 (mol/L): "))
    B0 = float(input("Enter initial concentration B0 (mol/L): "))
    t_end = float(input("Enter simulation time (s): "))
t = np.linspace(0, t_end, 500)

# 計算濃度
if A0 == B0:
    A = A0 / (1 + A0 * k * t)
    B = A
    C = A0 - A
else:
    delta = A0 - B0
    E = np.exp(-abs(delta) * k * t)
    if A0 > B0:
        B = B0 * delta * E / (A0 - B0 * E)
        A = delta + B
        C = B0 - B
    else:
        A = A0 * (-delta) * E / (B0 - A0 * E)
        B = -delta + A
        C = A0 - A

# 轉化率
A_conversion = (A0 - A[-1]) / A0 * 100
B_conversion = (B0 - B[-1]) / B0 * 100
print(f"Final concentration of A: {A[-1]:.4f} mol/L")
print(f"Final concentration of B: {B[-1]:.4f} mol/L")
print(f"Final concentration of C: {C[-1]:.4f} mol/L")
print(f"A conversion: {A_conversion:.2f}%")
print(f"B conversion: {B_conversion:.2f}%")

# 繪製濃度變化圖
plt.figure(figsize=(9, 5))
plt.plot(t, A, label="Reactant A", linewidth=2)
plt.plot(t, B, label="Reactant B", linewidth=2)
plt.plot(t, C, label="Product C", linewidth=2)
plt.xlabel("Time (s)")
plt.ylabel("Concentration (mol/L)")
plt.title("Multicomponent Reaction: A + B -> C")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()