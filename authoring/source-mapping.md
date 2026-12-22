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

## Bổ sung từ 0.5.0

Từ 0.15.0, dbt-transformation-patterns cung cấp ví dụ về fact và dimension. Phần Data Vault do dự án bổ sung theo yêu cầu. Đối chiếu định nghĩa [grain của Kimball](https://www.kimballgroup.com/data-warehouse-business-intelligence-resources/kimball-techniques/dimensional-modeling-techniques/grain/) và vai trò [hub, link và satellite trong AutomateDV](https://automate-dv.readthedocs.io/en/v0.9.2/worked_example/we_loading/). Hai tài liệu này phục vụ biên soạn, không phải dependency khi chạy. Hướng dẫn ORM và transaction rút nguyên tắc chung từ tài liệu JPA. Chỉ áp dụng API và cấu hình theo stack đã xác nhận.

Dòng có số dòng L chỉ đoạn trích giữ nguyên từ nguồn. Các dòng còn lại chỉ hướng dẫn biên soạn dựa trên nguồn tương ứng. Đối chiếu [registry](../routing/registry.json) để xem commit và điều kiện. Quy tắc chung áp dụng cả khi người dùng gọi một skill trực tiếp.

| Điểm vào | Nhánh | File gốc |
|---|---|---|
| dev-context | resume (primary) | [agent-skills · context-engineering](../upstream/agent-skills/skills/context-engineering/SKILL.md) |
| dev-context | memory (primary) | [agent-skills · context-engineering](../upstream/agent-skills/skills/context-engineering/SKILL.md) |
| dev-context | checkpoint (primary) | [mattpocock-skills · handoff](../upstream/mattpocock-skills/skills/productivity/handoff/SKILL.md) |
| dev-context | lessons (support) | [agent-skills · debugging-and-error-recovery](../upstream/agent-skills/skills/debugging-and-error-recovery/SKILL.md) |
| dev-context | record (support) | [agent-skills · context-engineering](../upstream/agent-skills/skills/context-engineering/SKILL.md) |
| dev-design-analysis | challenge (support) | [agent-skills · doubt-driven-development](../upstream/agent-skills/skills/doubt-driven-development/SKILL.md) |
| dev-qa-triage | verdict (default) | [mattpocock-skills · triage](../upstream/mattpocock-skills/skills/engineering/triage/SKILL.md) |
| dev-qa-triage | report (support) | [github-awesome-copilot · bug-reproduction-brief](../upstream/github-awesome-copilot/skills/bug-reproduction-brief/SKILL.md) |
| dev-qa-triage | reproduce (support) | [mattpocock-skills · diagnosing-bugs](../upstream/mattpocock-skills/skills/engineering/diagnosing-bugs/SKILL.md) |
| dev-qa-triage | impact (support) | [wshobson-agents · incident-runbook-templates](../upstream/wshobson-agents/plugins/incident-response/skills/incident-runbook-templates/SKILL.md) |
| dev-qa-triage | pushback (support) | [superpowers · receiving-code-review](../upstream/superpowers/skills/receiving-code-review/SKILL.md) |
| dev-clarify | goal (primary) | [agent-skills · interview-me](../upstream/agent-skills/skills/interview-me/SKILL.md) |
| dev-clarify | round (default) | [mattpocock-skills · grilling](../upstream/mattpocock-skills/skills/productivity/grilling/SKILL.md) |
| dev-solution | impact (primary) | [github-awesome-copilot · sql-object-impact-analysis](../upstream/github-awesome-copilot/skills/sql-object-impact-analysis/SKILL.md) |
| dev-solution | improve (primary) | [mattpocock-skills · improve-codebase-architecture](../upstream/mattpocock-skills/skills/engineering/improve-codebase-architecture/SKILL.md) |
| dev-solution | migration (primary) | [agent-skills · deprecation-and-migration](../upstream/agent-skills/skills/deprecation-and-migration/SKILL.md) |
| dev-solution | transaction (primary) | [github-awesome-copilot · java-hibernate-jpa · locking-transactions-caching.md](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/references/locking-transactions-caching.md) |
| dev-solution | database (primary) | [github-awesome-copilot · sql-code-review](../upstream/github-awesome-copilot/skills/sql-code-review/SKILL.md) |
| dev-solution | api (primary) | [agent-skills · api-and-interface-design](../upstream/agent-skills/skills/api-and-interface-design/SKILL.md) |
| dev-solution | module (primary) | [mattpocock-skills · codebase-design](../upstream/mattpocock-skills/skills/engineering/codebase-design/SKILL.md) |
| dev-solution | quality (primary) | [wshobson-agents · slo-implementation](../upstream/wshobson-agents/plugins/observability-monitoring/skills/slo-implementation/SKILL.md) |
| dev-solution | boundary (default) | [wshobson-agents · architecture-patterns](../upstream/wshobson-agents/plugins/backend-development/skills/architecture-patterns/SKILL.md) |
| dev-solution | map (support) | [github-awesome-copilot · architecture-blueprint-generator](../upstream/github-awesome-copilot/skills/architecture-blueprint-generator/SKILL.md) |
| dev-solution | web (support) | [wshobson-agents · api-design-principles](../upstream/wshobson-agents/plugins/backend-development/skills/api-design-principles/SKILL.md) |
| dev-code-standards | audit (primary) | [agent-skills · code-review-and-quality](../upstream/agent-skills/skills/code-review-and-quality/SKILL.md) |
| dev-code-standards | refresh (primary) | [github-awesome-copilot · generate-custom-instructions-from-codebase](../upstream/github-awesome-copilot/skills/generate-custom-instructions-from-codebase/SKILL.md) |
| dev-code-standards | layout (primary) | [github-awesome-copilot · folder-structure-blueprint-generator](../upstream/github-awesome-copilot/skills/folder-structure-blueprint-generator/SKILL.md) |
| dev-code-standards | standard (default) | [github-awesome-copilot · copilot-instructions-blueprint-generator](../upstream/github-awesome-copilot/skills/copilot-instructions-blueprint-generator/SKILL.md) |
| dev-code-standards | record (support) | [agent-skills · constraint-driven-development](../upstream/agent-skills/skills/constraint-driven-development/SKILL.md) |
| dev-implementation | refactor (primary) | [agent-skills · code-simplification L32-42,113-117,169,175-183](../upstream/agent-skills/skills/code-simplification/SKILL.md) |
| dev-implementation | execute (primary) | [superpowers · executing-plans](../upstream/superpowers/skills/executing-plans/SKILL.md) |
| dev-implementation | increment (default) | [agent-skills · incremental-implementation L115-124,143-145,211](../upstream/agent-skills/skills/incremental-implementation/SKILL.md) |
| dev-implementation | api (support) | [agent-skills · source-driven-development L65-74,93-95](../upstream/agent-skills/skills/source-driven-development/SKILL.md) |
| dev-implementation | mapping (support) | [agent-skills · spec-driven-development](../upstream/agent-skills/skills/spec-driven-development/SKILL.md) |
| dev-implementation | service (support) | [wshobson-agents · architecture-patterns](../upstream/wshobson-agents/plugins/backend-development/skills/architecture-patterns/SKILL.md) |
| dev-implementation | contract (support) | [wshobson-agents · api-design-principles](../upstream/wshobson-agents/plugins/backend-development/skills/api-design-principles/SKILL.md) |
| dev-implementation | queries (support) | [wshobson-agents · sql-optimization-patterns](../upstream/wshobson-agents/plugins/developer-essentials/skills/sql-optimization-patterns/SKILL.md) |
| dev-implementation | migration (support) | [wshobson-agents · database-migration](../upstream/wshobson-agents/plugins/framework-migration/skills/database-migration/SKILL.md) |
| dev-implementation | transaction (support) | [github-awesome-copilot · java-hibernate-jpa · locking-transactions-caching.md](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/references/locking-transactions-caching.md) |
| dev-implementation | replay (support) | [agent-skills · api-and-interface-design](../upstream/agent-skills/skills/api-and-interface-design/SKILL.md) |
| dev-implementation | failure (support) | [wshobson-agents · python-error-handling](../upstream/wshobson-agents/plugins/python-development/skills/python-error-handling/SKILL.md) |
| dev-implementation | python (support) | [wshobson-agents · python-design-patterns](../upstream/wshobson-agents/plugins/python-development/skills/python-design-patterns/SKILL.md) |
| dev-implementation | minimal (support) | [github-awesome-copilot · aspnet-minimal-api-openapi](../upstream/github-awesome-copilot/skills/aspnet-minimal-api-openapi/SKILL.md) |
| dev-implementation | ef (support) | [github-awesome-copilot · ef-core](../upstream/github-awesome-copilot/skills/ef-core/SKILL.md) |
| dev-implementation | spring (support) | [github-awesome-copilot · java-springboot](../upstream/github-awesome-copilot/skills/java-springboot/SKILL.md) |
| dev-implementation | jpa (support) | [github-awesome-copilot · java-hibernate-jpa](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/SKILL.md) |
| dev-testing | run (primary) | [superpowers · verification-before-completion](../upstream/superpowers/skills/verification-before-completion/SKILL.md) |
| dev-testing | audit (primary) | [github-awesome-copilot · test-gap-audit](../upstream/github-awesome-copilot/skills/test-gap-audit/SKILL.md) |
| dev-testing | strategy (primary) | [agent-skills · test-driven-development L175-186,234-248,303-312](../upstream/agent-skills/skills/test-driven-development/SKILL.md) |
| dev-testing | cycle (default) | [superpowers · test-driven-development L71-73,113,121-124,130-132,168,176-181,195-202](../upstream/superpowers/skills/test-driven-development/SKILL.md) |
| dev-testing | runner (support) | [agent-skills · test-driven-development L28-32](../upstream/agent-skills/skills/test-driven-development/SKILL.md) |
| dev-testing | quality (support) | [superpowers · test-driven-development · writing-good-tests.md L157-169,171-184](../upstream/superpowers/skills/test-driven-development/writing-good-tests.md) |
| dev-testing | patterns (support) | [agent-skills · test-driven-development · testing-patterns.md L16-31](../upstream/agent-skills/skills/test-driven-development/references/shared/testing-patterns.md) |
| dev-testing | requirements (support) | [agent-skills · spec-driven-development](../upstream/agent-skills/skills/spec-driven-development/SKILL.md) |
| dev-testing | partitions (support) | [github-awesome-copilot · breakdown-test](../upstream/github-awesome-copilot/skills/breakdown-test/SKILL.md) |
| dev-testing | decisions (support) | [github-awesome-copilot · breakdown-test](../upstream/github-awesome-copilot/skills/breakdown-test/SKILL.md) |
| dev-testing | states (support) | [github-awesome-copilot · breakdown-test](../upstream/github-awesome-copilot/skills/breakdown-test/SKILL.md) |
| dev-testing | unit (support) | [mattpocock-skills · tdd](../upstream/mattpocock-skills/skills/engineering/tdd/SKILL.md) |
| dev-testing | integration (support) | [agent-skills · test-driven-development](../upstream/agent-skills/skills/test-driven-development/SKILL.md) |
| dev-testing | contract (support) | [agent-skills · api-and-interface-design](../upstream/agent-skills/skills/api-and-interface-design/SKILL.md) |
| dev-testing | transaction (support) | [github-awesome-copilot · java-hibernate-jpa · locking-transactions-caching.md](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/references/locking-transactions-caching.md) |
| dev-testing | data (support) | [wshobson-agents · data-quality-frameworks](../upstream/wshobson-agents/plugins/data-engineering/skills/data-quality-frameworks/SKILL.md) |
| dev-testing | regression (support) | [superpowers · test-driven-development](../upstream/superpowers/skills/test-driven-development/SKILL.md) |
| dev-testing | python (support) | [wshobson-agents · python-testing-patterns](../upstream/wshobson-agents/plugins/python-development/skills/python-testing-patterns/SKILL.md) |
| dev-testing | spring (support) | [github-awesome-copilot · spring-boot-testing](../upstream/github-awesome-copilot/skills/spring-boot-testing/SKILL.md) |
| dev-testing | containers (support) | [github-awesome-copilot · java-testcontainers](../upstream/github-awesome-copilot/skills/java-testcontainers/SKILL.md) |
| dev-debugging | intermittent (primary) | [agent-skills · debugging-and-error-recovery](../upstream/agent-skills/skills/debugging-and-error-recovery/SKILL.md) |
| dev-debugging | localize (primary) | [agent-skills · debugging-and-error-recovery L91-101,190-196,198-199](../upstream/agent-skills/skills/debugging-and-error-recovery/SKILL.md) |
| dev-debugging | investigate (default) | [superpowers · systematic-debugging L48-68,120-141,143-160,168-170,180-183,186-188](../upstream/superpowers/skills/systematic-debugging/SKILL.md) |
| dev-debugging | tracing (support) | [superpowers · systematic-debugging · root-cause-tracing.md](../upstream/superpowers/skills/systematic-debugging/root-cause-tracing.md) |
| dev-debugging | waiting (support) | [superpowers · systematic-debugging · condition-based-waiting.md L34-46,89-93](../upstream/superpowers/skills/systematic-debugging/condition-based-waiting.md) |
| dev-debugging | defense (support) | [superpowers · systematic-debugging · defense-in-depth.md L14-18](../upstream/superpowers/skills/systematic-debugging/defense-in-depth.md) |
| dev-debugging | feedback (support) | [mattpocock-skills · diagnosing-bugs](../upstream/mattpocock-skills/skills/engineering/diagnosing-bugs/SKILL.md) |
| dev-debugging | debug-api (support) | [agent-skills · api-and-interface-design](../upstream/agent-skills/skills/api-and-interface-design/SKILL.md) |
| dev-debugging | debug-database (support) | [wshobson-agents · sql-optimization-patterns](../upstream/wshobson-agents/plugins/developer-essentials/skills/sql-optimization-patterns/SKILL.md) |
| dev-debugging | debug-concurrency (support) | [github-awesome-copilot · java-hibernate-jpa · locking-transactions-caching.md](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/references/locking-transactions-caching.md) |
| dev-debugging | debug-performance (support) | [wshobson-agents · sql-optimization-patterns](../upstream/wshobson-agents/plugins/developer-essentials/skills/sql-optimization-patterns/SKILL.md) |
| dev-debugging | debug-integration (support) | [superpowers · systematic-debugging](../upstream/superpowers/skills/systematic-debugging/SKILL.md) |
| dev-debugging | debug-regression (support) | [mattpocock-skills · diagnosing-bugs](../upstream/mattpocock-skills/skills/engineering/diagnosing-bugs/SKILL.md) |
| dev-debugging | java-debugging (support) | [github-awesome-copilot · java-debugging](../upstream/github-awesome-copilot/skills/java-debugging/SKILL.md) |
| dev-debugging | java-diagnostics (support) | [github-awesome-copilot · java-diagnostics](../upstream/github-awesome-copilot/skills/java-diagnostics/SKILL.md) |
| dev-debugging | java-hibernate-jpa (support) | [github-awesome-copilot · java-hibernate-jpa](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/SKILL.md) |
| dev-review | feedback (primary) | [superpowers · receiving-code-review L68-84,113-129](../upstream/superpowers/skills/receiving-code-review/SKILL.md) |
| dev-review | acceptance (primary) | [superpowers · verification-before-completion L27-33,38-48](../upstream/superpowers/skills/verification-before-completion/SKILL.md) |
| dev-review | diff (default) | [mattpocock-skills · code-review](../upstream/mattpocock-skills/skills/engineering/code-review/SKILL.md) |
| dev-review | business (support) | [mattpocock-skills · code-review](../upstream/mattpocock-skills/skills/engineering/code-review/SKILL.md) |
| dev-review | architecture (support) | [agent-skills · code-review-and-quality](../upstream/agent-skills/skills/code-review-and-quality/SKILL.md) |
| dev-review | code (support) | [agent-skills · code-review-and-quality](../upstream/agent-skills/skills/code-review-and-quality/SKILL.md) |
| dev-review | database (support) | [github-awesome-copilot · sql-code-review](../upstream/github-awesome-copilot/skills/sql-code-review/SKILL.md) |
| dev-review | tests (support) | [github-awesome-copilot · test-gap-audit](../upstream/github-awesome-copilot/skills/test-gap-audit/SKILL.md) |
| dev-review | security (support) | [agent-skills · security-and-hardening](../upstream/agent-skills/skills/security-and-hardening/SKILL.md) |
| dev-review | performance (support) | [agent-skills · performance-optimization](../upstream/agent-skills/skills/performance-optimization/SKILL.md) |
| dev-review | independent (support) | [superpowers · requesting-code-review](../upstream/superpowers/skills/requesting-code-review/SKILL.md) |
| dev-database | migration (primary) | [wshobson-agents · database-migration](../upstream/wshobson-agents/plugins/framework-migration/skills/database-migration/SKILL.md) |
| dev-database | reconcile (primary) | [github-awesome-copilot · sql-server-table-reconciliation](../upstream/github-awesome-copilot/skills/sql-server-table-reconciliation/SKILL.md) |
| dev-database | quality (primary) | [wshobson-agents · data-quality-frameworks](../upstream/wshobson-agents/plugins/data-engineering/skills/data-quality-frameworks/SKILL.md) |
| dev-database | transform (primary) | [wshobson-agents · dbt-transformation-patterns](../upstream/wshobson-agents/plugins/data-engineering/skills/dbt-transformation-patterns/SKILL.md) |
| dev-database | model (primary) | [wshobson-agents · dbt-transformation-patterns · details.md](../upstream/wshobson-agents/plugins/data-engineering/skills/dbt-transformation-patterns/references/details.md) |
| dev-database | design (primary) | [wshobson-agents · postgresql-table-design](../upstream/wshobson-agents/plugins/database-design/skills/postgresql-table-design/SKILL.md) |
| dev-database | transaction (primary) | [github-awesome-copilot · java-hibernate-jpa · locking-transactions-caching.md](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/references/locking-transactions-caching.md) |
| dev-database | orm (primary) | [github-awesome-copilot · java-hibernate-jpa · queries-pagination-batching.md](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/references/queries-pagination-batching.md) |
| dev-database | optimize (primary) | [wshobson-agents · sql-optimization-patterns](../upstream/wshobson-agents/plugins/developer-essentials/skills/sql-optimization-patterns/SKILL.md) |
| dev-database | sql (default) | [github-awesome-copilot · sql-code-review](../upstream/github-awesome-copilot/skills/sql-code-review/SKILL.md) |
| dev-database | impact (support) | [github-awesome-copilot · sql-object-impact-analysis](../upstream/github-awesome-copilot/skills/sql-object-impact-analysis/SKILL.md) |
| dev-database | postgres-review (support) | [github-awesome-copilot · postgresql-code-review](../upstream/github-awesome-copilot/skills/postgresql-code-review/SKILL.md) |
| dev-database | postgres-plan (support) | [github-awesome-copilot · postgresql-optimization](../upstream/github-awesome-copilot/skills/postgresql-optimization/SKILL.md) |
| dev-database | jpa (support) | [github-awesome-copilot · java-hibernate-jpa](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/SKILL.md) |
| dev-security | baseline (default) | [agent-skills · security-and-hardening](../upstream/agent-skills/skills/security-and-hardening/SKILL.md) |
| dev-security | model (support) | [github-awesome-copilot · threat-model-analyst](../upstream/github-awesome-copilot/skills/threat-model-analyst/SKILL.md) |
| dev-security | identity (support) | [wshobson-agents · auth-implementation-patterns](../upstream/wshobson-agents/plugins/developer-essentials/skills/auth-implementation-patterns/SKILL.md) |
| dev-security | ownership (support) | [agent-skills · security-and-hardening](../upstream/agent-skills/skills/security-and-hardening/SKILL.md) |
| dev-security | validation (support) | [agent-skills · api-and-interface-design](../upstream/agent-skills/skills/api-and-interface-design/SKILL.md) |
| dev-security | sql (support) | [github-awesome-copilot · sql-code-review](../upstream/github-awesome-copilot/skills/sql-code-review/SKILL.md) |
| dev-security | api (support) | [agent-skills · security-and-hardening](../upstream/agent-skills/skills/security-and-hardening/SKILL.md) |
| dev-security | session (support) | [wshobson-agents · auth-implementation-patterns](../upstream/wshobson-agents/plugins/developer-essentials/skills/auth-implementation-patterns/SKILL.md) |
| dev-security | secrets (support) | [wshobson-agents · secrets-management](../upstream/wshobson-agents/plugins/cicd-automation/skills/secrets-management/SKILL.md) |
| dev-security | data (support) | [agent-skills · security-and-hardening](../upstream/agent-skills/skills/security-and-hardening/SKILL.md) |
| dev-security | db-permissions (support) | [github-awesome-copilot · sql-code-review](../upstream/github-awesome-copilot/skills/sql-code-review/SKILL.md) |
| dev-security | testing (support) | [wshobson-agents · security-requirement-extraction](../upstream/wshobson-agents/plugins/security-scanning/skills/security-requirement-extraction/SKILL.md) |
| dev-security | dependencies (support) | [wshobson-agents · dependency-upgrade](../upstream/wshobson-agents/plugins/framework-migration/skills/dependency-upgrade/SKILL.md) |
| dev-ui-ux | visual (primary) | [github-awesome-copilot · web-design-reviewer](../upstream/github-awesome-copilot/skills/web-design-reviewer/SKILL.md) |
| dev-ui-ux | system (primary) | [wshobson-agents · design-system-patterns](../upstream/wshobson-agents/plugins/ui-design/skills/design-system-patterns/SKILL.md) |
| dev-ui-ux | screen (default) | [agent-skills · frontend-ui-engineering](../upstream/agent-skills/skills/frontend-ui-engineering/SKILL.md) |
| dev-ui-ux | access (support) | [agent-skills · accessibility-engineering](../upstream/agent-skills/skills/accessibility-engineering/SKILL.md) |
| dev-ui-ux | browser (support) | [agent-skills · browser-testing-with-devtools](../upstream/agent-skills/skills/browser-testing-with-devtools/SKILL.md) |
| dev-ui-ux | style (support) | [nextlevelbuilder-ui-ux-pro-max-skill · ui-ux-pro-max](../upstream/nextlevelbuilder-ui-ux-pro-max-skill/.claude/skills/ui-ux-pro-max/SKILL.md) |
| dev-release | pipeline (primary) | [wshobson-agents · deployment-pipeline-design](../upstream/wshobson-agents/plugins/cicd-automation/skills/deployment-pipeline-design/SKILL.md) |
| dev-release | rollout (default) | [agent-skills · shipping-and-launch](../upstream/agent-skills/skills/shipping-and-launch/SKILL.md) |
| dev-release | deploy (support) | [agent-skills · ci-cd-and-automation](../upstream/agent-skills/skills/ci-cd-and-automation/SKILL.md) |
| dev-operations | incident (primary) | [wshobson-agents · incident-runbook-templates](../upstream/wshobson-agents/plugins/incident-response/skills/incident-runbook-templates/SKILL.md) |
| dev-operations | postmortem (primary) | [wshobson-agents · postmortem-writing](../upstream/wshobson-agents/plugins/incident-response/skills/postmortem-writing/SKILL.md) |
| dev-operations | resources (primary) | [agent-skills · performance-optimization](../upstream/agent-skills/skills/performance-optimization/SKILL.md) |
| dev-operations | monitor (default) | [agent-skills · observability-and-instrumentation](../upstream/agent-skills/skills/observability-and-instrumentation/SKILL.md) |
| dev-operations | slo (support) | [wshobson-agents · slo-implementation](../upstream/wshobson-agents/plugins/observability-monitoring/skills/slo-implementation/SKILL.md) |
| dev-operations | cost (support) | [wshobson-agents · cost-optimization](../upstream/wshobson-agents/plugins/cloud-infrastructure/skills/cost-optimization/SKILL.md) |
| dev-handover | session (primary) | [mattpocock-skills · handoff](../upstream/mattpocock-skills/skills/productivity/handoff/SKILL.md) |
| dev-handover | delivery (default) | [agent-skills · documentation-and-adrs](../upstream/agent-skills/skills/documentation-and-adrs/SKILL.md) |
| dev-solution | ingestion (primary) | [wshobson-agents · airflow-dag-patterns](../upstream/wshobson-agents/plugins/data-engineering/skills/airflow-dag-patterns/references/details.md) |
| dev-implementation | events (support) | [wshobson-agents · architecture-patterns](../upstream/wshobson-agents/plugins/backend-development/skills/architecture-patterns/references/advanced-patterns.md) |
| dev-testing | journey (support) | [wshobson-agents · e2e-testing-patterns](../upstream/wshobson-agents/plugins/developer-essentials/skills/e2e-testing-patterns/SKILL.md) |
| dev-database | dataset (primary) | [wshobson-agents · data-quality-frameworks](../upstream/wshobson-agents/plugins/data-engineering/skills/data-quality-frameworks/references/details.md) |
| dev-database | dbt (support) | [wshobson-agents · dbt-transformation-patterns](../upstream/wshobson-agents/plugins/data-engineering/skills/dbt-transformation-patterns/references/details.md) |
| dev-operations | tracing (support) | [wshobson-agents · distributed-tracing](../upstream/wshobson-agents/plugins/observability-monitoring/skills/distributed-tracing/SKILL.md) |

## Kiểm tra ngữ nghĩa theo vai trò 0.19.0

Chạy `python tools/bindings.py --matrix` từ gốc repo để in đủ 151 dòng có liên kết tương đối theo authoring, kể cả 8 nhánh nằm ngoài bảng lịch sử. Giữ nguyên [ảnh chụp 0.18.0](review-0.18.0-mapping.md) và [nhận xét ban đầu](review-0.18.0-roles.md). Nhánh có một nguồn chính. Phần bổ sung ở đây là quyết định của dự án. Data Vault trong model vẫn là phần bổ sung riêng. Hash nguồn không chứng minh tương đương hành vi.

Mã dưới đây dùng tiền tố R19 trong [đề bài](../evals/test-cases/scenarios.md) và [đáp án](../evals/expected-results/rubric.md). Mỗi ca có tình huống chấp nhận và điều kiện phải chặn. Bảng ghi phạm vi đã đối chiếu cho lần thay đổi này, chưa đánh giá toàn bộ 132 bản viết lại.

| Chủ sở hữu và nhánh | Giữ | Bỏ hoặc giới hạn | Bổ sung của dự án | Ca |
|---|---|---|---|---|
| implementation · replay | Khóa theo ý định | Không suy an toàn từ payload | Tenant, kiểm lại quyền và số tác động | 12–14 |
| solution · transaction | Ranh giới nguyên tử và tranh chấp | Không áp API JPA mặc định | Bốn trạng thái DB và broker, so đường chuyển tin | 12 |
| database · transform | Tải gia tăng theo khóa | Bỏ ngưỡng số dòng cứng | Ties chờ xử lý, dấu xóa, đảo thứ tự | 01, 09 |
| database · quality | Chất lượng theo quy tắc | Không dùng ngưỡng mẫu | Tách mẫu số rỗng và mất nguồn | 15, 22 |
| database · reconcile | So theo khóa hai chiều | Bỏ script và driver | Snapshot, multiplicity, sai lệch khi tổng bằng | 04 |
| implementation · increment | Đoạn trích nguyên vẹn về build | Giới hạn cấm lặp ở router | Trạng thái hoặc bằng chứng mới, điều kiện dừng | 11 |
| database · dataset | Phiên bản, owner, trường | Không ép định dạng YAML | Ma trận reader và đổi đơn vị | 08 |
| database · dbt | Merge, thay phân vùng | Không áp chiến lược mặc định | Kiểm phân vùng cũ và mới, bằng chứng thực thi | 09 |
| solution · ingestion | Kiểm cấu trúc và phụ thuộc DAG | Không chạy scheduler hoặc import DAG | Snapshot, phân trang, cursor, tranh chấp chạy bù | 03–05 |
| implementation · events | Ghi ý định cùng giao dịch | Bỏ mã relay và thư viện mẫu | ACK, thứ tự, cô lập tin lỗi | 13 |
| testing · journey | Luồng trình duyệt cách ly | Không ép framework | Đổi tài khoản, rollback và reload | 17 |
| operations · tracing | Liên kết span | Bỏ cấu hình nhà cung cấp | Đoạn thiếu, giới hạn nhãn và dữ liệu | 16 |
| testing · contract | Kiểm reader cũ | Không cập nhật kỳ vọng để đạt | Mất ACK và hiệu ứng | 14 |
| debugging · debug-integration | Truy nguyên từng chặng | Không suy từ chặng sau | Tách commit và ACK | 07, 16 |
| security · data | Giảm dữ liệu lộ | Không cấp quyền | Marker giả, vùng tạm, hàng loại, retention | 10 |
| operations · monitor | Chỉ số và cảnh báo | Không đặt SLA mẫu | Ba mốc giờ, ngày nghỉ và heartbeat | 15 |
| release · pipeline | Giai đoạn và phê duyệt | Chỉ CI/CD | Tách thiết kế DAG | 03–05 |
| context · resume | Xác minh nguồn | Không tái sử dụng mù | Schema đổi dù SQL giữ nguyên | 18 |
| design-analysis · trace | Ma trận nội bộ | Không tự chọn ngày ghi nhận | Grain, tiền tệ và múi giờ | 24 |
| qa-triage · reproduce | Điều kiện tái hiện | Không phán khi lệch mốc | Phạm vi báo cáo | 19 |
| clarify · round | Hỏi đúng điểm chặn | Không hỏi lại FR rõ | Xung đột cùng phiên bản | 02 |
| code-standards · standard | Phạm vi quy tắc | Không áp chéo ngôn ngữ | Service và SQL | 20 |
| ui-ux · screen | Trạng thái người dùng | Không sửa code | Chặn lộ dữ liệu sau đổi tài khoản | 23 |
| handover · delivery | Bằng chứng bàn giao | Không chuyển quyền | Phân vùng và mốc job | 21 |
| workflow · route | Một chủ sở hữu mỗi bước | Không mở mọi chuyên môn | Phân loại pipeline theo đầu ra | 03–05 |
| planning · slices | Lát cắt và tiêu chí | Giữ đoạn trích, không chạy lô | Router yêu cầu điểm tiếp tục | 21 |
| Profile data và frontend | Checklist theo stage | Không nhân bản quyền triển khai | Bốn đích data, scope cache theo tài khoản | 01, 06, 07, 17 |
| solution · ingestion (0.19.1) | Kiểm phụ thuộc và lịch đã xác minh | Bỏ lịch bảy ngày cố định khỏi runtime | Lô liên tục, token có mốc trước, phạm vi giữ và nhập một lần | 03, 25–28 |
| database · transform (0.19.1) | Ưu tiên có phê duyệt, kiểm đối chứng | Không áp snapshot cho lịch sử | Tách số lần ghi và tác động, phân xử rồi replay | 01, 28–29 |
| Profile data (0.19.1) | Chỉ mở theo nhiệm vụ | Không chạy lại từ review hoặc điều tra | Kiểm iterator, mốc liên tục, phạm vi xung đột | 06–07, 27–29 |
| database · dataset (0.19.2) | Hợp đồng từng trường | Không áp kiểu số của SQLite cho mọi nguồn | Miền giá trị và nghĩa dấu xóa lúc nạp và phân xử | 30, 32 |
| database · quality (0.19.2) | Kiểm đủ và hợp lệ | Không tự coi trang rỗng là kết thúc | Kiểm tầng parser và DB, báo lỗi không lộ payload | 30, 33 |
| database · transform (0.19.2) | Tải lại theo khóa | Không tái dùng quyết định khi có giá trị mới | Quyền giao dịch, số lần xuất hiện, phê duyệt lại | 28, 30–31 |
| solution · ingestion (0.19.2) | Giới hạn nguồn và phục hồi | Không dùng cursor để duyệt công bố | Điều kiện kết thúc, tranh chấp chéo nguồn và đối soát cùng mốc | 31, 33 |
| Profile data · testing, review, debugging (0.19.2) | Một chủ sở hữu từng bước | Không thực thi khi chỉ thiết kế hoặc đánh giá | Ca âm trước ghi, điều kiện công bố, lần đổi kiểu sai đầu tiên | 30–32 |
