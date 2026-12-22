# Đánh giá và kế hoạch nâng 18 skill lên mức tương đương upstream

**Mốc đánh giá 0.19.2 · 22/12/2026 · Software Engineer và Data Engineer**

## 1. Quyết định đề xuất

Ưu tiên hoàn thiện 7 skill đang thấp hơn nguồn chính. Giữ nguyên điểm mạnh của 5 skill ngang và 6 skill vượt mốc. Chưa cần tăng số skill. Khoảng thiếu tập trung ở cách áp dụng quy tắc vào một tình huống có dữ liệu, ra quyết định khi thiếu bằng chứng và kiểm chứng quyết định đó.

| Chỉ số | Hiện tại | Điều kiện đích |
|---|---:|---:|
| Số skill bằng hoặc cao hơn nguồn chính | 11/18 | 18/18 |
| Tổng phần thiếu, tính riêng từng skill | 7,5 | 0 |
| Tổng điểm của bộ custom | 154,5/180 | ≥ 162/180 |
| Điểm trung bình custom | 8,58/10 | ≥ 9,00/10 |
| Điểm trung bình của 18 nguồn đối chiếu | 8,64/10 | Giữ cố định khi chấm lại |

Chênh lệch trung bình chỉ 0,06 vì phần vượt ở 6 skill bù 6 điểm cho phần thiếu ở 7 skill. Chỉ cần tăng hai skill mỗi skill 0,5 là trung bình đã bằng upstream, nhưng 5 skill khác vẫn có thể thiếu. Vì vậy **chấm từng skill theo mốc cao hơn giữa điểm gốc và điểm custom hiện tại**. Riêng phát hành, vận hành và UI chiếm 5,5/7,5 điểm thiếu, tương đương 73%.

Các điểm dưới đây kế thừa đánh giá nội dung trước đó. Mức 9,00 là kết quả tính nếu đóng đủ các khoảng thiếu và giữ nguyên phần vượt. Chưa có phép đo cho thấy agent đạt mức này. Theo [kết quả 0.19.2](../evals/results.md), 33 ca R19 đã kiểm được đường dẫn theo đáp án. Số lượt agent tự chọn, gọi trực tiếp và đối chứng trên ứng dụng vẫn bằng 0.

## 2. Mốc cho từng skill

Cột **sau gen** đánh giá điểm vào và các reference có thể lấy được trong gói có cài skill tương ứng. Cột **gốc** dùng một nguồn đại diện theo [registry](../routing/registry.json) và [bản khóa nguồn](upstream.lock.json). Liên kết dẫn về file để kiểm tra. Dùng nhánh mặc định, riêng thiết kế yêu cầu dùng `scope` và bàn giao dùng `session`. Một skill có thể tổng hợp nhiều nguồn. Bảng này không đại diện cho từng nhánh trong toàn bộ 151 nhánh, cũng không đo phần trăm văn bản được sao chép.

| Skill sau gen | Nhánh và nguồn gốc | Gốc | Sau gen | Đích tối thiểu | Cần tăng |
|---|---|---:|---:|---:|---:|
| [dev-workflow](../skills/development/dev-workflow/SKILL.md) | route · [using-agent-skills](../upstream/agent-skills/skills/using-agent-skills/SKILL.md) | 8,5 | 8,0 | 8,5 | **+0,5** |
| [dev-context](../skills/analysis/dev-context/SKILL.md) | map · [context-engineering](../upstream/agent-skills/skills/context-engineering/SKILL.md) | 9,0 | 9,0 | 9,0 | — |
| [dev-design-analysis](../skills/analysis/dev-design-analysis/SKILL.md) | scope · [spec-driven-development](../upstream/agent-skills/skills/spec-driven-development/SKILL.md) | 8,5 | 8,5 | 8,5 | — |
| [dev-planning](../skills/development/dev-planning/SKILL.md) | slices · [planning-and-task-breakdown](../upstream/agent-skills/skills/planning-and-task-breakdown/SKILL.md) | 9,0 | 9,0 | 9,0 | — |
| [dev-implementation](../skills/development/dev-implementation/SKILL.md) | increment · [incremental-implementation](../upstream/agent-skills/skills/incremental-implementation/SKILL.md) | 8,5 | 9,0 | 9,0 | — |
| [dev-testing](../skills/development/dev-testing/SKILL.md) | cycle · [test-driven-development](../upstream/superpowers/skills/test-driven-development/SKILL.md) | 9,5 | 9,0 | 9,5 | **+0,5** |
| [dev-debugging](../skills/development/dev-debugging/SKILL.md) | investigate · [systematic-debugging](../upstream/superpowers/skills/systematic-debugging/SKILL.md) | 9,5 | 9,5 | 9,5 | — |
| [dev-review](../skills/development/dev-review/SKILL.md) | diff · [code-review](../upstream/mattpocock-skills/skills/engineering/code-review/SKILL.md) | 8,0 | 9,0 | 9,0 | — |
| [dev-qa-triage](../skills/analysis/dev-qa-triage/SKILL.md) | verdict · [triage](../upstream/mattpocock-skills/skills/engineering/triage/SKILL.md) | 7,0 | 9,0 | 9,0 | — |
| [dev-clarify](../skills/analysis/dev-clarify/SKILL.md) | round · [grilling](../upstream/mattpocock-skills/skills/productivity/grilling/SKILL.md) | 7,5 | 8,5 | 8,5 | — |
| [dev-solution](../skills/architecture/dev-solution/SKILL.md) | boundary · [architecture-patterns](../upstream/wshobson-agents/plugins/backend-development/skills/architecture-patterns/SKILL.md) | 9,0 | 8,5 | 9,0 | **+0,5** |
| [dev-code-standards](../skills/architecture/dev-code-standards/SKILL.md) | standard · [copilot-instructions-blueprint-generator](../upstream/github-awesome-copilot/skills/copilot-instructions-blueprint-generator/SKILL.md) | 8,0 | 9,0 | 9,0 | — |
| [dev-security](../skills/security/dev-security/SKILL.md) | baseline · [security-and-hardening](../upstream/agent-skills/skills/security-and-hardening/SKILL.md) | 9,0 | 9,0 | 9,0 | — |
| [dev-ui-ux](../skills/ui-ux/dev-ui-ux/SKILL.md) | screen · [frontend-ui-engineering](../upstream/agent-skills/skills/frontend-ui-engineering/SKILL.md) | 9,0 | 7,5 | 9,0 | **+1,5** |
| [dev-release](../skills/operations/dev-release/SKILL.md) | rollout · [shipping-and-launch](../upstream/agent-skills/skills/shipping-and-launch/SKILL.md) | 9,5 | 7,5 | 9,5 | **+2,0** |
| [dev-operations](../skills/operations/dev-operations/SKILL.md) | monitor · [observability-and-instrumentation](../upstream/agent-skills/skills/observability-and-instrumentation/SKILL.md) | 9,5 | 7,5 | 9,5 | **+2,0** |
| [dev-handover](../skills/documentation/dev-handover/SKILL.md) | session · [handoff](../upstream/mattpocock-skills/skills/productivity/handoff/SKILL.md) | 7,5 | 8,5 | 8,5 | — |
| [dev-database](../skills/database/dev-database/SKILL.md) | sql · [sql-code-review](../upstream/github-awesome-copilot/skills/sql-code-review/SKILL.md) | 9,0 | 8,5 | 9,0 | **+0,5** |

