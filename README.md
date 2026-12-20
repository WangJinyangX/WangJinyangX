<div align="center">

<img src="assets/profile-banner-wide.svg" width="100%" alt="晨光下的雪山、松林与高山湖泊">

<img src="https://readme-typing-svg.demolab.com/?font=Fira+Code&amp;weight=600&amp;size=24&amp;duration=2800&amp;pause=1200&amp;color=5C91E6&amp;center=true&amp;vCenter=true&amp;width=620&amp;height=48&amp;lines=Hi%2C+I%E2%80%99m+Jinyang+Wang;Building+AI+apps+you+can+verify" alt="Hi, I’m Jinyang Wang · Building AI apps you can verify">

<a href="#user-content--featured-projects"><img src="https://img.shields.io/badge/Projects-245A81?style=flat-square&amp;logo=github&amp;logoColor=white" alt="跳转到代表项目"></a>
<a href="#user-content--open-source-contributions"><img src="https://img.shields.io/badge/Open_Source-326C64?style=flat-square&amp;logo=git&amp;logoColor=white" alt="跳转到开源贡献"></a>
<a href="#user-content--tech-stack"><img src="https://img.shields.io/badge/Tech_Stack-344968?style=flat-square&amp;logo=data:image/svg%2Bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSIyNCIgaGVpZ2h0PSIyNCIgdmlld0JveD0iMCAwIDI0IDI0Ij48cGF0aCBmaWxsPSIjZmZmIiBkPSJNMjIgNWE2LjMgNi4zIDAgMCAxLTguNiA4LjZsLTggOGEyLjUgMi41IDAgMCAxLTMuNS0zLjVsOC04QTYuMyA2LjMgMCAwIDEgMTguNSAxbC00LjIgNC4yIDMuNSAzLjV6Ii8%2BPC9zdmc%2B" alt="跳转到技术栈"></a>

</div>

<h2 align="center">👨‍💻 About Me</h2>

<p align="center">
  🔭 我开发 <strong>AI Agent 应用</strong>，让模型参与研究、规划和故障排查。<br>
  💡 模型提出方案，程序校验约束，关键操作由使用者确认。<br>
  🌱 我也为开源框架修复重复调用、状态丢失等问题，并补充回归测试。
</p>

## 🧩 Featured Projects

