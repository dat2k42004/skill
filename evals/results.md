# Kiểm tra 0.6.0 · 20/12/2026

- Windows, Python 3.14.4. `python tools/validate.py --upstream` xác minh 60 nhánh và sáu nguồn đã khóa. `python -m unittest discover -s evals -v` đạt 43/43. Đã thử chọn nhóm, chuyên môn, trùng đích agent, sai thư mục, biến trống, chỉnh sửa ngoài phần cấu hình và dừng trước khi ghi khi một đích bị chỉnh sửa.
- Bốn file chạy nhận cấu hình trực tiếp ở đầu file. Thử chạy không truyền tham số, kiểm tra các biến đã điền vẫn còn sau khi pull commit thay đổi công cụ và checklist.
- [Thử bốn file chạy](smoke_launchers.py) đạt trên Windows PowerShell và Ubuntu WSL. Git cục bộ, thư mục có khoảng trắng, submodule chưa khởi tạo, hai đích với ba tên agent. Lần xem trước giữ nguyên dự án. Lần ghi lấy commit mới, chạy bản công cụ mới, cập nhật checklist Backend và kiểm tra lại cả hai đích. Chưa thử pull từ GitHub vào dự án thật.
- Đối chiếu 13 gói 0.5.0 và 0.6.0. Đường dẫn và nội dung từng file runtime giống nhau. Manifest chỉ đổi phiên bản. Đã đối chiếu các ví dụ cấu hình ở mục 3 trong hướng dẫn với số skill trong gói build.

## Kiểm tra 0.5.0 · 20/12/2026

Windows. [Kết quả 0.4.0](results-0.4.0.md). Đã thử trong dự án tạm với AGENTS.md do trình cài tạo.

- Git báo sáu checkout đầy đủ, sạch và khớp gitlink. Đối chiếu từng byte 16 file Markdown và bốn giấy phép từ các nguồn mới với Git tại commit đã chọn.
- `python tools/validate.py --upstream` kiểm 60 nhánh, 53 file nguồn khóa SHA-256, 17 skill ở cả sáu profile với nhóm all. quick_validate.py của skill-creator xác nhận 17 điểm vào hợp lệ.
- `python -m unittest discover -s evals -v` đạt 35/35. Thử bản 0.4.0 → 17 skill → nhóm security và operations → tám skill → gỡ. Kiểm hash nguồn, giấy phép, thay đổi riêng, đường dẫn, khôi phục sau lỗi và tính lặp lại.
- Kiểm tra bằng hàm unpack của trình cài với 13 ZIP. Mỗi profile có gói mặc định 8 skill và nhóm all 17 skill. Backend với analysis, architecture, development và security có 13 skill.

## Ba lượt thử định tuyến độc lập

Mỗi agent nhận một tình huống tổng hợp và được hướng dẫn đọc AGENTS.md của một fixture Full-stack có đủ nhóm. Kết quả dựa trên câu trả lời và danh sách tài liệu agent báo đã đọc. Mục đích là đánh giá quyết định và định tuyến. Các ca này chưa kiểm chứng chạy ứng dụng hoặc triển khai thực.

| Đầu vào | Skill sau workflow | Kết quả |
|---|---|---|
| QA báo lỗi hoàn ngày 30, FR và UC mâu thuẫn, thiếu build và múi giờ | qa-triage, clarify | Giữ báo cáo mở, yêu cầu bằng chứng, đưa ra câu hỏi về quy tắc biên và mốc tính ngày trước khi lập plan |
| Đề xuất microservice dùng chung DB để xuất CSV và lấy tenant từ client | solution, code-standards, security, planning | Yêu cầu quyền được xác minh tại server, thử phương án trong module hiện tại trước, nêu ca cách ly tenant và đánh dấu thiếu dữ liệu tải |
| Form mất dữ liệu khi bị 403, staging thiếu cấu hình, p95 tăng ba lần | ui-ux, release, operations, handover | Dừng đề xuất lên production, tách bằng chứng từng môi trường, nêu cách kiểm giao diện, so sánh tải, điều kiện phục hồi và bàn giao |

## Chi phí đọc tĩnh

`python tools/measure.py dist/custom-dev-0.5.0-full-stack-groups-all.zip` với o200k_base. Tổng YAML của 17 skill là 550 token. Khối AGENTS.md tùy chọn cho Codex là 184 token. Mỗi hàng sau tính một SKILL.md và một hướng dẫn, chưa cộng prompt, mã nguồn, công cụ hay các bước khác.

| Nhánh | Token |
|---|---:|
| clarify / round | 326 |
| qa-triage / verdict | 357 |
| solution / boundary | 399 |
| code-standards / standard | 381 |
| security / baseline | 337 |
| ui-ux / screen | 362 |
| release / rollout | 326 |
| operations / incident | 346 |
| handover / delivery | 321 |

Đây là các đường đọc cố định. Chưa đo độ trễ hay chi phí đầy đủ của phiên trên từng IDE.