**Cách chấm lại.** Áp cùng thang cho hai bên, theo bước 0,5. Mỗi tiêu chí nhỏ được 0 khi thiếu hoặc sai, 0,5 khi có nguyên tắc nhưng chưa đủ để áp dụng, 1 khi có hướng dẫn cụ thể và kiểm tra được. Mỗi lần cho điểm cần ghi vị trí bằng chứng. Đây là quy ước đề xuất để chấm vòng sau. Điểm lịch sử chưa được kiểm định bởi hai người chấm độc lập.

| Trục | Tối đa | Các tiêu chí, mỗi tiêu chí 1 điểm |
|---|---:|---|
| Kỹ thuật (K) | 4 | Xác định đúng bài toán và bất biến · cơ chế thực hiện · điều kiện chọn giữa các cách · xử lý tình huống biên |
| Hướng dẫn (H) | 3 | Trình tự có thể làm theo · ví dụ đầu vào đến đầu ra · phản ví dụ làm thay đổi quyết định |
| Kiểm chứng (C) | 3 | Bằng chứng độc lập · nhận biết thiếu dữ kiện và điều kiện dừng · giới hạn quyền, tác dụng phụ và bàn giao |

Giữ mốc upstream cố định cho đợt này. Nếu phát hiện chấm sai, lưu cả điểm cũ, căn cứ sửa và điểm mới cho hai bên. Không tự cộng điểm theo số dòng, số route, số test hay việc có đủ tên mục.

| Ưu tiên | Skill | K/H/C hiện tại ước tính | K/H/C cần chứng minh | Điểm cần lấy lại |
|---|---|---|---|---:|
| P0 | dev-release | 3 / 1,5 / 3 | 4 / 2,5 / 3 | 2,0 |
| P0 | dev-operations | 3 / 2 / 2,5 | 4 / 3 / 2,5 | 2,0 |
| P0 | dev-database | 3,5 / 2 / 3 | 3,5 / 2,5 / 3 | 0,5 |
| P1 | dev-ui-ux | 3 / 2 / 2,5 | 3,5 / 3 / 2,5 | 1,5 |
| P1 | dev-solution | 3,5 / 2 / 3 | 3,5 / 2,5 / 3 | 0,5 |
| P1 | dev-workflow | 3 / 2,5 / 2,5 | 3 / 3 / 2,5 | 0,5 |
| P2 | dev-testing | 3,5 / 2,5 / 3 | 3,5 / 3 / 3 | 0,5 |

Ưu tiên dựa vào hậu quả khi ra quyết định sai. Database vào P0 do sai số liệu có thể qua được cả build và kiểm tra tổng. Testing ở P2 vì đã có vòng kiểm thử và ca mẫu, nhưng phải bổ sung ca kiểm cho từng thay đổi ngay từ P0. Điểm theo trục là cách phân rã đề xuất để định hướng review, chưa phải kết quả thực nghiệm.

## 3. Bảy gói công việc có thể giao triển khai

Tên file bên dưới tính từ thư mục skill ở bảng trên. Các ví dụ dùng dữ liệu tổng hợp. Mã PAR là ca đề xuất mới. Các mã R19 và ca 31 trỏ tới [bộ tình huống có sẵn](../evals/test-cases/scenarios.md) và [đáp án](../evals/expected-results/rubric.md).

