## 按项目查看

- [Spring AI Alibaba](#spring-ai-alibaba) · 模型调用预算、上下文限制与任务恢复
- [RAGFlow](#ragflow) · 并行输出与推理内容分离
- [Haystack Core Integrations](#haystack-core-integrations) · Dragonfly 向量检索评分

<h2 align="center">Spring AI Alibaba</h2>

　　[Spring AI Alibaba](https://github.com/alibaba/spring-ai-alibaba) 是用 Java 构建智能助手和工作流的框架。以订单助手为例，它可能先调用工具查订单，再等待用户确认，最后执行下一步。框架用 Agent 协调模型与工具，用图中的节点和分支安排执行顺序，并把中间状态存为检查点，让任务暂停后能从原处继续。

　　我主要改进了**模型调用和任务恢复**，修复了重试绕过调用上限、上下文超限后选错备用模型等问题。为了让任务从正确的位置继续执行，我还处理了工具调用被拒后对话无法接续、循环未按配置暂停以及并发请求覆盖会话记录的情况。

| 已合并的 PR |
| --- |
| **消除系统语言对待办状态解析的影响**<br>　　同一个待办状态 `in_Progress`，在英语环境下能正常保存，换到土耳其语环境却会被判为未知状态。原因是工具把状态名转成大写时沿用了 JVM 的默认语言规则。改用 `Locale.ROOT` 后，回归测试用相同的 JSON 调用已注册的待办工具，两种环境下保存的状态都是 `IN_PROGRESS`。未知状态仍会报错。<br>🟣&nbsp;Merged · [PR #5245](https://github.com/alibaba/spring-ai-alibaba/pull/5245) · [Issue #5244](https://github.com/alibaba/spring-ai-alibaba/issues/5244) |
| **上下文超限时只选择有明确预算的备用模型**<br>　　同样是输入过长，同步调用会跳过没有配置上下文预算的备用模型，流式调用却可能向它发送请求。流式调用中的超限错误可能藏在另一层异常里。框架沿异常链查找原因后，两种调用在回归测试中都只选中了明确配置预算的备用模型。<br>🟣&nbsp;Merged · [PR #5243](https://github.com/alibaba/spring-ai-alibaba/pull/5243) · [Issue #5242](https://github.com/alibaba/spring-ai-alibaba/issues/5242) |
| **流式重试遇到上下文超限时立即停止**<br>　　流式请求在返回首段内容前失败时，框架可以重试。如果重试一开始就遇到上下文超限，原来的逻辑还会再试一次，调用方最终只收到一个笼统的错误。现在，上下文超限或模型调用次数用尽都会终止重试。回归测试模拟了前一种情况，处理函数总共执行两次，调用方收到了原始异常。<br>🟣&nbsp;Merged · [PR #5241](https://github.com/alibaba/spring-ai-alibaba/pull/5241) · [Issue #5240](https://github.com/alibaba/spring-ai-alibaba/issues/5240) |
| **把模型重试计入单轮和会话上限**<br>　　单轮调用上限设为 1，框架却在收到两次 HTTP 503 后又发出了第三次请求。问题在于重试没有逐次计入限额。为此，框架在每次请求通过本地校验、即将发出时扣减额度，即使请求失败也保留这次用量。本地 HTTP 测试关闭了 SDK 自动重试，并把单轮和会话上限都设为 1。首轮只发出一次请求，同一会话的下一轮没有再发请求。<br>🟣&nbsp;Merged · [PR #5219](https://github.com/alibaba/spring-ai-alibaba/pull/5219) · [Issue #5214](https://github.com/alibaba/spring-ai-alibaba/issues/5214) |
| **工具调用超限后仍能继续对话**<br>　　一批工具调用超限时，框架在保存拒绝结果之前就抛出了异常。这样一来，下一轮对话里只有调用请求，没有对应的结果，手动恢复任务还会重试整批调用。现在，框架先按调用顺序保存拒绝结果，再报告超限。本地模拟服务收到的下一轮请求中，两条拒绝结果都排在新消息之前，被拒绝的工具一次也没有执行。<br>🟣&nbsp;Merged · [PR #5218](https://github.com/alibaba/spring-ai-alibaba/pull/5218) · [Issue #5215](https://github.com/alibaba/spring-ai-alibaba/issues/5215) |
| **修复循环任务未按配置逐轮暂停的问题**<br>　　一个配置了 `interruptAfter` 的循环本应每轮暂停一次，实际却跑完三轮才停下。循环回到同一节点时，当前节点与下一节点的编号恰好相同，框架误以为流程才刚启动。框架改为记录本次运行中是否已有节点执行完毕，以此区分首次进入和循环返回。回归测试覆盖了立即选择下一节点和恢复后再选择两种情况，逐轮核对执行次数、保存的状态和恢复位置。<br>🟣&nbsp;Merged · [PR #5217](https://github.com/alibaba/spring-ai-alibaba/pull/5217) · [Issue #5216](https://github.com/alibaba/spring-ai-alibaba/issues/5216) |
| **防止模型反复纠错绕过调用上限**<br>　　模型回答不符合指定格式时，框架会要求它重新作答。原先的计数漏掉了纠错请求，单轮限额为 1 时仍可能发出 3 次请求。修复后，纠错、切换输出策略和压缩上下文后的重试共用同一份额度，用量也写入检查点。关闭 SDK 自动重试后，本地同步和流式测试都只发出 1 次请求。即使校验失败，恢复会话时也会保留已消耗的额度。<br>🟣&nbsp;Merged · [PR #5210](https://github.com/alibaba/spring-ai-alibaba/pull/5210) · [Issue #5209](https://github.com/alibaba/spring-ai-alibaba/issues/5209) |
| **防止同一会话的两次运行互相覆盖**<br>　　同一会话中，两个请求可能都执行成功，下一轮对话却少了一条消息。原来的锁只保护单次读写，两个请求仍可能基于同一份旧记录写回，彼此覆盖。现在，`VersionedMemorySaver` 向底层存储申请独占执行权。若同一会话已有请求在运行，框架会在执行第一个节点前拒绝新请求。回归测试中，其他会话仍可正常完成。等首个请求结束再重试，三条消息的内容和顺序都正确。<br>🟣&nbsp;Merged · [PR #5208](https://github.com/alibaba/spring-ai-alibaba/pull/5208) |

[返回项目目录](#按项目查看)<br><br>

<h2 align="center">RAGFlow</h2>

　　[RAGFlow](https://github.com/infiniflow/ragflow) 可以把一批 PDF 等资料建成可问答的知识库。它解析文档，把内容切成片段，结合关键词和语义相似度找出相关原文，让读者能从答案回查出处。开发者还可以在画布上把检索、模型和工具连成工作流，用消息节点把结果发给用户。

　　我在 RAGFlow 中修复了两个与 **Agent 输出**有关的问题。并行的消息节点引用同一个 Agent 时，可以共用一次执行的结果，避免重复调用模型。兼容 OpenAI 的接口也能将推理过程和最终答案分开返回。

| 已合并的 PR |
| --- |
| **把推理过程和最终答案分开返回**<br>　　模型先输出推理草稿 `draft`，再给出答案 `42`，客户端读到的答案却是 `draft42`。兼容 OpenAI 的接口现在对流式和非流式响应使用同一套消息解析逻辑，将推理过程放入 `reasoning_content`，将答案放入 `content`，同时保留结构化结果中的原始文本。用本地模拟模型复现这一场景时，两种模式下的答案字段都只包含 `42`。<br>🟣&nbsp;Merged · [PR #23767](https://github.com/infiniflow/ragflow/pull/23767) · [Issue #23740](https://github.com/infiniflow/ragflow/issues/23740) |
| **两个并行输出共享一次 Agent 执行**<br>　　工作流末尾的两个消息节点引用同一个 Agent 时，原先会各自触发一次执行，两个分支甚至可能拿到不同的答案。借助 Go 的 `sync.Once`，两个节点在本次运行中共享执行结果或错误，分别按自己的模板生成消息。本地模拟测试中，模型请求从 2 次降至 1 次。共享结果时，每个节点要等消息完整后才能发送，单个输出节点仍可逐段返回。<br>🟣&nbsp;Merged · [PR #23717](https://github.com/infiniflow/ragflow/pull/23717) · [Issue #23705](https://github.com/infiniflow/ragflow/issues/23705) |

[返回项目目录](#按项目查看)<br><br>

<h2 align="center">Haystack Core Integrations</h2>

　　[Haystack Core Integrations](https://github.com/deepset-ai/haystack-core-integrations) 为 Python 问答框架 Haystack 提供连接外部服务的组件。同一条问答流程可以接入不同的向量数据库或换用本地模型。这些组件作为独立的 Python 包发布，负责把文档、查询和消息转换成各服务需要的格式，再把结果交回问答流程。

　　使用 **Valkey 向量检索组件**连接 Dragonfly 时，应用能找到相关文档，却拿不到评分。我修复了这个兼容性问题，并在两种数据库上验证了同步和异步查询。

| 已合并的 PR |
| --- |
| **恢复 Dragonfly 的向量检索评分**<br>　　检索器原本要求数据库把向量距离字段改名为 `score`，但 Dragonfly 2.1.0 会省略这个带别名的字段。直接请求原字段后，Dragonfly 和 Valkey 都能返回评分。实测中，两个向量完全匹配时的 L2 距离 0 也能正确保留。[评分修复](https://github.com/deepset-ai/haystack-core-integrations/releases/tag/integrations%2Fvalkey-v1.1.2)已随 [valkey-haystack 1.1.2](https://pypi.org/project/valkey-haystack/1.1.2/) 发布。<br>🟣&nbsp;Merged · [PR #4470](https://github.com/deepset-ai/haystack-core-integrations/pull/4470) |

[返回项目目录](#按项目查看)
