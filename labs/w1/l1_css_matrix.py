"""
W1 Micro-Lab L1: CSS 校验矩阵闭卷验证（d=3 旋转表面码 [[9, 1, 3]]）
目标（不读论文，45 行核心代码锁死“稳定子群 / CSS 码 / 逻辑算符反对易”）：
  1. 写出 9 个数据比特（3x3 网格）上的 4 条 X 校验与 4 条 Z 校验；
  2. 验证 CSS 正交条件：(Hx @ Hz.T) % 2 == 0（任意 X 和 Z 校验重叠偶数次，互不打架）；
  3. 枚举每个单比特 X 错误触发的 Z 警报（syndrome），肉眼看懂“如何定位错误”；
  4. 验证逻辑算符 XL / ZL 对所有校验隐身（syndrome 全 0），但彼此重叠奇数次（反对易）；
  5. [选做破坏实验] 把下面 Z_CHECKS[0] 改成 [0, 1, 3]（故意少 1 个比特），再跑一次看哪里爆红！

运行：
  python l1_css_matrix.py
"""

import numpy as np

# 3x3 数据比特编号：
#   0  1  2
#   3  4  5
#   6  7  8
N_DATA = 9

# 4 条 Z 稳定子（抓 X 比特翻转错误）
Z_CHECKS = [
    [0, 1, 3, 4],  # Z0: 左上 4 比特面（破坏测试：试着删掉 4 改成 [0, 1, 3]）
    [4, 5, 7, 8],  # Z1: 右下 4 比特面
    [1, 2],        # Z2: 右上 2 比特边界
    [6, 7],        # Z3: 左下 2 比特边界
]

# 4 条 X 稳定子（抓 Z 相位翻转错误）
X_CHECKS = [
    [1, 2, 4, 5],  # X0: 右上 4 比特面
    [3, 4, 6, 7],  # X1: 左下 4 比特面
    [0, 3],        # X2: 左上 2 比特边界
    [5, 8],        # X3: 右下 2 比特边界
]

# 逻辑算符（横跨整个码块）
XL_QUBITS = [0, 1, 2]  # 逻辑 X：顶行（横穿）
ZL_QUBITS = [0, 3, 6]  # 逻辑 Z：左列（纵穿）


def to_binary_matrix(check_list, n_cols=N_DATA):
    mat = np.zeros((len(check_list), n_cols), dtype=int)
    for row, qubits in enumerate(check_list):
        mat[row, qubits] = 1
    return mat


def main():
    Hx = to_binary_matrix(X_CHECKS)
    Hz = to_binary_matrix(Z_CHECKS)
    xl = to_binary_matrix([XL_QUBITS])[0]
    zl = to_binary_matrix([ZL_QUBITS])[0]

    print("=== 1. CSS 正交检查：(Hx @ Hz.T) % 2 ===")
    comm = (Hx @ Hz.T) % 2
    print(comm)
    assert np.all(comm == 0), "破坏成功！X 与 Z 校验出现奇数次重叠，测量顺序会互相打架！"
    print("PASS: 全为 0 -> 所有 X 校验与 Z 校验重叠偶数次，可以任意顺序并行测量。\n")

    print("=== 2. 单比特 X 错误 -> Z 警报（syndrome = (Hz @ e) % 2）===")
    syndrome_map = {}
    for q in range(N_DATA):
        e = np.zeros(N_DATA, dtype=int)
        e[q] = 1
        syn = tuple(((Hz @ e) % 2).tolist())
        syndrome_map.setdefault(syn, []).append(q)
        print(f"  数据比特 q{q} 发生 X 错误 -> Z 警报 = {syn}")
    print(f"  共 {len(syndrome_map)} 种不同警报（注意共享同一警报的边界比特，为 L3 简并性埋伏笔！）\n")

    print("=== 3. 逻辑算符检查（隐身 + 反对易）===")
    xl_syn = (Hz @ xl) % 2
    zl_syn = (Hx @ zl) % 2
    xl_zl_overlap = int((xl @ zl) % 2)
    print(f"  XL={XL_QUBITS} 触发 Z 警报: {xl_syn.tolist()} (全 0 = 对校验完全隐身)")
    print(f"  ZL={ZL_QUBITS} 触发 X 警报: {zl_syn.tolist()} (全 0 = 对校验完全隐身)")
    print(f"  XL 与 ZL 重叠位数 mod 2 = {xl_zl_overlap} (1 = 奇数交点 = 满足量子比特反对易)")
    assert np.all(xl_syn == 0) and np.all(zl_syn == 0) and xl_zl_overlap == 1

    # 4. 可选：用 Stim PauliString 交叉核验
    try:
        import stim
        def make_ps(pauli, qubits):
            s = ["_"] * N_DATA
            for q in qubits:
                s[q] = pauli
            return stim.PauliString("".join(s))

        xs = [make_ps("X", q) for q in X_CHECKS]
        zs = [make_ps("Z", q) for q in Z_CHECKS]
        assert all(x.commutes(z) for x in xs for z in zs)
        ps_xl, ps_zl = make_ps("X", XL_QUBITS), make_ps("Z", ZL_QUBITS)
        assert not ps_xl.commutes(ps_zl)
        print("\n[Stim 交叉验证 PASS] stim.PauliString 确认全部校验两两对易，且 XL/ZL 反对易！")
    except ImportError:
        print("\n[提示] 尚未安装 stim，装好后自动触发 Stim PauliString 交叉核验。")


if __name__ == "__main__":
    main()