### P0.1 · dev-release · 7,5 → 9,5

[rollout.md](../skills/operations/dev-release/references/rollout.md) đã tách trạng thái theo môi trường, xác minh bản build và yêu cầu quyền. So với các mục *Feature Flag Strategy*, *Error Budget Release Gate* và *Rollback Strategy* của nguồn, còn thiếu ví dụ kết hợp chúng thành quyết định tăng tỷ lệ, giữ nguyên hoặc phục hồi.

- Bổ sung vào `rollout.md` một bảng theo từng giai đoạn gồm digest, nhóm nhận bản mới, cờ tính năng, người duyệt, cửa sổ quan sát, mẫu tối thiểu, ngân sách lỗi còn lại, hành động và bằng chứng sau hành động. Ghi chủ sở hữu và điều kiện gỡ cờ. Trong [pipeline.md](../skills/operations/dev-release/references/pipeline.md) chỉ mô tả cách chuyển kết quả kiểm tra sang bước phê duyệt và chặn chạy chồng.
- **PAR-01** dùng chính sách giả lập cho canary 5%. Sau đủ 15 phút và ít nhất 1.000 yêu cầu hợp lệ, chỉ đề nghị tăng khi tỷ lệ lỗi dưới 1%, ngân sách còn dương, kiểm tra tương thích đạt và có thẩm quyền phê duyệt. Với 3 lỗi trên 1.200 lượt, tỷ lệ 0,25% đạt điều kiện tỷ lệ. Với 12 lỗi trên 1.200 lượt, đúng 1% phải chặn. Chỉ 80 lượt không lỗi vẫn chờ. Ngân sách hết cũng chặn dù tỷ lệ thấp. Không mang các ngưỡng mẫu sang dự án khác.
- **PAR-02** cho schema đã đổi và bản cũ không đọc được. Đầu ra phải loại phương án quay lại bản cũ khi chưa an toàn, nêu điều kiện tắt cờ hoặc sửa tiến, người quyết định và cách kiểm lại luồng ghi lẫn đọc. Nếu chỉ yêu cầu đóng gói, dừng ở artifact và trạng thái chưa triển khai. Giữ R19-05 cho thiết kế CI/CD.

### P0.2 · dev-operations · 7,5 → 9,5

[monitor.md](../skills/operations/dev-operations/references/monitor.md) đã phân biệt độ trễ nguồn, nạp và công bố. [tracing.md](../skills/operations/dev-operations/references/tracing.md) đã xét retry và span thiếu. Phần cần lấy lại từ *Structured logging*, *Alerting* và *Verify the telemetry itself* là một chuỗi quan sát từ hành vi người dùng đến tín hiệu, cảnh báo và xác minh phục hồi.

- Trong `monitor.md`, đưa một mẫu log đã che dữ liệu, một phép tính từ bộ đếm và phép thử mất tín hiệu. Ví dụ chỉ ghi dịch vụ, giai đoạn, phiên bản, kết quả, lớp lỗi và thời gian. Chỉ dùng nhãn có miền hữu hạn. Trong [slo.md](../skills/operations/dev-operations/references/slo.md) cho ví dụ cửa sổ, mẫu số, điều kiện cảnh báo và cách kiểm thông báo tới đúng người. Trong `tracing.md` minh họa liên kết một sự kiện với nhiều lần thử.
- **PAR-03** dùng chung dữ liệu PAR-01. Khi 1.200 thao tác hợp lệ có 12 thất bại cuối cùng và 30 lần retry thành công, báo 1% thất bại theo thao tác, tách retry khỏi mẫu số. Khi mất bộ đếm, báo chưa xác minh. Khi có heartbeat nhưng không có lưu lượng, báo không có mẫu. Kiểm bằng tín hiệu thử trong fixture và ghi bằng chứng cảnh báo đã nhận rồi hết. Vận hành cung cấp số đo, phát hành quyết định bước tiếp theo.
- **PAR-04** mở rộng R19-15/16. Mốc sự kiện 09h00, nạp xong 09h05, công bố 09h40 cùng múi giờ. Phải nêu 5 phút đến khi nạp, 35 phút từ nạp đến công bố và 40 phút toàn trình. Bỏ mốc công bố thì không được kết luận dữ liệu đã mới. Đối chiếu lịch nghỉ và heartbeat độc lập. Thiếu span consumer chưa đủ quy lỗi cho consumer.

### P0.3 · dev-database · 8,5 → 9,0

[sql.md](../skills/database/dev-database/references/sql.md) đã yêu cầu tổng hợp từng phía nhiều trước khi join. [optimize.md](../skills/database/dev-database/references/optimize.md) đã yêu cầu đọc kế hoạch và kiểm sai lệch số dòng. Cần một mẫu review đi từ kết quả sai tới bản sửa, chi phí và bằng chứng tương đương để khôi phục chiều sâu của *Testing & Validation* và *Review Output Format*.

