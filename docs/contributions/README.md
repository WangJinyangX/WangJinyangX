## 按项目查看

- [Spring AI Alibaba](#spring-ai-alibaba) · 模型调用预算、记忆与对话压缩、工具执行、任务路由、流式映射与恢复
- [RAGFlow](#ragflow) · 工作流导入、会话恢复、检索引用与证据快照、并行结果汇总
- [Apache SkyWalking](#apache-skywalking) · GenAI 评估与费用、调用链追踪、Agent 网关与 MCP 指标、基础设施监控
- [AnythingLLM](#anythingllm) · 模型路由、检索降级、工具调用上限、定时任务与文档处理
- [Haystack Core Integrations](#haystack-core-integrations) · Dragonfly 向量检索评分
- [LangBot](#langbot) · Agent 上下文与工具调用、知识库索引与混合检索、回复展示与工作流性能测试
- [Opik](#opik) · Haystack 并发追踪、LangGraph 审批提示与流式调用

<h2 align="center">Spring AI Alibaba</h2>

　　[Spring AI Alibaba](https://github.com/alibaba/spring-ai-alibaba) 是用 Java 构建智能助手和工作流的框架。以订单助手为例，它可能先调用工具查订单，再等待用户确认，最后执行下一步。框架用 Agent 协调模型与工具，用图中的节点和分支安排执行顺序，并把中间状态存为检查点，让任务暂停后能从原处继续。

　　我主要改进了 **Agent 执行与对话恢复**。在任务编排中，我修复了同一问题被重复分派、检索失败后仍继续写作、并行工具超时却报告成功等问题，并改进了路由模型的钩子顺序和流式结果映射。模型重试和循环执行时，框架会核对调用额度。处理长对话时，Agent 能读取刚搜到的记忆，压缩历史时会保留含图片的轮次。我也修复了任务恢复时误删工具结果、并发请求互相覆盖消息的问题。

| 已合并的 PR |
| --- |
| **让自定义流式映射真正作用到节点结果和消息**<br>　　使用 `GraphFlux.of` 为数据流设置结果和片段映射时，执行器原先只传递底层 `Flux`，跳过了两个回调，下游因此可能读到响应包装对象而非约定的业务值。`NodeExecutor` 现在在共享上游前对每个原始数据项执行映射，按配置键只保留最后一个映射值，待流式输出结束再提交状态；自定义片段用于消息和 CUSTOM 事件，原始对象仍供模型事件和聚合使用。离线回归验证了串行与并行流的最后结果、片段内容、原始数据保留，以及映射失败时不提交状态或执行后续节点。<br>🟣&nbsp;Merged · [PR #5280](https://github.com/alibaba/spring-ai-alibaba/pull/5280) · [Issue #5277](https://github.com/alibaba/spring-ai-alibaba/issues/5277) |
| **让路由模型在模型后置钩子之前执行**<br>　　`LlmRoutingAgent` 原先在前置、后置钩子都执行完后才调用路由模型，后置处理无法观察本轮路由结果。现在 `RoutingGraphBuildingStrategy` 在路由节点执行 `RoutingNode`，将选中的子 Agent 名称及对应输入写入状态；钩子执行后，分派边消费本轮待分派标记并复用已保存的选择。回归测试确认单个和多个子 Agent 都按前置钩子、路由模型、后置钩子、子任务的顺序执行。离线恢复测试还区分新旧检查点：新检查点复用本轮决定，旧检查点仍在分派时重新决定，避免重复请求或误用上轮结果。<br>🟣&nbsp;Merged · [PR #5279](https://github.com/alibaba/spring-ai-alibaba/pull/5279) · [Issue #5276](https://github.com/alibaba/spring-ai-alibaba/issues/5276) |
| **让并行工具的超时事件与模型收到的结果一致**<br>　　模型已收到工具超时的错误，事件流却可能迟迟没有结束事件，甚至在回调返回后报告成功。`AgentToolNode` 现在分别跟踪每个并行工具的调用尝试，重试前结束上一次尝试，最后一次的结果由外层调度决定。回归测试中，超时一旦生效，下一轮模型调用前就会发出 `TOOL_FAILED`。即使回调稍后完成，也不会再发出成功事件，其他工具的结果仍然保留。<br>🟣&nbsp;Merged · [PR #5266](https://github.com/alibaba/spring-ai-alibaba/pull/5266) · [Issue #5263](https://github.com/alibaba/spring-ai-alibaba/issues/5263) |
| **让 Agent 读到刚刚搜出的长期记忆**<br>　　工具筛选上限设为 1 时，Agent 能搜到 `profile`，却可能找不到读取它的 `read_memory`。普通 `ChatModel` 没有提供工具调用选项时，筛选器看不到回调上的 `ContextSourceTool` 标记。现在 `AgentLlmNode` 把带标记的工具名随请求传给筛选器，缺少选项时也能保留当前允许的上下文工具。离线测试中，Agent 从 `MemoryStore` 读出了偏好 `tea`，显式排除的工具仍不可用。<br>🟣&nbsp;Merged · [PR #5274](https://github.com/alibaba/spring-ai-alibaba/pull/5274) · [Issue #5271](https://github.com/alibaba/spring-ai-alibaba/issues/5271) |
| **避免重复分派第一个问题而遗漏后续问题**<br>　　路由模型把东京和京都的天气分两条派给同一个 Agent 时，两个分支都从 `weather_input` 读到东京，漏掉了京都。`RoutingNode` 在写入输入和分派任务前先检查目标名称，发现重复就要求路由模型合并问题后重新提交。模拟测试中，天气 Agent 只收到一次包含两座城市的请求。若重试耗尽仍有重复，框架会报错或把原始请求交给已配置的备用 Agent。<br>🟣&nbsp;Merged · [PR #5273](https://github.com/alibaba/spring-ai-alibaba/pull/5273) · [Issue #5270](https://github.com/alibaba/spring-ai-alibaba/issues/5270) |
| **检索中途失败时停止生成报告**<br>　　检索流把异常转成错误响应后，工作流仍继续更新状态、执行写作节点，最终返回的报告掩盖了检索失败。现在 `GraphFlux` 和 `ParallelGraphFlux` 的执行器在返回错误响应后就停止，不再提交本次状态或启动后续节点。并行分支在合并后的流上统一判断。回归测试覆盖了立即失败和先返回片段再失败两种情况，调用方都收到原始异常，写作节点没有执行，检查点也没有保存报告。<br>🟣&nbsp;Merged · [PR #5272](https://github.com/alibaba/spring-ai-alibaba/pull/5272) · [Issue #5269](https://github.com/alibaba/spring-ai-alibaba/issues/5269) |
| **循环达到模型调用上限后及时退出**<br>　　三轮循环只允许调用一次模型，限额钩子发出结束指令后，后续连线却仍把任务交给子 Agent。现在，循环离开钩子节点时会检查当前钩子是否声明并返回了 `JumpTo.end`。满足条件就清除跳转标记，走正常退出路径，避免沿用先前钩子遗留的指令。离线测试中，普通调用和流式调用都只请求了一次模型，保留了限额提示，也执行了退出清理。<br>🟣&nbsp;Merged · [PR #5267](https://github.com/alibaba/spring-ai-alibaba/pull/5267) · [Issue #5264](https://github.com/alibaba/spring-ai-alibaba/issues/5264) |
| **修复零轮循环仍执行一次的问题**<br>　　只配置模型前置钩子、没有配置 Agent 前置钩子时，`LoopAgent` 从模型钩子直接进入子任务，跳过了初始化和首次调度。结果是零轮循环也会执行，遍历数组时子任务还会收到整个数组。现在没有 Agent 前置钩子时，循环图从根节点开始初始化，由调度器选定要执行的轮次后再触发模型钩子。回归测试验证了零轮和三轮循环的执行次数，也确认数组元素会逐个传给子任务。<br>🟣&nbsp;Merged · [PR #5265](https://github.com/alibaba/spring-ai-alibaba/pull/5265) · [Issue #5262](https://github.com/alibaba/spring-ai-alibaba/issues/5262) |
| **避免用未完成的摘要替换对话历史**<br>　　摘要模型因长度限制提前停止时，仍可能返回一段文字。框架原先只要读到非空文本，就可能用半截摘要替换完整的工具调用和结果。现在框架在采用摘要前检查所选结果的结束原因和工具调用。遇到明确的截断、过滤或工具调用信号时，普通摘要流程保留原消息，检查点压缩沿用上次的摘要和范围。回归测试还验证了另一条候选被过滤时，选中的完整摘要仍然有效。<br>🟣&nbsp;Merged · [PR #5259](https://github.com/alibaba/spring-ai-alibaba/pull/5259) · [Issue #5258](https://github.com/alibaba/spring-ai-alibaba/issues/5258) |
| **压缩长对话后仍能继续追问早先的图片**<br>　　用户追问先前上传的图片时，检查点里还存着原图，模型却只看得到根据图注生成的摘要。现在框架保留含媒体或非文本工具结果的完整轮次，把前后的纯文本分段压缩。每次准备模型输入时最多生成一段摘要，仅在输入确实缩短时更新检查点。本地测试重新打开文件中的检查点后，图片和各段摘要仍按原顺序出现在模型输入中。媒体本身过多时，输入仍可能超出模型窗口。<br>🟣&nbsp;Merged · [PR #5253](https://github.com/alibaba/spring-ai-alibaba/pull/5253) · [Issue #5252](https://github.com/alibaba/spring-ai-alibaba/issues/5252) |
| **恢复一批工具调用时保留早先的相同结果**<br>　　如果两轮工具调用的编号和结果恰好相同，框架恢复后一批调用时会按哈希值删掉第一条匹配的回复，导致早先的请求失去对应结果。现在框架给当前批次的临时回复分配独立的历史消息 ID，恢复时只替换这条回复，按调用顺序写入完整结果。串行和并行测试都从文件检查点恢复，确认下一次模型请求保留了早先的回复，当前批次的结果也没有重复。<br>🟣&nbsp;Merged · [PR #5257](https://github.com/alibaba/spring-ai-alibaba/pull/5257) · [Issue #5256](https://github.com/alibaba/spring-ai-alibaba/issues/5256) |
| **防止失败或超时的工具调用改写 Agent 状态**<br>　　并行工具超时后，旧回调可能在重试成功后才写入共享状态。即使清空过共享数据，迟到的写入仍会混入最终结果。现在每次尝试都单独暂存更新。框架只保留成功且未取消的尝试所写的数据，等拦截器返回非错误结果、确认任务没有暂停后再合并。回归测试让超时回调在重试后写入，最终状态保留了重试结果，没有混入旧值。隔离范围限于 Agent 状态，工具已经执行的外部操作不会回滚。<br>🟣&nbsp;Merged · [PR #5249](https://github.com/alibaba/spring-ai-alibaba/pull/5249) · [Issue #5248](https://github.com/alibaba/spring-ai-alibaba/issues/5248) |
| **识别被包装的超限异常，避免重试耗尽额度**<br>　　流式请求因上下文超限被拒绝后，外层组件又包装了异常。重试拦截器没能识别原始原因，重复发送相同请求，甚至会用额度耗尽的错误掩盖最初的拒绝。现在同步调用和流式首段输出前的重试都会先沿异常链查找上下文或调用次数超限的异常，找到就直接传回。模拟模型的流式测试中，调用从 3 次降至 1 次，调用方仍能查到原始拒绝原因。<br>🟣&nbsp;Merged · [PR #5255](https://github.com/alibaba/spring-ai-alibaba/pull/5255) · [Issue #5254](https://github.com/alibaba/spring-ai-alibaba/issues/5254) |
| **请求取消后不再调用备用模型**<br>　　异步任务把取消异常包在另一层错误里时，框架会把取消当成普通故障，甚至把备用模型的答案当作成功结果返回。现在 `ModelFallbackInterceptor` 选择备用模型前会检查整条异常链，发现 `CancellationException` 就向调用方传回原来的错误。本地测试取消了仍在等待的模型请求，同步和流式两种调用都能收到取消信号，备用模型调用次数均为零。<br>🟣&nbsp;Merged · [PR #5251](https://github.com/alibaba/spring-ai-alibaba/pull/5251) · [Issue #5250](https://github.com/alibaba/spring-ai-alibaba/issues/5250) |
| **避免异步工具超时测试占用公共线程池**<br>　　模拟慢工具的测试已经结束，休眠任务却仍占着公共线程池，后续测试的异步写入因此超时。测试改用可控的 `CompletableFuture` 模拟等待，并在并行用例结束时释放等待中的线程。异步写入和并发调用使用测试专属的线程池，用完即关闭。本地按固定顺序回放 17 个用例，修复前有 2 个失败，修复后在 3 个和 4 个可用处理器下各连续通过 3 轮。此次只改测试，生产逻辑和超时值保持不变。<br>🟣&nbsp;Merged · [PR #5261](https://github.com/alibaba/spring-ai-alibaba/pull/5261) · [Issue #5260](https://github.com/alibaba/spring-ai-alibaba/issues/5260) |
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

　　我主要改进了 **Agent 工作流的执行与恢复**。导入工作流时，画布能还原循环分组和条件分支。执行检索时，Agent 可以用当前迭代项生成查询词，把答案引用的搜索结果关联到原文，后续搜索也不会改写已经返回的图片证据。在并行工作流中，我修复了消息节点重复执行 Agent、子任务的数组元素未被正确汇总的问题。我也改进了会话变量恢复和推理内容与最终答案的分离。

| 已合并的 PR |
| --- |
| **并行工作流也能按数组下标收集子任务结果**<br>　　并行组件收集每项子任务的输出时，原有路径解析只识别对象的字段，遇到数组就停止。比如读取每项检索结果 `hits.0.title`，明明有两条标题，汇总结果却都是空值。现在 `resolveParallelItemRef` 复用普通画布变量的路径解析函数 `ValueAtPath`，不新增引用语法，也不改变缺失值的处理。编译后执行的合成工作流验证，两项输出按原输入顺序得到 `alpha` 和 `beta`，缺失的下标仍各保留一个空位。三个相关 Go 包的 484 次测试与子测试通过；本地原生构建受 Windows DLL 前置条件限制，未验证真实模型、数据库或界面。<br>🟣&nbsp;Merged · [PR #24195](https://github.com/infiniflow/ragflow/pull/24195) · [Issue #24194](https://github.com/infiniflow/ragflow/issues/24194) |
| **让后续检索不会改写已经返回的图片证据**<br>　　同一片段再次命中并带回新的图片时，`SetRetrievalReferences` 会在旧片段映射上合并引用，先前已返回的检索片段和引用快照也随之变了。现在只有确实存在新图片引用时才复制受影响的片段映射，再把独立合并出的引用列表写入新映射，保留原文、顺序、去重和最佳名次。纯 Go 回归测试先保存两个读取结果，再合并图片，确认旧视图仍只包含 rank 2 的 image-a，新视图才包含两张图片并提升名次。该测试验证顺序读写中的快照一致性，不代表已验证并发竞态或真实检索后端。<br>🟣&nbsp;Merged · [PR #24018](https://github.com/infiniflow/ragflow/pull/24018) · [Issue #24016](https://github.com/infiniflow/ragflow/issues/24016) |
| **让 Agent 的答案能引用搜索工具找到的原文**<br>　　混合、向量和 BM25 搜索已经把片段返回给模型，生成引用时却找不到来源。工具原先只返回 JSON，没有把命中传给引用环节。现在启用引用的顶层 Agent 会在本次调用内收集过滤后成功返回的片段，合并同一片段的不同摘录，再把答案实际引用的片段和对应文档计数写入画布。用固定检索数据测试时，三条候选中只有答案标注的那条出现在引用列表里，子 Agent 的搜索结果也没有混入。<br>🟣&nbsp;Merged · [PR #24021](https://github.com/infiniflow/ragflow/pull/24021) · [Issue #24019](https://github.com/infiniflow/ragflow/issues/24019) |
| **保存画布时保留条件分支的去向**<br>　　导入只有组件定义的工作流时，后端把 `Switch` 的所有连线都接到默认出口 `start`。前端按分支出口保存时找不到目标，即使用户什么都没改，各条分支的去向也会被清空。现在生成画布时按原编号为每个条件和 `ELSE` 分别连线。回归测试确认，空分支不会改变后续编号，多个分支也能指向同一节点。此前已被清空的路由无法从这些连线中恢复。<br>🟣&nbsp;Merged · [PR #24024](https://github.com/infiniflow/ragflow/pull/24024) · [Issue #24022](https://github.com/infiniflow/ragflow/issues/24022) |
| **取消知识库查询后停止后续检索**<br>　　树形导航工具在查询第二个知识库时收到取消信号，仍可能把第一个库的命中结果当作成功结果返回。现在每次搜索、内容召回、读取聚类或子节点前，以及最终返回前，工具都会检查调用方的 `ctx.Err()`。回归测试用模拟服务确认，调用方取消或超时会得到相应错误和空输出。若只是后端单次查询超时，调用方仍在等待，工具可以继续尝试内容召回。<br>🟣&nbsp;Merged · [PR #23993](https://github.com/infiniflow/ragflow/pull/23993) · [Issue #23986](https://github.com/infiniflow/ragflow/issues/23986) |
| **避免旧会话覆盖草稿中已改类型的数组**<br>　　草稿把站点列表从城市名改成含 `city` 字段的对象后，旧会话仍会写回字符串，导致模板读不到城市。两种数组经 JSON 解码后都是 `[]any`，只比较外层类型无法区分。现在未锁定版本的会话恢复变量时，会按草稿声明逐项检查。测试确认，只要一项类型不符，就保留整组默认值。空数组没有元素可供判断，仍可恢复。<br>🟣&nbsp;Merged · [PR #23990](https://github.com/infiniflow/ragflow/pull/23990) · [Issue #23987](https://github.com/infiniflow/ragflow/issues/23987) |
| **让批量检索为每一项生成正确的查询词**<br>　　给查询模板加一条 Jinja 注释后，原本不同的两次检索都只发出了 `route-`。含注释或过滤器的模板由 Gonja 渲染，原先没有传入当前迭代的值和序号。现在仅在迭代绑定生效时，将它们以 `item` 和 `index` 传给模板。本地工作流测试用内存检索服务记录请求，确认带注释的模板分别发出 `route-rail` 和 `route-bus`，序号和大写过滤器也能正确生效。<br>🟣&nbsp;Merged · [PR #23982](https://github.com/infiniflow/ragflow/pull/23982) · [Issue #23976](https://github.com/infiniflow/ragflow/issues/23976) |
| **导入工作流时保留循环和批量迭代的分组**<br>　　导入文件只有组件定义、没有画布图时，重建过程丢掉了父子关系，导致循环无法编译，或让本应等整批处理完才发送的消息提前执行。现在按组件的 `parent_id` 先生成父节点，再把分组关系写回画布和组件。运行前合并循环起点时，也能直接读取刚生成的下游节点列表。回归测试从示例文件中移除画布图，验证重建后的分组与原图一致，两种循环都保留了下游连接。<br>🟣&nbsp;Merged · [PR #23979](https://github.com/infiniflow/ragflow/pull/23979) · [Issue #23974](https://github.com/infiniflow/ragflow/issues/23974) |
| **让消息节点在恢复前后都能读到工具调用**<br>　　消息节点按序号读取第一项工具的名称时，当轮执行会报找不到变量，从检查点恢复后却能成功。原始输出是 Go 的对象列表，经过 JSON 序列化再恢复后才变成解析器认识的通用列表。两种列表现在共用同一套索引逻辑，完整解析下标并检查范围。测试确认两条路径都能读取 `.0.name`，也都拒绝把 `.0abc` 当作第零项。<br>🟣&nbsp;Merged · [PR #23891](https://github.com/infiniflow/ragflow/pull/23891) · [Issue #23890](https://github.com/infiniflow/ragflow/issues/23890) |
| **区分 Wikipedia 查询失败和没有匹配结果**<br>　　MediaWiki 可能在 HTTP 200 的响应里返回错误。工具原先只读取页面列表，把查询失败也当成了零条结果。现在先检查响应顶层的 `error`，把错误码和原因交给 Agent。用本地模拟响应验证时，查询失败会明确报错，正常的空结果和仅含非致命警告的响应仍能成功返回。<br>🟣&nbsp;Merged · [PR #23889](https://github.com/infiniflow/ragflow/pull/23889) · [Issue #23888](https://github.com/infiniflow/ragflow/issues/23888) |
| **恢复导入后缺失的组件输入表单**<br>　　保存缺少画布图的工作流时，系统会把组件名称和参数直接写在组件上，表单和调试接口却只从嵌套的 `obj` 中读取。现在这两个接口在没有 `obj` 时读取平铺字段，也能找到嵌套的 Agent。回归测试确认表单接口重新返回 `query` 输入项，已保存的参数格式错误时，调试接口会在创建组件前报错。<br>🟣&nbsp;Merged · [PR #23887](https://github.com/infiniflow/ragflow/pull/23887) · [Issue #23886](https://github.com/infiniflow/ragflow/issues/23886) |
| **把推理过程和最终答案分开返回**<br>　　兼容 OpenAI 的接口曾把推理草稿 `draft` 和答案 `42` 拼成 `draft42` 返回给客户端。原先，接口直接读取消息正文，忽略了标明推理起止位置的事件。流式和非流式响应现在共用 `openAICompatDecoder`，根据标记和独立的推理字段区分两类内容，分别写入 `reasoning_content` 和 `content`。解析结构化输出时，JSON 字符串里的 `<think>` 会按原文保留。本地模拟测试中，两种模式的答案字段都只包含 `42`。<br>🟣&nbsp;Merged · [PR #23767](https://github.com/infiniflow/ragflow/pull/23767) · [Issue #23740](https://github.com/infiniflow/ragflow/issues/23740) |
| **两个并行输出共享一次 Agent 执行**<br>　　工作流末尾的两个消息节点各自调用 `Open` 读取同一个 Agent 的输出，原先会触发两次执行，甚至拿到不同的答案。引入 Go 的 `sync.Once` 后，Agent 在首次读取时才执行，后续节点直接复用这次执行的结果或错误。共享范围仅限本次工作流运行。本地模拟测试中，模型请求从 2 次降至 1 次。为避免片段交错，共享结果的节点等整条消息生成后再发送，单个节点仍可逐段输出。<br>🟣&nbsp;Merged · [PR #23717](https://github.com/infiniflow/ragflow/pull/23717) · [Issue #23705](https://github.com/infiniflow/ragflow/issues/23705) |

[返回项目目录](#按项目查看)<br><br>

<h2 align="center">Apache SkyWalking</h2>

　　[Apache SkyWalking](https://github.com/apache/skywalking) 帮助开发者监控分布式系统。一次请求经过多个服务时，开发者可以沿调用链找到最耗时的环节，再对照同一时段的消息队列和数据库指标排查原因。

　　我改进了 **GenAI 评估、调用链追踪和 Agent 可观测性**。模型费用估算区分不同供应商的同名模型，成功率也能正确计入没有错误描述的失败调用。在线评估中，我调整了非模型操作过滤、队列等待上限、无效评分处理和自定义布尔等级。Agent 会话记录标明内容截断状态，调用链搜索保留晚启动子任务的时间；网关时延分位数和 MCP 工具失败指标也更加准确。此外，我修复了乱序样本造成的速率误算、RabbitMQ 重投重复计数，以及 Kafka 和 PostgreSQL 部分指标漏计。

| 已合并的 PR |
| --- |
| **把 MCP 工具业务失败与协议错误分开统计**<br>　　Agent Router 的 `tools/call` 可能成功完成协议交互，却返回 `isError: true`，这种业务失败以 `failed` 状态上报。此前 SkyWalking 只有筛选 `error` 的错误次数指标，缺少这类工具失败的独立统计。服务、实例及各后端维度的 MAL 规则新增四项 `failed` 每分钟调用数指标，保留原有协议错误指标和总调用数。两组合成累计计数通过真实 OTLP 处理器及已编译的规则，验证 7 次工具失败与 2 次协议错误分别统计，后端标签隔离且调用总数仍为 27；12 项输出对照全部符合。未运行真实网关或工具，仪表板展示不在本次 PR 范围内。<br>🟣&nbsp;Merged · [PR #14425](https://github.com/apache/skywalking/pull/14425) · [Issue #14422](https://github.com/apache/skywalking/issues/14422) |
| **让自定义布尔评估等级真正写入记录**<br>　　在 `ai-evaluation.yml` 中为布尔裁判结果指定 `supported` 和 `unsupported` 时，未加引号的 `true`、`false` 会被 SnakeYAML 解析为布尔键。配置加载器原先只查找字符串键，结果回落为 `excellent` 或 `fail`，影响最终评估记录和等级筛选。加载器现在同时识别两种键类型，保留原有默认值和数值评分规则。43 项评估模块测试通过；另用公开配置加载接口和合成裁判 JSON，核对普通、带引号、混合及缺少映射四种配置。未调用真实评估模型或存储。<br>🟣&nbsp;Merged · [PR #14416](https://github.com/apache/skywalking/pull/14416) · [Issue #14415](https://github.com/apache/skywalking/issues/14415) |
| **恢复 Agent Router 延迟分位数的真实观测次数**<br>　　MAL 的 `histogram()` 已把直方图时延边界从秒转为毫秒，再乘 1,000 会放大每个桶的观测次数而不是改变边界，影响分位秩取整后的结果。现在 LLM 请求时延、首 Token 时延、每输出 Token 时延和 MCP 请求及初始化时延的十条服务、实例级分位数规则移除重复换算，标量平均值仍保留换算。1,608 项 MAL 脚本测试通过；用实际规则与分位数函数离线核对，25ms、750ms 桶的观测次数恢复为 2、1，对应 P75 从错误的 750ms 回到 25ms。未连接实际网关、模型或数据库。<br>🟣&nbsp;Merged · [PR #14421](https://github.com/apache/skywalking/pull/14421) · [Issue #14418](https://github.com/apache/skywalking/issues/14418) |
| **让调用链时间范围覆盖晚启动的子任务**<br>　　Zipkin 的调用链搜索在某个子任务已记录开始时间、但没有时长时，原先会将它排除在结束时间计算之外。汇总因此可能显示整条链路已经结束，而这个子任务还没开始。`ZipkinOTLPConverter` 现在用所有带有效时间戳的 Span 计算最后的已知时间，没有时长的只贡献开始时间；其自身时长仍未知。107 项 TraceQL 模块测试通过，另用真实 HTTP 处理器及合成存储验证搜索时间范围由 2ms 修正为 10ms，未使用实际采集器或数据库。<br>🟣&nbsp;Merged · [PR #14414](https://github.com/apache/skywalking/pull/14414) · [Issue #14413](https://github.com/apache/skywalking/issues/14413) |
| **模型调用失败不再因缺少错误描述而被算作成功**<br>　　OpenTelemetry 会用值为空的 Zipkin `error` 标签表达未附描述的错误。接收器保留了该标签，但 GenAI 分析器原先按标签的文字是否为空判断成功状态，导致模型及供应商成功率偏高。现在仅根据标签是否存在判断 Zipkin 模型调用是否失败，不改变 token、费用、时延或 Span 数量。新增对照测试区分无错误标签与空描述的错误；本地 Zipkin V2 解码检查也确认空标签保留。52 项 GenAI 分析器测试通过，使用的是合成 Span，未运行真实采集器或模型。<br>🟣&nbsp;Merged · [PR #14412](https://github.com/apache/skywalking/pull/14412) · [Issue #14411](https://github.com/apache/skywalking/issues/14411) |
| **避免同名模型套用其他供应商的价格**<br>　　不同供应商共用模型名或别名时，匹配器只保留最后一家的价格。它还把所有名称都当作前缀，导致 `gpt-4.1-mini` 套用 `gpt-4.1` 的价格。现在分析器和原生 TAL 规则先精确匹配名称或别名，再尝试以 `*` 标明的最长前缀。若命中多家报价，只按调用记录明确标注的供应商选价。在本地 Zipkin 模拟测试中，同样输入 1,000 个 token，A 和 B 的预估费用分别为 0.001 和 0.008，调换配置顺序后结果不变。<br>🟣&nbsp;Merged · [PR #14368](https://github.com/apache/skywalking/pull/14368) · [Issue #14367](https://github.com/apache/skywalking/issues/14367) |
| **避免把缺少理由的评分计入模型指标**<br>　　评估模型没有给出打分理由时，解析器会把缺失或为 `null` 的字段转成空字符串，分数仍可能计入统计。现在 `EvaluationResultParser` 逐项检查 `value` 和 `reason`，跳过字段缺失或为 `null` 的结果，显式返回的空字符串仍按原有类型规则处理。模拟评估时，同一批里的有效布尔结果正常写入，缺少理由的分数没有计入指标。整批结果都无效时，系统返回 `INVALID_RESPONSE`。<br>🟣&nbsp;Merged · [PR #14370](https://github.com/apache/skywalking/pull/14370) · [Issue #14369](https://github.com/apache/skywalking/issues/14369) |
| **在 Agent 会话中标明哪些内容未能完整保存**<br>　　会话记录显示改动了两个文件，却看不到文件列表，也没有说明原因。服务端关联工作区变更和工具执行记录时只传递数据，丢掉了内容状态。现在关联记录会保留 `truncated` 等标记。回归测试中，文件列表被截断后仍能查到文件数量和所属步骤。读取整条图文消息时，截图过大会标记为 `too_large` 并保留可读文字，单独读取文字块则不受影响。<br>🟣&nbsp;Merged · [PR #14366](https://github.com/apache/skywalking/pull/14366) · [Issue #14365](https://github.com/apache/skywalking/issues/14365) |
| **避免把 Agent 改写后的答案计入模型评分**<br>　　Agent 可能改写模型的回答，却在 `invoke_agent` 和下层 `chat` 两条调用记录中填入同一个模型名。评估器原先可能把两份答案都算到该模型名下。现在 OTLP 和 Zipkin 在采样前复用模型调用指标的判断规则，排除已知的非模型操作，仍允许操作名缺失或未知的记录参与采样。用模拟评估器离线验证时，这对记录只触发了一次评估，同一条链路中两次独立的模型调用仍分别计分。<br>🟣&nbsp;Merged · [PR #14357](https://github.com/apache/skywalking/pull/14357) · [Issue #14356](https://github.com/apache/skywalking/issues/14356) |
| **让多个分区共用 AI 评估队列的等待上限**<br>　　队列把容量分给各个分区时分别向上取整，配置最多等待 100 个任务，8 个分区却能排下 104 个。现在任务去重后需先取得共享信号量的一个名额。入队失败就归还名额并清除去重记录，入队成功则等到该任务开始评估时才释放名额。用本地模拟评估器阻塞执行时，等待任务数从 104 降到 100。即使消费者一次取出整批任务，尚未开始的任务仍占用名额。<br>🟣&nbsp;Merged · [PR #14355](https://github.com/apache/skywalking/pull/14355) · [Issue #14353](https://github.com/apache/skywalking/issues/14353) |
| **避免迟到的采样点拉低下一次瞬时速率**<br>　　收到较早的计数样本时，`irate()` 当次返回零，却把计算下一次速率的基准也退回了过去。现在 `CounterWindow` 按时间序列原子更新基准，只接受时间戳相同或更新的样本。测试依次送入第 20、10、30 秒的计数 200、180、300，最后一次按第 20 秒到第 30 秒的增量计算，结果从每秒 6 次修正为 10 次。<br>🟣&nbsp;Merged · [PR #14352](https://github.com/apache/skywalking/pull/14352) · [Issue #14351](https://github.com/apache/skywalking/issues/14351) |
| **修正 RabbitMQ 节点的消息投递速率**<br>　　原来的规则把四类投递次数相加，再加上其中已经包含的重投次数，导致同一次重投被算了两次。只删掉重投这一项，又会漏掉四类计数没有覆盖的 AMQP 1.0 和 Stream 投递。现在按集群和节点汇总各协议的投递总计数 `rabbitmq_global_messages_delivered_total`，再计算最近一分钟的每秒速率。模拟测试中，每秒 9 次投递里有 1 次重投，统计结果仍为每秒 9 次。只有 Stream 流量时测得每秒 3 次，AMQP 0-9-1 和 1.0 并用时测得每秒 12 次。<br>🟣&nbsp;Merged · [PR #14349](https://github.com/apache/skywalking/pull/14349) · [Issue #14344](https://github.com/apache/skywalking/issues/14344) |
| **单独显示 Kafka 副本拉取请求的速率**<br>　　Kafka 的请求速率图能显示消费者拉取数据的频率，却看不到副本同步时的拉取频率。原来的规则在计算速率前就过滤掉了 `FetchFollower`。将它加入筛选条件后，规则继续按请求类型分别计算速率。回归测试使用相隔 60 秒的两组模拟计数，副本拉取和消费者拉取分别为每秒 3 次和 2 次，拉取总量保持每秒 5 次，没有重复计数。<br>🟣&nbsp;Merged · [PR #14346](https://github.com/apache/skywalking/pull/14346) · [Issue #14343](https://github.com/apache/skywalking/issues/14343) |
| **补计 PostgreSQL 事务中止后的空闲会话**<br>　　服务和实例两级指标都漏掉了状态为 `idle in transaction (aborted)` 的会话。正则表达式把括号当作分组符，匹配不到状态名中的括号。两处筛选规则改用 `[(]aborted[)]` 匹配原文后，在包含六种状态的模拟数据中，两级统计都从 120 个会话增加到 127 个，补回了漏掉的 7 个，活跃会话等其他状态仍被排除。<br>🟣&nbsp;Merged · [PR #14345](https://github.com/apache/skywalking/pull/14345) · [Issue #14342](https://github.com/apache/skywalking/issues/14342) |

[返回项目目录](#按项目查看)<br><br>

<h2 align="center">AnythingLLM</h2>

　　[AnythingLLM](https://github.com/Mintplex-Labs/anything-llm) 让用户在工作区里围绕自己的资料提问。用户可以导入文档和邮件，从回答中的引用回到原文，也可以让 Agent 将数据整理成 Excel 文件。

　　我改进了 **模型路由、检索降级和 Agent 执行**，让路由按用户轮次选择模型，重排器失败后仍可返回符合条件的向量检索结果，并修复了工具调用超限和定时任务误报成功的问题。处理工作区资料时，同名网页的引用现在能分别指向各自的原文，邮件归档里没有可读正文时会明确报告失败。我还修正了 Agent 导出 Excel 时部分日期提前一天的问题。

| 已合并的 PR |
| --- |
| **让模型路由按真正的用户轮次选择模型**<br>　　OpenAI 兼容接口把本轮用户提示单独传入，而原路由规则用历史消息总数计数，既把助手和工具消息算入，也漏了本轮提示，可能让第三轮规则错过或提前触发。同步和流式处理现在共用 `countUserTurns`，只统计历史中角色为 user 的消息，再加上本轮提示，完整历史仍供令牌计算和模型推理。离线新增 10 个用例覆盖连续用户消息和含工具的历史，两种处理路径都传递正确轮次；五套相关 Jest 测试共 48 项通过，未进行真实模型调用或全套测试。<br>🟣&nbsp;Merged · [PR #7870](https://github.com/Mintplex-Labs/anything-llm/pull/7870) · [Issue #7866](https://github.com/Mintplex-Labs/anything-llm/issues/7866) |
| **重排模型不可用时保留向量检索结果**<br>　　LanceDB 已经找到符合阈值的片段，却因重排器无法取得模型而把结果当作空检索返回，问答失去了本可使用的文档上下文。现在重排失败会记录明确警告，并按原向量相似度从合格候选中取前 topN，再走统一的结果组装逻辑。候选过滤与成功重排路径不变。用真实 LanceDB 和重排器对照验证，模型未缓存且无网络时，由零片段恢复为最近片段；模型可用时，顺序与评分保持不变。内存数据库的回归测试另外覆盖无合格片段、成功重排和失败回退。<br>🟣&nbsp;Merged · [PR #7871](https://github.com/Mintplex-Labs/anything-llm/pull/7871) · [Issue #7867](https://github.com/Mintplex-Labs/anything-llm/issues/7867) |
| **让 Agent 遵守每次回答的工具调用上限**<br>　　上限设为 1 时，Agent 仍可能执行两次工具。流式和非流式循环都从零开始计数，判断下一次请求能否继续使用工具时漏算了当前调用。现在两条路径都用 `depth + 1` 与上限比较，最后一次允许的调用照常执行，结果随原调用编号返回给模型，下一次请求不再提供工具。本地模拟中，上限分别设为 1、2 和 10 时，工具执行次数从 2、3 和 11 次降到各自的上限。<br>🟣&nbsp;Merged · [PR #7830](https://github.com/Mintplex-Labs/anything-llm/pull/7830) · [Issue #7826](https://github.com/Mintplex-Labs/anything-llm/issues/7826) |
| **模型报错后，定时任务不再误发完成通知**<br>　　模型输出半段文字后中断，Agent 可能通过 `wssFailure` 通知错误，执行函数却正常返回。定时任务因此把残缺的回答保存为成功结果。现在任务处理器记录错误，交给工作线程按失败处理，只有 `ScheduledJobRun.complete()` 返回已完成的记录才发送成功通知。本地模拟验证了流式和非流式错误都不会触发成功通知，取消后迟到的回复也不会触发通知，正常返回空文本仍算成功。<br>🟣&nbsp;Merged · [PR #7828](https://github.com/Mintplex-Labs/anything-llm/pull/7828) · [Issue #7824](https://github.com/Mintplex-Labs/anything-llm/issues/7824) |
| **让同名网页的引用分别指向各自的原文**<br>　　引用列表原先只按标题分组。用欧洲站和美国站同名的退货政策页做测试时，两个页面的三个片段都指向欧洲站。桌面端和移动端共用的 `combineLikeSources` 现在按标题和来源分组，优先取片段的 `chunkSource`，缺失时用文档 URL，两者都没有的旧记录仍按标题归组。浏览器中的模拟测试显示，两端都把欧洲站的两个片段归在一起，美国站的一个片段单独列出，各自链接到对应的页面。<br>🟣&nbsp;Merged · [PR #7792](https://github.com/Mintplex-Labs/anything-llm/pull/7792) · [Issue #7791](https://github.com/Mintplex-Labs/anything-llm/issues/7791) |
| **避免 Agent 生成的 Excel 日期提前一天**<br>　　在上海时区，`2026-12-20` 导出后日期正确，`2026/12/20` 却显示为前一天。工具把后一种写法解析为本地午夜，ExcelJS 按 UTC 时间戳换算日期时就落到了前一天。现在 `calendarDate` 统一以 UTC 午夜构造并校验纯日期，保留原有的日月顺序设置。本地分别在上海和洛杉矶时区写入并回读工作簿，测试中的不同写法都保留了原日期。<br>🟣&nbsp;Merged · [PR #7798](https://github.com/Mintplex-Labs/anything-llm/pull/7798) · [Issue #7796](https://github.com/Mintplex-Labs/anything-llm/issues/7796) |
| **MBOX 邮件全部没有可读正文时明确报告失败**<br>　　导入邮件归档时，转换器会跳过没有可读正文的邮件，但只要解析出邮件就返回成功，即使没有生成任何可供索引的文档。现在 `asMbox` 在转换结束后检查文档列表，列表为空就返回失败并说明原因。本地测试中，两组空结果样例都返回了明确错误。空白邮件和有正文的邮件混在一起时，转换器仍会为有正文的那封邮件生成一份文档。<br>🟣&nbsp;Merged · [PR #7799](https://github.com/Mintplex-Labs/anything-llm/pull/7799) · [Issue #7797](https://github.com/Mintplex-Labs/anything-llm/issues/7797) |

[返回项目目录](#按项目查看)<br><br>

<h2 align="center">Haystack Core Integrations</h2>

　　[Haystack Core Integrations](https://github.com/deepset-ai/haystack-core-integrations) 为 Python 问答框架 Haystack 提供连接外部服务的组件。同一条问答流程可以接入不同的向量数据库或换用本地模型。这些组件作为独立的 Python 包发布，负责把文档、查询和消息转换成各服务需要的格式，再把结果交回问答流程。

　　使用 **Valkey 向量检索组件**连接 Dragonfly 时，应用能找到相关文档，却拿不到评分。我修复了这个兼容性问题，并在两种数据库上验证了同步和异步查询。

| 已合并的 PR |
| --- |
| **恢复 Dragonfly 的向量检索评分**<br>　　使用 Valkey 检索组件查询 Dragonfly 2.1.0 时，文档能正常返回，评分却是 `None`。检索器在 `FT.SEARCH` 中给距离字段 `__vector_score` 起了别名 `score`，Dragonfly 会省略这个带别名的字段。构造查询时去掉 `ReturnField` 的别名参数，原有解析器就能按原字段名取值。在 Dragonfly 和 Valkey 上实测同步与异步查询，评分均正常返回，包括精确匹配时为 0 的 L2 距离。[评分修复](https://github.com/deepset-ai/haystack-core-integrations/releases/tag/integrations%2Fvalkey-v1.1.2)已随 [valkey-haystack 1.1.2](https://pypi.org/project/valkey-haystack/1.1.2/) 发布。<br>🟣&nbsp;Merged · [PR #4470](https://github.com/deepset-ai/haystack-core-integrations/pull/4470) |

[返回项目目录](#按项目查看)<br><br>

<h2 align="center">LangBot</h2>

　　[LangBot](https://github.com/langbot-app/LangBot) 可以把 AI 助手接入微信、飞书和 Discord 等聊天平台。团队可以让助手根据内部文档回答问题，也可以直接和它对话。使用本地向量模型时，助手会把文本转换成向量，用来查找语义相近的资料。

　　我修复了 **LocalAgent 的上下文压缩和工具调用**问题，让助手在继续对话时能看到已执行工具的结果，也避免重复加载已写入摘要的消息。在**知识库索引与检索**方面，我修正了文档分段和问答索引，让混合检索只返回同一文档的一个版本，也让重排结果遵循模型给出的最终顺序。其他改动涉及本地向量推理与聊天请求并发、回复格式、运行日志和工作流性能测试。

| 已合并的 PR |
| --- |
| **压缩对话时保留工具图片对应的指令和执行结果**<br>　　用户让助手保存笔记并检查图片时，工具返回的图片会以用户消息的形式传给模型。LocalAgent 曾把它当成新请求，压缩后只剩图片，模型看不到原指令和保存成功的回执。现在会追踪模型尚未处理的工具结果，沿连续的调用批次回溯，把指令、调用、回执和图片一起保留。模拟模型和工具的测试覆盖了流式和非流式请求。上下文装不下整组消息时，助手会报错，避免把残缺的记录发给模型。<br>🟣&nbsp;Merged · [PR #3959](https://github.com/langbot-app/LangBot/pull/3959) · [Issue #3957](https://github.com/langbot-app/LangBot/issues/3957) |
| **减少工作流性能测试的偶发误报**<br>　　同一份代码有时会在前端性能测试中超出耗时增长上限，重跑却能通过。原测试分别取两种规模下的最短耗时，容易把不同负载下的结果拿来比较。现在先预热，再让两种规模的工作流相邻运行，每轮交换先后顺序，取 27 对样本耗时比的中位数。在分配了 2 个 CPU 的 Linux 容器中，原测试运行 25 次，路由检查失败 7 次。调整后 50 次全部通过，原有阈值仍能检出旧版的三处性能问题。<br>🟣&nbsp;Merged · [PR #3963](https://github.com/langbot-app/LangBot/pull/3963) · [Issue #3962](https://github.com/langbot-app/LangBot/issues/3962) |
| **工具调用 ID 重复时，运行日志仍能显示上一次失败**<br>　　模型连续两轮都省略调用 ID 时，系统可能两次都补上 `call_0`。网页端按 ID 合并事件，第二次发送成功就可能覆盖第一次超时的记录。现在只用 ID 查找进行中的调用，调用结束后立即移出索引，时间线再用步骤位置区分同名记录。用模拟接口做浏览器回归测试时，先失败后成功能看到两次发送和超时提示，两次都成功时也能正确计数。<br>🟣&nbsp;Merged · [PR #3961](https://github.com/langbot-app/LangBot/pull/3961) · [Issue #3960](https://github.com/langbot-app/LangBot/issues/3960) |
| **避免混合检索同时返回同一文档的新旧版本**<br>　　如果配送说明恰好在两次数据库查询之间发布了新版，向量检索和全文检索就可能分别给出周五和周四两个发货日期。向量服务仍在数据库外返回候选编号，随后用一条 SQL 读取对应段落和全文命中，两路共用相同的发布状态和元数据筛选条件。用模拟向量结果在 SQLite 和 PostgreSQL 上复测，跨越发布时刻的查询只返回旧版段落，下一次查询只返回新版，同一版本的多个段落仍可一起命中。<br>🟣&nbsp;Merged · [PR #3956](https://github.com/langbot-app/LangBot/pull/3956) · [Issue #3955](https://github.com/langbot-app/LangBot/issues/3955) |
| **非流式响应中调用 ID 为空时，下一轮仍能收到工具结果**<br>　　工具已经执行成功，但模型返回的调用 ID 为空，LocalAgent 清理上下文时就会把无法配对的调用和结果一起删掉。现在解析响应时会为这类调用生成唯一 ID，写入助手消息和工具结果时复用同一个 ID，模型提供的有效 ID 保持不变。离线测试在一轮里模拟了三次工具调用，其中两次缺少 ID。下一次模型请求带上了全部三组调用和对应结果。<br>🟣&nbsp;Merged · [PR #3942](https://github.com/langbot-app/LangBot/pull/3942) · [Issue #3941](https://github.com/langbot-app/LangBot/issues/3941) |
| **避免把模型推理时提到的编号当成检索排名**<br>　　模型先比较段落 0 和 1，最后把段落 2 排在首位，LangRAG 却按编号在整段回复中首次出现的顺序把段落 0 放在了最前面。现在解析排名前先去掉 `<think>` 块，包括末尾未闭合的部分。模拟回复中，无论是否附带推理过程，最终排名 `2,0,1` 都让段落 2 排在首位。只有推理内容时，仍沿用原始检索顺序。<br>🟣&nbsp;Merged · [PR #3944](https://github.com/langbot-app/LangBot/pull/3944) · [Issue #3943](https://github.com/langbot-app/LangBot/issues/3943) |
| **恢复对话时不再重复加载已写入摘要的消息**<br>　　LocalAgent 过滤空回复和缺少对应调用的工具结果后，仍按过滤后的消息数量去查原始记录的位置，导致摘要保存的进度落后于实际内容。现在每条保留的消息都带着原始位置，写入摘要时用最后一条被概括的消息更新 `covers_until`。模拟历史记录中，第一条消息被过滤，第二条写入摘要。恢复后只读到摘要和第三条消息，第二条原文不再重复出现。<br>🟣&nbsp;Merged · [PR #3946](https://github.com/langbot-app/LangBot/pull/3946) · [Issue #3945](https://github.com/langbot-app/LangBot/issues/3945) |
| **问答中带方括号时也能生成完整索引**<br>　　模型生成的答案里如果有 `[name]` 这样的参数名，LangRAG 原先会把其中的右方括号当成 JSON 数组的结尾，导致整段文档的问答都无法入索引。现在用 JSON 解码器读取完整数组，逐项保留问题和答案均为非空文本的记录，跳过无效项。本地模拟模型返回两组问答，修复前后均只调用一次，生成的索引记录从 0 条增加到 2 条，两条都保留了答案和原文片段。<br>🟣&nbsp;Merged · [PR #3931](https://github.com/langbot-app/LangBot/pull/3931) · [Issue #3930](https://github.com/langbot-app/LangBot/issues/3930) |
| **流式回复保留代码开头的缩进**<br>　　模型把缩进和代码分开发送时，LocalAgent 在等待首段有效输出的过程中会丢弃只有空白的片段。现在为每个候选模型单独暂存开头的空白，选定模型后才把它的前缀并入回复。这样既不会因为一个换行就提前选定模型，也不会把失败模型的空白带进备用模型的回答。本地模拟主模型成功、抛错和空输出结束三种情况，首段回复和最终内容都保留了所选模型开头的换行与四个空格。<br>🟣&nbsp;Merged · [PR #3928](https://github.com/langbot-app/LangBot/pull/3928) · [Issue #3927](https://github.com/langbot-app/LangBot/issues/3927) |
| **文档分段支持零重叠**<br>　　普通分段、父子分段和问答索引原先都把 0 当作未设置，仍让相邻片段重叠 50 个字符。三种策略现在共用同一段配置读取逻辑，仅在省略该参数或传入 `null` 时采用默认值。本地测试使用 256 个无分隔符的字符，每段 64 个字符，重叠长度设为 0。普通片段、子片段和问答来源片段的数量均从 15 个降至 4 个，生成问答的模拟调用也从 15 次降至 4 次。已有索引不会自动改写。<br>🟣&nbsp;Merged · [PR #3924](https://github.com/langbot-app/LangBot/pull/3924) · [Issue #3922](https://github.com/langbot-app/LangBot/issues/3922) |
| **让 Discord 长回复拆分后仍能完整显示旗帜**<br>　　当回复在第 2,000 个字符附近硬切分时，构成旗帜的两个区域指示符可能落在两条消息里。拆分器现在依据 Unicode 的配对规则从连续区域指示符的起点计数，仅在切分边界把一对指示符分开时向左移动一个字符，原消息长度限制、已有合法切分和发送顺序不变。回归测试中，两条消息的长度从 2,000 和 14 调整为 1,999 和 15，旗帜完整进入第二条消息；还核对了回复引用与附件位置，并通过 15 项相关单元测试。发送环节采用本地替身，未连接真实 Discord 平台。<br>🟣&nbsp;Merged · [PR #3786](https://github.com/langbot-app/LangBot/pull/3786) · [Issue #3785](https://github.com/langbot-app/LangBot/issues/3785) |
| **生成文本向量时，其他对话也能及时响应**<br>　　本地推理和向量转换原先同步占用事件循环，连无需检索的对话也得等。移到单独的线程串行执行后，每个工作区最多占用 4 个名额。调用方取消请求时，排队的任务等到出队才释放名额并跳过推理，已经开始的任务则等执行结束再释放。用 Chroma 的真实 MiniLM 模型和本地模拟对话服务做了 101 次对照，推理结束前收到回复的次数从 0 次增至 101 次，向量值和顺序保持一致。<br>🟣&nbsp;Merged · [PR #3791](https://github.com/langbot-app/LangBot/pull/3791) · [Issue #3789](https://github.com/langbot-app/LangBot/issues/3789) |

[返回项目目录](#按项目查看)<br><br>

<h2 align="center">Opik</h2>

　　当 AI 助手给出意外的答案时，开发者可以在 [Opik](https://github.com/comet-ml/opik) 中查看一次请求经过了哪些步骤，逐步核对模型输入、工具结果和最终回答。团队还可以用同一批样例评估不同版本的助手，比较回答质量。

　　我修复了 **Python SDK 的调用链追踪**问题，让共用连接器的 Haystack 任务各自保留正确的追踪 ID，也让生成器结束后的调用仍归属原来的任务。在 LangGraph 的人工审批流程中，我还修正了追踪记录里的提示文字乱码。

| 已合并的 PR |
| --- |
| **重复读取已结束的输出流后，后续调用仍归属原任务**<br>　　生成器已经耗尽，再读一次虽然不会返回新内容，却可能让后续调用变成根节点，甚至用它的结果覆盖外层函数的输出。追踪包装器重新进入了已结束的调用，退出时把仍在运行的外层调用也移出了栈。现在同步和异步包装器发现追踪已结束，就把操作直接交给原生成器。回归测试确认，再读一次后，后续调用仍挂在外层函数下，整条链路也保留了外层函数的返回值。<br>🟣&nbsp;Merged · [PR #10573](https://github.com/comet-ml/opik/pull/10573) · [Issue #10570](https://github.com/comet-ml/opik/issues/10570) |
| **让 LangGraph 审批提示在追踪记录中正确显示**<br>　　用户看到的审批提示是 `Café`，追踪记录里却成了 `CafÃ©`。解析器还原换行等转义字符时，把 UTF-8 的每个字节都当成了独立字符。现在先用 `backslashreplace` 将非 ASCII 字符转成转义序列，再统一解码。测试覆盖了重音字母、中文、表情和反斜杠。在本地运行 LangGraph 的暂停与恢复流程时，整条链路和暂停节点记录的提示都与 LangGraph 返回的原文一致。<br>🟣&nbsp;Merged · [PR #10572](https://github.com/comet-ml/opik/pull/10572) · [Issue #10569](https://github.com/comet-ml/opik/issues/10569) |
| **避免并发运行的 Haystack 任务拿到彼此的追踪 ID**<br>　　两个异步任务共用一个 `OpikConnector` 时，先开始的任务可能读到另一个任务的追踪 ID，退出时还会移除对方的调用记录。原先所有任务共用一个列表，现在用 `ContextVar` 为各自的执行上下文保存调用栈，只移除当前结束的调用，并跳过已在其他任务中结束的记录。离线测试让两个任务交错执行，各自取回了正确的 ID。在另一个任务中关闭异步流后，原任务也能回到父调用。<br>🟣&nbsp;Merged · [PR #10571](https://github.com/comet-ml/opik/pull/10571) · [Issue #10568](https://github.com/comet-ml/opik/issues/10568) |

[返回项目目录](#按项目查看)
