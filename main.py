import numpy as np
import matplotlib.pyplot as plt
# 輸入反應參數
print("Chemical Reaction Kinetics Simulator")
print("------------------------------------")
k=float(input("Enter reaction rate constant k (1/s): "))
A0=float(input("Enter initial concentration A0 (mol/L): "))
t_end=float(input("Enter simulation time (s): "))
while k <= 0 or A0 < 0 or t_end <= 0:
    print("Invalid input! Try again.")
    k = float(input("Enter reaction rate constant k (1/s): "))
    A0 = float(input("Enter initial concentration A0 (mol/L): "))
    t_end = float(input("Enter simulation time (s): "))
# 計算反應物與生成物濃度
t = np.linspace(0,t_end,500)
A = A0 * np.exp(-k * t)
B = A0 - A
# 計算半衰期
half_life = np.log(2) / k
print("\nSimulation Results")
print("------------------")
print(f"Half-life: {half_life:.4f} s")
print(f"Final concentration of A: {A[-1]:.4f} mol/L")
print(f"Final concentration of B: {B[-1]:.4f} mol/L")
# 濃度變化圖
plt.figure(figsize=(9, 5))
plt.plot(t, A, label="Reactant A", linewidth=2)
plt.plot(t, B, label="Product B", linewidth=2)
plt.xlabel("Time (s)")
plt.ylabel("Concentration (mol/L)")
plt.title("First-Order Reaction: A -> B")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()