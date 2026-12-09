"""
W1 Micro-Lab L1 (纯 Stim 版): 直接从 Stim 表面码电路反推 CSS 校验矩阵与逻辑算符
改一行 DISTANCE = 3 / 5 / 7 即可自动适配任意码距，零手写坐标！

学到的 Stim 核心 API：
  - stim.Circuit.generated(...)        生成标准旋转表面码电路
  - stim.PauliString.before(clifford)  反向传播辅助比特 Z 测量 -> 自动抽出局部稳定子
  - PauliString.to_numpy()             把稳定子转为 0/1 二进制矩阵 Hx / Hz
  - OBSERVABLE_INCLUDE                 直接从电路抽出逻辑算符 XL / ZL

运行（WSL quantum 环境）：
  python l1_css_matrix.py
"""

import numpy as np
import stim

DISTANCE = 3  # 改成 5 或 7 直接测试任意码距！


def extract_surface_code_from_stim(d: int):
    """直接从 Stim 生成的电路抽出 Hx, Hz, xl, zl（零手写硬编码）"""
    cz = stim.Circuit.generated("surface_code:rotated_memory_z", distance=d, rounds=1)
    cx = stim.Circuit.generated("surface_code:rotated_memory_x", distance=d, rounds=1)

    # 1. 抽出数据比特编号 & 辅助比特编号 & 1 轮纯 Clifford 测量门（H + 4xCX + H）
    data_qs = [t.value for inst in cz if inst.name == "M" for t in inst.targets_copy()]
    anc_qs = [t.value for inst in cz if inst.name == "MR" for t in inst.targets_copy()]
    cliff = stim.Circuit()
    recording = False
    for inst in cz:
        if inst.name == "R":
            recording = True
            continue
        if inst.name == "MR":
            break
        if recording:
            cliff.append(inst)

    # 2. 对每个辅助比特的 Z 测量做反向 Clifford 传播 -> 得到它实际测的数据比特稳定子
    x_stabs, z_stabs = [], []
    for a in anc_qs:
        z_anc = stim.PauliString(cz.num_qubits)
        z_anc[a] = "Z"
        stab_full = z_anc.before(cliff)
        sub = stim.PauliString([stab_full[q] for q in data_qs])
        xs, zs = sub.to_numpy()
        if xs.any() and not zs.any():
            x_stabs.append((a, sub, xs.astype(int)))
        elif zs.any() and not xs.any():
            z_stabs.append((a, sub, zs.astype(int)))

    # 3. 从 OBSERVABLE_INCLUDE 直接抽出逻辑算符 ZL / XL
    def get_obs_vec(circuit, m_name):
        m_len = len([i for i in circuit if i.name == m_name][-1].targets_copy())
        obs = [i for i in circuit if i.name == "OBSERVABLE_INCLUDE"][0]
        vec = np.zeros(len(data_qs), dtype=int)
        for t in obs.targets_copy():
            vec[m_len + t.value] = 1
        return vec

    Hx = np.array([row for _, _, row in x_stabs], dtype=int)
    Hz = np.array([row for _, _, row in z_stabs], dtype=int)
    zl = get_obs_vec(cz, "M")
    xl = get_obs_vec(cx, "MX")
    return x_stabs, z_stabs, Hx, Hz, xl, zl


def main():
    x_stabs, z_stabs, Hx, Hz, xl, zl = extract_surface_code_from_stim(DISTANCE)
    n_data = Hx.shape[1]

    print(f"=== 从 Stim 自动抽出的 d={DISTANCE} 旋转表面码（[[{n_data}, 1, {DISTANCE}]]）===")
    for a, ps, _ in x_stabs:
        print(f"  X 校验 (anc {a:2d}): {ps}")
    for a, ps, _ in z_stabs:
        print(f"  Z 校验 (anc {a:2d}): {ps}")

    # 1. 验证 CSS 正交条件：(Hx @ Hz.T) % 2 == 0
    # [破坏实验] 试着取消下面这行注释，故意翻转 Hx[0, 0]，看哪几条校验立刻打架！
    # Hx[0, 0] ^= 1
    comm = (Hx @ Hz.T) % 2
    print(f"\n=== 1. CSS 正交检查 (Hx @ Hz.T) % 2（形状 {comm.shape}）===")
    print(comm)
    assert np.all(comm == 0), "破坏成功！X 与 Z 校验出现奇数次重叠，测量互相打架！"
    print("PASS: 全为 0 -> 所有 X/Z 校验两两对易，顺序无关、可并行测。")

    # 2. 枚举单比特 X 错误触发的 Z 警报（syndrome）
    print(f"\n=== 2. 单比特 X 错误 -> Z 警报（共 {n_data} 个数据比特）===")
    groups = {}
    for q in range(n_data):
        e = np.zeros(n_data, dtype=int)
        e[q] = 1
        syn = tuple(((Hz @ e) % 2).tolist())
        groups.setdefault(syn, []).append(q)
        if n_data <= 9:
            print(f"  q{q} 发生 X 错误 -> Z 警报 = {syn}")
    shared = {k: v for k, v in groups.items() if len(v) > 1}
    print(f"  共享完全相同警报的边界简并比特组：{list(shared.values())}（差值刚好是 2-比特 X 稳定子！）")

    # 3. 验证逻辑算符 XL / ZL：对所有校验隐身，彼此反对易
    xl_syn = (Hz @ xl) % 2
    zl_syn = (Hx @ zl) % 2
    overlap = int((xl @ zl) % 2)
    print("\n=== 3. 逻辑算符检查（隐身 + 反对易）===")
    print(f"  XL 位置={np.where(xl == 1)[0].tolist()} -> 触发 Z 警报全 0? {bool(np.all(xl_syn == 0))}")
    print(f"  ZL 位置={np.where(zl == 1)[0].tolist()} -> 触发 X 警报全 0? {bool(np.all(zl_syn == 0))}")
    print(f"  XL 与 ZL 交点数 mod 2 = {overlap} (1 = 奇数交点 = 反对易)")
    assert np.all(xl_syn == 0) and np.all(zl_syn == 0) and overlap == 1
    print("\nALL PASS!")


if __name__ == "__main__":
    main()
