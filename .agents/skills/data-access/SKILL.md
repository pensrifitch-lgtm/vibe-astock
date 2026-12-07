---
name: data-access
description: A 股零鉴权取数手册。当需要真实的行情 / 市值 / 估值快照、季度报告期累计财务数据、机构一致预期 EPS、PE 历史序列、公告标题、日 K 线、交易日历时使用;只允许运行本 skill 登记的脚本取数(腾讯 / 新浪 / 同花顺 / baostock / 深交所 / 东财),禁止凭模型记忆给数,禁止自造爬虫。概念解释、观点讨论等不需要取数的话题不要加载。
---
# A 股零鉴权取数(data-access)

## 详情（按需）
- 研究最高纪律：`methodology/constitution.md`
- 计算契约：`calc/SPEC.md`（金额/比率/倍数必须经 `calc/cli.py`，禁止心算）
- 取数只跑登记脚本：`.agents/skills/data-access/scripts/`；校验：`scripts/check_fetch_allowlist.py`
- 长参数表与阶段产物清单以 SPEC / company-research 编排器为准，本 skill 不再复述。
