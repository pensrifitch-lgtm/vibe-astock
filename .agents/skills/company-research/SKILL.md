---
name: company-research
description: A 股 / 港股 / 美股个股研究六阶段 SOP(profile → financials → estimates → valuation → risk → report),Phase 0 范围 = 财务估值闭环。当任务是研究 / 分析 / 评估一只或多只**已指定代码**的个股时使用(港股 / 美股的口径差异见 §7);规定每阶段取哪些数据、调哪些 calc 函数、必须落盘什么产物、过什么 Gate。不用于:从市场中筛选标的、泛行业讨论、概念解释、给投资动作建议。
---
# 个股研究 SOP(company-research)

## 0. 开工三件事
1. 解析标的:A 股代码 → 6 位 + 市场(SH/SZ/BJ);港股 5 位数字(HK)、美股代码(US)见 §7;由任一 data-access 脚本完成校验。**只给名称不给代码时,要求用户提供代码**(Phase 0 没有登记的名称解析脚本,不得自造反查)。解析失败就停,不猜。
2. 确定运行目录 `.local/runs/<run-id>/`(编排器给定;手工运行用 `YYYYMMDD-HHMMSS-<symbol>`);取数脚本由编排器 / 研究者传 `--out-dir` 执行(原始响应进 `raw/`,结构化输出进 `fetch/`),calc 一律传 `--run-dir`,每次计算一个文件写入 `calcs/`。
3. 若 `knowledge/companies/` 有该标的档案:只作线索读取(status 为 stale / refuted 的不得引用为事实);其中历史结论与本次实时数据冲突时,必须用实时数据反证并在报告"风险与反证"中写明,不顺从旧结论。


## 详情（按需）
- 研究最高纪律：`methodology/constitution.md`
- 计算契约：`calc/SPEC.md`（金额/比率/倍数必须经 `calc/cli.py`，禁止心算）
- 取数只跑登记脚本：`.agents/skills/data-access/scripts/`；校验：`scripts/check_fetch_allowlist.py`
- 长参数表与阶段产物清单以 SPEC / company-research 编排器为准，本 skill 不再复述。
