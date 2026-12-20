# 006 · Bản 0.16.0 và sáu phiên triển khai

## Phiên 1 · Audit và phân tích khoảng trống

Đối chiếu trên nhánh main, VERSION 0.15.0, cây làm việc ban đầu sạch. README, hướng dẫn và profiles/catalog.json mô tả 18 skill, 6 profile. tools/bindings.py, registry và 92 hash khóa 141 nhánh. Chỉ tra các đoạn liên quan ở context-engineering, handoff và debugging-and-error-recovery. Giữ nguyên sáu gitlink.

| Thành phần | Kết quả kiểm tra | Quyết định |
|---|---|---|
| AGENTS, authoring, install.ps1/sh và update.ps1/sh | Có mẫu biến, kiểm tra checkout và chế độ xem trước. Update gọi lại project.py sau pull. Chưa có mode memory. | Lưu lựa chọn trong gói theo đích, khôi phục từ biên nhận. Tách kiến thức khỏi mã cài đặt. |
| build-release, validate, install và extensions | Có kiểm hash, marker theo phiên bản, đồ thị, rollback và checklist theo profile. Profile đơn lẻ có thể thiếu context. | Bật memory thì thêm đúng dev-context còn thiếu. Tắt giữ nhóm cũ. Kiểm marker cũ trước khi thay. |
| dev-context, dev-handover, dev-workflow | Có resume một phần, bản bàn giao và bỏ qua bước còn hiệu lực. Chưa có Task ID, mức rủi ro, chống ghi đè hoặc nguồn hết hạn. | Một chủ sở hữu truy xuất và một chủ sở hữu bàn giao. Không cần dev-memory. |
| dev-design-analysis, dev-planning, dev-code-standards | Có trace, task, standards và trạng thái quy ước. Chưa nối nguồn với mốc công việc. | Không sao chép chuẩn. Kiểm lại đúng mục ADR, FR, UC và module. |
| dev-implementation, dev-testing, dev-debugging, dev-review | Đã có một vòng TDD, ca hồi quy, điều tra, nghiệm thu chỉ đọc. Thiếu chọn lọc bài học và lưu bằng chứng liên phiên. | Chỉ lưu lỗi có nguyên nhân và bằng chứng sửa, nối test hiện hữu. |
| dev-qa-triage, dev-security, dev-database | Có phân biệt yêu cầu với hành vi, phân quyền và kiểm soát ghi schema. | Lịch sử chỉ gợi ý ca kiểm, không quyết định verdict hoặc cấp quyền. |
| evals, tools/measure.py | Có fixture và ước lượng token tĩnh. Thiếu phép so sánh A–D và test dữ liệu memory. | Tách kiểm tra thuật toán, kiểm tra runtime, hành vi agent và đo phiên. |

## Kế hoạch có thể tiếp tục ở từng phiên

| Phiên | Phụ thuộc | Đầu ra và điều kiện qua phiên |
|---|---|---|
| 1. Audit và thiết kế | Bản 0.15.0 | Xác minh nguồn, khoảng trống, trách nhiệm và rủi ro trong ADR này |
| 2. Kho dữ liệu và CLI | 1 | Markdown cục bộ, kiểm tra nguồn và đường dẫn, preview, xung đột, bài học và archive có test độc lập |
| 3. Điều phối và skill | 1–2 | L0–L4, resume, checkpoint, phân loại, phòng lỗi và định tuyến theo phạm vi. Kiểm binding và đồ thị |
| 4. Đóng gói và cài đặt | 3 | Cấu hình, nâng cấp, thay đổi profile, rollback và gỡ giữ nguyên dữ liệu. Test bằng dự án tạm |
| 5. Kiểm chứng | 2–4 | Validate, upstream, unittest, ZIP, tình huống CTX/BUG/MEM, đo tĩnh và so sánh A–D |
| 6. Tài liệu và tự rà | 5 | Cấu hình, câu lệnh, prompt, kết quả thật và giới hạn trong hướng dẫn và evals/results.md |

Khi chuyển phiên, nêu mã phiên, đầu ra đã có, file thay đổi, kết quả kiểm tra và bước còn thiếu. Đọc diff và kết quả thay vì chạy lại toàn bộ công việc. Không ghi Git.

## Lựa chọn kiến trúc

Markdown theo bản ghi có tiêu đề, nhãn và trường một dòng. File nhỏ, đọc trực tiếp khi không có Python. So với một file tổng, tăng số file nhưng tránh xung đột và đọc thừa. So với cơ sở dữ liệu, không có giao dịch đa bản ghi hoặc tìm kiếm ngữ nghĩa. Chỉ mục chỉ là bộ nhớ đệm có thể xây lại. Không đọc nội dung mọi bài học khi tìm theo nhãn.

Mỗi đích cài có lựa chọn riêng. Dữ liệu chia sẻ trong cùng thư mục dự án, không phụ thuộc nhà cung cấp. Các worktree có thư mục riêng, phải chuyển bản ghi đã lọc có chủ đích. CLI Python độc lập nằm ngoài ZIP để giữ runtime chỉ Markdown. Người dùng có thể dùng bản sao tin cậy của một file CLI. Không tự chạy helper, không yêu cầu dịch vụ. Dữ liệu không xác minh được chỉ là gợi ý.

Phiên bản mới giữ tương thích bằng cấu hình mặc định off và balanced. Chi phí mode bật gồm hướng dẫn ngắn, kiểm nguồn và duy trì bản ghi. Hạn chế lưu bằng milestone và truy xuất theo phạm vi. Ưu tiên tính đúng khi ngân sách mềm không đủ.
