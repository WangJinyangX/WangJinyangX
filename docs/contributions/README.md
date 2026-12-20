# 🌱 Open Source Contributions

这里按项目整理我的代码改动、问题报告和技术讨论。状态列显示我提交的 PR 是否已合并，单独的问题报告和讨论则显示 Issue 状态。

[返回 GitHub 主页](https://github.com/WangJinyangX)

## 按项目查看

- [Spring AI Alibaba](#spring-ai-alibaba)
- [RAGFlow](#ragflow)
- [Haystack Core Integrations](#haystack-core-integrations)
- [Haystack](#haystack)
- [Spring AI](#spring-ai)
- [HolmesGPT](#holmesgpt)
- [LangGraph](#langgraph)

## Spring AI Alibaba

[Spring AI Alibaba](https://github.com/alibaba/spring-ai-alibaba) 是 Java Agent 开发框架，支持工具调用、工作流编排和检查点恢复。

**我的贡献**集中在模型调用预算、工具超限后的对话恢复，以及同一会话的并发控制。

| 贡献内容 | Issue / PR | 状态 |
| --- | :---: | :---: |
| **模型重试计入预算** · 限额为 1 时，503 重试曾发出 3 次请求。修复后只发 1 次，失败也占用会话预算。 | [Issue #5214](https://github.com/alibaba/spring-ai-alibaba/issues/5214)<br>[PR #5219](https://github.com/alibaba/spring-ai-alibaba/pull/5219) | 🟣&nbsp;Merged |
| **工具超限后仍能恢复对话** · 报错前保存对应的拒绝结果，从检查点恢复时不重复执行已拒绝的工具。 | [Issue #5215](https://github.com/alibaba/spring-ai-alibaba/issues/5215)<br>[PR #5218](https://github.com/alibaba/spring-ai-alibaba/pull/5218) | 🟣&nbsp;Merged |
| **自循环节点按轮暂停** · 节点每轮执行后按配置暂停，恢复时沿用检查点中的位置和状态。 | [Issue #5216](https://github.com/alibaba/spring-ai-alibaba/issues/5216)<br>[PR #5217](https://github.com/alibaba/spring-ai-alibaba/pull/5217) | 🟣&nbsp;Merged |
| **结构化输出重试共用预算** · 输出校正、策略回退和上下文压缩后的重试共用调用上限，失败后保留会话用量。 | [Issue #5209](https://github.com/alibaba/spring-ai-alibaba/issues/5209)<br>[PR #5210](https://github.com/alibaba/spring-ai-alibaba/pull/5210) | 🟣&nbsp;Merged |
| **防止并发覆盖** · 版本化内存检查点拒绝同一会话内重叠的运行，不影响不同会话并行。 | [Issue #4489](https://github.com/alibaba/spring-ai-alibaba/issues/4489)<br>[PR #5208](https://github.com/alibaba/spring-ai-alibaba/pull/5208) | 🟣&nbsp;Merged |
| **待办状态解析不受 JVM 区域设置影响** · 固定大小写转换规则，在 `en-US` 和 `tr-TR` 下验证待办工具的混合大小写输入。 | [Issue #5244](https://github.com/alibaba/spring-ai-alibaba/issues/5244)<br>[PR #5245](https://github.com/alibaba/spring-ai-alibaba/pull/5245) | 🟢&nbsp;Open |
| **回退时识别被包装的超限错误** · 流式调用也从异常链识别上下文超限，跳过没有独立预算策略的候选模型。 | [Issue #5242](https://github.com/alibaba/spring-ai-alibaba/issues/5242)<br>[PR #5243](https://github.com/alibaba/spring-ai-alibaba/pull/5243) | 🟢&nbsp;Open |
| **流式重试保留上下文超限错误** · 重试开始时若同步抛出超限错误，直接返回该错误。已有输出的请求仍不重试。 | [Issue #5240](https://github.com/alibaba/spring-ai-alibaba/issues/5240)<br>[PR #5241](https://github.com/alibaba/spring-ai-alibaba/pull/5241) | 🟢&nbsp;Open |

## RAGFlow

[RAGFlow](https://github.com/infiniflow/ragflow) 将文档解析、混合检索和引用溯源接入问答与 Agent 工作流。

**我的贡献**包括让并行输出复用同一次 Agent 执行、分开返回推理和答案。我还提交了父分块分页与检索诊断的改动。

| 贡献内容 | Issue / PR | 状态 |
| --- | :---: | :---: |
| **分开返回推理和答案** · OpenAI 兼容接口在流式和非流式响应中用不同字段返回推理与正文，并保留结构化输出原文。 | [相关 Issue #23740](https://github.com/infiniflow/ragflow/issues/23740)<br>[PR #23767](https://github.com/infiniflow/ragflow/pull/23767) | 🟣&nbsp;Merged |
| **并行输出共用一次 Agent 执行** · 两个终点各自收到完整消息。用本地模型替身验证时，请求从 2 次降到 1 次。 | [Issue #23705](https://github.com/infiniflow/ragflow/issues/23705)<br>[PR #23717](https://github.com/infiniflow/ragflow/pull/23717) | 🟣&nbsp;Merged |
| **按下标读出工具调用结果** · 实时执行与检查点恢复后的列表都支持下标引用，并拒绝不完整的数字下标。 | [Issue #23890](https://github.com/infiniflow/ragflow/issues/23890)<br>[PR #23891](https://github.com/infiniflow/ragflow/pull/23891) | 🟢&nbsp;Open |
| **区分 Wikipedia 接口错误和空结果** · 即使 HTTP 请求成功，工具也会报告响应体中的 API 错误。正常的空结果保持不变。 | [Issue #23888](https://github.com/infiniflow/ragflow/issues/23888)<br>[PR #23889](https://github.com/infiniflow/ragflow/pull/23889) | 🟢&nbsp;Open |
| **读取规范化 Agent 组件的元数据** · 组件表单与调试入口兼容嵌套及扁平的 DSL 组件结构。 | [Issue #23886](https://github.com/infiniflow/ragflow/issues/23886)<br>[PR #23887](https://github.com/infiniflow/ragflow/pull/23887) | 🟢&nbsp;Open |
| **修正 Loop 判空条件** · `empty` 和 `not empty` 无需填写比较值，仍按原规则校验双操作数条件。 | [Issue #23742](https://github.com/infiniflow/ragflow/issues/23742)<br>[PR #23747](https://github.com/infiniflow/ragflow/pull/23747) | 🟢&nbsp;Open |
| **在发送重排请求前检查预算** · 查询占满模型输入窗口时，直接返回限额错误，避免发送空候选或触发模型组切换。 | [Issue #23743](https://github.com/infiniflow/ragflow/issues/23743)<br>[PR #23746](https://github.com/infiniflow/ragflow/pull/23746) | 🟢&nbsp;Open |
| **父分块先合并排名，再分页** · 避免同一父分块跨页重复、分数不一致。候选不完整时返回明确错误。 | [Issue #23741](https://github.com/infiniflow/ragflow/issues/23741)<br>[PR #23745](https://github.com/infiniflow/ragflow/pull/23745) | 🟢&nbsp;Open |
| **解释相似度阈值为何过滤结果** · 通过可选诊断返回被阈值过滤的候选数量和分数信息，不改变默认检索结果。 | [Issue #20148](https://github.com/infiniflow/ragflow/issues/20148)<br>[PR #23692](https://github.com/infiniflow/ragflow/pull/23692) | 🟢&nbsp;Open |

## Haystack Core Integrations

[Haystack Core Integrations](https://github.com/deepset-ai/haystack-core-integrations) 通过独立的 Python 包为 Haystack 接入文档存储、向量索引和模型服务。

**我的贡献**包括已合并的 Dragonfly 评分修复。我还提交了 FAISS 文档更新修复，并报告了 Ollama 工具结果传递问题。

| 贡献内容 | Issue / PR | 状态 |
| --- | :---: | :---: |
| **恢复 Dragonfly 检索评分** · 去掉字段别名，兼容 Valkey 并保留 L2 零分。修复已随 [valkey-haystack 1.1.2](https://pypi.org/project/valkey-haystack/1.1.2/) 发布，未涉及文档请求。 | [相关 Issue #4408](https://github.com/deepset-ai/haystack-core-integrations/issues/4408)<br>[PR #4470](https://github.com/deepset-ai/haystack-core-integrations/pull/4470) | 🟣&nbsp;Merged |
| **隔离 FAISS 文档的共享元数据** · 过滤更新时只替换命中的文档，避免连带改写其他文档。回归测试覆盖更新和检索。 | [Issue #4483](https://github.com/deepset-ai/haystack-core-integrations/issues/4483)<br>[PR #4487](https://github.com/deepset-ai/haystack-core-integrations/pull/4487) | 🟢&nbsp;Open |
| **报告 Ollama 无法接收文本块工具结果** · 同步和异步复现均显示工具已执行，但下一次请求未发出。其他贡献者提交了修复 [PR #4509](https://github.com/deepset-ai/haystack-core-integrations/pull/4509)。 | [Issue #4482](https://github.com/deepset-ai/haystack-core-integrations/issues/4482) | 🟢&nbsp;Open |

## Haystack

[Haystack](https://github.com/deepset-ai/haystack) 是 Python AI 应用框架，可用组件搭建检索管道和调用工具的 Agent。

**我提交的改动**让 Agent 在压缩对话历史后仍能遵守本轮结构化输出的重试上限。

| 贡献内容 | Issue / PR | 状态 |
| --- | :---: | :---: |
| **保留重试次数** · 将本轮纠错次数保存在裁剪后仍可读取的消息上，避免滑动窗口移除旧消息后重复调用模型和工具。 | [Issue #14278](https://github.com/deepset-ai/haystack/issues/14278)<br>[PR #14289](https://github.com/deepset-ai/haystack/pull/14289) | 🟢&nbsp;Open |

## Spring AI

[Spring AI](https://github.com/spring-projects/spring-ai) 为 Spring 应用提供统一的模型、工具和向量存储接口。

**我提交的改动**涉及工具调用与结果配对、检索增强文本的多轮重放、文档读取和查询去重。

| 贡献内容 | Issue / PR | 状态 |
| --- | :---: | :---: |
| **让工具搜索错误留在模型循环里** · 保留超限错误和原调用 ID，不把错误文本误解析成工具名列表，让模型能处理失败结果。 | [Issue #7639](https://github.com/spring-projects/spring-ai/issues/7639)<br>[PR #7645](https://github.com/spring-projects/spring-ai/pull/7645) | 🟢&nbsp;Open |
| **会话记忆中的工具调用和结果成对重放** · 历史过滤掉助手消息时，只补回与当前工具结果相关的待处理调用，不恢复更早的被过滤消息。 | [Issue #7637](https://github.com/spring-projects/spring-ai/issues/7637)<br>[PR #7644](https://github.com/spring-projects/spring-ai/pull/7644) | 🟢&nbsp;Open |
| **重放检索增强后的用户文本** · 下一轮请求保留补充的检索内容，避免改变 OpenAI Responses 的推理上下文前缀。会话日志仍保存原始提问。 | [相关 Issue #7503](https://github.com/spring-projects/spring-ai/issues/7503)<br>[PR #7565](https://github.com/spring-projects/spring-ai/pull/7565) | 🟢&nbsp;Open |
| **保留 Markdown 缩进代码块** · 缩进代码和围栏代码走同一套读取逻辑，测试覆盖启用和关闭代码块提取的行为。 | [PR #7522](https://github.com/spring-projects/spring-ai/pull/7522) | 🟢&nbsp;Open |
| **给空 Prompt 补上首条用户消息** · 修复增强文本被空消息列表静默丢弃的问题，保留原有聊天选项。 | [PR #7521](https://github.com/spring-projects/spring-ai/pull/7521) | 🟢&nbsp;Open |
| **去重后再检索** · 相同的 `Query` 只调度一次，文本相同但上下文不同的查询仍独立检索。 | [相关 Issue #5124](https://github.com/spring-projects/spring-ai/issues/5124)<br>[PR #7520](https://github.com/spring-projects/spring-ai/pull/7520) | 🟢&nbsp;Open |

## HolmesGPT

[HolmesGPT](https://github.com/HolmesGPT/holmesgpt) 是面向运维的故障调查 Agent，可结合 Kubernetes 事件、监控指标和日志排查异常。

**我提交的改动**涉及重复工具调用识别、图像上下文计数，以及健康检查暂停和恢复时的任务调度。

| 贡献内容 | Issue / PR | 状态 |
| --- | :---: | :---: |
| **识别等价的重复调用** · 按工具声明的类型转换参数后再比较，避免数字和等值文本触发两次执行。审批和执行仍用原参数。 | [Issue #2831](https://github.com/HolmesGPT/holmesgpt/issues/2831)<br>[PR #2834](https://github.com/HolmesGPT/holmesgpt/pull/2834) | 🟢&nbsp;Open |
| **跨 CLI 会话缓存版本检查** · 先展示上次结果，再后台刷新。刷新失败时保留旧值，也处理已安装版本高于缓存版本的情况。 | [Issue #566](https://github.com/HolmesGPT/holmesgpt/issues/566)<br>[PR #2812](https://github.com/HolmesGPT/holmesgpt/pull/2812) | 🟢&nbsp;Open |
| **停用触发器时暂停待执行健康检查** · 恢复后只认领已到期的任务，未来任务继续排队。 | [PR #2801](https://github.com/HolmesGPT/holmesgpt/pull/2801) | 🟢&nbsp;Open |
| **普通工具结果遵循视觉模式开关** · 关闭视觉时不把工具返回的图片内联发给模型，仍保留已有的结果大小检查。 | [PR #2800](https://github.com/HolmesGPT/holmesgpt/pull/2800) | 🟢&nbsp;Open |
| **Claude 图像继续计入缓存后的上下文总量** · 重算历史消息时复用图像 token 估算，既不漏算，也不重复解码。 | [PR #2799](https://github.com/HolmesGPT/holmesgpt/pull/2799) | 🟢&nbsp;Open |
| **区分健康检查失败与执行错误** · 补充告警文档，并验证执行错误会记为 `error`，不发送只针对 `fail` 的通知。 | [PR #2798](https://github.com/HolmesGPT/holmesgpt/pull/2798) | 🟢&nbsp;Open |

## LangGraph

[LangGraph](https://github.com/langchain-ai/langgraph) 用有状态的图编排 Agent 工作流，支持检查点恢复和流式输出。

**我报告了两项流式输出问题**（#10203、#9966），并在 #6447 的讨论中补充了复现和本地验证。以下三项均为 Issue 记录。

| 贡献内容 | Issue / PR | 状态 |
| --- | :---: | :---: |
| **报告成对更新时流式消息丢失** · 最终状态有两条消息，但消息流漏发了内容。我在讨论中附上修复分支和同步、异步回归结果。 | [Issue #10203](https://github.com/langchain-ai/langgraph/issues/10203)<br>[我的回复](https://github.com/langchain-ai/langgraph/issues/10203#issuecomment-7775216455) | 🟢&nbsp;Open |
| **报告 Windows 流式测试偶发失败** · 建议用异步事件替代时间戳判断，验证测试能识别输出被延迟到最后才发送的情况。 | [Issue #9966](https://github.com/langchain-ai/langgraph/issues/9966)<br>[我的回复](https://github.com/langchain-ai/langgraph/issues/9966#issuecomment-7760707571) | 🟢&nbsp;Open |
| **复现异步节点的自定义流事件问题** · 对比 CPython 3.10 和 3.11 下显式传入流写入器的行为，在上游讨论中报告结果。 | [Issue #6447](https://github.com/langchain-ai/langgraph/issues/6447)<br>[我的回复](https://github.com/langchain-ai/langgraph/issues/6447#issuecomment-7311439611) | 🟢&nbsp;Open |
