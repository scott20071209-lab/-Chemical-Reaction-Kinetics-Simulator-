import numpy as np
import matplotlib.pyplot as plt
print(" Chemical Reaction Kinetics Simulator")
print("Select Reaction Model:")
print("1. First-Order Reaction (A - B)")
print("2. Consecutive Reaction (A - B - C)")
print("3. Parallel Reaction (A - B and A - C)")
print("4. Multicomponent Reaction (A + B - C)")
choice = input("Enter your choice (1-4): ")

if choice == "1":
    print("\nFirst-Order Reaction: A - B")
    k=float(input("Enter reaction rate constant k (1/s): "))
    A0=float(input("Enter initial concentration A0 (mol/L): "))
    t_end=float(input("Enter simulation time (s): "))
    while k <= 0 or A0 < 0 or t_end <= 0:
        print("Invalid input, try again.")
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

elif choice == "2":
    print("\nConsecutive Reaction: A - B - C")
    k1 = float(input("Enter k1 (1/s): "))
    k2 = float(input("Enter k2 (1/s): "))
    A0 = float(input("Enter initial concentration A0 (mol/L): "))
    t_end = float(input("Enter simulation time (s): "))
    while k1 <= 0 or k2 <= 0 or A0 < 0 or t_end <= 0:
        print("Invalid input! Please try again.")
        k1 = float(input("Enter k1 (1/s): "))
        k2 = float(input("Enter k2 (1/s): "))
        A0 = float(input("Enter initial concentration A0 (mol/L): "))
        t_end = float(input("Enter simulation time (s): "))
    t = np.linspace(0, t_end, 500)

    # A 的濃度
    A = A0 * np.exp(-k1 * t)

    # B 的濃度
    if k1 == k2:
        B = A0 * k1 * t * np.exp(-k1 * t)
    else:
        B = A0 * k1 / (k2 - k1) * (np.exp(-k1 * t)-np.exp(-k2 * t))

    # C 的濃度
    C = A0 - A - B

    # B 的最大濃度
    B_max = B[0]
    t_max = t[0]
    for i in range(len(B)):
        if B[i] > B_max:
            B_max = B[i]
            t_max = t[i]

    # 顯示結果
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

elif choice == "3":
    print("\nParallel Reaction: A -> B and A -> C")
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

elif choice == "4":
    print("\nMulticomponent Reaction: A + B -> C")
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
    
else:
    print("Invalid choice! Please select 1-4.")