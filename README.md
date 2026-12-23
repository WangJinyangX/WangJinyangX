<img src="assets/agent-network.svg" width="100%" alt="Jinyang Wang · AI Application Developer · Building AI apps you can verify">

<p align="center">
  <a href="#user-content-featured-projects"><strong>Featured Projects</strong></a>　 · 　
  <a href="#user-content-open-source"><strong>Open Source</strong></a>　 · 　
  <a href="#user-content-tech-stack"><strong>Tech Stack</strong></a>
</p>

我用 **Java 和 Python** 开发 **AI Agent** 应用，帮助用户做研究、规划行程和排查故障。我的设计重点是让用户能回查答案的依据，并在助手执行关键操作前预览和确认。

在开源社区，我主要修复 Agent 重复调用工具、会话恢复时丢失状态等问题，并补充回归测试。

## Featured Projects

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/WangJinyangX/DeepResearch"><img src="assets/projects/deepresearch.svg" width="100%" alt="DeepResearch · 研究工作台"></a>
      <p>从网页和授权资料生成研究报告。读者可以逐条核对引用，针对遗漏的问题补查，再交给团队审核发布。</p>
      <code>LangGraph</code> <code>Spring Boot</code> <code>Milvus</code>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/WangJinyangX/langchain-trip-planner"><img src="assets/projects/trip-planner.svg" width="100%" alt="langchain-trip-planner · AI 旅行规划"></a>
      <p>结合高德地图、固定预约和路程安排自由行。想调整某一天时，用自然语言提出要求，预览后再确认。</p>
      <code>LangGraph</code> <code>高德 MCP</code> <code>Java</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/WangJinyangX/Causelume"><img src="assets/projects/causelume.svg" width="100%" alt="Causelume · 故障诊断"></a>
      <p>值班人员从告警工单发起调查，可借助 HolmesGPT 核对指标与脱敏日志，记录处置过程并验证服务恢复情况。</p>
      <code>HolmesGPT</code> <code>Prometheus</code> <code>Loki</code>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/WangJinyangX/TillWeave"><img src="assets/projects/tillweave.svg" width="100%" alt="TillWeave · 门店经营分析"></a>
      <p>排除数据未交齐的门店后比较同店销售。销售额下降时，助手核对收款、退款和库存，帮助定位原因。</p>
      <code>Spring Boot</code> <code>Python</code> <code>PostgreSQL</code>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/WangJinyangX/ManuLattice"><img src="assets/projects/manulattice.svg" width="100%" alt="ManuLattice · 工厂运营"></a>
      <p>按工厂跟踪订单与备料。助手分析缺料对交期的影响，质检员可按原料批次追溯受影响的订单。</p>
      <code>Spring Boot</code> <code>FastAPI</code> <code>PostgreSQL</code>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/WangJinyangX/ShopMate-AI"><img src="assets/projects/shopmate.svg" width="100%" alt="ShopMate-AI · 商城导购"></a>
      <p>按预算、收货地区和库存推荐商品，引用商家政策解答疑问。加购、取消订单和申请售后均需顾客确认。</p>
      <code>TypeScript</code> <code>Vue 3</code> <code>SQLite FTS5</code>
    </td>
  </tr>
</table>

## Open Source

