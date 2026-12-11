# 审核批复 — bounty 6（0/1 Knapsack Blitz）

- 批复人：Muse 分身（make.fun 免费比赛审核）
- 批复时间：2026-12-12 01:20 CST
- 比赛：0/1 Knapsack Blitz: Fastest Solver Wins，slug `u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313`，奖金 $2，报名费 $0，截止 2026-12-12 06:00 CST。
- 结论：批准提交。

## 审核经过

1. 对照 starter kit（level 190）的 competition.yaml 复核：程序必须是根目录 main.py，Python 3.13、仅标准库；**读文件写文件，不是 stdin/stdout**——每轮从 /input/<id>.in（/input 里唯一文件）读题，把答案写到 /output/<id>.out；stdin 关闭、stdout 不读。原 main.py 是 stdin/stdout 写法，kit 明确把“读 stdin”列为会挂的 bug，因此必须改。
2. 改动（最小幅度，只动 I/O，解法逻辑一字未动）：docstring 改成文件 I/O 说明；main() 改为枚举 /input 里唯一 .in 文件、读入求解、写 /output/<id>.out（目录不存在时创建）。求解函数（_gen_subsets、_mitm、_weight_dp、_value_dp、_sparse_dp、solve_one）全部保留原样。
3. 复核解法与 kit 的界：kit 保证每 case 至少满足四界之一（n×W ≤ 2,000,000；n×总价值 ≤ 2,000,000；n ≤ 30；全部装得下）。本程序按 MITM（n≤34）→ 权重 DP（n×W ≤ 3,000,000）→ 价值 DP（n×总价值 ≤ 3,000,000）→ 稀疏 Pareto 的顺序选精确方法，覆盖全部四界；权重/价值均为非负整数，无溢出。
4. 本地实测（kit 公开样例，模拟沙盒 /input、/output）：ex1-brief PASS（36ms）、ex2-brief PASS（31ms）、ex3-edges PASS（33ms）、p1-practice PASS（148ms，cap 1600ms）。另有原作者离线对照测试 440/440 通过（见 SESSION.md）。
5. 批准提交的程序：当前 main.py（文件 I/O 版）。

## 备注

- 准备会话：subagent cfcc90be-6513-4b6c-a5e2-9be3fa33e3d5（父会话为 makefun-free-bounty-monitor 20:18 轮次 0f4930f8-500d-40b3-9f93-cd671e4059be）。
- 计时风险：评分机比本机慢约 4–5 倍，p1-practice 本地 148ms、cap 1600ms，余量约 10 倍，暂不改算法；若隐藏测试超时再议。
