# Đề xuất nhóm skill phát triển hệ thống full-stack

Ngày đánh giá 19/12/2026 · Nền hiện tại 0.4.0 · Đề xuất để xét duyệt

Đội BA cung cấp tài liệu. QA cung cấp kịch bản và phản hồi. Người phát triển chịu trách nhiệm kiểm chứng yêu cầu với hệ thống, chốt giải pháp, triển khai và bàn giao. Đề xuất giữ tám điểm vào hiện có và bổ sung chín điểm vào theo nhu cầu. Đã triển khai trong 0.5.0 với `--groups all`. Các nhận định về giới hạn của 0.4.0 bên dưới là bối cảnh thiết kế. Xem [bản triển khai](decisions/005-groups.md).

## 1. Bảy nhóm theo công việc

Mỗi dòng có một nguồn khởi đầu cho trường hợp phổ biến. Khi task có nhiều giai đoạn, mỗi giai đoạn chọn một hướng dẫn chính. Cột cuối mô tả giới hạn công việc hoặc điểm bàn giao. Tên nhóm dùng cho tài liệu và chọn gói.

| Nhóm | Điểm vào | Nguồn chính đề xuất | Kết quả cần nhận |
|---|---|---|---|
| 1. Hiểu và phản biện | dev-context · có | [context-engineering](../upstream/agent-skills/skills/context-engineering/SKILL.md) | Luồng đang chạy, cấu hình thực tế, nơi lưu dữ liệu, lệnh kiểm và phạm vi ảnh hưởng |
| 1 | dev-design-analysis · mở rộng | [trace hiện có](../skills/analysis/dev-design-analysis/references/trace.md) | Đối chiếu BA với contract, code, dữ liệu và test. Câu hỏi trả BA kèm tình huống phân biệt |
| 1 | dev-qa-triage · mới | [triage](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/engineering/triage/SKILL.md) | Phân loại báo cáo QA, tái hiện và soạn phản hồi. Đổi sang debugging khi cần điều tra nguyên nhân |
| 1 | dev-clarify · mới | [grilling](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/grilling/SKILL.md) | Hỏi đáp trước plan, danh sách quyết định, giả định, điểm chặn và tiêu chí chấp nhận |
| 2. Kiến trúc và chuẩn code | dev-solution · mới | [architecture-patterns](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/plugins/backend-development/skills/architecture-patterns/SKILL.md) | Chọn giải pháp theo ràng buộc. Đầu ra gồm sơ đồ luồng, biên module, API, dữ liệu, lỗi, chi phí, cách chuyển đổi và lý do chọn |
| 2 | dev-code-standards · mới | [constraint-driven-development](../upstream/agent-skills/skills/constraint-driven-development/SKILL.md) | Chuẩn áp dụng cho từng repo, mẫu chức năng đã duyệt, luật phụ thuộc và lệnh kiểm |
| 3. Lập kế hoạch và triển khai | dev-workflow · có | [router hiện có](../skills/development/dev-workflow/SKILL.md) | Chuyển giao các bước còn thiếu, kết thúc đúng sản phẩm được yêu cầu |
| 3 | dev-planning · mở rộng | [planning-and-task-breakdown](../upstream/agent-skills/skills/planning-and-task-breakdown/SKILL.md) | Kế hoạch dựa trên quyết định, ràng buộc kiến trúc và cách kiểm từng task |
| 3 | dev-implementation · có | [incremental-implementation](../upstream/agent-skills/skills/incremental-implementation/SKILL.md) | Thay đổi nhỏ theo task. Với kế hoạch sẵn có, chọn nhánh [execute](../skills/development/dev-implementation/references/execute.md) |
| 3 | dev-testing · có | [test-driven-development](../upstream/superpowers/skills/test-driven-development/SKILL.md) | Một chu kỳ test cho thay đổi hành vi. Giữ nhánh riêng cho thiết kế test hoặc chỉ chạy test |
| 3 | dev-debugging · có | [systematic-debugging](../upstream/superpowers/skills/systematic-debugging/SKILL.md) | Nguyên nhân có bằng chứng, ca tái hiện và kiểm tra hồi quy |
| 3 | dev-review · mở rộng | [code-review-and-quality](../upstream/agent-skills/skills/code-review-and-quality/SKILL.md) | Đối chiếu diff với quyết định, chuẩn cấu trúc và kết quả kiểm tra |
| 4. Bảo mật | dev-security · mới | [security-and-hardening](../upstream/agent-skills/skills/security-and-hardening/SKILL.md) | Kiểm soát cần có, cách kiểm, bằng chứng, rủi ro còn lại và điều kiện phát hành |
| 5. UI/UX | dev-ui-ux · mới | [frontend-ui-engineering](../upstream/agent-skills/skills/frontend-ui-engineering/SKILL.md) | Luồng thao tác, trạng thái màn hình, đặc tả component và cách kiểm giao diện |
| 6. Phát hành và vận hành | dev-release · mới | [shipping-and-launch](../upstream/agent-skills/skills/shipping-and-launch/SKILL.md) | Phiên bản artifact, ma trận môi trường, cấu hình, migration, smoke test, điều kiện dừng và khôi phục |
| 6 | dev-operations · mới | [observability-and-instrumentation](../upstream/agent-skills/skills/observability-and-instrumentation/SKILL.md) | Sức khỏe dịch vụ, tài nguyên, hướng dẫn xử lý sự cố, cách xác nhận phục hồi |
| 7. Bàn giao | dev-handover · mới | [documentation-and-adrs](../upstream/agent-skills/skills/documentation-and-adrs/SKILL.md) | Hồ sơ bản giao cho đội tiếp nhận dựa trên diff, artifact, môi trường và kết quả thực tế |