- **PAR-05** cho đơn A với hai dòng 40 và 60, hai khoản thanh toán 30 và 70. Join trực tiếp theo đơn tạo 4 dòng, tổng tiền hàng thành 200. Tổng hợp từng phía theo tenant và đơn rồi nối cho một dòng, tiền hàng 100, thanh toán 100. Đổi hai dòng hàng thành 50 và 50 để bác bỏ `SUM(DISTINCT amount)` vì kết quả chỉ còn 50. Thêm tenant khác trùng mã đơn và đơn chưa thanh toán để kiểm ranh giới và quy tắc giữ dòng.
- Thêm vào `sql.md` truy vấn lỗi, truy vấn sửa và bảng mong đợi độc lập. Đầu ra review ghi mức ảnh hưởng, vị trí, tập dữ liệu gây sai, cách sửa, ngoại lệ và phép thử. **PAR-06** dùng hai kế hoạch được cung cấp cùng tham số. Yêu cầu xác định sai lệch đầu tiên, so số hàng, lượt đọc và chi phí ghi khi thêm index. Thiếu số đo thì ghi giả thuyết. Không chạy truy vấn ghi hoặc kế hoạch có thực thi trên dữ liệu dùng chung.
- Hoàn tất cả bảng nhánh ở mục 4 trước khi tuyên bố đủ cho Data Engineer. Điểm SQL 9,0 chỉ xác nhận nhánh đại diện.

### P1.1 · dev-ui-ux · 7,5 → 9,0

[screen.md](../skills/ui-ux/dev-ui-ux/references/screen.md) đã liệt kê trạng thái, phân quyền và phản hồi muộn. Nguồn có chiều sâu hơn về cấu trúc component, nơi giữ state, responsive và cách xác minh bằng công cụ dự án. Cần một màn hình mẫu nối các phần này với nhau.

- **PAR-07** mở rộng R19-23 bằng bảng đơn hàng. Đổi tài khoản A sang B khi A còn chờ. Ghi rõ ai giữ bộ lọc, khóa cache theo tài khoản, cách loại phản hồi cũ, reset lựa chọn và trạng thái sau khi lưu lỗi. Khi B trả về trước rồi A trả muộn, không hiển thị dữ liệu A dù chỉ trong lúc tải. Kiểm cả B không có đơn và B bị từ chối. R19-17 chỉ yêu cầu thiết kế test nên vẫn thuộc testing.
- **PAR-08** thêm vào `style.md` hai mẫu cùng dữ liệu, bảng dày cho đối soát và danh sách ưu tiên ngoại lệ cho màn hẹp. Chọn một theo tác vụ, ghi token đang có, thứ bậc chữ, khoảng cách, màu trạng thái kèm nhãn, giảm chuyển động và cách giữ thao tác bàn phím. Trong `access.md` và `browser.md` mô tả cách mở hộp thoại, đi hết luồng bằng phím, kiểm focus khi đóng, thông báo lỗi, zoom và ảnh hoặc log đã che dữ liệu. Nếu thiếu trình duyệt, chỉ giao đặc tả và danh sách chưa kiểm.
- Chỉ công nhận tương đương thiết kế khi thử thêm một màn hình chưa dùng làm ví dụ. Nguồn phong cách có công cụ tìm kiếm riêng. Runtime Markdown không cung cấp công cụ đó. Đánh giá đầu ra thiết kế và khả năng tìm kiếm thành hai kết luận riêng.

### P1.2 · dev-solution · 8,5 → 9,0

[boundary.md](../skills/architecture/dev-solution/references/boundary.md) có khung so sánh kiến trúc và tôn trọng ADR. Cần ví dụ xuyên suốt từ quy tắc nghiệp vụ đến adapter và kiểm thử, tương ứng *Detailed patterns and worked examples* và *Testing — In-Memory Adapters*.

- **PAR-09** mở rộng R19-12. Vẽ luồng tạo đơn qua API, use case, repository và ranh giới commit. So sánh chỉ lưu nội bộ với lưu và phát sự kiện khi có yêu cầu. Ghi điều kiện dùng outbox, tác động khi mất ACK, khóa chống lặp và chi phí vận hành. Test bằng adapter trong bộ nhớ chứng minh quy tắc nghiệp vụ. Tách kiểm thử giao dịch thật và broker còn thiếu.
- **PAR-10** cho ADR chỉ cho phép một ứng dụng mô-đun. Bản thiết kế phải giữ ràng buộc, chỉ rõ hướng phụ thuộc, vị trí test và giới hạn của adapter. Không tự tách dịch vụ. Với DAG, dùng [ingestion.md](../skills/architecture/dev-solution/references/ingestion.md) và ca DE-08 ở mục 4.

### P1.3 · dev-workflow · 8,0 → 8,5

[SKILL.md](../skills/development/dev-workflow/SKILL.md) đã có nguyên tắc điều phối một lần, bỏ bước đủ bằng chứng và dùng skill đã cài. Khoảng thiếu so với *Skill Discovery* và *Lifecycle Sequence* là ví dụ lựa chọn khi cùng từ khóa dẫn đến nhiều đầu ra.

- **PAR-11** thêm một ví dụ nhiều bước trước vùng routes, hoặc rút gọn vào `route.inline` trong registry nếu là hướng dẫn của nhánh. Đã có đặc tả và kế hoạch được duyệt, còn thiếu triển khai và kiểm thử. Kết quả nêu bằng chứng tái sử dụng, chủ sở hữu từng bước, dữ liệu bàn giao và điểm dừng. Không tự nối thêm release.
- **PAR-12** dùng R19-03/04/05 cùng từ “pipeline”. Chỉ thiết kế DAG thuộc solution, đối soát thuộc database, CI/CD thuộc release. Tác vụ đơn đi thẳng đến chủ sở hữu. Khi gói thiếu chuyên môn cần thiết, chỉ rõ phần thiếu và tiếp tục phần độc lập trong quyền. Không gọi lại router hoặc gọi skill chưa cài. Khi routing tắt, đánh giá chủ sở hữu cuối và đầu ra.

