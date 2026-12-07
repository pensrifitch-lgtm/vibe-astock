---
name: valuation
description: 成长股估值口径手册(A 股为主,US/HK 通用):扣非×4 年化 PE、前瞻 PE、TTM PE 历史分位、PEG(扣非×4 PE ÷ 前瞻 CAGR)、前瞻 CAGR 与 TTM 同比交叉验证、一致预期分歧、四锚 PE 消化年数与"30 倍锚三铁律"、判读规则与常见错误。当任务涉及估值、PE、PEG、贵不贵、能不能消化、历史分位、一致预期时加载;只讨论概念、与估值无关的取数 / 行情 / 公告问题不要加载。所有数字一律经 calc/ 计算,本 skill 只管口径与判读,不给价格锚、不给投资动作建议。
---
# 成长股估值口径(valuation)

## 0. 四条铁律
1. 每一个 PE / CAGR / PEG / 年数都必须是一次 `calc/cli.py` 调用的输出(带 calculation_id 与输入证据 id);没有对应证据就写"未获取:原因",不拿记忆或别的口径顶替。
2. **不输出价格锚**(目标价 / 合理价 / 买入价 / 止损价)。消化年数的"锚"是 PE 倍数情景,不是价格;报告里只给"情景 → 年数"表和裁决点。
3. **PEG 低 ≠ 安全**:PEG 的分母(前瞻 CAGR)是整条计算里唯一的预测,周期一转 E 被下修、PEG 跳升。任何 PEG 判读必须同时给出"前瞻 vs TTM 事实是否对得上"。
4. 单位与报告期随证据原样带入 calc,由 calc 归一;不在提示词里换算万元 / 亿元、不自己年化。


## 详情（按需）
- 研究最高纪律：`methodology/constitution.md`
- 计算契约：`calc/SPEC.md`（金额/比率/倍数必须经 `calc/cli.py`，禁止心算）
- 取数只跑登记脚本：`.agents/skills/data-access/scripts/`；校验：`scripts/check_fetch_allowlist.py`
- 长参数表与阶段产物清单以 SPEC / company-research 编排器为准，本 skill 不再复述。
