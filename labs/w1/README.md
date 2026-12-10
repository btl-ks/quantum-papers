# W1 破坏微实验全家桶（Jupyter `.ipynb` · 纯 Stim 调试版）

全部 4 个 W1 实验均已配齐并在 WSL Conda **`quantum`** 内核实测跑通（带完整内联曲线图），直接拉下来逐格调试即可！

## 3+1 工具库（已全部装入 WSL `quantum`）
`stim` · `pymatching`（含 `enable_correlations=True`）· `ldpc`（BP+OSD）· `beliefmatching`

## W1 全套 4 个 Notebook
1. **`l1_css_matrix.ipynb`** `[x]`：纯 Stim 反向传播自动抽出任意码距（`d=3/5/7`）$H_X, H_Z, X_L, Z_L$ + `BREAK_ORTHOGONALITY` 破坏测试。
2. **`l2_hook_error.ipynb`**：把 4 层 CNOT 从 `(0,1,2,3)` 调成 `(0,2,1,3)`，亲眼看 `shortest_graphlike_error()` 码距 3→2（5→3）+ $O(p^2) \to O(p)$ 崩盘图。
3. **`l3_degeneracy.ipynb`**：枚举 $d=3$ 权重 $\le 2$ 错误，用 GF(2) 行空间区分简并等价（31 对）vs 逻辑错误（24 对），并量化 MLD 求和 vs 单条 MWPM 概率差。
4. **`l4_strong_baselines.ipynb`**：内置 `C2` 胶囊（超边 + BP+OSD）+ 同 `.dem` 正面 PK 四大经典解码器，画出 **LER–延迟 Pareto 前沿图**。
