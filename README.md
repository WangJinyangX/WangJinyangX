<img src="assets/agent-network.svg" width="100%" alt="Jinyang Wang · AI Application Developer · Agent 从问题规划、并行检索与工具调用到核验证据并作答">

<p align="center">
  <a href="#user-content--featured-projects"><strong>Featured Projects</strong></a>　 · 　
  <a href="#user-content--open-source"><strong>Open Source</strong></a>　 · 　
  <a href="#user-content--tech-stack"><strong>Tech Stack</strong></a>
</p>

<p align="center">
  我开发 <strong>AI Agent 应用</strong>，让研究报告能回查原文，让行程变更可以先预览、再确认。<br>
  在开源社区，我修复工具重复调用、会话恢复时丢失状态等问题，并补充回归测试。
</p>

<h2><img src="assets/projects.svg" width="23" alt=""> Featured Projects</h2>

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/WangJinyangX/DeepResearch"><img src="assets/projects/deepresearch.svg" width="100%" alt="DeepResearch · 研究工作台"></a>
      <p>从网页和授权资料生成研究报告。逐条回查引用，找出还没回答的问题，定向补查后交给团队审核发布。</p>
      <code>LangGraph</code> <code>Spring Boot</code> <code>Milvus</code>
      <p><a href="https://github.com/WangJinyangX/DeepResearch">源码</a> · <a href="https://github.com/WangJinyangX/DeepResearch#从问题到报告">界面预览</a> · <a href="https://github.com/WangJinyangX/DeepResearch#两个研究示例">研究示例</a> · <a href="https://github.com/WangJinyangX/DeepResearch#架构与目录">架构</a> · <a href="https://github.com/WangJinyangX/DeepResearch/releases/latest">发行版</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/WangJinyangX/langchain-trip-planner"><img src="assets/projects/trip-planner.svg" width="100%" alt="langchain-trip-planner · AI 旅行规划"></a>
      <p>用高德地图查询地点，按预约和交通时间规划行程。临时改一天的计划时，先预览新路线，确认后再更新。</p>
      <code>LangGraph</code> <code>高德 MCP</code> <code>Java</code>
      <p><a href="https://github.com/WangJinyangX/langchain-trip-planner">源码</a> · <a href="https://github.com/WangJinyangX/langchain-trip-planner#界面预览">界面预览</a> · <a href="https://github.com/WangJinyangX/langchain-trip-planner#怎样让助手改行程">局部改排</a> · <a href="https://github.com/WangJinyangX/langchain-trip-planner#架构与目录">架构</a> · <a href="https://github.com/WangJinyangX/langchain-trip-planner/releases/latest">发行版</a></p>
    </td>
  </tr>
</table>

### More Projects

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/WangJinyangX/Causelume"><img src="assets/projects/causelume.svg" width="100%" alt="Causelume · 故障诊断"></a>
      <p>值班人员从告警工单发起调查，可借助 HolmesGPT 核对指标与脱敏日志，记录处置过程并验证服务恢复情况。</p>
      <code>HolmesGPT</code> <code>Prometheus</code> <code>Loki</code>
      <p><a href="https://github.com/WangJinyangX/Causelume">源码</a> · <a href="https://github.com/WangJinyangX/Causelume#一次结算接口-503-的处理过程">503 排查</a> · <a href="https://github.com/WangJinyangX/Causelume#系统架构">架构</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/WangJinyangX/TillWeave"><img src="assets/projects/tillweave.svg" width="100%" alt="TillWeave · 门店经营分析"></a>
      <p>排除数据未交齐的门店后比较同店销售。销售额下降时，助手核对收款、退款和库存，帮助定位原因。</p>
      <code>Spring Boot</code> <code>Python</code> <code>PostgreSQL</code>
      <p><a href="https://github.com/WangJinyangX/TillWeave">源码</a> · <a href="https://github.com/WangJinyangX/TillWeave#从净销售下降-700-元查到门店证据">门店案例</a> · <a href="https://github.com/WangJinyangX/TillWeave#架构与源码入口">架构</a></p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/WangJinyangX/ManuLattice"><img src="assets/projects/manulattice.svg" width="100%" alt="ManuLattice · 工厂运营"></a>
      <p>按工厂跟踪订单与备料。助手分析缺料对交期的影响，质检员可按原料批次追溯受影响的订单。</p>
      <code>Spring Boot</code> <code>FastAPI</code> <code>PostgreSQL</code>
      <p><a href="https://github.com/WangJinyangX/ManuLattice">源码</a> · <a href="https://github.com/WangJinyangX/ManuLattice#合成订单样板">订单样例</a> · <a href="https://github.com/WangJinyangX/ManuLattice#架构与使用范围">架构</a></p>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/WangJinyangX/ShopMate-AI"><img src="assets/projects/shopmate.svg" width="100%" alt="ShopMate-AI · 商城导购"></a>
      <p>按预算、收货地区和库存推荐商品，引用商家政策解答疑问。加购、取消订单和申请售后均需顾客确认。</p>
      <code>TypeScript</code> <code>Vue 3</code> <code>SQLite FTS5</code>
      <p><a href="https://github.com/WangJinyangX/ShopMate-AI">源码</a> · <a href="https://github.com/WangJinyangX/ShopMate-AI#智能导购与-ai-agent">导购示例</a> · <a href="https://github.com/WangJinyangX/ShopMate-AI#运行架构">架构</a></p>
    </td>
  </tr>
</table>

<img src="assets/divider.svg" width="100%" alt="">

