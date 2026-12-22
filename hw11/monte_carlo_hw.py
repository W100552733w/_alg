"""
第11週習題：蒙地卡羅隨機法
姓名：葉俊成
學號：111210544
AI 使用聲明：本程式架構與部分範例程式碼由 AI (Gemini) 協助生成，並經過本人檢視與測試驗證。
"""

import math
import random
import time

# =============================================================
# 1. 用數值方法來算單變數微分和積分
# =============================================================
def diff_1d(f, x, h=1e-6):
    """單變數數值微分（中央差分法）"""
    return (f(x + h) - f(x - h)) / (2 * h)

def integral_1d_riemann(f, low, high, steps=10000):
    """單變數數值積分（黎曼積分法 / 矩形法中點）"""
    dx = (high - low) / steps
    total = 0.0
    for i in range(steps):
        x = low + (i + 0.5) * dx
        total += f(x) * dx
    return total


# =============================================================
# 2. 用蒙地卡羅法來算單變數積分
# =============================================================
def integral_1d_mc(f, low, high, samples=100000):
    """單變數蒙地卡羅積分：E[f(X)] * (high - low)"""
    total = 0.0
    for _ in range(samples):
        x = random.uniform(low, high)
        total += f(x)
    return (total / samples) * (high - low)


# =============================================================
# 3. 用數值方法來算 n 變數微分(梯度) 和積分 (超體積)
# =============================================================
def grad_nd(f, x, h=1e-6):
    """n 變數數值微分（計算梯度向量 Gradient）"""
    n = len(x)
    g = []
    for i in range(n):
        x_plus = list(x)
        x_minus = list(x)
        x_plus[i] += h
        x_minus[i] -= h
        g.append((f(x_plus) - f(x_minus)) / (2 * h))
    return g

def integral_nd_volume_riemann(in_region, low, high, steps_per_dim=10):
    """
    n 變數數值積分計算超體積（以遞迴展開黎曼網格）
    in_region(x): 回傳 True/False 或 1/0 表示點是否在區域內
    """
    n = len(low)
    dx = [(high[i] - low[i]) / steps_per_dim for i in range(n)]
    cell_vol = math.prod(dx)

    def recurse(dim, current_x):
        if dim == n:
            return in_region(current_x)
        total = 0.0
        for i in range(steps_per_dim):
            current_x[dim] = low[dim] + (i + 0.5) * dx[dim]
            total += recurse(dim + 1, current_x)
        return total

    return recurse(0, [0.0] * n) * cell_vol


# =============================================================
# 4. 用蒙地卡羅法來算 n 變數積分 (超體積)
# =============================================================
def integral_nd_volume_mc(in_region, low, high, samples=100000):
    """n 變數蒙地卡羅法計算超體積"""
    n = len(low)
    box_vol = math.prod(high[i] - low[i] for i in range(n))
    hits = 0
    for _ in range(samples):
        x = [random.uniform(low[i], high[i]) for i in range(n)]
        if in_region(x):
            hits += 1
    return (hits / samples) * box_vol


# =============================================================
# 5. 請用黎曼積分法，寫函數 integral(f, low, high) 來做 n 變數積分
#    範例：f(x) = x_1^2 + ... + x_n^2, low=0, high=1
#    分別用 1 維, 2 維, 5 維, 100 維來計算
# =============================================================
def integral(f, low, high, steps_per_dim=10):
    """
    通用 n 變數黎曼積分法
    f: 多變數函數，接受 list[float]
    low, high: 長度為 n 的邊界陣列
    """
    n = len(low)
    dx = [(high[i] - low[i]) / steps_per_dim for i in range(n)]
    cell_vol = math.prod(dx)

    def recurse(dim, current_x):
        if dim == n:
            return f(current_x)
        total = 0.0
        for i in range(steps_per_dim):
            current_x[dim] = low[dim] + (i + 0.5) * dx[dim]
            total += recurse(dim + 1, current_x)
        return total

    return recurse(0, [0.0] * n) * cell_vol


