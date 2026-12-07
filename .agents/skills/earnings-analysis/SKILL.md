---
name: earnings-analysis
description: 财报拆解手册:报告期累计值 → 单季(quarterize)→ 最新单季 / TTM / TTM 同比 / 环比的口径地图,扣非与归母的取舍(一次性损益),季节性与报告期对齐(分子分母同期),三表交叉核对(利润表 / 资产负债表 / 现金流量表),比率(毛利率 / 费用率 / 负债率)一律经 calc ratio,"转向看最新期、规模看 TTM"的判读模板与质量检查清单。当任务涉及财报、季报、业绩、利润拆分、同比环比、毛利率、现金流、扣非时加载;只查行情 / 公告 / 产业链结构、或只讨论概念不涉及财务数字的任务不要加载。取数层不做任何算术,所有派生数字出自 calc;不给投资动作建议。
---
# 财报拆解(earnings-analysis)

## 0. 四条铁律
1. A 股财报披露的是**报告期累计值**(Q1 / H1 / Q1–Q3 / 全年);任何"单季""环比"都必须经 `quarterize` 拆出来,不在脑子里减。
2. **扣非 vs 归母**:估值分子用扣非(一次性损益不能 ×4),增速主判用归母(与一致预期 EPS 同口径),两者并列报、差异大时必须解释(投资收益 / 补助 / 减值 / 公允价值变动)。
3. 分子分母同期、同口径:同比对同季、TTM 对 TTM,不拿累计值比单季。
4. 比率(毛利率 / 净利率 / 费用率 / 负债率 / 占比)一律 `ratio(numerator, denominator, label, unit_in)`,两数同单位由你保证,calc 不换算单位。


## 详情（按需）
- 研究最高纪律：`methodology/constitution.md`
- 计算契约：`calc/SPEC.md`（金额/比率/倍数必须经 `calc/cli.py`，禁止心算）
- 取数只跑登记脚本：`.agents/skills/data-access/scripts/`；校验：`scripts/check_fetch_allowlist.py`
- 长参数表与阶段产物清单以 SPEC / company-research 编排器为准，本 skill 不再复述。
