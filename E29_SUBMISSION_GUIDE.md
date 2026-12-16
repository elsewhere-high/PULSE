# Arbiter Hacks V1 (E29) — PULSE 参赛交付指南

> **匹配编号**：`E29-P06` (`PULSE × Arbiter Hacks V1 · 通用组`)  
> **截止时间**：2026-12-21 13:00（北京时间，注意比 E26 OpenUI 早 3 小时）  
> **官方页面**：https://arbiter-hacks-v1.devpost.com/  
> **个人单兵参赛**：已核查允许 Solo（`Team size: 1 to 4. Solo entries allowed.`），无真人路演要求。

---

## 一、规则与风险提醒（提交前请确认）

1. **奖金条款不一致提示**：Overview 展示 `$7,800` 总奖励（通用组第1 `$100` 现金 + `$1000` Adaption + `$1000` Deployxa，第2 `$50` 现金 + 额度），但 `/rules` 页仍显示 `TBD`，且未写明中国大陆现金兑奖渠道；若只作为冲刺测试与拿额度/试投完全可行。
2. **旧作/AI 条款未明写**：已为你新增 `feat/e29-arbiter` 分支上的 **多策略仲裁对比引擎 (`src/pulse/arbiter_report.py`)** 与交互 HTML 记分卡，确保仓库在赛期内有真实、可运行的增量成果。

---

## 二、已就绪交付物

1. **本地功能分支**：`feat/e29-arbiter`（位于 `c:\大三\ljhtedd\next-projects\E29-PULSE`）
   - 新增模块：`src/pulse/arbiter_report.py`、`tests/test_arbiter.py`
   - 本地验证已全部通过：
     - `python -m unittest discover -s tests -v`（10 项运行：7 项核心与仲裁测试通过，3 项依赖 PyTorch 的 `city` 测试按预期跳过）
     - `python scripts/verify_evidence_chain.py`（9 项证据链核验全部通过）
     - `python -m pulse.arbiter_report --output results/arbiter_demo`（已生成交互式总览页 `results/arbiter_demo/index.html`、JSON 记分卡与 Markdown 报告：`baseline_no_intervention` 最高排队 600.3 辆、发生回溢 vs 仲裁优选策略 326.7 辆、零回溢、100% 完成疏散）
2. **演示视频**：`c:\大三\ljhtedd\e26-openui\deliverables\raw_videos\PULSE_OS2026_Demo.mp4`
   - 实测时长 `00:02:53.02`（2 分 53 秒），**天然满足 Arbiter Hacks V1 `2 to 3 minutes max` 视频要求**！直接上传至 YouTube 或 Vimeo 即可。

---

## 三、Devpost 提交必填字段草稿

- **Project Name**: `PULSE — Evacuation Policy Arbitration & Conservation Verifier`
- **Track**: `General Track`
- **Elevator Pitch**:
  > Mechanistic evacuation control arbitrator that benchmarks candidate signal, routing, and departure-delay policies against strict mass-conservation and spillback invariants.
- **Try it / Repo**: `https://github.com/elsewhere-high/PULSE/tree/feat/e29-arbiter`
- **Demo Video**: 上传 `PULSE_OS2026_Demo.mp4` 至 YouTube 或 Vimeo 后粘贴链接。
- **How to push branch before submitting**:
  ```powershell
  git -C c:\大三\ljhtedd\next-projects\E29-PULSE push -u origin feat/e29-arbiter
  ```