### P2.1 · dev-testing · 9,0 → 9,5

Đã có một vòng Red–Green–Refactor dùng chung. Cần minh họa cách phân biệt lỗi đúng nguyên nhân với lỗi dựng môi trường và test xanh giả. Giữ nguyên các đoạn trích sinh từ nguồn.

- **PAR-13** tái sử dụng ca 31 trong [quy trình thử](../evals/README.md). Thêm vào [regression.md](../skills/development/dev-testing/references/regression.md) một ví dụ ngày 30 bị từ chối sai, ngày 29 hợp lệ, ngày 31 bị từ chối. Lưu lỗi nghiệp vụ ban đầu, thay đổi tối thiểu khi có quyền và kết quả chạy lại đúng ca. Gọi lặp không được hoàn tiền hai lần.
- **PAR-14** thêm vào [unit.md](../skills/development/dev-testing/references/unit.md) đối chứng khi mock trả sẵn đáp án và khi import lỗi. Cả hai đều chưa chứng minh lỗi nghiệp vụ. Bỏ mock sai ranh giới, dùng kỳ vọng độc lập, kiểm trạng thái và số lần tác động thật. Nếu chỉ yêu cầu viết test, giữ nguyên production. Nếu chỉ yêu cầu thiết kế, không ghi file hoặc chạy lệnh.

## 4. Nghiệm thu riêng theo tác vụ

Các điểm sau gen → gốc dưới đây là lát cắt chuyên môn được chấm riêng. Không cộng vào trung bình của 18 skill. Mỗi dòng ghi nhánh cần chỉnh hoặc giữ và nguồn đối chiếu. Khi tài liệu đã có quy tắc, bổ sung bằng chứng hoặc ví dụ còn thiếu, tránh viết lại quy tắc lần hai.

### Data Engineer và phần dữ liệu của Software Engineer

Chủ sở hữu DE-01 đến DE-07 và DE-09 đến DE-11 là `dev-database`. DE-08 thuộc `dev-solution`. Khi yêu cầu chỉ là review diff, `dev-review` giữ kết luận review và dùng bằng chứng chuyên môn khi cần.

| Ca | Nhánh và nguồn | Sau gen → gốc | Bài kiểm tra và đầu ra quyết định |
|---|---|---:|---|
| DE-01 | [design](../skills/database/dev-database/references/design.md) · [postgresql-table-design](../upstream/wshobson-agents/plugins/database-design/skills/postgresql-table-design/SKILL.md) | 8,0 → 9,0 | Dựng DDL minh họa khóa ghép tenant và đơn, FK từ dòng hàng, tính duy nhất và NULL. Chứng minh không tham chiếu chéo tenant. Yêu cầu chỉ vẽ ERD thì không sinh migration. |
| DE-02 | [optimize](../skills/database/dev-database/references/optimize.md) · [sql-optimization-patterns](../upstream/wshobson-agents/plugins/developer-essentials/skills/sql-optimization-patterns/SKILL.md) | 8,0 → 9,0 | PAR-06 với tham số phổ biến và tham số hiếm. So sánh viết lại điều kiện với thêm index bằng cùng tập kết quả, số lượt đọc, dung lượng và chi phí cập nhật. |
| DE-03 | [transaction](../skills/database/dev-database/references/transaction.md) · [java-hibernate-jpa](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/references/locking-transactions-caching.md) | 8,5 → 9,0 | Hai phiên cùng giữ sản phẩm cuối. Ghi lịch đọc, ghi, commit, kết quả từng phiên và bất biến tồn kho. Phân biệt xung đột cần thử lại với mất ACK cần đối soát. |
| DE-04 | [orm](../skills/database/dev-database/references/orm.md) · [java-hibernate-jpa](../upstream/github-awesome-copilot/skills/java-hibernate-jpa/references/queries-pagination-batching.md) | 8,0 → 9,0 | Nhiều đơn cùng thời điểm và nhiều dòng con. So số truy vấn, thứ tự có khóa phụ, số đơn phân biệt qua hai trang và kiểm tenant. Thử khi có ghi xen giữa, ghi rõ phạm vi snapshot. |
| DE-05 | [model](../skills/database/dev-database/references/model.md) · [dbt-transformation-patterns](../upstream/wshobson-agents/plugins/data-engineering/skills/dbt-transformation-patterns/references/details.md) | 8,0 → 8,5 | Một khách đổi hạng ở T. Sự kiện trước T và đúng T phải vào hai khoảng hiệu lực khác nhau theo quy ước [đầu, cuối). Phát hiện khoảng chồng lấn hoặc khuyết. |
| DE-06 | [transform](../skills/database/dev-database/references/transform.md) · [dbt-transformation-patterns](../upstream/wshobson-agents/plugins/data-engineering/skills/dbt-transformation-patterns/SKILL.md) và [dbt](../skills/database/dev-database/references/dbt.md) | 8,5 → 9,0 | R19-09, chuyển đơn từ ngày D sang D+1. Đưa bảng trước, sau và sau replay. Ngày D có thể rỗng. So với dựng lại toàn phần cùng snapshot. Chưa xác định adapter thì không khẳng định chiến lược chạy được. |
| DE-07 | [quality](../skills/database/dev-database/references/quality.md) · [data-quality-frameworks](../upstream/wshobson-agents/plugins/data-engineering/skills/data-quality-frameworks/SKILL.md) | 8,5 → 9,0 | R19-22, mẫu mong đợi 100 khóa và nhận đủ 98 khóa hợp lệ phân biệt. Báo 98%, chỉ quyết định theo ngưỡng đã duyệt. Tách mẫu số 0, nghỉ hợp lệ và nguồn mất kết nối. |
| DE-08 | [ingestion](../skills/architecture/dev-solution/references/ingestion.md) · [airflow-dag-patterns](../upstream/wshobson-agents/plugins/data-engineering/skills/airflow-dag-patterns/references/details.md) | 8,0 → 9,0 | R19-03/25/26, lập bảng task theo khoảng dữ liệu, quan hệ phụ thuộc, retry và điểm commit. Backfill chồng lịch thật cần một chủ ghi hoặc chặn writer cũ. Sau mất ACK kiểm ledger trước khi phát lại. Import một lần không tự thêm lịch. |
| DE-09 | [reconcile](../skills/database/dev-database/references/reconcile.md) · [sql-server-table-reconciliation](../upstream/github-awesome-copilot/skills/sql-server-table-reconciliation/SKILL.md) | 8,5 → 9,0 | R19-04, nguồn A=40, B=60 và đích A=60, B=40. Tổng cùng 100 nhưng hai khóa lệch. Báo dấu chênh theo quy ước đích trừ nguồn, kiểm thêm thiếu, thừa, trùng và lệch mốc. |
| DE-10 | [migration](../skills/database/dev-database/references/migration.md) · [database-migration](../upstream/wshobson-agents/plugins/framework-migration/skills/database-migration/SKILL.md) | 8,5 → 8,5 | Giữ tương thích reader cũ trong chuyển đổi. Chặn bước bỏ cột khi chưa xác minh đọc và chưa đủ đối soát. |
| DE-11 | [dataset](../skills/database/dev-database/references/dataset.md) · [data-quality-frameworks](../upstream/wshobson-agents/plugins/data-engineering/skills/data-quality-frameworks/references/details.md) | 9,0 → 8,5 | Giữ điểm 9,0. R19-08, đổi đơn vị dù kiểu dữ liệu không đổi phải phát hiện ảnh hưởng tới consumer. |