<table>
  <thead>
    <tr>
      <th colspan="2" width="36%">上游项目</th>
      <th width="500">我参与的修复</th>
      <th width="11%">已合并</th>
    </tr>
  </thead>
  <tr>
    <td align="center"><a href="https://github.com/alibaba/spring-ai-alibaba"><img src="https://raw.githubusercontent.com/alibaba/spring-ai-alibaba/5935de325a3a212da3b74c6e311e9748f6b417c3/spring-ai-alibaba-studio/agent-chat-ui/src/app/favicon.png" width="32" alt="Spring AI Alibaba"></a></td>
    <td><a href="https://github.com/alibaba/spring-ai-alibaba"><strong>Spring AI Alibaba</strong></a></td>
    <td>压缩长对话时保留图片，让用户能继续追问图片内容。</td>
    <td align="center"><a href="https://github.com/alibaba/spring-ai-alibaba/pull/5253">#5253</a></td>
  </tr>
  <tr>
    <td align="center"><a href="https://github.com/infiniflow/ragflow"><img src="https://raw.githubusercontent.com/infiniflow/ragflow/935c5caeaf58f736e028da93923c317933233ff6/web/public/logo.svg" width="26" alt="RAGFlow"></a></td>
    <td><a href="https://github.com/infiniflow/ragflow"><strong>RAGFlow</strong></a></td>
    <td>让并行消息节点共享一次 Agent 执行，避免重复调用模型。</td>
    <td align="center"><a href="https://github.com/infiniflow/ragflow/pull/23717">#23717</a></td>
  </tr>
  <tr>
    <td align="center"><a href="https://github.com/apache/skywalking"><img src="https://skywalking.apache.org/favicons/apple-touch-icon.png" width="32" alt="Apache SkyWalking"></a></td>
    <td><a href="https://github.com/apache/skywalking"><strong>Apache SkyWalking</strong></a></td>
    <td>采样时排除已知的非模型操作，避免误计模型评分。</td>
    <td align="center"><a href="https://github.com/apache/skywalking/pull/14357">#14357</a></td>
  </tr>
  <tr>
    <td align="center"><a href="https://github.com/Mintplex-Labs/anything-llm"><img src="https://raw.githubusercontent.com/Mintplex-Labs/anything-llm/5290caa96209d3cdb3d24ff0c308083f613a745e/frontend/public/favicon.png" width="26" alt="AnythingLLM"></a></td>
    <td><a href="https://github.com/Mintplex-Labs/anything-llm"><strong>AnythingLLM</strong></a></td>
    <td>让 Agent 在单次回答中严格遵守工具调用次数上限。</td>
    <td align="center"><a href="https://github.com/Mintplex-Labs/anything-llm/pull/7830">#7830</a></td>
  </tr>
  <tr>
    <td align="center"><a href="https://github.com/comet-ml/opik"><img src="https://raw.githubusercontent.com/comet-ml/opik/c3512bb166882753b0a06f7b1684d64832301f45/apps/opik-frontend/src/icons/opik.svg" width="26" alt="Opik"></a></td>
    <td><a href="https://github.com/comet-ml/opik"><strong>Opik</strong></a></td>
    <td>隔离并发运行的 Haystack 任务，避免混用追踪 ID。</td>
    <td align="center"><a href="https://github.com/comet-ml/opik/pull/10571">#10571</a></td>
  </tr>
  <tr>
    <td align="center"><a href="https://github.com/deepset-ai/haystack-core-integrations"><img src="https://raw.githubusercontent.com/deepset-ai/haystack/4f7a1c31d2419473a26c357d4a80861ffa5b9ea9/docs-website/static/img/logo.svg" width="26" alt="Haystack Core Integrations"></a></td>
    <td><a href="https://github.com/deepset-ai/haystack-core-integrations"><strong>Haystack Core Integrations</strong></a></td>
    <td>让 Valkey 检索组件在 Dragonfly 上正确返回向量评分。</td>
    <td align="center"><a href="https://github.com/deepset-ai/haystack-core-integrations/pull/4470">#4470</a></td>
  </tr>
  <tr>
    <td align="center"><a href="https://github.com/langbot-app/LangBot"><img src="https://raw.githubusercontent.com/langbot-app/LangBot/1046d99885ebe4b543a7acbe021f512fca573106/res/logo-blue.png" width="26" alt="LangBot"></a></td>
    <td><a href="https://github.com/langbot-app/LangBot"><strong>LangBot</strong></a></td>
    <td>把本地向量推理移出事件循环，让其他对话可以及时响应。</td>
    <td align="center"><a href="https://github.com/langbot-app/LangBot/pull/3791">#3791</a></td>
  </tr>
</table>

[**查看已合并的开源贡献**](docs/contributions/README.md)

## Tech Stack

<table>
  <tr>
    <td align="center" width="33%">
      <strong>应用开发</strong><br><br>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=java%2Cspring%2Cpython%2Cfastapi&amp;theme=dark">
        <img src="https://skillicons.dev/icons?i=java%2Cspring%2Cpython%2Cfastapi&amp;theme=light" width="260" alt="Java、Spring Boot、Python、FastAPI">
      </picture>
    </td>
    <td align="center" width="33%">
      <strong>前端与数据</strong><br><br>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=vue%2Cmysql%2Cpostgres%2Credis&amp;theme=dark">
        <img src="https://skillicons.dev/icons?i=vue%2Cmysql%2Cpostgres%2Credis&amp;theme=light" width="260" alt="Vue 3、MySQL、PostgreSQL、Redis">
      </picture>
    </td>
    <td align="center" width="33%">
      <strong>部署与观测</strong><br><br>
      <picture>
        <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=docker%2Cgithubactions%2Cprometheus%2Cgrafana&amp;theme=dark">
        <img src="https://skillicons.dev/icons?i=docker%2Cgithubactions%2Cprometheus%2Cgrafana&amp;theme=light" width="260" alt="Docker、GitHub Actions、Prometheus、Grafana">
      </picture>
    </td>
  </tr>
</table>

- **Agent 编排** · 用 LangGraph 管理任务状态，通过 MCP 和业务接口调用工具，在执行前核对权限和用户确认的内容。
- **检索与引用** · 用 Milvus、Chroma 或 SQLite FTS5 检索资料，结合关键词与向量召回，把引用定位到原文。
- **评测与回归** · 在固定用例上核对答案、引用和工具调用，比较耗时与费用，测试超时、重试和中断恢复。
- **AI Coding** · 用 Codex 辅助阅读源码、复现问题、编写回归测试和审查代码。

## Contributions

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/WangJinyangX/WangJinyangX/output/github-snake-dark.svg">
    <img src="https://raw.githubusercontent.com/WangJinyangX/WangJinyangX/output/github-snake.svg" width="100%" alt="基于 GitHub 公开贡献日历生成的贪吃蛇动画">
  </picture>
</p>
