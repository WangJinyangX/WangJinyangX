# 🌱 Open Source Contributions

这里按项目整理我的代码改动、问题报告和技术讨论。每条都附上可回查的上游记录；**Open** 表示尚未合并的 PR 或仍开放的 Issue。

[返回 GitHub 主页](https://github.com/WangJinyangX#user-content--open-source-contributions)

## 按项目查看

- [Spring AI Alibaba](#spring-ai-alibaba)
- [RAGFlow](#ragflow)
- [Haystack Core Integrations](#haystack-core-integrations)
- [Haystack](#haystack)
- [Spring AI](#spring-ai)
- [HolmesGPT](#holmesgpt)
- [LangGraph](#langgraph)

## Spring AI Alibaba

　　当 Java Agent 不再是「问一次、答一次」，而要反复调用工具、按结果决定下一步，还要等人工确认，就需要管理整个执行过程。[Spring AI Alibaba](https://github.com/alibaba/spring-ai-alibaba) 把这件事分成两层：Agent Framework 管模型、工具和上下文如何协作；底层 Graph 则把流程写成带状态的节点和分支，保存检查点，让长任务能暂停、恢复。

　　**我的贡献**集中在 Agent 的执行边界：模型重试要计入预算，工具超限后仍能从检查点恢复，同一会话的并发运行不能互相覆盖。

| 贡献内容 | Issue / PR | 状态 |
| --- | --- | :---: |
| **模型重试计入预算**：限额为 1 时，连续的 503 曾触发 3 次请求。修复后按实际发出的请求扣减，失败也保留会话用量；回归中首轮只发 1 次，下一轮不再发请求。 | [Issue #5214](https://github.com/alibaba/spring-ai-alibaba/issues/5214) · [PR #5219](https://github.com/alibaba/spring-ai-alibaba/pull/5219) | 🟣&nbsp;Merged |
| **工具超限后仍能恢复对话**：抛出限额错误前，先保存与工具调用对应的拒绝结果；从检查点恢复时不重复执行已拒绝的工具。 | [Issue #5215](https://github.com/alibaba/spring-ai-alibaba/issues/5215) · [PR #5218](https://github.com/alibaba/spring-ai-alibaba/pull/5218) | 🟣&nbsp;Merged |
| **自循环节点按轮暂停**：每轮执行 `interruptAfter`，恢复时从检查点记录的状态和位置继续。 | [Issue #5216](https://github.com/alibaba/spring-ai-alibaba/issues/5216) · [PR #5217](https://github.com/alibaba/spring-ai-alibaba/pull/5217) | 🟣&nbsp;Merged |
| **结构化输出重试共用预算**：校正输出、策略回退和上下文压缩后的重试共用调用上限；失败后不重置会话用量。 | [Issue #5209](https://github.com/alibaba/spring-ai-alibaba/issues/5209) · [PR #5210](https://github.com/alibaba/spring-ai-alibaba/pull/5210) | 🟣&nbsp;Merged |
| **阻止同一会话的并发覆盖**：拒绝同一 `VersionedMemorySaver` 会话上重叠的运行，不影响不同会话并行。 | [Issue #4489](https://github.com/alibaba/spring-ai-alibaba/issues/4489) · [PR #5208](https://github.com/alibaba/spring-ai-alibaba/pull/5208) | 🟣&nbsp;Merged |
| **流式重试保留上下文超限错误**：重试发起时同步抛出的超限错误直接返回，不再额外调用模型；仍不重试已经输出内容的请求。 | [Issue #5240](https://github.com/alibaba/spring-ai-alibaba/issues/5240) · [PR #5241](https://github.com/alibaba/spring-ai-alibaba/pull/5241) | 🟢&nbsp;Open |
| **被包装的超限错误也遵守回退预算**：流式路径从异常链识别上下文超限，跳过没有独立预算策略的候选；同步与流式行为一致。 | [Issue #5242](https://github.com/alibaba/spring-ai-alibaba/issues/5242) · [PR #5243](https://github.com/alibaba/spring-ai-alibaba/pull/5243) | 🟢&nbsp;Open |
| **待办状态解析不依赖 JVM 区域设置**：固定大小写转换规则，并用 `en-US` 与 `tr-TR` 验证 `write_todos` 的混合大小写输入。 | [Issue #5244](https://github.com/alibaba/spring-ai-alibaba/issues/5244) · [PR #5245](https://github.com/alibaba/spring-ai-alibaba/pull/5245) | 🟢&nbsp;Open |

## RAGFlow

　　把 PDF 里的一张表变成可追溯的回答，不只是把文字交给模型。[RAGFlow](https://github.com/infiniflow/ragflow) 将文档解析、分块和索引接到全文与向量混合检索，再把召回内容的出处带回答案；读者可以点开引用核对原文。它也提供 Agent 工作流，把检索、模型和工具串进一项多步骤任务。

　　**我的贡献**主要涉及检索结果和 Agent 输出：同一个 Agent 被两个并行输出读取时只执行一次，推理与答案分开返回；另外提交了父分块分页和检索诊断方面的改动。

| 贡献内容 | Issue / PR | 状态 |
| --- | --- | :---: |
| **推理与答案分开返回**：OpenAI 兼容接口分别用 `reasoning_content` 和 `content`，覆盖流式与非流式响应，并保留结构化输出原文。 | [相关 Issue #23740](https://github.com/infiniflow/ragflow/issues/23740) · [PR #23767](https://github.com/infiniflow/ragflow/pull/23767) | 🟣&nbsp;Merged |
| **多个并行输出只执行一次 Agent**：两个终点读取同一结果时，共用一次执行并各自渲染完整消息，单终点仍可流式输出。本地模型替身验证请求数从 2 次降到 1 次。 | [Issue #23705](https://github.com/infiniflow/ragflow/issues/23705) · [PR #23717](https://github.com/infiniflow/ragflow/pull/23717) | 🟣&nbsp;Merged |
| **修正 Loop 的判空条件**：`empty` 和 `not empty` 不再要求填写比较值；需要两个操作数的条件仍按原规则校验。 | [Issue #23742](https://github.com/infiniflow/ragflow/issues/23742) · [PR #23747](https://github.com/infiniflow/ragflow/pull/23747) | 🟢&nbsp;Open |
| **重排预算不足时在本地拒绝**：当查询占满模型的输入窗口时，返回明确的限额错误，而不是把空候选发给模型或触发模型组切换。 | [Issue #23743](https://github.com/infiniflow/ragflow/issues/23743) · [PR #23746](https://github.com/infiniflow/ragflow/pull/23746) | 🟢&nbsp;Open |
| **父分块先合并排名，再分页**：避免同一父分块在不同页重复出现、分数还不一致；候选结果不完整时给出明确错误，不返回误导性页码。 | [Issue #23741](https://github.com/infiniflow/ragflow/issues/23741) · [PR #23745](https://github.com/infiniflow/ragflow/pull/23745) | 🟢&nbsp;Open |
| **解释相似度阈值为何过滤结果**：通过可选诊断返回被阈值过滤的候选数量和分数信息，不改变默认检索结果。 | [Issue #20148](https://github.com/infiniflow/ragflow/issues/20148) · [PR #23692](https://github.com/infiniflow/ragflow/pull/23692) | 🟢&nbsp;Open |
| **读取规范化 Agent 组件的元数据**：组件表单与调试入口兼容嵌套及扁平的 DSL 组件结构。 | [Issue #23886](https://github.com/infiniflow/ragflow/issues/23886) · [PR #23887](https://github.com/infiniflow/ragflow/pull/23887) | 🟢&nbsp;Open |
| **区分 Wikipedia 接口错误和空结果**：HTTP 成功但响应体带有 API 错误时，工具返回明确错误；正常的空搜索结果不变。 | [Issue #23888](https://github.com/infiniflow/ragflow/issues/23888) · [PR #23889](https://github.com/infiniflow/ragflow/pull/23889) | 🟢&nbsp;Open |
| **按下标读出工具调用结果**：实时执行与检查点恢复后的列表都支持下标引用，并拒绝不完整的数字下标。 | [Issue #23890](https://github.com/infiniflow/ragflow/issues/23890) · [PR #23891](https://github.com/infiniflow/ragflow/pull/23891) | 🟢&nbsp;Open |

## Haystack Core Integrations

　　一条 Haystack 检索链可以保持不变，下面的文档存储、向量索引或模型服务却可能完全不同。[Haystack Core Integrations](https://github.com/deepset-ai/haystack-core-integrations) 把这些对接做成独立发布的 Python 包，例如 `valkey-haystack` 和 `faiss-haystack`。对接的难点不只是接口能调用，还要让分数、过滤条件和更新结果符合调用方的预期。

　　**我的贡献**落在这两处：已合并 Dragonfly 检索评分的兼容修复；另提交了 FAISS 过滤更新的修复，避免修改一条文档时连带改写另一条。

| 贡献内容 | Issue / PR | 状态 |
| --- | --- | :---: |
| **恢复 Dragonfly 的向量检索评分**：去掉计算字段别名，让 Dragonfly 和 Valkey 都返回解析器认识的字段，同时保留合法的 L2 零分。已随 [`valkey-haystack 1.1.2`](https://pypi.org/project/valkey-haystack/1.1.2/) 发布；不包含同一 Issue 的文档请求。 | [相关 Issue #4408](https://github.com/deepset-ai/haystack-core-integrations/issues/4408) · [PR #4470](https://github.com/deepset-ai/haystack-core-integrations/pull/4470) | 🟣&nbsp;Merged |
| **隔离 FAISS 文档的共享元数据**：过滤更新时替换目标文档而不改共享字典，避免未命中的另一条文档也被改写。回归同时检查两条记录和过滤检索结果。 | [Issue #4483](https://github.com/deepset-ai/haystack-core-integrations/issues/4483) · [PR #4487](https://github.com/deepset-ai/haystack-core-integrations/pull/4487) | 🟢&nbsp;Open |
| **报告 Ollama 无法接收文本块工具结果**：同步和异步复现均显示工具已执行，但下一次请求未发出。修复由其他贡献者提交：[PR #4509](https://github.com/deepset-ai/haystack-core-integrations/pull/4509)。 | [Issue #4482](https://github.com/deepset-ai/haystack-core-integrations/issues/4482) | 🟢&nbsp;Open |

## Haystack

　　一个知识库应用可能要先解析文档、建索引，再根据问题选择检索或调用工具。[Haystack](https://github.com/deepset-ai/haystack) 用可组合的 Python 组件把这些步骤拆开：开发者可以替换检索器、调整路由，也可以让 Agent 在运行时决定是否调用工具，而不必把整条流程绑在一个提示词里。

　　**我提交的改动**针对滑动窗口压缩：较早的纠错消息即使被裁掉，本轮结构化输出的重试次数也不应该丢失。

| 贡献内容 | Issue / PR | 状态 |
| --- | --- | :---: |
| **滑动窗口压缩不再重置结构化输出重试**：把当前轮次的纠错次数保留在裁剪后仍可读取的消息上，防止较早的纠错被裁掉后反复调用模型和工具。 | [Issue #14278](https://github.com/deepset-ai/haystack/issues/14278) · [PR #14289](https://github.com/deepset-ai/haystack/pull/14289) | 🟢&nbsp;Open |

## Spring AI

　　在 Spring 应用里接入模型，不只是调用一次 API：每轮请求还可能要读会话历史、补检索结果、执行工具，再把结果交回模型。[Spring AI](https://github.com/spring-projects/spring-ai) 提供统一的模型和向量存储接口，并通过 `ChatClient` 的 Advisor 链把这些行为组合起来，让业务代码不用各自维护一套调用流程。

　　**我提交的改动**主要涉及这条请求链：工具结果与调用 ID 如何配对，检索增强后的文本如何在下一轮重放，以及文档读取和查询去重。

| 贡献内容 | Issue / PR | 状态 |
| --- | --- | :---: |
| **让工具搜索错误留在模型循环里**：保留超限错误和原调用 ID，不把错误文本误解析成工具名列表，让模型能处理失败结果。 | [Issue #7639](https://github.com/spring-projects/spring-ai/issues/7639) · [PR #7645](https://github.com/spring-projects/spring-ai/pull/7645) | 🟢&nbsp;Open |
| **会话记忆中的工具调用和结果成对重放**：历史过滤掉助手消息时，只补回与当前工具结果相关的待处理调用，不恢复更早的被过滤消息。 | [Issue #7637](https://github.com/spring-projects/spring-ai/issues/7637) · [PR #7644](https://github.com/spring-projects/spring-ai/pull/7644) | 🟢&nbsp;Open |
| **重放已增强的用户文本**：让下一轮发给模型的历史保留先前检索补充的文本，避免 OpenAI Responses 的推理上下文前缀变化；会话日志仍保存原始提问。 | [相关 Issue #7503](https://github.com/spring-projects/spring-ai/issues/7503) · [PR #7565](https://github.com/spring-projects/spring-ai/pull/7565) | 🟢&nbsp;Open |
| **保留 Markdown 缩进代码块**：缩进代码和围栏代码走同一套读取逻辑，测试覆盖启用和关闭代码块提取的行为。 | [PR #7522](https://github.com/spring-projects/spring-ai/pull/7522) | 🟢&nbsp;Open |
| **给空 Prompt 补上首条用户消息**：修复增强文本被空消息列表静默丢弃的问题，保留原有聊天选项。 | [PR #7521](https://github.com/spring-projects/spring-ai/pull/7521) | 🟢&nbsp;Open |
| **去重后再检索**：相同的 `Query` 只调度一次；文本相同但上下文不同的查询仍独立检索。 | [相关 Issue #5124](https://github.com/spring-projects/spring-ai/issues/5124) · [PR #7520](https://github.com/spring-projects/spring-ai/pull/7520) | 🟢&nbsp;Open |

## HolmesGPT

　　收到一条服务异常告警后，值班工程师往往要来回查 Kubernetes 事件、Prometheus 指标和应用日志。[HolmesGPT](https://github.com/HolmesGPT/holmesgpt) 是面向这类场景的 SRE 调查 Agent：它通过工具集查询配置好的数据源，把原本分散的排查步骤串起来，并据收集到的信息给出调查结果。

　　**我提交的改动**关注调查过程的几处边界：重复工具调用的判断、图像上下文计数，以及健康检查暂停和恢复时怎样处理排队任务。

| 贡献内容 | Issue / PR | 状态 |
| --- | --- | :---: |
| **工具参数规范化后仍能识别重复调用**：比较按工具 schema 转换后的参数，避免数字字符串等价却再次执行；审批和真正调用仍接收原参数。 | [Issue #2831](https://github.com/HolmesGPT/holmesgpt/issues/2831) · [PR #2834](https://github.com/HolmesGPT/holmesgpt/pull/2834) | 🟢&nbsp;Open |
| **跨 CLI 会话缓存版本检查**：先展示上次检查结果，再在后台刷新；刷新失败时保留旧值，并覆盖已安装版本比旧缓存更新的场景。 | [Issue #566](https://github.com/HolmesGPT/holmesgpt/issues/566) · [PR #2812](https://github.com/HolmesGPT/holmesgpt/pull/2812) | 🟢&nbsp;Open |
| **停用触发器时暂停待执行健康检查**：恢复后只认领已到期的任务，未来任务继续排队。 | [PR #2801](https://github.com/HolmesGPT/holmesgpt/pull/2801) | 🟢&nbsp;Open |
| **普通工具结果遵循视觉模式开关**：关闭视觉时不把工具返回的图片内联发给模型，仍保留已有的结果大小检查。 | [PR #2800](https://github.com/HolmesGPT/holmesgpt/pull/2800) | 🟢&nbsp;Open |
| **Claude 图像继续计入缓存后的上下文总量**：重算历史消息时复用图像 token 估算，既不漏算，也不重复解码。 | [PR #2799](https://github.com/HolmesGPT/holmesgpt/pull/2799) | 🟢&nbsp;Open |
| **区分健康检查失败与执行错误**：补充告警文档，并验证执行错误会记为 `error`，不发送只针对 `fail` 的通知。 | [PR #2798](https://github.com/HolmesGPT/holmesgpt/pull/2798) | 🟢&nbsp;Open |

## LangGraph

　　耗时较长的 Agent 任务既可能中途暂停，也需要边执行边把进展发给界面。[LangGraph](https://github.com/langchain-ai/langgraph) 用共享状态、节点和边来描述流程，可以把确定性的业务步骤和模型驱动的步骤放在同一张图里；检查点负责保存进度，流式接口负责传出消息和状态更新。

　　**我在 LangGraph 报告了两项流式输出相关问题（#9966、#10203）**，并在 #6447 的讨论中补充了异步自定义事件的复现与本地验证。这三项都是 Issue 记录，不是上游 PR。

| 贡献内容 | Issue / PR | 状态 |
| --- | --- | :---: |
| **核对成对更新丢失流式消息**：发现最终状态有两条消息，但 `messages` 流漏发了消息；在讨论里附上修复分支和同步、异步回归结果。 | [Issue #10203](https://github.com/langchain-ai/langgraph/issues/10203) · [我的回复](https://github.com/langchain-ai/langgraph/issues/10203#issuecomment-7775216455) | 🟢&nbsp;Open |
| **让 Windows 流式测试不再依赖时间戳**：建议用 `asyncio.Event` 验证输出时机，并核对测试能识别把输出攒到最后一次性发送的情况。 | [Issue #9966](https://github.com/langchain-ai/langgraph/issues/9966) · [我的回复](https://github.com/langchain-ai/langgraph/issues/9966#issuecomment-7760707571) | 🟢&nbsp;Open |
| **复现异步节点的自定义流事件问题**：在 CPython 3.10 和 3.11 对照显式 `StreamWriter` 参数的行为，并在上游讨论里报告复现和本地验证。 | [Issue #6447](https://github.com/langchain-ai/langgraph/issues/6447) · [我的回复](https://github.com/langchain-ai/langgraph/issues/6447#issuecomment-7311439611) | 🟢&nbsp;Open |