<h2><img src="assets/upstream.svg" width="23" alt=""> Open Source</h2>

<table>
  <thead>
    <tr>
      <th colspan="2" width="36%">上游项目</th>
      <th width="600">我参与的修复</th>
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

<a href="docs/contributions/README.md"><img src="https://raw.githubusercontent.com/WangJinyangX/WangJinyangX/output/merged-prs.svg" width="100%" alt="我在以上七个上游仓库中已合并的公开 PR 数量，按仓库统计，每日更新"></a>

[**查看已合并的开源贡献**](docs/contributions/README.md)

<img src="assets/divider.svg" width="100%" alt="">

<h2><img src="assets/stack.svg" width="23" alt=""> Tech Stack</h2>

<table>
  <tr>
    <td width="22%"><strong>AI &amp; Agents</strong></td>
    <td width="750">
      <img src="https://img.shields.io/badge/LangGraph-114B53?style=flat-square&amp;logo=langgraph&amp;logoColor=79F8DE" height="23" alt="LangGraph">
      <img src="https://img.shields.io/badge/LangChain%20Core-114B53?style=flat-square&amp;logo=langchain&amp;logoColor=79F8DE" height="23" alt="LangChain Core">
      <img src="https://img.shields.io/badge/MCP-114B53?style=flat-square&amp;logo=modelcontextprotocol&amp;logoColor=79F8DE" height="23" alt="MCP">
      <img src="https://img.shields.io/badge/HolmesGPT-114B53?style=flat-square" height="23" alt="HolmesGPT">
      <br>用 LangGraph 编排任务，按需调用地图和诊断工具。
    </td>
  </tr>
  <tr>
    <td width="22%"><strong>RAG &amp; Data</strong></td>
    <td width="750">
      <img src="https://img.shields.io/badge/Milvus-174066?style=flat-square&amp;logo=milvus&amp;logoColor=86DDFE" height="23" alt="Milvus">
      <img src="https://img.shields.io/badge/Chroma-174066?style=flat-square" height="23" alt="Chroma">
      <img src="https://img.shields.io/badge/SQLite%20FTS5-174066?style=flat-square&amp;logo=sqlite&amp;logoColor=86DDFE" height="23" alt="SQLite FTS5">
      <img src="https://img.shields.io/badge/PostgreSQL-174066?style=flat-square&amp;logo=postgresql&amp;logoColor=86DDFE" height="23" alt="PostgreSQL">
      <img src="https://img.shields.io/badge/Redis-174066?style=flat-square&amp;logo=redis&amp;logoColor=86DDFE" height="23" alt="Redis">
      <br>结合关键词和向量检索，融合排序后把引用定位到原文。
    </td>
  </tr>
  <tr>
    <td width="22%"><strong>Development</strong></td>
    <td width="750">
      <img src="https://img.shields.io/badge/Java-313969?style=flat-square" height="23" alt="Java">
      <img src="https://img.shields.io/badge/Spring%20Boot-313969?style=flat-square&amp;logo=springboot&amp;logoColor=BBC7FF" height="23" alt="Spring Boot">
      <img src="https://img.shields.io/badge/Python-313969?style=flat-square&amp;logo=python&amp;logoColor=BBC7FF" height="23" alt="Python">
      <img src="https://img.shields.io/badge/FastAPI-313969?style=flat-square&amp;logo=fastapi&amp;logoColor=BBC7FF" height="23" alt="FastAPI">
      <img src="https://img.shields.io/badge/Vue%203-313969?style=flat-square&amp;logo=vuedotjs&amp;logoColor=BBC7FF" height="23" alt="Vue 3">
      <br>由后端校验数据权限、库存和用户确认的操作范围。
    </td>
  </tr>
  <tr>
    <td width="22%"><strong>Infrastructure</strong></td>
    <td width="750">
      <img src="https://img.shields.io/badge/Docker-423468?style=flat-square&amp;logo=docker&amp;logoColor=D7BDFD" height="23" alt="Docker">
      <img src="https://img.shields.io/badge/GitHub%20Actions-423468?style=flat-square&amp;logo=githubactions&amp;logoColor=D7BDFD" height="23" alt="GitHub Actions">
      <img src="https://img.shields.io/badge/Prometheus-423468?style=flat-square&amp;logo=prometheus&amp;logoColor=D7BDFD" height="23" alt="Prometheus">
      <img src="https://img.shields.io/badge/Grafana-423468?style=flat-square&amp;logo=grafana&amp;logoColor=D7BDFD" height="23" alt="Grafana">
      <br>用容器交付应用，通过指标和链路追踪排查异常。
    </td>
  </tr>
  <tr>
    <td width="22%"><strong>AI Coding</strong></td>
    <td width="750">
      <img src="https://img.shields.io/badge/Codex-114B53?style=flat-square" height="23" alt="Codex">
      <br>辅助阅读源码、复现问题、编写回归测试和审查代码。
    </td>
  </tr>
</table>

**评测与回归** · 在固定用例上核对答案、引用和工具调用，比较耗时与费用，测试超时、重试和中断恢复。

<img src="assets/divider.svg" width="100%" alt="">

<h2><img src="assets/activity.svg" width="23" alt=""> Contributions</h2>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/WangJinyangX/WangJinyangX/output/github-snake-dark.svg">
    <img src="https://raw.githubusercontent.com/WangJinyangX/WangJinyangX/output/github-snake.svg" width="100%" alt="基于 GitHub 公开贡献日历生成的贪吃蛇动画">
  </picture>
</p>