## 2. Phản biện áp dụng cho tất cả skill

Đề xuất sinh quy tắc ngắn ngay trong từng SKILL.md bằng hàm render của [bindings.py](../tools/bindings.py). Như vậy khi gọi trực tiếp từng skill, agent vẫn đọc được quy tắc. Nguồn tham khảo là [receiving-code-review](../upstream/superpowers/skills/receiving-code-review/SKILL.md) và [doubt-driven-development](../upstream/agent-skills/skills/doubt-driven-development/SKILL.md). Chỉ lấy cách kiểm chứng và xem xét giả định. Việc mở thêm phiên agent hoặc công bố nhận xét ra bên ngoài cần xét riêng theo yêu cầu.

> Kiểm tra yêu cầu bằng nguồn và hành vi quan sát được. Khi phát hiện mâu thuẫn hoặc rủi ro đáng kể, nêu bằng chứng, tác động, phương án và khuyến nghị. Hỏi người có thẩm quyền nếu quyết định làm đổi nghiệp vụ, quyền hoặc phạm vi. Tiếp tục phần độc lập đã rõ.

- Chấp nhận phản hồi hợp lý dù hành vi hiện tại khác tài liệu. Có thể chính code đang sai. Một quy tắc đã duyệt và một hành vi quan sát được là hai loại bằng chứng khác nhau.
- Với yêu cầu đơn giản đã rõ, xử lý trực tiếp. Với thay đổi lớn, so sánh giữ thiết kế hiện tại với ít nhất một phương án khác theo cùng tiêu chí về đúng nghiệp vụ, độ phức tạp, bảo mật, hiệu năng, vận hành và chi phí chuyển đổi.
- Khi có bất đồng, ghi rõ nguồn, phiên bản, tình huống cụ thể, kết quả kỳ vọng, kết quả quan sát, ảnh hưởng và quyết định cần xin. Phân biệt yêu cầu mới, lỗi triển khai, tài liệu lệch, môi trường chưa đúng và thiếu bằng chứng.
- Ưu tiên quy tắc trong repo và quyết định đã duyệt. Khi có xung đột với yêu cầu hiện tại, nêu rõ phần cần thay đổi và người có quyền chốt. Ghi các kết luận còn mở vào kế hoạch.

### Ví dụ xuyên suốt về hoàn đơn

BA ghi cho phép hoàn đến hết ngày 30. Use Case ghi dưới 30 ngày. QA báo đơn ở ngày 30 phải hoàn được. Code so sánh nhỏ hơn 30.

