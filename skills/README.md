# Chọn skill theo công việc

Điền tên các nhóm cách nhau bằng khoảng trắng vào biến `SKILL_GROUPS` trong [file cài đặt](../HUONG-DAN-SU-DUNG.md). Bản cài trong dự án giữ cấu trúc `skills/dev-*/SKILL.md` để agent tìm thấy từng skill.

| Nhóm | Skill | Khi cần |
|---|---|---|
| analysis | [dev-context](analysis/dev-context/SKILL.md) | Tìm luồng code, điểm vào, test và quy ước hiện tại |
| analysis | [dev-design-analysis](analysis/dev-design-analysis/SKILL.md) | Đối chiếu tài liệu BA với hành vi hệ thống, chỉ ra mâu thuẫn |
| analysis | [dev-qa-triage](analysis/dev-qa-triage/SKILL.md) | Kiểm chứng báo lỗi của QA, phân biệt lỗi và yêu cầu mới |
| analysis | [dev-clarify](analysis/dev-clarify/SKILL.md) | Hỏi đáp để chốt quyết định trước khi lập kế hoạch |
| architecture | [dev-solution](architecture/dev-solution/SKILL.md) | So sánh phương án kiến trúc và giới hạn hệ thống |
| architecture | [dev-code-standards](architecture/dev-code-standards/SKILL.md) | Chọn mẫu code, ranh giới module và quy tắc kiểm tra |
| development | [dev-workflow](development/dev-workflow/SKILL.md) | Điều phối công việc qua nhiều bước |
| development | [dev-planning](development/dev-planning/SKILL.md) | Chia việc theo file, phụ thuộc và nghiệm thu |
| development | [dev-implementation](development/dev-implementation/SKILL.md) | Triển khai thay đổi đã chốt |
| development | [dev-testing](development/dev-testing/SKILL.md) | Thiết kế, viết hoặc chạy kiểm thử |
| development | [dev-debugging](development/dev-debugging/SKILL.md) | Tái hiện, khoanh vùng và sửa lỗi |
| development | [dev-review](development/dev-review/SKILL.md) | Rà soát diff và bằng chứng nghiệm thu |
| security | [dev-security](security/dev-security/SKILL.md) | Rà quyền, dữ liệu và cấu hình an toàn |
| ui-ux | [dev-ui-ux](ui-ux/dev-ui-ux/SKILL.md) | Thiết kế và đánh giá giao diện, trải nghiệm, khả năng tiếp cận |
| operations | [dev-release](operations/dev-release/SKILL.md) | Chuẩn bị triển khai, xác minh môi trường và phương án phục hồi |
| operations | [dev-operations](operations/dev-operations/SKILL.md) | Chẩn đoán sự cố và tối ưu tài nguyên |
| documentation | [dev-handover](documentation/dev-handover/SKILL.md) | Soạn tài liệu bàn giao từ thay đổi và kết quả kiểm tra |

Nhóm `development` cần thêm `dev-context` và `dev-design-analysis` cho workflow. Chọn chuyên môn bằng biến `DEV`. Để cài riêng nhóm khác như `operations documentation`, để trống `DEV`.