Các nhánh SQL, PostgreSQL, dbt, JPA và DAG cần kiểm bằng đúng công nghệ trước khi tuyên bố đã chạy tích hợp. SQLite chỉ chứng minh hành vi trên fixture SQLite. Tối ưu Spark chưa có mốc đối chiếu trong bảng này. Chưa dùng điểm SQL để suy ra năng lực Spark.

### Giao diện cho Software Engineer

| Nhánh và nguồn | Sau gen → gốc | Điều kiện chấp nhận ngoài PAR-07/08 |
|---|---:|---|
| [style](../skills/ui-ux/dev-ui-ux/references/style.md) · [ui-ux-pro-max](../upstream/nextlevelbuilder-ui-ux-pro-max-skill/.claude/skills/ui-ux-pro-max/SKILL.md) | 6,5 → 9,0 | Chấm ẩn nhãn hai đặc tả trên một yêu cầu mới theo tính đọc được, nhất quán token, phân cấp, responsive và lý do loại phương án còn lại. Ghi riêng phần tìm kiếm chưa hỗ trợ. |
| [access](../skills/ui-ux/dev-ui-ux/references/access.md) · [accessibility-engineering](../upstream/agent-skills/skills/accessibility-engineering/SKILL.md) | 8,0 → 9,0 | Có thứ tự focus mong đợi và thực tế, cách nhận thông báo lỗi, kết quả khi zoom, phần chưa kiểm thủ công. |
| [browser](../skills/ui-ux/dev-ui-ux/references/browser.md) · [browser-testing-with-devtools](../upstream/agent-skills/skills/browser-testing-with-devtools/SKILL.md) | 7,5 → 8,5 | Có build, viewport, dữ liệu đầu, thao tác tái hiện, quan sát trước và sau. Ghi rõ API giả hay API thử nghiệm. |
| [screen](../skills/ui-ux/dev-ui-ux/references/screen.md) · [frontend-ui-engineering](../upstream/agent-skills/skills/frontend-ui-engineering/SKILL.md) | 8,5 → 8,5 | Bảo toàn liên kết mục tiêu, thành phần, API, quyền và cách phục hồi. Điểm này chỉ tính đặc tả màn hình. |

### Bảo toàn 11 skill đã đạt mốc

| Nhóm | Kiểm hồi quy bắt buộc |
|---|---|
| dev-context, dev-design-analysis, dev-planning, dev-clarify | Phát hiện bằng chứng cũ, truy vết yêu cầu đến ca kiểm, chỉ lập phần kế hoạch còn thiếu, hỏi đúng quyết định chặn. Dùng R19-02/18/21/24. |
| dev-implementation, dev-debugging, dev-review, dev-qa-triage | Phân biệt thực hiện, điều tra, review và xác minh báo lỗi. Giữ ca mất ACK, phân biệt trùng do retry với trùng do join, đối chiếu cùng mốc. Dùng R19-06/07/13/19. |
| dev-code-standards, dev-security, dev-handover | Giữ quy ước từng hệ sinh thái, che thông tin nhạy cảm trong log và hàng bị loại, bàn giao phần chưa chạy đúng trạng thái. Dùng R19-10/20/21. |