1. **dev-context** tìm phép tính thời gian, cấu hình múi giờ, trạng thái đơn, điều kiện quyền và test đang có.
2. **dev-design-analysis** tạo ba ca 29, 30, 31 ngày, chỉ ra điểm khác ở ngày 30 và xác định tài liệu đang áp dụng.
3. **dev-qa-triage** kiểm tra build, tài khoản, dữ liệu và mốc thời gian của QA. Tạm phân loại ngày 30 là xung đột đặc tả. Lỗi ở ngày 29 trên đơn hợp lệ có thể được điều tra riêng ngay.
4. **dev-clarify** hỏi người có quyền quyết định về ngày biên. Nếu câu trả lời phụ thuộc cách tính ngày, hỏi tiếp về múi giờ và ngày lịch hay 24 giờ. Đề xuất phương án kèm tác động lên dữ liệu cũ.
5. **dev-planning** gắn quyết định đã chốt với task và test. Nếu quyết định ngày 30 còn mở, chỉ triển khai phần độc lập. Khi đã rõ, dùng cùng ví dụ để kiểm tra UI, API và xử lý nền.

Mẫu trả lời QA trong ca trên

> Đã tái hiện việc từ chối ở ngày 30 trên bản đang kiểm tra. FR cho phép ngày 30, UC loại ngày này. Cần xác nhận quy tắc biên trước khi kết luận lỗi. Đề nghị đính kèm mốc tạo đơn, thời điểm thử và múi giờ. Các ca 29 và 31 ngày sẽ được dùng để đối chiếu.

## 3. Các nhánh cần thiết và nguồn bổ sung

### Hỏi đáp với agent

Dùng [grilling](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/grilling/SKILL.md) làm nguồn cho quyết định phụ thuộc nhau. Ở commit đã đọc, [grill-me](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/grill-me/SKILL.md) chỉ gọi lại grilling. Áp dụng [interview-me](../upstream/agent-skills/skills/interview-me/SKILL.md) khi cần khai thác mục tiêu còn thiếu. Chọn một nguồn theo tình huống.

1. Tự đọc tài liệu và code để giải quyết câu hỏi đã có đáp án. Ghi quyết định nào phụ thuộc quyết định nào.
2. Hỏi tối đa ba câu độc lập trong một lượt. Với mỗi câu, cung cấp lựa chọn, khuyến nghị, lý do và hệ quả. Khi câu trả lời thay đổi hướng thiết kế, hỏi từng bước.
3. Sau mỗi lượt, cập nhật quyết định, loại câu hỏi đã giải quyết hoặc mất hiệu lực. Chỉ chuyển sang plan chi tiết khi có thể mô tả hành vi thành công, lỗi, quyền và cách kiểm cho phần sắp làm.

Giới hạn ba câu là đề xuất để thử nghiệm. Nguồn gốc cho phép hỏi cả nhóm quyết định sẵn sàng trong một lượt. Hạn chế câu hỏi dẫn dắt khiến người dùng dễ đồng ý mặc định.

### Kiến trúc, backend và kế hoạch