| 项目与技术栈 | 项目说明与示例 |
| :---: | --- |
| **[DeepResearch](https://github.com/WangJinyangX/DeepResearch)**<br>LangGraph<br>Spring Boot<br>Milvus | **研究报告与原文核验**<br>研究助手检索网页或授权资料，生成带引用的报告。读者可回查原文，针对疑点单独补查。审核通过后，系统冻结正文、证据与发布范围。<br>[研究流程](https://github.com/WangJinyangX/DeepResearch#从问题到报告) · [评测记录](https://github.com/WangJinyangX/DeepResearch/blob/main/docs/evaluation-closeout.md) |
| **[AI 旅行规划](https://github.com/WangJinyangX/langchain-trip-planner)**<br>LangGraph<br>高德 MCP<br>Java | **按天调整旅行计划**<br>选中第二天，输入“多留点时间给故宫”。Agent 通过高德 MCP 查询候选地点，本地求解器按预约、路程和游览时长排程。用户确认后只更新当天行程。<br>[界面预览](https://github.com/WangJinyangX/langchain-trip-planner#界面预览) · [改排示例](https://github.com/WangJinyangX/langchain-trip-planner#怎样让助手改行程) |
| **[Causelume](https://github.com/WangJinyangX/Causelume)**<br>HolmesGPT<br>Prometheus<br>Loki | **故障诊断与证据回放**<br>值班人员选定故障时段后，系统将指标和脱敏日志保存为快照，供 HolmesGPT 只读分析。团队可回查诊断依据，也能回放同一组证据比较模型。<br>[界面截图](https://github.com/WangJinyangX/Causelume#控制台实景) · [诊断评测](https://github.com/WangJinyangX/Causelume/blob/main/docs/agent-evaluation.md) |
| **[TillWeave](https://github.com/WangJinyangX/TillWeave)**<br>Spring Boot<br>Python<br>PostgreSQL | **门店销售变化分析**<br>净销售少了 700 元，都是缺货造成的吗？在合成案例中，后端核算支付和退款差额，Agent 对照库存与分时销量，发现缺货前销量已下降。<br>[分析案例](https://github.com/WangJinyangX/TillWeave#从净销售下降-700-元查到门店证据) |
| **[ManuLattice](https://github.com/WangJinyangX/ManuLattice)**<br>Spring Boot<br>FastAPI<br>PostgreSQL | **原料批次与交付追溯**<br>质检员可从原料批号查到受影响的客户交付，也能从发货单反查原料。调查助手根据授权记录列出已核实的事实和待确认事项。<br>[操作界面](https://github.com/WangJinyangX/ManuLattice#运行截图) |
| **[ShopMate-AI](https://github.com/WangJinyangX/ShopMate-AI)**<br>TypeScript<br>Vue&nbsp;3<br>SQLite FTS5 | **智能导购与售后咨询**<br>导购助手按预算和配送地区筛选有货的商品，结合关键词和向量检索回答退换货问题，并引用商家政策。顾客确认加购后，后端重新校验权限和业务状态。<br>[导购示例](https://github.com/WangJinyangX/ShopMate-AI#智能导购与-ai-agent) |

## 🔭 Focus

- **可溯源 RAG** · 按资料权限检索，结合关键词与向量召回，将引用定位到原文，证据不足时标明缺口。
- **Agent 编排与操作确认** · 用 LangGraph 编排任务，通过 MCP 或业务接口查询数据，执行前核对用户确认的内容和最新业务状态。
- **Agent 执行可靠性** · 用回归测试检查重试是否超出预算、并行分支是否重复调用模型、任务恢复后是否丢失状态。
- **经营分析与数据权限** · 后端按企业和门店权限计算同店销售差额，Agent 用脱敏数据核对假设，列出正反证据。
- **Agent 评测** · 在固定业务用例上比较模型与检索策略，逐案核对任务结果、引用依据、工具调用、耗时和费用。

## 🌱 Open Source Contributions

以下三项改动均已由上游合并。

- **Spring AI Alibaba** · 将模型重试计入调用预算，修复限额为 1 次却发出 3 次请求的问题。[PR&nbsp;#5219](https://github.com/alibaba/spring-ai-alibaba/pull/5219)
- **RAGFlow** · 让两个并行输出共用一次 Agent 执行，各自拿到完整消息。[PR&nbsp;#23717](https://github.com/infiniflow/ragflow/pull/23717)
- **Haystack Core Integrations** · 恢复 Dragonfly 的向量检索评分，保留精确匹配时的零距离。[PR&nbsp;#4470](https://github.com/deepset-ai/haystack-core-integrations/pull/4470)

[**查看全部开源贡献与技术讨论**](docs/contributions/README.md)

## 🛠 Tech Stack

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=java%2Cspring%2Cpython%2Cfastapi%2Cvue%2Cmysql%2Cpostgres%2Credis%2Cdocker%2Cgithubactions%2Cprometheus%2Cgrafana&amp;perline=12&amp;theme=dark">
    <img src="https://skillicons.dev/icons?i=java%2Cspring%2Cpython%2Cfastapi%2Cvue%2Cmysql%2Cpostgres%2Credis%2Cdocker%2Cgithubactions%2Cprometheus%2Cgrafana&amp;perline=12&amp;theme=light" alt="Java、Spring Boot、Python、FastAPI、Vue 3、MySQL、PostgreSQL、Redis、Docker、GitHub Actions、Prometheus、Grafana">
  </picture>
</p>

**Agent** · LangGraph、HolmesGPT、高德 MCP<br>
**检索与观测** · Milvus、Chroma、SQLite FTS5、RRF、Prometheus、Loki<br>
**AI Coding** · 使用 Codex 辅助源码分析、问题复现、回归测试与代码审查。

## 🐍 Contributions

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/WangJinyangX/WangJinyangX/output/github-snake-dark.svg">
    <img src="https://raw.githubusercontent.com/WangJinyangX/WangJinyangX/output/github-snake.svg" width="800" alt="基于 GitHub 公开贡献日历生成的贪吃蛇动画">
  </picture>
</p>
