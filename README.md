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

| 项目 | 解决的问题 | 技术栈 |
| :---: | --- | :---: |
| **[Deep&#8203;Research](https://github.com/WangJinyangX/DeepResearch)** | 研究结论难以核实时，读者可回查引用原文，针对证据缺口单独补查。 | <sub>LangGraph · Spring Boot · Milvus</sub> |
| **[AI 旅行规&#8288;划](https://github.com/WangJinyangX/langchain-trip-planner)** | 临时改行程时，按预约和交通耗时重排指定日期，保留其余安排。 | <sub>LangGraph · 高德 MCP · Java</sub> |
| **[Cause&#8203;lume](https://github.com/WangJinyangX/Causelume)** | 故障恢复后，值班人员仍能用事发时的指标和日志复核诊断结论。 | <sub>HolmesGPT · Prometheus · Loki</sub> |
| **[Till&#8203;Weave](https://github.com/WangJinyangX/TillWeave)** | 门店销售下滑时，运营人员可对照库存和分时销量，排查缺货的影响。 | <sub>Spring Boot · Python · PostgreSQL</sub> |
| **[Manu&#8203;Lattice](https://github.com/WangJinyangX/ManuLattice)** | 原料出现质量问题时，质检员可按批次查出哪些客户收到了相关产品。 | <sub>Spring Boot · FastAPI · PostgreSQL</sub> |
| **[Shop&#8203;Mate-AI](https://github.com/WangJinyangX/ShopMate-AI)** | 顾客可按预算和配送地区筛选有货的商品，并核对商家的退换政策。 | <sub>TypeScript · Vue&nbsp;3 · SQLite FTS5</sub> |

## 🔭 Focus

- **可溯源 RAG** · 按资料权限检索，结合关键词与向量召回，将引用定位到原文，证据不足时标明缺口。
- **Agent 编排与操作确认** · 用 LangGraph 编排任务，通过 MCP 或业务接口查询数据，执行前核对用户确认的内容和最新业务状态。
- **Agent 执行可靠性** · 用回归测试检查重试是否超出预算、并行分支是否重复调用模型、任务恢复后是否丢失状态。
- **经营分析与数据权限** · 后端按企业和门店权限计算同店销售差额，Agent 用脱敏数据核对假设，列出正反证据。
- **Agent 评测** · 在固定业务用例上比较模型与检索策略，逐案核对任务结果、引用依据、工具调用、耗时和费用。

## 🌱 Open Source Contributions

- **[Spring AI Alibaba](https://github.com/alibaba/spring-ai-alibaba)** · A Java framework for building AI agents and multi-agent workflows.
- **[RAGFlow](https://github.com/infiniflow/ragflow)** · An open-source platform for building AI agents that answer questions using your documents.
- **[Haystack Core Integrations](https://github.com/deepset-ai/haystack-core-integrations)** · Python packages that connect Haystack to models, vector databases, and tools.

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
