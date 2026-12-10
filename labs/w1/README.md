# W1 破坏微实验（Jupyter `.ipynb` · 纯 Stim 调试版）

全部实验均采用 **`.ipynb`**，在 VS Code / Jupyter 里选择 WSL Conda **`quantum`** 内核直接逐格调试（支持内联 Stim SVG 稳定子图与 Matplotlib 曲线）。

## 已有环境检查（WSL `conda activate quantum`）
已装好：`stim`、`sinter`、`pymatching`、`numpy`、`matplotlib`、`ipykernel`。  
等做到 `L4` 时再补装 `ldpc`（及可选 `beliefmatching`）：
```bash
conda activate quantum
pip install ldpc beliefmatching
```

## 本周实验清单
- **`l1_css_matrix.ipynb`** `[x]`：纯 Stim 反向传播自动抽出任意码距（`d=3/5/7`）$H_X, H_Z, X_L, Z_L$ + `BREAK_ORTHOGONALITY` 破坏测试。
- **`l2_hook_error.ipynb`**：故意把 4 层 CNOT 从 `(0,1,2,3)` 调成 `(0,2,1,3)`，亲眼看 `shortest_graphlike_error()` 码距 3→2（5→3）+ 画 $O(p^2) \to O(p)$ 崩盘图。
- `l3_degeneracy.ipynb`（下一步）：枚举权重 $\le 2$ 错误，用 GF(2) 行空间判断简并等价 vs 逻辑错误。
- `l4_strong_baselines.ipynb`（下一步）：同 `.dem` 跑标准/关联 PyMatching + BP+OSD，画 LER–延迟 Pareto 图。
