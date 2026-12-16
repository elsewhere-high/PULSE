# Arbiter Hacks V1 (E29) — PULSE 参赛交付指南

> **匹配编号**：`E29-P06` (`PULSE × Arbiter Hacks V1 · General Track`)  
> **截止时间**：**2026-12-21 13:00（北京时间）**（比 E26 早 3 小时）  
> **官方页面**：https://arbiter-hacks-v1.devpost.com/  
> **报名与提交**：需登录 Devpost 并点 `Join hackathon` 选择 **General Track**（不可同时投两个赛道，Theme Track 限垃圾分类/回收，故我们投 General Track）。允许 1 人 Solo 参赛，无路演。

---

## 一、已推送仓库与验证结论

- **GitHub 分支**：`https://github.com/elsewhere-high/PULSE/tree/feat/e29-arbiter`（已推送，提交 `ec9ca7e`）
- **实机浏览器预览**：`http://localhost:8129/`（`0` 控制台报错，`0` 请求失败）
- **自动化验证**：
  - `python -m unittest discover -s tests -v`：运行 10 项（7 项核心及仲裁测试通过，3 项依赖 `PyTorch` 的 `test_city` 跳过）
  - `python scripts/verify_evidence_chain.py`：**9/9 项证据链完整性校验全部通过**
  - `python -m pulse.arbiter_report --output results/arbiter_demo`：已生成交互式总览记分卡与双图 SVG

---

## 二、演示视频（2 选 1，推荐新合成英文静音版）

1. **推荐 — 全新英文解说框架静音版（2 分 18 秒）**：`c:\大三\ljhtedd\next-projects\E29-PULSE\PULSE-E29-Arbiter-Demo.mp4`
   - 符合 Devpost `[2 to 3] minutes max` 要求，全程英文字幕/卡片说明，含实时记分卡 UI 截图与仿真过程，**零中文音频**。
   - **YouTube 上传标题建议**：`PULSE — Evacuation Policy Arbitration & Conservation Verifier (Arbiter Hacks V1)`
   - **可见性**：设为 **Public** 或 **Unlisted**。
2. 备用原版（2 分 53 秒中文配音）：`c:\大三\ljhtedd\e26-openui\deliverables\raw_videos\PULSE_OS2026_Demo.mp4`

---

## 三、Devpost 表单直接复制填入

- **Project Title**：`PULSE — Evacuation Policy Arbitration & Conservation Verifier`
- **Track**：`General Track`
- **Public Code Repository**：`https://github.com/elsewhere-high/PULSE/tree/feat/e29-arbiter`
- **Demo Video**：粘贴你上传到 YouTube / Vimeo 的链接
- **Written Description**（完整英文，覆盖官方要求的 *What it does / How we built it / What we'd do next*）：

```markdown
## What it does
PULSE is a deterministic evacuation strategy simulator and **policy arbitrator** built for emergency planning. Instead of trusting heuristic or LLM-generated routing suggestions blindly, PULSE evaluates competing signal-offset, route-weight, and departure-delay policies across multiple random seeds against strict physical invariants—mass conservation (`conservation_error == 0.0`), zero capacity spillback, completion rate, and queue oscillation.

Across multi-seed benchmarks at 1,000-vehicle demand (`python -m pulse.arbiter_report`), the winning policy cuts average peak queue from **600.3 → 326.7 vehicles** (`-273.7` vehicles), eliminates spillback (`YES → NO`), reduces oscillation (`0.2000 → 0.0000`), and raises evacuation completion from **72.3% → 100.0%**.

## How we built it
- **Zero-dependency Python 3 core (`src/pulse/`)**: Mesoscopic evacuation dynamics (`model.py`), multi-trial parameter search and demand-boundary sweep (`experiment.py`), and a clean arbitration scorecard generator (`arbiter_report.py`).
- **Automated Evidence & Reproducibility (`scripts/verify_evidence_chain.py`)**: Regenerates flat tables byte-for-byte from 48 recorded simulation summaries and checks counterexample failure boundaries (including regimes where unverified LLM coordination degrades late-stage evacuation safety).
- **Interactive Visualization**: Generates shared-scale SVGs (`queue_response.svg`, `demand_boundary.svg`), JSON/Markdown scorecards, and a self-contained HTML arbitration dashboard (`results/arbiter_demo/index.html`).

## Challenges & What we'd do next
- **Strict verification vs. raw AI heuristics**: Ensuring every candidate recommendation is gated by conservation and spillback checks rather than optimizing a single noisy metric.
- **Next steps**: Connect the mesoscopic arbitrator directly to microscopic SUMO/TraCI road networks for real-world city calibration, and expose a streaming WebSocket UI for real-time dispatch operators.
```

---

## 四、规则与奖金提示
- Overview 显示总奖励 `$7,800`（General Track 第一名 `$100` 现金 + `$1000` Adaption Credits + `$1000` Deployxa Credits；第二名 `$50` 现金 + Credits；参与奖列 `$500` Adaption Credits），但 `/rules` 页面仍写着 `TBD` 且未明确中国大陆现金兑奖方式。已投入成本极低，适合顺手提交冲榜与拿额度。
