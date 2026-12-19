# Danh mục nguồn

Bản 0.5.0 sử dụng [sáu submodule đầy đủ](decisions/005-groups.md). Bảng bên dưới ghi lại hai nguồn của đợt khảo sát đầu tiên.

## Khảo sát nguồn ngày 19/12/2026

Git index của thư mục cha chưa có commit đầu tiên. Hai gitlink trong index khớp HEAD của từng checkout và cả hai working tree con sạch. Mốc để tái lập nằm trong [upstream.lock.json](upstream.lock.json). Phiên bản bên dưới là tag tại HEAD, không khẳng định là mới nhất trên mạng.

|Ký hiệu|Kho và phiên bản|Commit|Giấy phép|
|---|---|---|---|
|S|[obra/superpowers](https://github.com/obra/superpowers) v7.1.0|522986dabe61efd8bee711a6ffe30df679cf6195|[MIT, Jesse Vincent](../upstream/superpowers/LICENSE)|
|A|[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) 0.6.19|57d90c8b288b6d87787e6451f24af6e095ef4488|[MIT, Addy Osmani](../upstream/agent-skills/LICENSE)|

S có 15 skill, adapter plugin, hooks, scripts, tests, docs và tài nguyên riêng như task-start, task-done, review-package. A có 26 skill, agents, commands, hooks, scripts, evals, docs và references dùng chung. Cả hai có .agents/plugins/marketplace.json. Không nạp plugin hay thực thi hook. Đọc metadata trước, tập trung quy trình chính vào định tuyến, đặc tả, ngữ cảnh, lập kế hoạch, thực thi, TDD, điều tra và review. Các chủ đề chuyên ngành được khảo sát theo mô tả và các mục liên quan để xếp lộ trình, chưa kiểm định công cụ đi kèm.

Các liên kết dẫn đến SKILL.md thực tế. Cột cuối chỉ độ dài ký tự đầu vào nếu đọc cả file (chuẩn LF, bỏ tài nguyên phụ), không phải số token hay thời gian chạy. [Ma trận](source-mapping.md) ghi đầu vào, đầu ra, giới hạn và quyết định theo từng file.

|Nguồn|Khi nào dùng theo metadata nguồn (trích câu đầu)|Ký tự|
|---|---|---:|
|A [accessibility-engineering](../upstream/agent-skills/skills/accessibility-engineering/SKILL.md)|Audits existing interfaces for WCAG 2.2 AA conformance and remediates the violations found|7804|
|A [api-and-interface-design](../upstream/agent-skills/skills/api-and-interface-design/SKILL.md)|Guides stable API and interface design|14860|
|A [browser-testing-with-devtools](../upstream/agent-skills/skills/browser-testing-with-devtools/SKILL.md)|Tests in real browsers via Chrome DevTools MCP|14080|
|A [ci-cd-and-automation](../upstream/agent-skills/skills/ci-cd-and-automation/SKILL.md)|Automates CI/CD pipeline setup|11353|
|A [code-review-and-quality](../upstream/agent-skills/skills/code-review-and-quality/SKILL.md)|Conducts multi-axis code review|21684|
|A [code-simplification](../upstream/agent-skills/skills/code-simplification/SKILL.md)|Simplifies code for clarity|13671|
|A [constraint-driven-development](../upstream/agent-skills/skills/constraint-driven-development/SKILL.md)|Establishes a project's quality bar as a written contract and stops agents quietly lowering it|22153|
|A [context-engineering](../upstream/agent-skills/skills/context-engineering/SKILL.md)|Optimizes agent context setup|15184|
|A [debugging-and-error-recovery](../upstream/agent-skills/skills/debugging-and-error-recovery/SKILL.md)|Guides systematic root-cause debugging|10949|
|A [deprecation-and-migration](../upstream/agent-skills/skills/deprecation-and-migration/SKILL.md)|Manages deprecation and migration|12731|
|A [documentation-and-adrs](../upstream/agent-skills/skills/documentation-and-adrs/SKILL.md)|Records decisions and documentation, and detects when documentation has drifted from the code it describes|13639|
|A [doubt-driven-development](../upstream/agent-skills/skills/doubt-driven-development/SKILL.md)|Subjects every non-trivial decision to a fresh-context adversarial review before it stands|16665|
|A [frontend-ui-engineering](../upstream/agent-skills/skills/frontend-ui-engineering/SKILL.md)|Builds production-quality, accessible, responsive user-facing UIs|12541|
|A [git-workflow-and-versioning](../upstream/agent-skills/skills/git-workflow-and-versioning/SKILL.md)|Structures git workflow practices|14388|
|A [idea-refine](../upstream/agent-skills/skills/idea-refine/SKILL.md)|Refines raw ideas into sharp, actionable concepts through structured divergent and convergent thinking|9374|
|A [incremental-implementation](../upstream/agent-skills/skills/incremental-implementation/SKILL.md)|Delivers changes incrementally in thin, verifiable slices|9330|
|A [interview-me](../upstream/agent-skills/skills/interview-me/SKILL.md)|Extracts what the user actually wants instead of what they think they should want|15034|
|A [observability-and-instrumentation](../upstream/agent-skills/skills/observability-and-instrumentation/SKILL.md)|Instruments code so production behavior is visible and diagnosable|13891|
|A [performance-optimization](../upstream/agent-skills/skills/performance-optimization/SKILL.md)|Optimizes application performance across frontend, backend, queries, and databases|16723|
|A [planning-and-task-breakdown](../upstream/agent-skills/skills/planning-and-task-breakdown/SKILL.md)|Breaks work into ordered tasks|10594|
|A [security-and-hardening](../upstream/agent-skills/skills/security-and-hardening/SKILL.md)|Hardens code against vulnerabilities|17566|
|A [shipping-and-launch](../upstream/agent-skills/skills/shipping-and-launch/SKILL.md)|Prepares production launches|11517|
|A [source-driven-development](../upstream/agent-skills/skills/source-driven-development/SKILL.md)|Grounds every implementation decision in official documentation|10237|
|A [spec-driven-development](../upstream/agent-skills/skills/spec-driven-development/SKILL.md)|Creates specs before coding|16869|
|A [test-driven-development](../upstream/agent-skills/skills/test-driven-development/SKILL.md)|Drives development with tests using the red-green-refactor loop|16757|
|A [using-agent-skills](../upstream/agent-skills/skills/using-agent-skills/SKILL.md)|Discovers and invokes agent skills|9969|
|S [brainstorming](../upstream/superpowers/skills/brainstorming/SKILL.md)|You MUST use this before any creative work - creating features, building components, adding functionality, modifying behavior, or planning anything new, in software or out of it (a talk, a business, a renovation).|17707|
|S [diagnosing-superpowers](../upstream/superpowers/skills/diagnosing-superpowers/SKILL.md)|Use when a superpowers session went wrong and your human partner wants to know why — repeated work, ignored plans, stumbles, poor results, a skill that didn't fire, it took too long, why is it so expensive, what is it doing — or wants to build a bug report for the superpowers maintainers, for the current session or a past one identified by id or path, on any harness.|6937|
|S [dispatching-parallel-agents](../upstream/superpowers/skills/dispatching-parallel-agents/SKILL.md)|Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies|6052|
|S [executing-plans](../upstream/superpowers/skills/executing-plans/SKILL.md)|Use when executing an implementation plan in the current session as the implementer yourself — your human partner chose inline execution, or no subagent tool is available|19820|
|S [finishing-a-development-branch](../upstream/superpowers/skills/finishing-a-development-branch/SKILL.md)|Use when implementation is complete, all tests pass, and you need to decide how to integrate the work|11324|
|S [receiving-code-review](../upstream/superpowers/skills/receiving-code-review/SKILL.md)|Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or technically questionable - requires technical rigor and verification, not performative agreement or blind implementation|6165|
|S [requesting-code-review](../upstream/superpowers/skills/requesting-code-review/SKILL.md)|Use when completing tasks, implementing major features, or before merging to verify work meets requirements|2518|
|S [subagent-driven-development](../upstream/superpowers/skills/subagent-driven-development/SKILL.md)|Use when executing implementation plans with independent tasks in the current session|19865|
|S [systematic-debugging](../upstream/superpowers/skills/systematic-debugging/SKILL.md)|Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes|9512|
|S [test-driven-development](../upstream/superpowers/skills/test-driven-development/SKILL.md)|Use when implementing any feature or bugfix, before writing implementation code|9556|
|S [using-git-worktrees](../upstream/superpowers/skills/using-git-worktrees/SKILL.md)|Use when starting feature work that needs isolation from current workspace or before executing implementation plans - ensures an isolated workspace exists via native tools or git worktree fallback|8659|
|S [using-superpowers](../upstream/superpowers/skills/using-superpowers/SKILL.md)|Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY response including clarifying questions|3180|
|S [verification-before-completion](../upstream/superpowers/skills/verification-before-completion/SKILL.md)|Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any success claims; evidence before assertions always|3598|
|S [writing-plans](../upstream/superpowers/skills/writing-plans/SKILL.md)|Use when you have a spec or requirements for a multi-step task, before touching code|10289|
|S [writing-skills](../upstream/superpowers/skills/writing-skills/SKILL.md)|Use when creating new skills, editing existing skills, or verifying skills work before deployment|16720|
