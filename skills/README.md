# Chọn skill theo công việc

Điền tên các nhóm cách nhau bằng khoảng trắng vào biến `SKILL_GROUPS` trong [file cài đặt](../HUONG-DAN-SU-DUNG.md). Bản cài trong dự án giữ cấu trúc `skills/<nhóm>/dev-<tên>/SKILL.md`. Agent tra `skills/index.md` để tìm các skill đã cài.

| Nhóm | Skill | Khi cần |
|---|---|---|
| analysis | [dev-context](analysis/dev-context/SKILL.md) | Tìm luồng code, quản lý hồ sơ theo module, checkpoint, resume và bài học khi bật memory |
| analysis | [dev-design-analysis](analysis/dev-design-analysis/SKILL.md) | Đối chiếu tài liệu BA với hành vi hệ thống, chỉ ra mâu thuẫn |
| analysis | [dev-qa-triage](analysis/dev-qa-triage/SKILL.md) | Đối chiếu từng phản ánh với quy tắc đã duyệt và bằng chứng tái hiện, đánh giá ảnh hưởng và soạn phản hồi BA/QA |
| analysis | [dev-clarify](analysis/dev-clarify/SKILL.md) | Hỏi đáp để chốt quyết định trước khi lập kế hoạch |
| architecture | [dev-solution](architecture/dev-solution/SKILL.md) | Kiểm tra kiến trúc đã duyệt, phản biện thiết kế, đánh giá ảnh hưởng, thiết kế DAG nạp dữ liệu và khôi phục, module, dữ liệu, giao dịch, API và yêu cầu phi chức năng |
| architecture | [dev-code-standards](architecture/dev-code-standards/SKILL.md) | Học, lưu, cập nhật quy tắc từng dự án trong `.custom-dev/standards.md` và kiểm tra vi phạm kiến trúc |
| development | [dev-workflow](development/dev-workflow/SKILL.md) | Điều phối công việc qua nhiều bước |
| development | [dev-planning](development/dev-planning/SKILL.md) | Chia việc theo file, phụ thuộc và nghiệm thu |
| development | [dev-implementation](development/dev-implementation/SKILL.md) | Ánh xạ thiết kế sang code và test, xử lý ghi đồng thời, tương thích API hoặc refactor giữ hành vi |
| development | [dev-testing](development/dev-testing/SKILL.md) | Sinh ca từ yêu cầu, audit độ phủ, viết hoặc chạy test, kiểm thử hồi quy và điều phối TDD |
| development | [dev-debugging](development/dev-debugging/SKILL.md) | Tái hiện và chẩn đoán lỗi API, dữ liệu, đồng thời, hiệu năng, tích hợp, hồi quy hoặc build |
| development | [dev-review](development/dev-review/SKILL.md) | Review diff theo 7 phương diện, hỗ trợ reviewer độc lập và kiểm chứng nghiệm thu |
| database | [dev-database](database/dev-database/SKILL.md) | Thiết kế ERD, tối ưu SQL, giao dịch, ORM, migration theo yêu cầu, hợp đồng dataset, mô hình kho, ETL/ELT, chất lượng và đối soát dữ liệu |
| security | [dev-security](security/dev-security/SKILL.md) | Checklist bảo mật backend và dữ liệu nhạy cảm, kiểm soát theo loại thay đổi và bằng chứng nghiệm thu |
| ui-ux | [dev-ui-ux](ui-ux/dev-ui-ux/SKILL.md) | Thiết kế và đánh giá giao diện, trải nghiệm, khả năng tiếp cận |
| operations | [dev-release](operations/dev-release/SKILL.md) | Thiết kế CI/CD và chuẩn bị triển khai, xác minh môi trường và phương án phục hồi |
| operations | [dev-operations](operations/dev-operations/SKILL.md) | Đo độ trễ dữ liệu, truy vết phân tán, chẩn đoán sự cố và tối ưu tài nguyên |
| documentation | [dev-handover](documentation/dev-handover/SKILL.md) | Soạn tài liệu bàn giao từ thay đổi và kết quả kiểm tra |

Nhóm `development` cần thêm `dev-context` và `dev-design-analysis` cho workflow. Với `DEV` bằng `be`, `backend`, `full-stack` hoặc `data-engineering`, nhóm này tự thêm `dev-database`. Có thể chọn riêng `database` và để trống `DEV`. Để cài riêng nhóm khác như `operations documentation`, để trống `DEV`.
