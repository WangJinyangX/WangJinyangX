## 按项目查看

- [Spring AI Alibaba](#spring-ai-alibaba) · 模型调用预算、上下文限制与任务恢复
- [RAGFlow](#ragflow) · 并行输出与推理内容分离
- [Haystack Core Integrations](#haystack-core-integrations) · Dragonfly 向量检索评分

<h2 align="center">Spring AI Alibaba</h2>

　　[Spring AI Alibaba](https://github.com/alibaba/spring-ai-alibaba) 是用 Java 构建智能助手和工作流的框架。以订单助手为例，它可能先调用工具查订单，再等待用户确认，最后执行下一步。框架用 Agent 协调模型与工具，用图中的节点和分支安排执行顺序，并把中间状态存为检查点，让任务暂停后能从原处继续。

　　**我的贡献**集中在模型调用和任务恢复。我修复了模型重试绕过调用上限、上下文超限后选错备用模型等问题，也处理了工具调用被拒后对话无法接续、循环任务未按配置暂停和并发请求覆盖会话记录的情况。

| 已合并的 PR |
| --- |
| **消除系统语言对待办状态解析的影响**<br>　　在土耳其语环境中，JVM 的大小写转换规则会让 `in_Progress` 被判为未知状态。我用 `Locale.ROOT` 统一状态名的转换规则。回归测试通过实际注册的待办工具传入 JSON，确认英语和土耳其语环境都能保存同一状态，未知值仍会报错。<br>🟣&nbsp;Merged · [PR #5245](https://github.com/alibaba/spring-ai-alibaba/pull/5245) · [Issue #5244](https://github.com/alibaba/spring-ai-alibaba/issues/5244) |
| **上下文超限时只选择有明确预算的备用模型**<br>　　流式调用中，上下文超限异常被外层错误包住，框架可能转向没有配置上下文预算的模型。我在选择备用模型时沿异常链查找超限原因。同步和流式入口的回归测试都确认，只有配置了预算策略的备用模型收到请求。<br>🟣&nbsp;Merged · [PR #5243](https://github.com/alibaba/spring-ai-alibaba/pull/5243) · [Issue #5242](https://github.com/alibaba/spring-ai-alibaba/issues/5242) |
| **流式重试遇到上下文超限时立即停止**<br>　　首个片段发出前若请求失败，框架会尝试重试。重试刚开始就抛出上下文超限错误时，原逻辑可能再调用一次并丢失原错误。我将上下文和调用次数超限都设为终止条件。测试确认只执行首次调用和一次重试，调用方收到原始异常。<br>🟣&nbsp;Merged · [PR #5241](https://github.com/alibaba/spring-ai-alibaba/pull/5241) · [Issue #5240](https://github.com/alibaba/spring-ai-alibaba/issues/5240) |
| **把模型重试计入单轮和会话上限**<br>　　单轮限额为 1 时，服务连续返回 HTTP 503，框架重试后实际发出了 3 次请求。我改为在每次请求通过本地校验、即将发出时扣减额度，失败后也保存用量。本地 HTTP 测试中关闭 SDK 重试，单轮和会话上限均设为 1，首轮只发 1 次，下一轮不再发请求。<br>🟣&nbsp;Merged · [PR #5219](https://github.com/alibaba/spring-ai-alibaba/pull/5219) · [Issue #5214](https://github.com/alibaba/spring-ai-alibaba/issues/5214) |
| **工具调用超限后仍能继续对话**<br>　　一批工具调用超限时，框架先抛错，历史里只留下了调用请求。下一轮缺少对应结果，显式恢复还会重试这批调用。我改为先按调用顺序保存拒绝结果，再抛出限额错误。本地模拟服务收到的下一轮请求中，两条拒绝结果都排在新消息前，被拒绝的工具一次也没执行。<br>🟣&nbsp;Merged · [PR #5218](https://github.com/alibaba/spring-ai-alibaba/pull/5218) · [Issue #5215](https://github.com/alibaba/spring-ai-alibaba/issues/5215) |
| **修复循环任务未按配置逐轮暂停的问题**<br>　　节点把下一步指回自己时，当前和下一节点的编号相同，框架把它当成刚进入流程，导致配置了 `interruptAfter` 的三轮循环全部跑完才暂停。我改为记录本次运行中是否已有节点执行完毕。回归测试逐轮检查调用次数、保存的状态和恢复位置，覆盖立即决定下一步和恢复后再决定两种情况。<br>🟣&nbsp;Merged · [PR #5217](https://github.com/alibaba/spring-ai-alibaba/pull/5217) · [Issue #5216](https://github.com/alibaba/spring-ai-alibaba/issues/5216) |
| **防止模型反复纠错绕过调用上限**<br>　　模型返回的内容不符合指定格式时，框架会要求它重答。原先一次调用里的多次纠错可能绕过限额。我让纠错、切换输出策略和压缩上下文后的重试共用预算，并将用量写入检查点。本地同步和流式测试中，限额为 1 时请求从 3 次降至 1 次，校验失败后恢复也不会重置会话用量。<br>🟣&nbsp;Merged · [PR #5210](https://github.com/alibaba/spring-ai-alibaba/pull/5210) · [Issue #5209](https://github.com/alibaba/spring-ai-alibaba/issues/5209) |
| **防止同一会话的两次运行互相覆盖**<br>　　两个请求同时读到旧消息，各自写回后，最后一次写入会覆盖另一轮对话。我让保存会话版本的 `VersionedMemorySaver` 向底层存储申请独占执行权，在执行节点前就拒绝同一会话的冲突请求。测试中，另一个会话仍能完成，等首个请求结束后重试，三条消息顺序完整。<br>🟣&nbsp;Merged · [PR #5208](https://github.com/alibaba/spring-ai-alibaba/pull/5208) |

[返回项目目录](#按项目查看)<br><br>

<h2 align="center">RAGFlow</h2>

　　[RAGFlow](https://github.com/infiniflow/ragflow) 可以把一批 PDF 等资料建成可问答的知识库。它解析文档，把内容切成片段，结合关键词和语义相似度找出相关原文，让读者能从答案回查出处。开发者还可以在画布上把检索、模型和工具连成工作流，用消息节点把结果发给用户。

　　**我的贡献**涉及 Agent 消息输出。我修复了两个消息节点重复执行同一个 Agent 的问题，也让兼容 OpenAI 的接口分别返回推理过程和最终答案，避免用户在回答中看到混入的推理草稿。

| 已合并的 PR |
| --- |
| **把推理过程和最终答案分开返回**<br>　　在兼容 OpenAI 的接口里，模型先输出推理草稿 `draft`，再回答 `42`，客户端却拿到了 `draft42`。我让流式和非流式响应共用消息解析逻辑，把推理放入 `reasoning_content`，正文放入 `content`，保留结构化结果里的原始文本。本地模型替身验证了两种模式，答案字段都只包含 `42`。<br>🟣&nbsp;Merged · [PR #23767](https://github.com/infiniflow/ragflow/pull/23767) · [Issue #23740](https://github.com/infiniflow/ragflow/issues/23740) |
| **两个并行输出共享一次 Agent 执行**<br>　　两个消息节点分别读取同一份延迟生成的结果时，原来会各自启动一次 Agent。我用 Go 的 `sync.Once` 让它只执行一次，两个节点共用结果或错误，再各自渲染消息。本地模拟模型的请求从 2 次降到 1 次。共享输出要等消息完整后才发送，单个输出仍能逐段返回。<br>🟣&nbsp;Merged · [PR #23717](https://github.com/infiniflow/ragflow/pull/23717) · [Issue #23705](https://github.com/infiniflow/ragflow/issues/23705) |

[返回项目目录](#按项目查看)<br><br>

<h2 align="center">Haystack Core Integrations</h2>

　　[Haystack Core Integrations](https://github.com/deepset-ai/haystack-core-integrations) 为 Python 问答框架 Haystack 提供连接外部服务的组件。同一条问答流程可以接入不同的向量数据库或换用本地模型。这些组件作为独立的 Python 包发布，负责把文档、查询和消息转换成各服务需要的格式，再把结果交回问答流程。

　　**我的贡献**涉及向量检索。使用 Valkey 检索组件连接 Dragonfly 时，应用能找到文档，却读不到评分。我修复了这一问题，并在两种数据库上验证了检索结果。

| 已合并的 PR |
| --- |
| **恢复 Dragonfly 的向量检索评分**<br>　　检索器给距离字段起别名后，Dragonfly 会省略这个字段，应用虽然搜到了文档，却读不到分数。我改为请求原字段，在 Dragonfly 和 Valkey 上实测了同步与异步查询，精确匹配时的 L2 距离 0 也能保留。[评分修复](https://github.com/deepset-ai/haystack-core-integrations/releases/tag/integrations%2Fvalkey-v1.1.2)已随 [valkey-haystack 1.1.2](https://pypi.org/project/valkey-haystack/1.1.2/) 发布。<br>🟣&nbsp;Merged · [PR #4470](https://github.com/deepset-ai/haystack-core-integrations/pull/4470) |

[返回项目目录](#按项目查看)
