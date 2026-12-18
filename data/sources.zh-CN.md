# Eurostat 数据来源与变量定义

[English](sources.md) · [中文报告](../report.zh-CN.md)

四份 JSON-stat 文件均于 2026 年 12 月 2 日（新加坡时间）从 Eurostat 下载，覆盖德国（DE）和法国（FR）。财政数据的更新时间为 2026 年 10 月 21 日 11:00（UTC+2），物价数据为 2026 年 2 月 6 日 23:00（UTC+1）。为保持能源危机期间的统计口径，HICP 沿用历史序列 `prc_hicp_manr` 的 ECOICOP 分类。

| 文件 | 数据集与指标 | 单位及期间 |
| --- | --- | --- |
| [gdp.json](gdp.json) | `gov_10dd_edpt1` 全经济部门（S1）按市场价格计算的 GDP（B1GQ） | 百万欧元，2019—2024 年 |
| [government.json](government.json) | `gov_10dd_edpt1` 一般政府（S13）合并债务总额（GD）、净贷出或净借入（B9）、利息支出（D41PAY） | 百万欧元，2019—2024 年 |
| [fiscal-flows.json](fiscal-flows.json) | `gov_10a_main` 一般政府总收入（TR）和总支出（TE） | 占 GDP 比重（%），2019—2024 年 |
| [hicp.json](hicp.json) | `prc_hicp_manr` 全品类（CP00）调和消费者价格指数同比变化率（RCH_A） | %，2019 年 1 月至 2024 年 12 月 |

原始数据来自欧盟统计局（Eurostat），各表的 API 查询链接见[英文数据说明](sources.md)。在线数据可能随修订而变化。脚本检查缺失值、保留原始观测标记，并在导出时统一舍入。Eurostat 对后续计算及图表处理不承担责任。参见[版权与再利用条款](https://ec.europa.eu/eurostat/help/copyright-notice)。

## 输出表

| 文件 | 指标及解释 |
| --- | --- |
| [年度财政账户](../results/annual-fiscal.csv) | 名义金额以百万欧元计，财政比率按 GDP 的百分比表示。标记栏为空表示原始记录没有标记。 |
| [月度 HICP](../results/monthly-hicp.csv) | 全品类价格同比变化率（%）和原始标记。 |
| [债务分解](../results/debt-decomposition.csv) | 名义 GDP 增速与有效利率以百分比表示，债务增量与存量流量调整另列百万欧元金额。各项贡献以百分点计，舍入前合计等于债务率变动。 |
| [累计结果](../results/window-summary.csv) | 2021 年末与 2024 年末债务率、三年累计贡献、名义债务增量（百万欧元）及完整样本期的通胀峰值。 |
| [债务稳定情景](../results/stabilization-sensitivity.csv) | 期初债务率、名义增速、固定有效利率、稳定债务率所需的初级余额及维持 2024 年初级余额占比时的债务率变化。初级余额为正表示盈余。 |
