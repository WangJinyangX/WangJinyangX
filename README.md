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

<table>
  <thead>
    <tr>
      <th align="center" width="15%">项目</th>
      <th align="center">项目介绍</th>
      <th align="center" width="30%">技术栈</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="left"><strong><a href="https://github.com/WangJinyangX/DeepResearch">DeepResearch</a></strong></td>
      <td align="left">团队在同一工作台撰写、审核和发布研究报告。Agent 检索网页或授权资料，读者可回查引用原文，针对未解答的问题单独补查。</td>
      <td align="left">LangGraph · Spring&nbsp;Boot · Milvus</td>
    </tr>
    <tr>
      <td align="left"><strong><a href="https://github.com/WangJinyangX/langchain-trip-planner">AI&nbsp;旅行规划</a></strong></td>
      <td align="left">自由行助手用高德地图查找景点和餐厅，按偏好、预约和路程规划每日行程。想改某一天时，说出新要求，预览后再确认。</td>
      <td align="left">LangGraph · 高德&nbsp;MCP · Java</td>
    </tr>
    <tr>
      <td align="left"><strong><a href="https://github.com/WangJinyangX/Causelume">Causelume</a></strong></td>
      <td align="left">值班人员从告警工单发起调查，可借助 HolmesGPT 分析监控指标和脱敏日志，核对诊断依据、记录处理措施并验证服务是否恢复。</td>
      <td align="left">HolmesGPT · Prometheus · Loki</td>
    </tr>
    <tr>
      <td align="left"><strong><a href="https://github.com/WangJinyangX/TillWeave">TillWeave</a></strong></td>
      <td align="left">总部可以比较各门店的销售表现，单独查看数据不全的门店。销售额下降时，助手核对收款和退款，对照缺货前后的销量排查原因。</td>
      <td align="left">Spring&nbsp;Boot · Python · PostgreSQL</td>
    </tr>
    <tr>
      <td align="left"><strong><a href="https://github.com/WangJinyangX/ManuLattice">ManuLattice</a></strong></td>
      <td align="left">面向多工厂的生产管理平台，支持备料、生产和分批交付。调查助手分析缺料与交期风险，质检员可按原料批次追查受影响的订单。</td>
      <td align="left">Spring&nbsp;Boot · FastAPI · PostgreSQL</td>
    </tr>
    <tr>
      <td align="left"><strong><a href="https://github.com/WangJinyangX/ShopMate-AI">ShopMate-AI</a></strong></td>
      <td align="left">自营商城的导购助手按预算、配送地区和库存筛选商品，引用商家政策解答退换货问题。加购、取消待付款订单或申请售后均需顾客确认。</td>
      <td align="left">TypeScript · Vue&nbsp;3 · SQLite&nbsp;FTS5</td>
    </tr>
  </tbody>
</table>

## 🔭 Focus

- **可溯源 RAG** · 按资料权限检索，结合关键词与向量召回，将引用定位到原文，证据不足时标明缺口。
- **Agent 编排与操作确认** · 用 LangGraph 编排任务，通过 MCP 或业务接口查询数据，执行前核对用户确认的内容和最新业务状态。
- **Agent 执行可靠性** · 用回归测试检查重试是否超出预算、并行分支是否重复调用模型、任务恢复后是否丢失状态。
- **经营分析与数据权限** · 后端按企业和门店权限计算同店销售差额，Agent 用脱敏数据核对假设，列出正反证据。
- **Agent 评测** · 在固定业务用例上比较模型与检索策略，逐案核对任务结果、引用依据、工具调用、耗时和费用。

## 🌱 Open Source Contributions

- **[Spring AI Alibaba](https://github.com/alibaba/spring-ai-alibaba)** · A Java framework for building AI agents and multi-agent workflows.
- **[RAGFlow](https://github.com/infiniflow/ragflow)** · An open-source platform for building AI agents that answer questions using your documents.
- **[Apache SkyWalking](https://github.com/apache/skywalking)** · A platform for monitoring and tracing distributed systems.
- **[AnythingLLM](https://github.com/Mintplex-Labs/anything-llm)** · An AI workspace for chatting with documents and automating tasks with agents.
- **[Opik](https://github.com/comet-ml/opik)** · An open-source platform for tracing, evaluating, and monitoring AI agents and LLM applications.
- **[Haystack Core Integrations](https://github.com/deepset-ai/haystack-core-integrations)** · Python packages that connect Haystack to models, vector databases, and tools.
- **[LangBot](https://github.com/langbot-app/LangBot)** · A platform for bringing AI assistants into chat apps like WeChat, Slack, and Discord.

[**查看已合并的开源贡献**](docs/contributions/README.md)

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
