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
      <th width="16%">项目</th>
      <th>项目介绍</th>
      <th width="16%">技术栈</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td align="center"><strong><a href="https://github.com/WangJinyangX/DeepResearch">Deep&#8203;Research</a></strong></td>
      <td>Agent 检索公开网页或授权资料，起草带引用的研究报告。读者可回查原文、定向补查未回答的问题，审核通过后冻结正文、证据与发布范围。</td>
      <td align="center">Lang&#8203;Graph<br>Spring Boot<br>Milvus</td>
    </tr>
    <tr>
      <td align="center"><strong><a href="https://github.com/WangJinyangX/langchain-trip-planner">AI 旅行规&#8288;划</a></strong></td>
      <td>通过高德 MCP 查询候选地点，模型按偏好拟定草案，求解器按预约和到离时间排程。支持自然语言局部改排与带引用的攻略问答。</td>
      <td align="center">Lang&#8203;Graph<br>高德 MCP<br>Java</td>
    </tr>
    <tr>
      <td align="center"><strong><a href="https://github.com/WangJinyangX/Causelume">Cause&#8203;lume</a></strong></td>
      <td>冻结 Prometheus 指标和 Loki 日志，供 HolmesGPT 只读分析。值班人员核查推断依据并验证恢复，评测时可回放固定证据对比模型。</td>
      <td align="center">Holmes&#8203;GPT<br>Prome&#8203;theus<br>Loki</td>
    </tr>
    <tr>
      <td align="center"><strong><a href="https://github.com/WangJinyangX/TillWeave">Till&#8203;Weave</a></strong></td>
      <td>总部对比同店净销售，单列数据不全的门店。只读 Agent 按权限核对交易、商品和库存证据，店长接手异常并跟踪处理效果。</td>
      <td align="center">Spring Boot<br>Python<br>Postgre&#8203;SQL</td>
    </tr>
    <tr>
      <td align="center"><strong><a href="https://github.com/WangJinyangX/ManuLattice">Manu&#8203;Lattice</a></strong></td>
      <td>从客户订单追踪备料、生产和分批交付。调查助手依据授权业务记录分析缺料、交期风险和质量异常，可沿批次关系回查证据。</td>
      <td align="center">Spring Boot<br>FastAPI<br>Postgre&#8203;SQL</td>
    </tr>
    <tr>
      <td align="center"><strong><a href="https://github.com/WangJinyangX/ShopMate-AI">Shop&#8203;Mate-AI</a></strong></td>
      <td>Agent 按预算、配送地区和多仓库存筛选商品，通过混合检索引用商家政策。加购、取消待付款订单和申请售后均需顾客确认。</td>
      <td align="center">Type&#8203;Script<br>Vue&nbsp;3<br>SQLite FTS5</td>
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
- **[Haystack Core Integrations](https://github.com/deepset-ai/haystack-core-integrations)** · Python packages that connect Haystack to models, vector databases, and tools.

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