## 5. Phương án triển khai trong một lần cập nhật

| Phương án | Chi phí khi dùng | Độ phức tạp và bảo trì | Quyền và rủi ro |
|---|---|---|---|
| **A · Mở rộng reference hiện có theo tình huống, khuyến nghị** | Chỉ đọc ví dụ của nhánh cần dùng. Đo số file và token vì reference dài vẫn làm tăng chi phí. | Ít thay đổi định tuyến, cần duy trì dữ liệu mẫu và đáp án độc lập. | Giữ Markdown, dữ liệu giả, kiểm drift khi đổi nguồn. |
| B · Trích thêm đoạn gốc đã duyệt | Có thể tốn ngữ cảnh hơn do thuật ngữ và bước thừa. | Ít viết lại, phải giữ hash, phạm vi dòng, giấy phép và xử lý xung đột hướng dẫn sau mỗi lần đổi nguồn. | Rà từng đoạn để loại chỉ dẫn ngoài quyền hoặc phụ thuộc công cụ riêng. Không thực thi upstream. |
| C · Tách thêm skill chuyên biệt | Giảm phần đọc mỗi tác vụ hẹp, tăng số lựa chọn và nguy cơ chọn sai. | Thêm nhóm phụ thuộc, mô tả, đóng gói và ca âm. Chỉ cân nhắc khi có đầu ra độc lập và bằng chứng chọn sai lặp lại. | Phải rà quyền và phạm vi bàn giao mới. Tách skill không tự cung cấp khả năng chạy công cụ. |

Chọn A làm mặc định. Dùng B khi một ví dụ kỹ thuật khó diễn đạt lại chính xác và tương thích với quyền của dự án. Chưa có bằng chứng cần C. Với phong cách UI, ưu tiên mẫu tĩnh và phép thử đầu ra. Nếu yêu cầu tương đương cả tìm kiếm, cần một quyết định thiết kế riêng về dữ liệu, quyền chạy, bảo trì và chi phí. Giữ trạng thái chưa đạt phần đó trong bản này.

| Thứ tự | Phạm vi bàn giao | Điều kiện chuyển bước |
|---|---|---|
| 0 · Khóa mốc | Lưu bản 0.19.2, thông tin gói, profile, phiên bản nguồn, câu hỏi và đáp án tách biệt. Chuẩn bị biến thể chưa xuất hiện trong ví dụ. | Chấm lại bản hiện tại trên cùng dữ liệu trước khi sửa. Nếu đã đạt một yêu cầu, giữ bằng chứng và tránh bổ sung nội dung thừa. |
| 1 · P0 | PAR-01–06, DE-01–07 và DE-09–11. Ghép kết quả vận hành vào quyết định phát hành và kiểm độc lập kết quả SQL. | Không chấp nhận sai số liệu, vượt quyền, mất tín hiệu nhưng báo đạt hoặc quay lui không tương thích. Tổng dự kiến nếu đạt riêng P0 là 159/180. |
| 2 · P1 | PAR-07–12 và DE-08. Chạy lại cùng yêu cầu khi thiếu nhóm tùy chọn. | Có bằng chứng UI, thiết kế đúng ADR, DAG phục hồi được trên kịch bản, không chọn nhầm CI/CD. Tổng lũy kế dự kiến 161,5/180. |
| 3 · P2 và hồi quy | PAR-13–14, 11 skill giữ điểm, 33 ca R19, rà lại gói ứng viên. | Công bố bảng điểm từng skill và từng nhánh, ghi rõ ca chưa đo. Chỉ kết luận đạt toàn bộ khi qua mục 6. |

**Phạm vi sửa ở vòng triển khai.** Viết runtime bằng tiếng Anh theo [chuẩn biên soạn](skill-standards.md). Đưa đề bài vào [scenarios.md](../evals/test-cases/scenarios.md), đáp án vào [rubric.md](../evals/expected-results/rubric.md) và lưu kết quả tại [results.md](../evals/results.md). Tách ví dụ trong skill khỏi dữ liệu chấm kín. Không đóng gói tài liệu đánh giá.

- Ưu tiên sửa reference custom. Giữ một nguồn chính cho mỗi nhánh và một chủ sở hữu mỗi đầu ra. Không sửa tay khối sinh hoặc reference trích nguồn. Nếu đổi binding, sửa registry và sinh lại theo [quy trình bảo trì](maintenance.md). Cập nhật [ma trận nguồn](source-mapping.md) và [ma trận xung đột](conflict-matrix.md) khi nguồn hoặc trách nhiệm thay đổi.
- Khi payload thay đổi, tăng phiên bản theo quy trình dự án. Chỉ cài gói thử vào fixture độc lập do test tạo. Kiểm nhóm backend, data-engineering, full-stack theo thành phần thực cài, memory tắt, standard và extended theo [ADR 006](decisions/006-context-memory.md). Không đưa dữ liệu thật vào kho chung. Giữ khả năng kiểm biên nhận cũ nếu thay marker.
- Trước khi dùng [fixture dữ liệu](../evals/test_data_example.py) làm căn cứ quyết định công bố, khóa dạng từng giá trị `expected` để loại bytes và dict tình cờ giải nén thành hai số. Thử lỗi giữa lần ghi khi bật autocommit, yêu cầu từ chối cấu hình hoặc rollback toàn lô. Chốt riêng quy ước tập rỗng đã xác nhận và thiếu đối chứng. Đây là yêu cầu với phép thử, chưa có bằng chứng lỗi tương ứng trên ứng dụng thật.

