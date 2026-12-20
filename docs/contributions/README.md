# 🌱 Open Source Contributions

我参与了 **7 个开源项目**，已有 **8 个 PR 被上游合并**。另有 24 个开放中的 PR 和 6 项问题报告与技术讨论。

**Merged** 表示 PR 已合并，**Open** 表示 PR 或 Issue 仍开放。**Closed** 只表示 Issue 已关闭。每条记录末尾都附有上游链接。

[返回 GitHub 主页](https://github.com/WangJinyangX)

## 按项目查看

- [Spring AI Alibaba](#spring-ai-alibaba) · 模型调用预算、任务恢复与并发控制
- [RAGFlow](#ragflow) · Agent 消息输出、检索分页与重排
- [Haystack Core Integrations](#haystack-core-integrations) · 向量检索评分、文档更新与工具消息
- [Haystack](#haystack) · 长对话压缩后的重试计数
- [Spring AI](#spring-ai) · 多轮工具调用与知识库检索
- [HolmesGPT](#holmesgpt) · 故障调查、上下文用量与健康检查
- [LangGraph](#langgraph) · 流式输出与异步节点的复现和讨论

## Spring AI Alibaba

　　[Spring AI Alibaba](https://github.com/alibaba/spring-ai-alibaba) 是用 Java 构建智能助手和工作流的框架。以订单助手为例，它可能先调用工具查订单，再等待用户确认，最后执行下一步。框架用 Agent 协调模型与工具，用图中的节点和分支安排执行顺序，并把中间状态存为检查点，让任务暂停后能从原处继续。

　　**我的贡献**集中在执行过程中容易出错的三个环节。我修复了模型重试绕过调用上限、工具超限后对话无法接续，以及同一会话并发运行时消息被覆盖的问题。

| 已合并的 PR |
| --- |
| **把模型重试计入单轮和会话上限**<br>　　单轮限额为 1 时，服务连续返回 HTTP 503，框架重试后实际发出了 3 次请求。我改为在每次请求通过本地校验、即将发出时扣减额度，失败后也保存用量。本地 HTTP 测试中关闭 SDK 重试，单轮和会话上限均设为 1，首轮只发 1 次，下一轮不再发请求。<br>🟣&nbsp;Merged · [PR #5219](https://github.com/alibaba/spring-ai-alibaba/pull/5219) · [Issue #5214](https://github.com/alibaba/spring-ai-alibaba/issues/5214) |
| **工具调用超限后仍能继续对话**<br>　　一批工具调用超限时，框架先抛错，历史里只留下了调用请求。下一轮缺少对应结果，显式恢复还会重试这批调用。我改为先按调用顺序保存拒绝结果，再抛出限额错误。本地模拟服务收到的下一轮请求中，两条拒绝结果都排在新消息前，被拒绝的工具一次也没执行。<br>🟣&nbsp;Merged · [PR #5218](https://github.com/alibaba/spring-ai-alibaba/pull/5218) · [Issue #5215](https://github.com/alibaba/spring-ai-alibaba/issues/5215) |
| **修复循环任务未按配置逐轮暂停的问题**<br>　　节点把下一步指回自己时，当前和下一节点的编号相同，框架把它当成刚进入流程，导致配置了 `interruptAfter` 的三轮循环全部跑完才暂停。我改为记录本次运行中是否已有节点执行完毕。回归测试逐轮检查调用次数、保存的状态和恢复位置，覆盖立即决定下一步和恢复后再决定两种情况。<br>🟣&nbsp;Merged · [PR #5217](https://github.com/alibaba/spring-ai-alibaba/pull/5217) · [Issue #5216](https://github.com/alibaba/spring-ai-alibaba/issues/5216) |
| **防止模型反复纠错绕过调用上限**<br>　　模型返回的内容不符合指定格式时，框架会要求它重答。原先一次调用里的多次纠错可能绕过限额。我让纠错、切换输出策略和压缩上下文后的重试共用预算，并将用量写入检查点。本地同步和流式测试中，限额为 1 时请求从 3 次降至 1 次，校验失败后恢复也不会重置会话用量。<br>🟣&nbsp;Merged · [PR #5210](https://github.com/alibaba/spring-ai-alibaba/pull/5210) · [Issue #5209](https://github.com/alibaba/spring-ai-alibaba/issues/5209) |
| **防止同一会话的两次运行互相覆盖**<br>　　两个请求同时读到旧消息，各自写回后，最后一次写入会覆盖另一轮对话。我让保存会话版本的 `VersionedMemorySaver` 向底层存储申请独占执行权，在执行节点前就拒绝同一会话的冲突请求。测试中，另一个会话仍能完成，等首个请求结束后重试，三条消息顺序完整。<br>🟣&nbsp;Merged · [PR #5208](https://github.com/alibaba/spring-ai-alibaba/pull/5208) · [Issue #4489](https://github.com/alibaba/spring-ai-alibaba/issues/4489) |

| 开放中的 PR |
| --- |
| **消除系统语言对待办状态解析的影响**<br>　　在土耳其语环境中，JVM 的大小写转换规则会让 `in_Progress` 被判为未知状态。我用 `Locale.ROOT` 统一状态名的转换规则。回归测试通过实际注册的待办工具传入 JSON，确认英语和土耳其语环境都能保存同一状态，未知值仍会报错。<br>🟢&nbsp;Open · [PR #5245](https://github.com/alibaba/spring-ai-alibaba/pull/5245) · [Issue #5244](https://github.com/alibaba/spring-ai-alibaba/issues/5244) |
| **上下文超限时只选择有明确预算的备用模型**<br>　　流式调用中，上下文超限异常被外层错误包住，框架可能转向没有配置上下文预算的模型。我在选择备用模型时沿异常链查找超限原因。同步和流式入口的回归测试都确认，只有配置了预算策略的备用模型收到请求。<br>🟢&nbsp;Open · [PR #5243](https://github.com/alibaba/spring-ai-alibaba/pull/5243) · [Issue #5242](https://github.com/alibaba/spring-ai-alibaba/issues/5242) |
| **流式重试遇到上下文超限时立即停止**<br>　　首个片段发出前若请求失败，框架会尝试重试。重试刚开始就抛出上下文超限错误时，原逻辑可能再调用一次并丢失原错误。我将上下文和调用次数超限都设为终止条件。测试确认只执行首次调用和一次重试，调用方收到原始异常。<br>🟢&nbsp;Open · [PR #5241](https://github.com/alibaba/spring-ai-alibaba/pull/5241) · [Issue #5240](https://github.com/alibaba/spring-ai-alibaba/issues/5240) |

[返回项目目录](#按项目查看)

## RAGFlow

　　[RAGFlow](https://github.com/infiniflow/ragflow) 可以把一批 PDF 等资料建成可问答的知识库。它解析文档，把内容切成片段，结合关键词和语义相似度找出相关原文，让读者能从答案回查出处。开发者还可以在画布上把检索、模型和工具连成工作流，用消息节点把结果发给用户。

　　**我的贡献**涵盖答案如何生成和证据如何检索。我修复了多个输出节点重复执行同一个 Agent、推理文本混入最终答案的问题，还提交了检索分页、重排和结果诊断方面的改动。

| 已合并的 PR |
| --- |
| **把推理过程和最终答案分开返回**<br>　　在兼容 OpenAI 的接口里，模型先输出推理草稿 `draft`，再回答 `42`，客户端却拿到了 `draft42`。我让流式和非流式响应共用消息解析逻辑，把推理放入 `reasoning_content`，正文放入 `content`，保留结构化结果里的原始文本。本地模型替身验证了两种模式，答案字段都只包含 `42`。<br>🟣&nbsp;Merged · [PR #23767](https://github.com/infiniflow/ragflow/pull/23767) · [相关 Issue #23740](https://github.com/infiniflow/ragflow/issues/23740) |
| **两个并行输出共享一次 Agent 执行**<br>　　两个消息节点分别读取同一份延迟生成的结果时，原来会各自启动一次 Agent。我用 Go 的 `sync.Once` 让它只执行一次，两个节点共用结果或错误，再各自渲染消息。本地模拟模型的请求从 2 次降到 1 次。共享输出要等消息完整后才发送，单个输出仍能逐段返回。<br>🟣&nbsp;Merged · [PR #23717](https://github.com/infiniflow/ragflow/pull/23717) · [Issue #23705](https://github.com/infiniflow/ragflow/issues/23705) |

| 开放中的 PR |
| --- |
| **让工具调用列表在恢复前后都能按下标读取**<br>　　消息模板想读取第一个工具的名称，刚执行完时却找不到变量，从检查点恢复后反而能读到。原因是列表在 JSON 转换前后类型不同。我让两种列表共用下标解析逻辑。测试还确认，形如 `0abc` 的错误下标不会再被当成第 0 项。<br>🟢&nbsp;Open · [PR #23891](https://github.com/infiniflow/ragflow/pull/23891) · [Issue #23890](https://github.com/infiniflow/ragflow/issues/23890) |
| **区分维基百科搜索失败和确实没有结果**<br>　　维基百科接口可能返回 HTTP 200，却在响应正文里说明查询失败。原来的工具只读页面列表，导致 Agent 把失败当成没有匹配项。我增加了对接口错误字段的检查，用本地模拟响应验证了查询失败、正常空结果和非致命警告三种情况。<br>🟢&nbsp;Open · [PR #23889](https://github.com/infiniflow/ragflow/pull/23889) · [Issue #23888](https://github.com/infiniflow/ragflow/issues/23888) |
| **恢复保存工作流后丢失的组件输入表单**<br>　　保存只含组件的工作流时，系统会自动补齐流程图，把组件名称和参数放在外层。表单接口只读嵌套结构，因而找不到这些字段。我让输入表单和调试入口识别两种布局。接口测试确认查询字段能重新显示，损坏的参数仍会被拒绝。<br>🟢&nbsp;Open · [PR #23887](https://github.com/infiniflow/ragflow/pull/23887) · [Issue #23886](https://github.com/infiniflow/ragflow/issues/23886) |
| **让循环可以只根据变量是否为空来结束**<br>　　用户选了“为空”或“非空”后，界面会隐藏比较值，但前端和后端仍要求填写。我统一了两端的校验，只对这两种条件省去比较值。测试中变量始终有值，“非空”在第 1 轮停止，“为空”运行至第 4 轮上限，普通比较仍需填写值。<br>🟢&nbsp;Open · [PR #23747](https://github.com/infiniflow/ragflow/pull/23747) · [Issue #23742](https://github.com/infiniflow/ragflow/issues/23742) |
| **避免超长查询让重排模型收到空文档**<br>　　重排模型要同时读取问题和候选段落。问题过长时，原逻辑会把所有段落裁成空字符串，模型仍可能返回看似有效的分数。我在调用前检查剩余空间，明确报告长度超限，并阻止无效的模型切换。测试中空间耗尽时调用次数为 0，仍有空间时照常截取候选。<br>🟢&nbsp;Open · [PR #23746](https://github.com/infiniflow/ragflow/pull/23746) · [Issue #23743](https://github.com/infiniflow/ragflow/issues/23743) |
| **先合并同一原文的命中片段，再分页**<br>　　同一段原文拆出的两个片段分别得到 0.95 和 0.85 分。先分页再合并会让原文连续出现两次，且分数随页码变化。我在同一候选范围内先按父段落分组、计算均分和总数，再分页。如果读取父段落持续报错，就提示从首页重试，避免页码错位。回归用例中这段原文只占一项，得分为 0.90，下一页展示另一段原文。<br>🟢&nbsp;Open · [PR #23745](https://github.com/infiniflow/ragflow/pull/23745) · [Issue #23741](https://github.com/infiniflow/ragflow/issues/23741) |
| **让使用者看懂检索结果为什么为空**<br>　　搜索没有返回内容时，很难区分没有候选和候选得分太低。我增加了可选诊断，统计打分和通过阈值的数量，列出最接近阈值的落选片段编号及分数，不返回原文或向量。测试中 25 条落选记录只展示得分最高的 20 条，并检查访问范围和原有结果不受影响。<br>🟢&nbsp;Open · [PR #23692](https://github.com/infiniflow/ragflow/pull/23692) · [Issue #20148](https://github.com/infiniflow/ragflow/issues/20148) |

| 问题报告与技术讨论 |
| --- |
| **报告子 Agent 的中间结果替代最终答案**<br>　　开启引用后，父 Agent 已生成最终答案，工作流发出的消息流却只有子 Agent 的工具结果。我用本地模型替身分别运行带有和不带子 Agent 的流程。在没有检索片段的条件下，两组各测 10 次，只有调用子 Agent 的一组每次都漏掉了最终答案。<br>⚪&nbsp;Closed · [Issue #23706](https://github.com/infiniflow/ragflow/issues/23706) |

[返回项目目录](#按项目查看)

## Haystack Core Integrations

　　[Haystack Core Integrations](https://github.com/deepset-ai/haystack-core-integrations) 为 Python 问答框架 Haystack 提供连接外部服务的组件。同一条问答流程可以接入不同的向量数据库或换用本地模型。这些组件作为独立的 Python 包发布，负责把文档、查询和消息转换成各服务需要的格式，再把结果交回问答流程。

　　**我的贡献**围绕检索结果和工具消息的准确性展开。我修复了 Dragonfly 评分丢失，提交了防止 FAISS 更新影响其他文档的改动，还报告了 Ollama 工具消息的格式问题，并参与 Pinecone 混合检索设计讨论。

| 已合并的 PR |
| --- |
| **恢复 Dragonfly 的向量检索评分**<br>　　检索器给距离字段起别名后，Dragonfly 会省略这个字段，应用虽然搜到了文档，却读不到分数。我改为请求原字段，在 Dragonfly 和 Valkey 上实测了同步与异步查询，精确匹配时的 L2 距离 0 也能保留。[评分修复](https://github.com/deepset-ai/haystack-core-integrations/releases/tag/integrations%2Fvalkey-v1.1.2)已随 [valkey-haystack 1.1.2](https://pypi.org/project/valkey-haystack/1.1.2/) 发布，未包含该 Issue 的文档请求。<br>🟣&nbsp;Merged · [PR #4470](https://github.com/deepset-ai/haystack-core-integrations/pull/4470) · [相关 Issue #4408](https://github.com/deepset-ai/haystack-core-integrations/issues/4408) |

| 开放中的 PR |
| --- |
| **防止 FAISS 按条件更新时误改其他文档**<br>　　两份文档共用同一个元数据字典时，只发布其中一份，另一份也会出现在已发布列表里。我改为合并元数据后用副本替换命中的文档。测试刻意让未命中的文档与查询向量更接近，确认更新只影响一份文档，过滤检索也只返回正确的那份。<br>🟢&nbsp;Open · [PR #4487](https://github.com/deepset-ai/haystack-core-integrations/pull/4487) · [Issue #4483](https://github.com/deepset-ai/haystack-core-integrations/issues/4483) |

| 问题报告与技术讨论 |
| --- |
| **报告工具已执行、Ollama 却无法继续对话的问题**<br>　　Haystack 的工具可以返回多块文本，Ollama 客户端却要求消息内容是字符串。我用普通字符串和文本块做对照，在本地模拟 HTTP 响应的同步和异步流程中都复现了工具成功、下一次模型请求未发出的现象，并建议按顺序拼接文本。另一位贡献者提交了修复草稿 [PR #4509](https://github.com/deepset-ai/haystack-core-integrations/pull/4509)。<br>🟢&nbsp;Open · [Issue #4482](https://github.com/deepset-ai/haystack-core-integrations/issues/4482) |
| **讨论 Pinecone 如何同时检索关键词和语义**<br>　　我在讨论中指出，当时的对接在写入时忽略稀疏向量，查询时也只使用稠密向量。我提出在同一索引中保存两者，用权重调节关键词和语义匹配的贡献，并请维护者评估应当扩展现有接口还是等迁移后再实现。这项工作停留在设计讨论阶段。<br>🟢&nbsp;Open · [Issue #695](https://github.com/deepset-ai/haystack-core-integrations/issues/695) · [我的回复](https://github.com/deepset-ai/haystack-core-integrations/issues/695#issuecomment-7758269474) |

[返回项目目录](#按项目查看)

## Haystack

　　[Haystack](https://github.com/deepset-ai/haystack) 是用 Python 构建检索问答和 Agent 应用的框架。开发者可以把检索、排序和生成组件连成一条处理流程，也可以让 Agent 根据模型输出反复调用工具，直到拿到符合要求的结果。

　　**我提交的改动**针对长对话中的结构化输出校验。应用要求模型按指定格式回答时，Agent 可以要求它纠错。即使为了腾出上下文空间而裁掉旧消息，已经用掉的重试次数也应该保留。

| 开放中的 PR |
| --- |
| **防止对话压缩后漏算已用的纠错次数**<br>　　在城市查询示例中，每次重答前都要调用工具。工具结果太长，滑动窗口就会裁掉旧的纠错消息，导致计数变小。我把本轮已用次数写在最后一条保留消息的副本上，新一轮再清零。本地用模拟模型将重试上限设为 2，无论是否压缩，同步和异步流程都在 6 次模型调用、3 次工具调用后停止。<br>🟢&nbsp;Open · [PR #14289](https://github.com/deepset-ai/haystack/pull/14289) · [Issue #14278](https://github.com/deepset-ai/haystack/issues/14278) |

[返回项目目录](#按项目查看)

## Spring AI

　　[Spring AI](https://github.com/spring-projects/spring-ai) 让 Java 应用通过统一接口调用不同模型、检索文档和执行业务工具。以多轮问答为例，`ChatClient` 可以在请求发出前通过一组请求处理组件（Advisor） 读取对话历史、补充检索资料，再把模型需要的工具结果传回去。

　　**我提交的改动**涉及多轮对话和知识库检索。我处理了工具结果找不到对应调用、上一轮补充的检索资料在重放时丢失，以及重复查询导致检索中断等问题。

| 开放中的 PR |
| --- |
| **工具搜索失败后让模型仍能处理错误**<br>　　搜索可用工具的次数超限后，工具管理器会返回错误文本。原逻辑却把它当作工具名称列表解析，对话因此中断。我检查错误标记，只从完整的字符串数组中提取工具名，并把错误和调用编号一并传回模型。测试覆盖了普通与流式调用，以及同一批次里一项失败、另一项成功的情况。<br>🟢&nbsp;Open · [PR #7645](https://github.com/spring-projects/spring-ai/pull/7645) · [Issue #7639](https://github.com/spring-projects/spring-ai/issues/7639) |
| **重放对话时把工具调用和结果配对**<br>　　只读取用户消息的过滤器也会过滤掉助手发起的工具调用，导致模型收到一条找不到来源的结果。我在历史缺失时只查找当前待完成的调用，按编号与结果配对。两轮对话测试确认，较早被过滤的消息没有重新出现，会话日志也未被改写。<br>🟢&nbsp;Open · [PR #7644](https://github.com/spring-projects/spring-ai/pull/7644) · [Issue #7637](https://github.com/spring-projects/spring-ai/issues/7637) |
| **让下一轮请求保留模型实际读过的检索资料**<br>　　会话先保存用户原话，检索组件随后才补充资料。下一轮只重放原话时，OpenAI Responses 会因重放内容与早先的输入不一致而报错。我在模型调用前记录符合过滤条件的增强文本，重放时使用它，日志仍保留原话。用本地 HTTP 服务和 JDBC 会话做五轮测试，第 5 轮能准确重放第 4 轮的输入前缀。<br>🟢&nbsp;Open · [PR #7565](https://github.com/spring-projects/spring-ai/pull/7565) · [相关 Issue #7503](https://github.com/spring-projects/spring-ai/issues/7503) |
| **读取 Markdown 时保留缩进代码块**<br>　　把技术文档导入知识库时，读取器认识用反引号围起来的代码，却会跳过用缩进表示的代码。我让两种代码块共用处理逻辑，并在开启和关闭代码块提取时分别核对文档分段、代码正文和元数据。<br>🟢&nbsp;Open · [PR #7522](https://github.com/spring-projects/spring-ai/pull/7522) |
| **让空提示词也能接收第一条用户消息**<br>　　补充用户消息的逻辑原来写在遍历已有消息的循环里，列表为空时整段逻辑都会跳过。我把追加操作移到查找结束后。测试确认新提示词包含第一条消息并沿用原有模型选项，传入的空提示词保持不变。<br>🟢&nbsp;Open · [PR #7521](https://github.com/spring-projects/spring-ai/pull/7521) |
| **避免重复的检索请求让整次问答失败**<br>　　一个问题扩展出两个相同查询时，系统会执行两次检索，再因结果映射中键重复而中断。我在调度检索前按完整查询去重。测试确认相同查询只执行一次，而文字相同、上下文不同的两条查询仍各自保留检索结果。<br>🟢&nbsp;Open · [PR #7520](https://github.com/spring-projects/spring-ai/pull/7520) · [相关 Issue #5124](https://github.com/spring-projects/spring-ai/issues/5124) |

[返回项目目录](#按项目查看)

## HolmesGPT

　　服务告警后，值班人员往往需要把部署变更、运行日志和监控指标放在一起看。[HolmesGPT](https://github.com/HolmesGPT/holmesgpt) 是面向生产故障调查的开源 Agent。它调用已配置的工具查询 Kubernetes 等系统，把证据交给模型分析，也能按触发条件在后台执行健康检查。

　　**我提交的改动**涉及调查时重复调用工具、图片占用的上下文被低估，以及停用健康检查后队列中的任务仍可能执行。我还用测试说明了哪些检查结果会触发通知。

| 开放中的 PR |
| --- |
| **识别写法不同、含义相同的工具调用**<br>　　设置查询条数上限时，模型传入字符串 `"50"`，工具执行时却把它保存为数字 `50`，下次同样的查询就绕过了重复检查。我按工具声明的类型转换参数后再比较，审批和执行仍接收原值。在固定模型响应、模拟 Grafana 接口的测试中，连续五轮重复查同样的五页数据，检索请求从 25 次降至 5 次，修改查询上限仍能触发新请求。<br>🟢&nbsp;Open · [PR #2834](https://github.com/HolmesGPT/holmesgpt/pull/2834) · [Issue #2831](https://github.com/HolmesGPT/holmesgpt/issues/2831) |
| **让命令行跨会话复用版本检查结果**<br>　　每次运行 `holmes ask` 都要联网检查更新，网络慢时还可能错过提示。我把上次成功获取的版本写入本地配置目录，新会话先用缓存提示，再后台刷新。测试覆盖了跨进程复用，以及刷新失败时保留上次结果。<br>🟢&nbsp;Open · [PR #2812](https://github.com/HolmesGPT/holmesgpt/pull/2812) · [Issue #566](https://github.com/HolmesGPT/holmesgpt/issues/566) |
| **停用触发器后暂停队列中的健康检查**<br>　　关闭触发器时，已经排队的任务仍可能被定时器取走。我让定时器跳过停用的触发器并保留队列。组件测试确认停用期间没有创建检查，重新启用后只领取已到期的任务，每项一次，未来的任务继续等待。<br>🟢&nbsp;Open · [PR #2801](https://github.com/HolmesGPT/holmesgpt/pull/2801) |
| **关闭视觉模式后不再把工具图片发给模型**<br>　　普通工具返回图片时，即使关闭视觉模式，构造下一轮模型消息时仍可能带上图片。我在组装消息时检查视觉开关，同时保留对完整工具结果的大小检查。测试中，超出预算的 4.2 MB 图片仍触发原有错误，消息里没有嵌入该图。<br>🟢&nbsp;Open · [PR #2800](https://github.com/HolmesGPT/holmesgpt/pull/2800) |
| **避免读取缓存时低估图片占用的 token 数**<br>　　估算 Claude 还能接收多少上下文时，复用历史消息的缓存可能漏掉图片。我把图片占用的 token 估算值和每条消息的总量一起缓存。用包含 8 张图片的历史重复计算时，前后总量一致，也没有再次读取图片尺寸。<br>🟢&nbsp;Open · [PR #2799](https://github.com/HolmesGPT/holmesgpt/pull/2799) |
| **区分服务检查未通过和检查本身没能执行**<br>　　运维人员需要知道收到告警是否意味着检查发现了异常。我补充了告警模式说明，并用配置了通知地址的测试模拟模型拒绝请求。接口记录执行错误 `error`，没有调用通知地址，已有用例也验证了检查结果为 `fail` 时会发送通知。<br>🟢&nbsp;Open · [PR #2798](https://github.com/HolmesGPT/holmesgpt/pull/2798) |

[返回项目目录](#按项目查看)

## LangGraph

　　[LangGraph](https://github.com/langchain-ai/langgraph) 用图来组织需要持续运行的 Agent 任务。节点执行模型或工具调用，边决定下一步，各节点通过共享状态传递结果。应用可以保存进度以便中断后继续，也可以在任务结束前把消息和进度事件逐步推给用户。

　　**我报告了两项流式输出问题**，分别涉及消息漏发和 Windows 上的测试误判。我还在另一项讨论中补充了异步节点的跨版本复现。下列三项是问题报告和技术讨论，修复实验只在本地或个人 Fork 中验证。

| 问题报告与技术讨论 |
| --- |
| **报告最终状态有消息、实时输出却为空的问题**<br>　　节点在一次更新里用键值对连续写入两条消息，最终状态保留了两条，实时监听方却一条都收不到。我在个人分支让流式处理复用状态更新的有序解析逻辑，保留原有去重行为。同步和异步回归测试在修改前失败，修改后通过。<br>🟢&nbsp;Open · [Issue #10203](https://github.com/langchain-ai/langgraph/issues/10203) · [我的回复](https://github.com/langchain-ai/langgraph/issues/10203#issuecomment-7775216455) |
| **定位 Windows 上流式测试的偶发误判**<br>　　两次更新都正常到达，测试却要求时间戳相差超过 10 毫秒，而复现机器的时钟分辨率约为 15.6 毫秒。我提出用 `asyncio.Event` 协调生产者与接收方，在 Windows 上验证新测试既能通过正常流程，也能识别故意把消息攒到最后才发送的情况。<br>🟢&nbsp;Open · [Issue #9966](https://github.com/langchain-ai/langgraph/issues/9966) · [我的回复](https://github.com/langchain-ai/langgraph/issues/9966#issuecomment-7760707571) |
| **补充异步节点发送自定义进度事件的跨版本复现**<br>　　在异步工具的讨论中，我另测了给图节点显式传入 `StreamWriter` 事件写入器的场景。同一张图在 Python 3.10 中找不到运行上下文，在 3.11 中能收到父图和子图的事件。我在本地调整写入器的注入方式，验证两个版本都能通过区分父图和子图事件的回归测试。<br>🟢&nbsp;Open · [Issue #6447](https://github.com/langchain-ai/langgraph/issues/6447) · [我的回复](https://github.com/langchain-ai/langgraph/issues/6447#issuecomment-7311439611) |

[返回项目目录](#按项目查看) · [返回 GitHub 主页](https://github.com/WangJinyangX)
