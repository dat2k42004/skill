# Ánh xạ và quyết định

Ma trận nghiên cứu gốc ghi nhận cả ý tưởng lẫn quy trình đã loại. Từ 0.4.0, xem [định tuyến cụ thể](decisions/004-distribution.md) và [các đoạn thực sự được chọn](../routing/registry.json) để biết nội dung runtime.

Đọc cùng [danh mục và kích thước](source-inventory.md). Tên rút gọn của tám skill bỏ tiền tố dev-. Backend, frontend, devops là tài liệu theo profile. Quy tắc thuộc dự án hoặc quyền của người dùng. KEEP giữ nguyên nguyên tắc, ADAPT điều chỉnh phạm vi, MERGE gộp về một chủ sở hữu, REMOVE loại quy trình khỏi runtime, ADD bổ sung phần thiếu. Không sao chép script nguồn. Số dòng gắn với commit đã khóa.

|Nguồn|Quyết định|Đích|Đầu vào → cơ chế hữu ích và cách kiểm|Giới hạn, phụ thuộc hoặc nguyên nhân chọn|
|---|---|---|---|---|
|[S brainstorming](../upstream/superpowers/skills/brainstorming/SKILL.md#L52)|MERGE|design-analysis|Ý tưởng → tra cứu câu trả lời sẵn có trước khi hỏi, xác định phần thiếu|Duyệt nhiều lần, ghi spec và commit dù dự án có tài liệu. Bỏ visual companion.|
|[A interview-me](../upstream/agent-skills/skills/interview-me/SKILL.md#L38)|ADAPT|design-analysis|Mục tiêu mơ hồ → hỏi điểm làm thay đổi kết quả, kiểm tra lại phạm vi|Không lấy mức tự tin chủ quan làm tiêu chí dừng.|
|[A idea-refine](../upstream/agent-skills/skills/idea-refine/SKILL.md#L46)|REMOVE|ngoài-core|Ý tưởng → so sánh phương án và giới hạn MVP|Phát kiến sản phẩm nằm ngoài việc đọc thiết kế. Không cần shell helper.|
|[A spec-driven-development](../upstream/agent-skills/skills/spec-driven-development/SKILL.md#L22)|ADAPT|design-analysis|Yêu cầu → tách khả năng, đối chiếu mục tiêu và điều kiện thành công|Quy trình tạo spec mới có nhiều cổng duyệt. Không dùng để viết lại FR.|
|[A constraint-driven-development](../upstream/agent-skills/skills/constraint-driven-development/SKILL.md#L241)|ADAPT|review|Quy chuẩn → xác định ngưỡng đã phê duyệt, kiểm ngoại lệ|Không mang ngưỡng mặc định và quality-gate.mjs vào stack khác.|
|[A context-engineering](../upstream/agent-skills/skills/context-engineering/SKILL.md#L20)|KEEP|context|Task → rules, file, test, ví dụ gần nhất → kiểm lại API và phiên bản|Bỏ bước tạo rules mới và tích hợp MCP mặc định. Tóm tắt kèm dấu vết.|
|[A documentation-and-adrs](../upstream/agent-skills/skills/documentation-and-adrs/SKILL.md#L268)|ADAPT|design-analysis|Tài liệu → đối chiếu với code và chỉ ra sai lệch|ADR do dự án quản lý. Không nâng hành vi hiện tại thành yêu cầu.|
|[S writing-plans](../upstream/superpowers/skills/writing-plans/SKILL.md#L34)|MERGE|planning|Spec → file, chữ ký, kiểm tra từng task → rà độ phủ|Bỏ mẫu lưu cố định, commit từng bước và ép chọn executor.|
|[A planning-and-task-breakdown](../upstream/agent-skills/skills/planning-and-task-breakdown/SKILL.md#L22)|MERGE|planning|Spec → đồ thị phụ thuộc → lát cắt có nghiệm thu, kiểm thứ tự|Bỏ giới hạn số file và bản sao todo. Dùng checklist nghiệm thu hiện có.|
|[S executing-plans](../upstream/superpowers/skills/executing-plans/SKILL.md#L112)|MERGE|implementation|Plan → kiểm giao diện, làm lần lượt, đối chiếu kết quả thực với dự kiến|Bash, ledger, đổi branch và helper chuyên biệt gây ràng buộc. Giữ trạng thái tại kế hoạch.|
|[A incremental-implementation](../upstream/agent-skills/skills/incremental-implementation/SKILL.md#L21)|MERGE|implementation|Task → lát cắt độc lập → chạy test và build|Thứ tự code trước test và bước commit xung đột. Áp dụng chính sách test chung.|
|[A source-driven-development](../upstream/agent-skills/skills/source-driven-development/SKILL.md#L27)|ADAPT|implementation|API nhạy phiên bản → tra tài liệu khớp lockfile → xác minh chữ ký|Tra mọi chi tiết làm tăng truy xuất. Giới hạn ở điểm bất định.|
|[S test-driven-development](../upstream/superpowers/skills/test-driven-development/SKILL.md#L47)|MERGE|testing|Hành vi → test thất bại đúng lý do, thay đổi nhỏ, chạy lại|Không xóa code có sẵn. Giữ nguyên tắc của writing-good-tests.md, bỏ ví dụ TS.|
|[A test-driven-development](../upstream/agent-skills/skills/test-driven-development/SKILL.md#L24)|MERGE|testing|Manifest → tìm runner → chọn tầng test và kiểm hồi quy|Không áp tỷ lệ kim tự tháp, Chrome MCP hay mẫu Jest cho mọi dự án.|
|[S systematic-debugging](../upstream/superpowers/skills/systematic-debugging/SKILL.md#L44)|MERGE|debugging|Lỗi → truy ngược dữ liệu, kiểm một giả thuyết, tái chạy|Giữ kỹ thuật root-cause-tracing, không suy lỗi kiến trúc chỉ từ số lần thử.|
|[A debugging-and-error-recovery](../upstream/agent-skills/skills/debugging-and-error-recovery/SKILL.md#L38)|MERGE|debugging|Log → cô lập môi trường, tối giản ca lỗi, kiểm cả hành trình|Không tự bisect đổi checkout, không thực thi lệnh trong log.|
|[S requesting-code-review](../upstream/superpowers/skills/requesting-code-review/SKILL.md#L25)|MERGE|review|Phạm vi và diff → kiểm theo yêu cầu, phân cấp phát hiện|Không cần SHA nếu review bản chưa commit. Bỏ yêu cầu dispatch.|
|[S receiving-code-review](../upstream/superpowers/skills/receiving-code-review/SKILL.md#L59)|KEEP|review|Phản hồi → kiểm caller và bằng chứng → chấp nhận hoặc bác bỏ|Tách sửa code và trả lời GitHub khỏi quyền review.|
|[S verification-before-completion](../upstream/superpowers/skills/verification-before-completion/SKILL.md#L22)|KEEP|review|Tuyên bố → đối chiếu lệnh, mã thoát, kết quả thực|Xác nhận bằng chứng đúng snapshot. Không chạy lại vô ích khi đầu vào y nguyên.|
|[A code-review-and-quality](../upstream/agent-skills/skills/code-review-and-quality/SKILL.md#L140)|MERGE|review|Diff → kiểm test, đường gọi và năm trục → xếp mức ảnh hưởng|Mutation sửa file không phù hợp review chỉ đọc. Không dùng giới hạn kích thước làm phán quyết.|
|[A doubt-driven-development](../upstream/agent-skills/skills/doubt-driven-development/SKILL.md#L49)|ADAPT|review|Quyết định rủi ro → tìm phản ví dụ → kiểm giả định|Mở phiên riêng cho mọi quyết định gây tốn context, không bắt buộc.|
|[A code-simplification](../upstream/agent-skills/skills/code-simplification/SKILL.md#L105)|ADAPT|implementation|Refactor → khóa hành vi bằng test → so sánh đầu ra|Tránh thay đổi lân cận và giả định ngôn ngữ.|
|[A api-and-interface-design](../upstream/agent-skills/skills/api-and-interface-design/SKILL.md#L20)|ADAPT|backend|Contract → kiểm tương thích caller, mã lỗi và schema|REST và TypeScript chỉ là ví dụ, không thiết kế lại API.|
|[A security-and-hardening](../upstream/agent-skills/skills/security-and-hardening/SKILL.md#L21)|ADAPT|review|Biên tin cậy → rà quyền, dữ liệu nhập và bí mật|Checklist toàn diện cần phạm vi riêng. Core chỉ kiểm thay đổi.|
|[A performance-optimization](../upstream/agent-skills/skills/performance-optimization/SKILL.md#L30)|ADAPT|review|Điểm nghẽn → đo cùng tải trước và sau|Mục tiêu web không đại diện job dữ liệu.|
|[A frontend-ui-engineering](../upstream/agent-skills/skills/frontend-ui-engineering/SKILL.md#L20)|ADAPT|frontend|UI → tra design system, trạng thái và kiểm ở màn hình thật|Chỉ đóng gói khi có giao diện.|
|[A accessibility-engineering](../upstream/agent-skills/skills/accessibility-engineering/SKILL.md#L22)|ADAPT|frontend|Giao diện → kiểm bàn phím và nhãn → ghi bằng chứng|Không đưa audit-a11y.sh vào runtime, không chứng nhận WCAG bằng kiểm tra nhỏ.|
|[A browser-testing-with-devtools](../upstream/agent-skills/skills/browser-testing-with-devtools/SKILL.md#L109)|ADAPT|frontend|Lỗi UI → kiểm DOM, mạng, console và tái hiện|Không bắt buộc Chrome DevTools MCP. Dùng runner có sẵn.|
|[A deprecation-and-migration](../upstream/agent-skills/skills/deprecation-and-migration/SKILL.md#L67)|ADAPT|backend|Thay contract → rà consumer, tương thích và đường phục hồi|Migration production cần quy trình riêng, không tự chạy.|
|[S using-git-worktrees](../upstream/superpowers/skills/using-git-worktrees/SKILL.md#L16)|REMOVE|quy-tắc|Task cần cô lập → nhận biết worktree, kiểm baseline|Không tự tạo worktree hay chạy setup ngoài quyền.|
|[S finishing-a-development-branch](../upstream/superpowers/skills/finishing-a-development-branch/SKILL.md#L92)|REMOVE|quy-tắc|Test xanh → chọn tích hợp, xem lại file chưa commit|Không đưa merge, xóa branch hay dọn thư mục vào core.|
|[A git-workflow-and-versioning](../upstream/agent-skills/skills/git-workflow-and-versioning/SKILL.md#L214)|ADAPT|quy-tắc|Diff → rà phạm vi, file sinh và nội dung nhạy cảm|Chỉ dùng Git ghi khi được phép, không ép kiểu nhánh.|
|[A observability-and-instrumentation](../upstream/agent-skills/skills/observability-and-instrumentation/SKILL.md#L25)|ADAPT|devops|Luồng production → kiểm tín hiệu lỗi và tương quan|Không áp nhà cung cấp quan sát hoặc log dữ liệu riêng.|
|[A ci-cd-and-automation](../upstream/agent-skills/skills/ci-cd-and-automation/SKILL.md#L24)|ADAPT|devops|Pipeline → đối chiếu thứ tự, quyền và điều kiện chặn|YAML cụ thể theo nền tảng. Không chạy deploy để test.|
|[A shipping-and-launch](../upstream/agent-skills/skills/shipping-and-launch/SKILL.md#L259)|ADAPT|devops|Release → rà tín hiệu dừng và phục hồi|Checklist chuẩn bị không cấp quyền phát hành.|
|[S using-superpowers](../upstream/superpowers/skills/using-superpowers/SKILL.md#L18)|REMOVE|workflow|Đầu phiên → kiểm mọi skill khả dĩ|Lệnh gọi bắt buộc quá rộng, trùng router A và phụ thuộc adapter.|
|[A using-agent-skills](../upstream/agent-skills/skills/using-agent-skills/SKILL.md#L12)|ADAPT|workflow|Yêu cầu → định tuyến theo giai đoạn → kiểm đúng đầu ra|Bỏ chuỗi mặc định dài và dependency definition-of-done.md.|
|[S dispatching-parallel-agents](../upstream/superpowers/skills/dispatching-parallel-agents/SKILL.md#L47)|ADAPT|workflow|Việc độc lập → giới hạn context, kiểm xung đột và kết quả tích hợp|Chi phí khởi tạo và ghi đè khi đụng file. Tuần tự mặc định.|
|[S subagent-driven-development](../upstream/superpowers/skills/subagent-driven-development/SKILL.md#L181)|REMOVE|workflow|Mỗi task → implementer và reviewer riêng → review tổng|Tốn phiên và yêu cầu scripts dùng chung. Không tạo executor thứ hai.|
|[S writing-skills](../upstream/superpowers/skills/writing-skills/SKILL.md#L184)|ADAPT|evals|Skill → thử tình huống có áp lực và xem hành vi|Dùng cho bảo trì, không chuyển quy trình viết skill vào dự án tiêu thụ.|
|[S diagnosing-superpowers](../upstream/superpowers/skills/diagnosing-superpowers/SKILL.md#L19)|REMOVE|evals|Phiên lỗi → phân tích dấu vết và kiểm lặp|Phụ thuộc log plugin. Chỉ giữ phương pháp đo độc lập.|
|A spec-driven-development §Specify và code-review-and-quality §Correctness|ADD|design-analysis và review|FR → UC → scenario → thiết kế → code → test|Hai nguồn không có mẫu đối soát đầy đủ cho lớp, sequence, DB và các mâu thuẫn liên module.|
|A context-engineering §Restartable Session Boundaries|ADD|context|Tệp đầu vào → hash nội dung → kiểm lại phần đổi|Commit không thể hiện bản sửa chưa commit.|
|A using-agent-skills §Skill Discovery, S using-superpowers §Platform Adaptation|ADD|tools|Profile → ZIP → thư mục chuẩn có biên nhận|Cần triển khai được khi không có plugin, không để agent tự hiểu profile.|
|A incremental-implementation §Slicing Strategies|ADD|data-engineering|Mô hình → kiểm grain, khóa và kết quả chạy lại|Hai danh mục không có quy trình SQL/dbt độc lập.|

## Chi phí và phạm vi tái sử dụng

Các nguyên tắc tra cứu, giả thuyết, bằng chứng, phân rã và nghiệm thu dùng được trên nhiều stack. Ví dụ JS, công cụ trình duyệt, worktree và script shell cần thay bằng công cụ của dự án. Chi phí đọc tệp lớn xem ở danh mục. Chi phí lặp lớn nhất về mặt thiết kế đến từ việc gọi thêm người thực hiện, review và nạp lại tài liệu cho mỗi task. Đây là rủi ro cần đo, chưa có số liệu token. Chỉ dùng một biểu mẫu đối soát và checklist theo lĩnh vực. Kiến trúc được kiểm tại review dựa vào quy định dự án, không buộc một pattern.

## Bổ sung 0.5.0

Các dòng sau là hướng dẫn biên soạn có nguồn gốc. Đối chiếu [registry](../routing/registry.json) để xem commit và điều kiện. Quy tắc chung áp dụng cả khi người dùng gọi một skill trực tiếp.

| Điểm vào | Nhánh | File gốc |
|---|---|---|
| dev-design-analysis | challenge (support) | [agent-skills · doubt-driven-development](../upstream/agent-skills/skills/doubt-driven-development/SKILL.md) |
| dev-qa-triage | verdict (default) | [mattpocock-skills · triage](../upstream/mattpocock-skills/skills/engineering/triage/SKILL.md) |
| dev-qa-triage | pushback (support) | [superpowers · receiving-code-review](../upstream/superpowers/skills/receiving-code-review/SKILL.md) |
| dev-clarify | goal (primary) | [agent-skills · interview-me](../upstream/agent-skills/skills/interview-me/SKILL.md) |
| dev-clarify | round (default) | [mattpocock-skills · grilling](../upstream/mattpocock-skills/skills/productivity/grilling/SKILL.md) |
| dev-solution | api (primary) | [agent-skills · api-and-interface-design](../upstream/agent-skills/skills/api-and-interface-design/SKILL.md) |
| dev-solution | migration (primary) | [agent-skills · deprecation-and-migration](../upstream/agent-skills/skills/deprecation-and-migration/SKILL.md) |
| dev-solution | boundary (default) | [wshobson-agents · architecture-patterns](../upstream/wshobson-agents/plugins/backend-development/skills/architecture-patterns/SKILL.md) |
| dev-solution | map (support) | [github-awesome-copilot · architecture-blueprint-generator](../upstream/github-awesome-copilot/skills/architecture-blueprint-generator/SKILL.md) |
| dev-solution | improve (support) | [mattpocock-skills · improve-codebase-architecture](../upstream/mattpocock-skills/skills/engineering/improve-codebase-architecture/SKILL.md) |
| dev-code-standards | layout (primary) | [github-awesome-copilot · folder-structure-blueprint-generator](../upstream/github-awesome-copilot/skills/folder-structure-blueprint-generator/SKILL.md) |
| dev-code-standards | standard (default) | [agent-skills · constraint-driven-development](../upstream/agent-skills/skills/constraint-driven-development/SKILL.md) |
| dev-security | model (primary) | [github-awesome-copilot · threat-model-analyst](../upstream/github-awesome-copilot/skills/threat-model-analyst/SKILL.md) |
| dev-security | deploy (primary) | [agent-skills · ci-cd-and-automation](../upstream/agent-skills/skills/ci-cd-and-automation/SKILL.md) |
| dev-security | baseline (default) | [agent-skills · security-and-hardening](../upstream/agent-skills/skills/security-and-hardening/SKILL.md) |
| dev-ui-ux | visual (primary) | [github-awesome-copilot · web-design-reviewer](../upstream/github-awesome-copilot/skills/web-design-reviewer/SKILL.md) |
| dev-ui-ux | system (primary) | [wshobson-agents · design-system-patterns](../upstream/wshobson-agents/plugins/ui-design/skills/design-system-patterns/SKILL.md) |
| dev-ui-ux | screen (default) | [agent-skills · frontend-ui-engineering](../upstream/agent-skills/skills/frontend-ui-engineering/SKILL.md) |
| dev-ui-ux | access (support) | [agent-skills · accessibility-engineering](../upstream/agent-skills/skills/accessibility-engineering/SKILL.md) |
| dev-ui-ux | browser (support) | [agent-skills · browser-testing-with-devtools](../upstream/agent-skills/skills/browser-testing-with-devtools/SKILL.md) |
| dev-ui-ux | style (support) | [nextlevelbuilder-ui-ux-pro-max-skill · ui-ux-pro-max](../upstream/nextlevelbuilder-ui-ux-pro-max-skill/.claude/skills/ui-ux-pro-max/SKILL.md) |
| dev-release | pipeline (primary) | [wshobson-agents · deployment-pipeline-design](../upstream/wshobson-agents/plugins/cicd-automation/skills/deployment-pipeline-design/SKILL.md) |
| dev-release | rollout (default) | [agent-skills · shipping-and-launch](../upstream/agent-skills/skills/shipping-and-launch/SKILL.md) |
| dev-operations | incident (primary) | [wshobson-agents · incident-runbook-templates](../upstream/wshobson-agents/plugins/incident-response/skills/incident-runbook-templates/SKILL.md) |
| dev-operations | postmortem (primary) | [wshobson-agents · postmortem-writing](../upstream/wshobson-agents/plugins/incident-response/skills/postmortem-writing/SKILL.md) |
| dev-operations | resources (primary) | [agent-skills · performance-optimization](../upstream/agent-skills/skills/performance-optimization/SKILL.md) |
| dev-operations | monitor (default) | [agent-skills · observability-and-instrumentation](../upstream/agent-skills/skills/observability-and-instrumentation/SKILL.md) |
| dev-operations | slo (support) | [wshobson-agents · slo-implementation](../upstream/wshobson-agents/plugins/observability-monitoring/skills/slo-implementation/SKILL.md) |
| dev-operations | cost (support) | [wshobson-agents · cost-optimization](../upstream/wshobson-agents/plugins/cloud-infrastructure/skills/cost-optimization/SKILL.md) |
| dev-handover | session (primary) | [mattpocock-skills · handoff](../upstream/mattpocock-skills/skills/productivity/handoff/SKILL.md) |
| dev-handover | delivery (default) | [agent-skills · documentation-and-adrs](../upstream/agent-skills/skills/documentation-and-adrs/SKILL.md) |