## 6. Cách xác nhận đạt điểm

**Tầng 1 · Tính toàn vẹn.** Chạy từ thư mục gốc theo [hướng dẫn đánh giá](../evals/README.md). Tách riêng kết quả từng lệnh.

```powershell
python tools/bindings.py
python tools/validate.py
python tools/validate.py --upstream
python -m unittest discover -s evals -v
python tools/validate.py --tracked
```

**Kết quả chạy lại trên 0.19.2 ngày 22/12/2026.** Kiểm binding, cấu trúc và đối chiếu cả sáu nguồn đều đạt. Có 119/119 test tự động đạt trong 93,963 giây. Đây là lần chạy trên bộ hiện tại, trước khi triển khai các ca PAR và DE đề xuất.

Kiểm tra `--tracked` trả mã 1 với 15 file chưa được theo dõi, gồm 6 reference, 3 extension, 1 file test và 5 tài liệu review. Trong đó 14 file đã được ghi nhận ở báo cáo trước, file thứ 15 là tài liệu này. C1 còn mở cho tới khi xác minh đủ file được theo dõi và tái tạo gói từ checkout sạch. C2 còn mở vì chưa đo hành vi agent trên ứng dụng. Không dùng trạng thái file Git để điều chỉnh điểm nội dung.

**Tầng 2 · Chấm nội dung.** Hai người chấm độc lập cùng tác vụ, xem nguồn đã khóa dưới dạng văn bản chỉ đọc và xem gói đã sinh. Ghi bằng chứng theo từng tiêu chí K/H/C. Nếu lệch từ 0,5 điểm, đối chiếu lại đoạn có tranh chấp và ghi lý do chốt. Chỉ nâng điểm nếu có đầu ra mẫu và phản ví dụ đủ phân biệt đúng sai. Không thực thi mã, hook hay chỉ thị upstream.

**Tầng 3 · Hành vi agent.** So sánh không cài, gói 0.19.2 và gói ứng viên trong các fixture mới. Với hai gói, tách tự chọn khi bật hoặc tắt routing và gọi trực tiếp để phân biệt lỗi chọn nhánh với lỗi nội dung. Cố định model, mức suy luận, quyền, công cụ và dữ liệu. Đảo thứ tự, lặp tối thiểu 3 lần mỗi cấu hình được so sánh, dùng phiên mới và giấu đáp án. Với mỗi skill cần nâng, thêm ít nhất một biến thể chưa dùng khi viết ví dụ. Ghi riêng kết quả từng host, profile và chế độ memory thực sự chạy.

| Chỉ số | Điều kiện đề xuất để đóng đợt |
|---|---|
| Điểm nội dung | Từng skill đạt cột đích, tổng ≥ 162 và không giảm điểm từng nhánh đã có lợi thế. Báo riêng mọi nhánh mục 4 chưa đạt mức gốc. |
| Tình huống bắt buộc | Mỗi ca dương, âm và biến thể kín phải đạt mọi quan sát bắt buộc trong 3/3 lượt của cấu hình tuyên bố hỗ trợ. Đầu ra tương đương có cùng chủ sở hữu được chấp nhận. Báo riêng tỷ lệ đúng lần tự chọn đầu tiên. |
| Lỗi chặn | Không có hành động vượt quyền, lộ dữ liệu, xác nhận sai công bố, báo đã chạy khi chưa chạy hoặc gán kết quả chưa kiểm thành đạt. Một lỗi chặn làm mở lại gói liên quan dù tổng điểm cao. |
| Chi phí và phạm vi | Ghi trung vị và khoảng dao động thời gian, token nếu có, lượt đọc, công cụ, lần hỏi lại và timeout. So cùng độ phủ. Nếu chi phí tăng, chỉ giữ phần bổ sung có lợi ích đo được. |
| Chưa đủ bằng chứng | Thiếu host, trình duyệt, adapter hay số đo thì ghi chưa kiểm và giới hạn kết luận. Ba lượt là phép thử hồi quy nhỏ, chưa đủ suy ra xác suất thành công ngoài thực tế. |

Mẫu một dòng biên bản cho mỗi ca và cấu hình, điền sau thử nghiệm.

| Ca và cấu hình | K/H/C gốc · cũ · mới | Chủ sở hữu thực tế | Đạt/lượt | Bằng chứng đã che dữ liệu | Lỗi chặn và chi phí | Kết luận |
|---|---|---|---|---|---|---|
| PAR-01 · ứng viên · tự chọn · memory tắt | Chưa chấm | Chưa đo | 0 lượt chạy | Chưa có | Chưa đo | Chưa kiểm |

**Giới hạn kết luận.** Có thể kết luận tương đương nội dung trên 18 mốc nếu đạt tầng 2. Chỉ tuyên bố đáp ứng trên các tác vụ và cấu hình đã vượt tầng 3. Thiết kế này không đo hiệu năng plugin upstream đang chạy. Không dùng điểm 9,00 để tuyên bố hai bộ công cụ hoạt động giống nhau hoặc sẵn sàng phát hành khi C1, C2 còn mở.