# =============================================================
# 6. 改用蒙地卡羅法做 n 變數積分，題目同上一題
# =============================================================
def integral_mc(f, low, high, samples=100000):
    """通用 n 變數蒙地卡羅積分法"""
    n = len(low)
    box_vol = math.prod(high[i] - low[i] for i in range(n))
    total = 0.0
    for _ in range(samples):
        x = [random.uniform(low[i], high[i]) for i in range(n)]
        total += f(x)
    return (total / samples) * box_vol


# =============================================================
# 測試範例主程式
# =============================================================
if __name__ == '__main__':
    random.seed(42)

    print("=== 1. 單變數數值微分與積分 (f(x) = x^2) ===")
    f1 = lambda x: x ** 2
    print(f"微分 f'(2)   = {diff_1d(f1, 2.0):.6f}  (理論值: 4.000000)")
    print(f"積分 ∫0->1   = {integral_1d_riemann(f1, 0, 1):.6f}  (理論值: 0.333333)")

    print("\n=== 2. 單變數蒙地卡羅積分 (f(x) = x^2) ===")
    print(f"MC 積分 ∫0->1 = {integral_1d_mc(f1, 0, 1, samples=100000):.6f}  (理論值: 0.333333)")

    print("\n=== 3 & 4. n 變數梯度與超體積 (3維單位球: x^2+y^2+z^2 <= 1) ===")
    f_sum_sq = lambda x: sum(xi ** 2 for xi in x)
    in_unit_ball = lambda x: 1.0 if sum(xi ** 2 for xi in x) <= 1.0 else 0.0
    exact_3d_ball = (4 / 3) * math.pi  # ~ 4.188790

    print(f"梯度 ∇f([1, 2, 3])     = {[round(v, 4) for v in grad_nd(f_sum_sq, [1.0, 2.0, 3.0])]}  (理論值: [2, 4, 6])")
    t0 = time.perf_counter()
    vol_r = integral_nd_volume_riemann(in_unit_ball, [-1, -1, -1], [1, 1, 1], steps_per_dim=20)
    print(f"黎曼 3D 球體積 (20^3)  = {vol_r:.6f}  (理論值: {exact_3d_ball:.6f}, 耗時: {time.perf_counter()-t0:.4f}s)")

    t0 = time.perf_counter()
    vol_mc = integral_nd_volume_mc(in_unit_ball, [-1, -1, -1], [1, 1, 1], samples=100000)
    print(f"MC   3D 球體積 (1e5次) = {vol_mc:.6f}  (理論值: {exact_3d_ball:.6f}, 耗時: {time.perf_counter()-t0:.4f}s)")

    print("\n=== 5. 黎曼積分法 integral(f, low, high) 測試 f(x) = x_1^2 + ... + x_n^2 ===")
    for dim, steps in [(1, 100), (2, 50), (5, 8)]:
        low, high = [0.0] * dim, [1.0] * dim
        t0 = time.perf_counter()
        ans = integral(f_sum_sq, low, high, steps_per_dim=steps)
        cost = time.perf_counter() - t0
        print(f"維度 {dim:3d} (每維切 {steps:3d} 格, 共 {steps**dim:>7d} 點) => 結果: {ans:.6f} (理論值: {dim/3:.6f}) 耗時: {cost:.4f}s")
    print("維度 100 => 無法使用黎曼積分！即使每維只切 2 格，總網格數也高達 2^100 ≈ 1.26e30，會發生『維度災難』。")

    print("\n=== 6. 蒙地卡羅法 integral_mc(f, low, high) 測試 f(x) = x_1^2 + ... + x_n^2 ===")
    for dim in [1, 2, 5, 100]:
        low, high = [0.0] * dim, [1.0] * dim
        t0 = time.perf_counter()
        ans = integral_mc(f_sum_sq, low, high, samples=50000)
        cost = time.perf_counter() - t0
        print(f"維度 {dim:3d} (隨機抽樣 50000 點) => 結果: {ans:.6f} (理論值: {dim/3:.6f}) 耗時: {cost:.4f}s")
