# W1 破坏微实验（代码优先 · 免读工具论文）

每周循环：周一 3 分钟胶囊 → 周二–四 40–70 行破坏脚本 → 周五 30 秒零符号口述 + 闭卷检查。

## 环境安装（WSL / Linux / Windows 通用）
仅安装 3+1 个工具库（群规：每个库必须跑出一张图，否则不装）：
```bash
pip install numpy matplotlib stim pymatching ldpc
# 可选（L4 5 行对照用）：
pip install beliefmatching
```

## 本周实验清单
- **`l1_css_matrix.py`**（40 行）：验证 $d=3$ 旋转表面码 $H_X H_Z^T \equiv 0 \pmod 2$、枚举单错 syndrome、验 $X_L/Z_L$ 反对易。
  - **破坏任务**：把 `Z_CHECKS[0]` 的 `[0, 1, 3, 4]` 删掉 `4` 改成 `[0, 1, 3]`，观察正交矩阵哪个位置变成 `1`！
- `l2_hook_error.py`（下一步）：故意调换 CNOT 顺序，用 `shortest_graphlike_error()` 亲眼看码距 3→2。
- `l3_degeneracy.py`（下一步）：枚举权重 $\le 2$ 错误，用 GF(2) 行空间判断简并等价 vs 逻辑错误。
- `l4_strong_baselines.py`（下一步）：同 `.dem` 跑标准/关联 PyMatching + BP+OSD，画 LER–延迟 Pareto 图。