- **Khảo sát repo** dùng [architecture-blueprint-generator](https://github.com/github/awesome-copilot/blob/ccf3a00b8ff9e1f885aa0b6d6599d04ec11d226b/skills/architecture-blueprint-generator/SKILL.md) cho quan hệ module hoặc [folder-structure-blueprint-generator](https://github.com/github/awesome-copilot/blob/ccf3a00b8ff9e1f885aa0b6d6599d04ec11d226b/skills/folder-structure-blueprint-generator/SKILL.md) cho tổ chức thư mục. Rút phần liên quan đến module đang thay đổi và một chức năng mẫu. Việc phát hiện một mẫu chỉ chứng minh mẫu đó tồn tại.
- **Thiết kế giải pháp** dùng [architecture-patterns](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/plugins/backend-development/skills/architecture-patterns/SKILL.md) cho ranh giới và chiều phụ thuộc, [api-and-interface-design](../upstream/agent-skills/skills/api-and-interface-design/SKILL.md) cho hợp đồng, [deprecation-and-migration](../upstream/agent-skills/skills/deprecation-and-migration/SKILL.md) khi thay giao diện hoặc dữ liệu đã có người dùng. Ghi lựa chọn quan trọng bằng ADR theo [documentation-and-adrs](../upstream/agent-skills/skills/documentation-and-adrs/SKILL.md).
- **Chuẩn code dự án** ưu tiên quy ước và công cụ đã có. Ghi đường dẫn mẫu, quy tắc đặt tên, tổ chức module, phần được dùng chung, nơi xử lý validation, phân quyền, giao dịch, mapping lỗi, retry, logging và vị trí test. Ghi cả ngoại lệ được duyệt và lệnh kiểm ở CI. Các ngưỡng về độ phủ, độ trễ hoặc tài nguyên cần có số liệu hay quyết định của dự án.
- **Lập kế hoạch chi tiết** lấy cấu trúc task từ [writing-plans](../upstream/superpowers/skills/writing-plans/SKILL.md). Mỗi task có ID yêu cầu, quyết định liên quan, phạm vi file, mẫu tham chiếu, quy tắc phải giữ, thay đổi contract, test và kết quả mong đợi. Ghi rõ giới hạn như cấm thêm dependency hoặc thay schema khi chưa có quyết định.
- **Thực thi** kiểm thay đổi thực tế theo giới hạn trên bằng diff, lint, kiểm tra phụ thuộc, test kiến trúc và test hợp đồng trong CI. Markdown giúp agent chọn cách làm. CI có thể chặn vi phạm đã mã hóa thành quy tắc. Quyết định kiến trúc mới cần được xem xét lại khi vượt giới hạn task.

Ví dụ với dự án mới có nghiệp vụ giao dịch, có thể đưa modular monolith theo module nghiệp vụ vào danh sách phương án. Đặt điểm vào HTTP, xử lý use case, quy tắc nghiệp vụ và truy cập dữ liệu ở các vị trí có trách nhiệm rõ. Với CRUD đơn giản, đánh giá chi phí thêm layer hoặc interface. Với hệ thống sẵn có, lấy module ổn định làm mốc. Chỉ đề xuất tách dịch vụ khi có yêu cầu rõ về triển khai, cô lập hoặc mở rộng độc lập.

### Bảo mật trong suốt vòng đời

- Trước plan, dùng nhánh mô hình hóa rủi ro tham khảo [threat-model-analyst](https://github.com/github/awesome-copilot/blob/ccf3a00b8ff9e1f885aa0b6d6599d04ec11d226b/skills/threat-model-analyst/SKILL.md). Đầu ra là luồng dữ liệu, tài sản, biên tin cậy, yêu cầu kiểm soát và người chịu trách nhiệm. Chỉ chọn phần liên quan đến thay đổi.
- Trong code, chọn [security-and-hardening](../upstream/agent-skills/skills/security-and-hardening/SKILL.md) cho kiểm soát quyền trên từng tài nguyên, tách tenant, kiểm tra đầu vào, bảo vệ dữ liệu, quản lý bí mật, phiên và phụ thuộc. Mỗi yêu cầu quan trọng cần ca kiểm tra dương và âm trên dữ liệu cách ly.
- Trước phát hành, đối chiếu quyền tài khoản dịch vụ, cấu hình theo môi trường, bảo vệ bí mật, nguồn artifact, log và phương án khôi phục. Chọn yêu cầu phù hợp từ [OWASP ASVS](https://asvs.owasp.org/) làm tiêu chí kiểm chứng cho ứng dụng web và API. Ghi phiên bản, mã yêu cầu và bằng chứng.
- Đưa các kiểm tra ngắn bắt buộc vào plan, implementation, review và release theo loại thay đổi. Mở skill chuyên sâu khi thay quyền, dữ liệu nhạy cảm, tích hợp ngoài hoặc cấu hình triển khai. Ghi rõ rủi ro chưa đánh giá được.

### UI/UX cho full-stack

- Chọn [design-system-patterns](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/plugins/ui-design/skills/design-system-patterns/SKILL.md) cho token giao diện, component và theme. Dựa trên thư viện dự án, vai trò người dùng, nhiệm vụ chính và điều kiện thành công. Dùng [frontend-ui-engineering](../upstream/agent-skills/skills/frontend-ui-engineering/SKILL.md) cho luồng màn hình, responsive, lỗi thao tác, loading, empty, 403, retry và phản hồi bất đồng bộ.
- Chọn [accessibility-engineering](../upstream/agent-skills/skills/accessibility-engineering/SKILL.md) cho bàn phím, focus, label và khả năng tiếp cận. Có thể tham khảo [web-design-reviewer](https://github.com/github/awesome-copilot/blob/ccf3a00b8ff9e1f885aa0b6d6599d04ec11d226b/skills/web-design-reviewer/SKILL.md) cho đánh giá trực quan. [browser-testing-with-devtools](../upstream/agent-skills/skills/browser-testing-with-devtools/SKILL.md) cần Chrome DevTools MCP. Ghi rõ nền tảng, kích thước màn hình và loại bằng chứng quan sát được.
- Khi cần khám phá phong cách mới, cân nhắc [ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/blob/0e3b53b6ee21e4c5e7c2b8a0a2daf55238f98eb2/.claude/skills/ui-ux-pro-max/SKILL.md). Nguồn này có quy trình tìm kiếm bằng công cụ riêng nên cần đánh giá dữ liệu và script trước khi đưa vào hệ thống chỉ đóng gói Markdown.

### Phát hành, vận hành và bàn giao

| Công việc | Nhánh nguồn | Yêu cầu đầu ra |
|---|---|---|
| Pipeline | [deployment-pipeline-design](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/plugins/cicd-automation/skills/deployment-pipeline-design/SKILL.md) hoặc [ci-cd-and-automation](../upstream/agent-skills/skills/ci-cd-and-automation/SKILL.md) | Cổng kiểm tra, quyền, artifact bất biến, điều kiện chuyển môi trường |
| Release | [shipping-and-launch](../upstream/agent-skills/skills/shipping-and-launch/SKILL.md) | Bảng dev/test/staging/prod theo môi trường thực có. Ghi build ID, cấu hình khác biệt, migration, smoke test, độ khỏe và đường khôi phục |
| Độ tin cậy | [slo-implementation](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/plugins/observability-monitoring/skills/slo-implementation/SKILL.md) | Chỉ số người dùng, mục tiêu đã thống nhất, cửa sổ đo, cảnh báo có hành động và chủ sở hữu |
| Tài nguyên | [performance-optimization](../upstream/agent-skills/skills/performance-optimization/SKILL.md) hoặc [cost-optimization](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/plugins/cloud-infrastructure/skills/cost-optimization/SKILL.md) khi có dữ liệu chi phí cloud | Đo CPU, RAM, truy vấn, throughput, p95, tỷ lệ lỗi, chi phí theo tải. So sánh trước và sau ở tải tương đương |
| Sự cố | [incident-runbook-templates](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/plugins/incident-response/skills/incident-runbook-templates/SKILL.md) | Ghi tác động, bản phát hành gần nhất, tín hiệu, cách khoanh vùng, chủ sở hữu, giảm ảnh hưởng, cách xác nhận phục hồi |
| Sau sự cố | [postmortem-writing](https://github.com/wshobson/agents/blob/ec7a90c03fcb6a453bf79e14de611b23d04c1c53/plugins/incident-response/skills/postmortem-writing/SKILL.md) | Timeline, nguyên nhân đã xác minh, việc phòng ngừa, người phụ trách và mốc kiểm |
| Bàn giao | [documentation-and-adrs](../upstream/agent-skills/skills/documentation-and-adrs/SKILL.md) | Phạm vi đã giao, quyết định, API/schema, artifact, migration, bằng chứng theo môi trường, vấn đề mở, cách kiểm lại, bước tiếp theo theo người nhận |
| Chuyển phiên agent | [handoff](https://github.com/mattpocock/skills/blob/6634aff3416b6cd9cc6ac825ab68349096ff35eb/skills/productivity/handoff/SKILL.md) | Bối cảnh tối thiểu, file đã sửa, kiểm tra đã chạy, điểm dừng và quyết định còn thiếu |

Ưu tiên quảng bá cùng bản build qua các môi trường khi nền tảng cho phép. Ghi riêng trạng thái đã build, đã triển khai và đã xác minh. Với frontend đóng cấu hình lúc build, ghi hash theo môi trường và kiểm chênh lệch. Việc chuẩn bị kế hoạch triển khai và việc kích hoạt deploy là hai phạm vi quyền riêng. Bản bàn giao cho QA cần dữ liệu và ca kiểm. Bản cho vận hành cần cấu hình, tín hiệu, xử lý lỗi và khôi phục. Bản cho developer cần module, quyết định và giới hạn thiết kế.

## 4. Chọn upstream và tích hợp

Hai nguồn đang dùng có commit trong [lock](upstream.lock.json). Các đường dẫn GitHub trong tài liệu trỏ tới phiên bản đã khảo sát. GitHub API nhận diện giấy phép MIT ở cấp repo cho các ứng viên bên dưới. Trước khi nhập nội dung, kiểm tra lại giấy phép, tài nguyên, tài liệu tham chiếu và ghi công với đúng bản chọn.

| Repo ứng viên | Commit đã khảo sát | Khuyến nghị |
|---|---|---|
| [mattpocock/skills](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb) | `6634aff3416b` | Ưu tiên cho hỏi đáp và phân loại phản hồi. Loại hành động tự ghi issue, PR và lời gọi công cụ riêng. |
| [wshobson/agents](https://github.com/wshobson/agents/tree/ec7a90c03fcb6a453bf79e14de611b23d04c1c53) | `ec7a90c03fcb` | Ưu tiên cho kiến trúc backend, vận hành và design system. Chỉ chọn các file liên quan. |
| [github/awesome-copilot](https://github.com/github/awesome-copilot/tree/ccf3a00b8ff9e1f885aa0b6d6599d04ec11d226b) | `ccf3a00b8ff9` | Bổ sung có chọn lọc cho khảo sát cấu trúc, mô hình hóa rủi ro và review UI. Rà các file tham chiếu ngoài SKILL.md. |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/0e3b53b6ee21e4c5e7c2b8a0a2daf55238f98eb2) | `0e3b53b6ee21` | Để tùy chọn khi phát sinh nhu cầu thiết kế mới. |

Đề xuất nhập hai nguồn ưu tiên trước. Nếu muốn tối thiểu công bảo trì, thử quy trình bằng hai nguồn hiện có và các mẫu riêng của repo, đo số quyết định bị bỏ sót trước khi thêm nguồn. Không tự nạp cả kho nội dung vào mỗi prompt.

### Những giới hạn của công cụ 0.4.0

- [bindings.py](../tools/bindings.py) giới hạn tên repo nguồn và định dạng đường dẫn. Các nguồn mới có cấu trúc như `skills/productivity/…` hoặc `plugins/…/skills/…`. Cần khai báo đường dẫn theo từng nguồn và kiểm cả hàm lập danh mục, đối chiếu hash và giấy phép.
- [validate.py](../tools/validate.py) và [install.py](../tools/install.py) đang dùng tập CORE cố định. Cần giữ khả năng đọc biên nhận cũ, kiểm gói có skill tùy chọn, cập nhật bảng định tuyến và kiểm tra phụ thuộc. [measure.py](../tools/measure.py) cũng cần thêm kịch bản mới.
- Giữ `dev-*` để tương thích với định dạng tên hiện tại. Có thể bổ sung nhóm lựa chọn bên cạnh profile công nghệ trong [catalog](../profiles/catalog.json). Mỗi gói cần đủ phụ thuộc cho những skill được chọn. Tránh tạo vòng lặp giữa skill điều phối và skill chuyên môn.
- Với nguồn có workflow gắn tracker, plugin hoặc script, ưu tiên `custom` kèm `derived_from` và biên soạn lại theo quyền dự án. Trích nguyên văn khi phần được chọn tự đủ nghĩa. Xem lại thay đổi trước khi nâng commit.

## 5. Lộ trình và tiêu chí quyết định

| Đợt | Phạm vi thử | Ca phải đạt |
|---|---|---|
| 1 | Quy tắc phản biện chung, mở rộng design-analysis và planning, thêm clarify, qa-triage, solution, code-standards và security | Phản biện đúng ca ngày 30, nhận diện lỗi thật ở ca 29, không tự áp đặt nghiệp vụ. Task có mẫu code, ràng buộc quyền, giới hạn dependency và lệnh kiểm |
| 2 | ui-ux, release và operations | Form xử lý 403, phản hồi cũ và bàn phím. Bản chạy trên test có bằng chứng riêng. Phát hiện staging thiếu cấu hình, xác định tín hiệu để khoanh vùng và đề xuất phục hồi |
| 3 | handover và tối ưu chi phí đọc | Một thành viên khác kiểm lại được chức năng từ tài liệu. Biết chính xác môi trường đã xác minh, phần còn thiếu và người tiếp nhận |

So sánh bộ 0.4.0 với từng nhóm mới trên cùng fixture. Ghi tỷ lệ chọn đúng, số câu hỏi đã có đáp án, quyết định tự suy diễn, vi phạm ranh giới code, số bước kiểm có bằng chứng, số file đọc và token. Chạy thêm ca âm như chỉ đổi nhãn UI để phát hiện agent mở cả workflow khi không cần. Chưa có số đo hành vi cho các skill mới.
