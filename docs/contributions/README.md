## 按项目查看

- [Spring AI Alibaba](#spring-ai-alibaba) · 模型调用预算、上下文限制与任务恢复
- [RAGFlow](#ragflow) · 并行输出与推理内容分离
- [Apache SkyWalking](#apache-skywalking) · Kafka 副本拉取请求速率与 PostgreSQL 空闲会话统计
- [Haystack Core Integrations](#haystack-core-integrations) · Dragonfly 向量检索评分

<h2 align="center">Spring AI Alibaba</h2>

　　[Spring AI Alibaba](https://github.com/alibaba/spring-ai-alibaba) 是用 Java 构建智能助手和工作流的框架。以订单助手为例，它可能先调用工具查订单，再等待用户确认，最后执行下一步。框架用 Agent 协调模型与工具，用图中的节点和分支安排执行顺序，并把中间状态存为检查点，让任务暂停后能从原处继续。

　　我主要参与了**模型调用与 Agent 执行机制**的改进，修复了重试绕过调用上限、上下文超限后选错备用模型等问题。工作流方面，我完善了循环逐轮暂停和工具调用超限后的对话恢复机制，也解决了同一会话中并发请求互相覆盖消息的问题。

| 已合并的 PR |
| --- |
| **消除系统语言对待办状态解析的影响**<br>　　待办工具能在英语环境下识别 `in_Progress`，换成土耳其语却报“未知状态”。`TodoStatus.fromValue` 按 JVM 默认语言将状态名转成大写，土耳其语中的 `i` 会变成带点的 `İ`，和枚举名中的 `I` 不匹配。改用 `toUpperCase(Locale.ROOT)` 后，状态转换不再受系统语言影响。用同一份 JSON 调用已注册的工具，两种环境下都能保存 `IN_PROGRESS`，未知状态仍会报错。<br>🟣&nbsp;Merged · [PR #5245](https://github.com/alibaba/spring-ai-alibaba/pull/5245) · [Issue #5244](https://github.com/alibaba/spring-ai-alibaba/issues/5244) |
| **上下文超限时只选择有明确预算的备用模型**<br>　　主模型拒绝过长的输入后，流式调用可能选中没有配置上下文预算的备用模型。流式处理有时会把超限异常包在另一层错误里，原来的判断只看最外层。`ModelFallbackInterceptor` 现在沿异常链查找 `ContextWindowExceededException`，确认超限后跳过没有独立预算的候选模型。回归测试中，同步和流式调用都只选中了配置了预算的备用模型。<br>🟣&nbsp;Merged · [PR #5243](https://github.com/alibaba/spring-ai-alibaba/pull/5243) · [Issue #5242](https://github.com/alibaba/spring-ai-alibaba/issues/5242) |
| **流式重试遇到上下文超限时立即停止**<br>　　流式请求在输出首段内容前失败，重试时又遇到上下文超限，框架却继续尝试，最后只报了一个笼统的错误。原来的检查只处理流中返回的异常，漏掉了启动重试时直接抛出的异常。将检查移到共用的 `retryStreamingModelCall` 入口后，上下文超限和调用次数用尽都会立即终止重试。即使测试允许重试所有错误，处理函数也只执行了两次，调用方收到了原始异常。<br>🟣&nbsp;Merged · [PR #5241](https://github.com/alibaba/spring-ai-alibaba/pull/5241) · [Issue #5240](https://github.com/alibaba/spring-ai-alibaba/issues/5240) |
| **把模型重试计入单轮和会话上限**<br>　　普通对话的单轮调用上限设为 1，框架却在连续收到两次 HTTP 503 后又发出了第三次请求。原先只有启用结构化输出时，发送请求的拦截器才能拿到本轮额度。改由 `AgentLlmNode` 直接传递额度后，普通对话的重试也要逐次计数。每次请求通过本地校验后、发出前扣减额度，失败也保留用量。本地 HTTP 测试关闭 SDK 重试后，将单轮和会话上限都设为 1，首轮只发出一次请求，下一轮没有再发。<br>🟣&nbsp;Merged · [PR #5219](https://github.com/alibaba/spring-ai-alibaba/pull/5219) · [Issue #5214](https://github.com/alibaba/spring-ai-alibaba/issues/5214) |
| **工具调用超限后仍能继续对话**<br>　　工具调用超限后，对话历史里只剩请求，没有对应的结果，手动恢复任务还会重试整批调用。原因是 `ToolCallLimitHook` 在保存拒绝结果之前就抛出了异常。借助 `DeferredNodeFailure` 延后抛错，框架可以先按调用顺序合并已有答复和拒绝结果，清除待确认状态并写入检查点，再向调用方报告超限。本地模拟服务收到的下一轮请求中，两条拒绝结果都排在新消息之前，被拒绝的工具一次也没有执行。<br>🟣&nbsp;Merged · [PR #5218](https://github.com/alibaba/spring-ai-alibaba/pull/5218) · [Issue #5215](https://github.com/alibaba/spring-ai-alibaba/issues/5215) |
| **修复循环任务未按配置逐轮暂停的问题**<br>　　设置了 `interruptAfter` 的循环本应逐轮暂停，实际却跑完三轮才停下。节点把下一步指回自己时，当前节点和下一节点的编号相同，框架据此误判流程才刚启动。新的判断依据是本次运行是否已有节点执行完毕。`GraphRunnerContext` 在生成节点输出时设置 `hasCompletedNode` 标记，检查暂停条件时读取这个标记。回归测试中，无论立即选择下一节点还是恢复后再选择，循环都能逐轮暂停并从保存的位置继续。<br>🟣&nbsp;Merged · [PR #5217](https://github.com/alibaba/spring-ai-alibaba/pull/5217) · [Issue #5216](https://github.com/alibaba/spring-ai-alibaba/issues/5216) |
| **防止模型反复纠错绕过调用上限**<br>　　模型回答格式不符时，框架会要求它重答。原先只按整轮结构化输出计数，漏掉了纠错请求。修复后，纠错、切换输出策略和压缩上下文后的重试共用 `StructuredTurn` 记录的额度。`beforeRequest()` 在每次发送前检查并更新计数，校验失败时也把会话用量写入检查点，恢复后不会重置。关闭 SDK 重试、单轮限额为 1 时，本地同步和流式测试的请求数均从 3 次降至 1 次。<br>🟣&nbsp;Merged · [PR #5210](https://github.com/alibaba/spring-ai-alibaba/pull/5210) · [Issue #5209](https://github.com/alibaba/spring-ai-alibaba/issues/5209) |
| **防止同一会话的两次运行互相覆盖**<br>　　同一会话的两个请求都执行成功，下一轮却少了一条消息。`VersionedMemorySaver` 原先只锁住单次读写，两个请求仍可能从同一份旧记录出发，后写入的结果覆盖先前的更新。实现 `ManagedCheckpointSaver` 接口后，框架可以按指定的 `threadId` 向底层存储申请整次运行的独占权。同一会话的冲突请求在执行首个节点前就会被拒绝。回归测试中，另一会话仍能完成，等首个请求结束再重试，三条消息的顺序和内容都正确。<br>🟣&nbsp;Merged · [PR #5208](https://github.com/alibaba/spring-ai-alibaba/pull/5208) |

[返回项目目录](#按项目查看)<br><br>

<h2 align="center">RAGFlow</h2>

　　[RAGFlow](https://github.com/infiniflow/ragflow) 可以把一批 PDF 等资料建成可问答的知识库。它解析文档，把内容切成片段，结合关键词和语义相似度找出相关原文，让读者能从答案回查出处。开发者还可以在画布上把检索、模型和工具连成工作流，用消息节点把结果发给用户。

　　我在 RAGFlow 中修复了两个与 **Agent 输出**有关的问题。并行的消息节点引用同一个 Agent 时，可以共用一次执行的结果，避免重复调用模型。兼容 OpenAI 的接口也能将推理过程和最终答案分开返回。

| 已合并的 PR |
| --- |
| **把推理过程和最终答案分开返回**<br>　　兼容 OpenAI 的接口曾把推理草稿 `draft` 和答案 `42` 拼成 `draft42` 返回给客户端。原先，接口直接读取消息正文，忽略了标明推理起止位置的事件。流式和非流式响应现在共用 `openAICompatDecoder`，根据标记和独立的推理字段区分两类内容，分别写入 `reasoning_content` 和 `content`。解析结构化输出时，JSON 字符串里的 `<think>` 会按原文保留。本地模拟测试中，两种模式的答案字段都只包含 `42`。<br>🟣&nbsp;Merged · [PR #23767](https://github.com/infiniflow/ragflow/pull/23767) · [Issue #23740](https://github.com/infiniflow/ragflow/issues/23740) |
| **两个并行输出共享一次 Agent 执行**<br>　　工作流末尾的两个消息节点各自调用 `Open` 读取同一个 Agent 的输出，原先会触发两次执行，甚至拿到不同的答案。引入 Go 的 `sync.Once` 后，Agent 在首次读取时才执行，后续节点直接复用这次执行的结果或错误。共享范围仅限本次工作流运行。本地模拟测试中，模型请求从 2 次降至 1 次。为避免片段交错，共享结果的节点等整条消息生成后再发送，单个节点仍可逐段输出。<br>🟣&nbsp;Merged · [PR #23717](https://github.com/infiniflow/ragflow/pull/23717) · [Issue #23705](https://github.com/infiniflow/ragflow/issues/23705) |

[返回项目目录](#按项目查看)<br><br>

<h2 align="center">Apache SkyWalking</h2>

　　[Apache SkyWalking](https://github.com/apache/skywalking) 帮助开发者监控分布式系统。一次请求经过多个服务时，开发者可以沿调用链找到最耗时的环节，再对照同一时段的消息队列和数据库指标排查原因。

　　我修复了 SkyWalking 处理 **OpenTelemetry 指标**时漏计 Kafka 副本拉取请求和 PostgreSQL 空闲会话的问题，并用模拟数据运行项目自带的指标分析规则，验证修复后的统计结果。

| 已合并的 PR |
| --- |
| **单独显示 Kafka 副本拉取请求的速率**<br>　　Kafka 的请求速率图能显示消费者拉取数据的频率，却看不到副本同步时的拉取频率。原来的规则在计算速率前就过滤掉了 `FetchFollower`。将它加入筛选条件后，规则继续按请求类型分别计算速率。回归测试使用相隔 60 秒的两组模拟计数，副本拉取和消费者拉取分别为每秒 3 次和 2 次，拉取总量保持每秒 5 次，没有重复计数。<br>🟣&nbsp;Merged · [PR #14346](https://github.com/apache/skywalking/pull/14346) · [Issue #14343](https://github.com/apache/skywalking/issues/14343) |
| **补计 PostgreSQL 事务中止后的空闲会话**<br>　　服务和实例两级指标都漏掉了状态为 `idle in transaction (aborted)` 的会话。正则表达式把括号当作分组符，匹配不到状态名中的括号。两处筛选规则改用 `[(]aborted[)]` 匹配原文后，在包含六种状态的模拟数据中，两级统计都从 120 个会话增加到 127 个，补回了漏掉的 7 个，活跃会话等其他状态仍被排除。<br>🟣&nbsp;Merged · [PR #14345](https://github.com/apache/skywalking/pull/14345) · [Issue #14342](https://github.com/apache/skywalking/issues/14342) |

[返回项目目录](#按项目查看)<br><br>

<h2 align="center">Haystack Core Integrations</h2>

　　[Haystack Core Integrations](https://github.com/deepset-ai/haystack-core-integrations) 为 Python 问答框架 Haystack 提供连接外部服务的组件。同一条问答流程可以接入不同的向量数据库或换用本地模型。这些组件作为独立的 Python 包发布，负责把文档、查询和消息转换成各服务需要的格式，再把结果交回问答流程。

　　使用 **Valkey 向量检索组件**连接 Dragonfly 时，应用能找到相关文档，却拿不到评分。我修复了这个兼容性问题，并在两种数据库上验证了同步和异步查询。

| 已合并的 PR |
| --- |
| **恢复 Dragonfly 的向量检索评分**<br>　　使用 Valkey 检索组件查询 Dragonfly 2.1.0 时，文档能正常返回，评分却是 `None`。检索器在 `FT.SEARCH` 中给距离字段 `__vector_score` 起了别名 `score`，Dragonfly 会省略这个带别名的字段。构造查询时去掉 `ReturnField` 的别名参数，原有解析器就能按原字段名取值。在 Dragonfly 和 Valkey 上实测同步与异步查询，评分均正常返回，包括精确匹配时为 0 的 L2 距离。[评分修复](https://github.com/deepset-ai/haystack-core-integrations/releases/tag/integrations%2Fvalkey-v1.1.2)已随 [valkey-haystack 1.1.2](https://pypi.org/project/valkey-haystack/1.1.2/) 发布。<br>🟣&nbsp;Merged · [PR #4470](https://github.com/deepset-ai/haystack-core-integrations/pull/4470) |

[返回项目目录](#按项目查看)
