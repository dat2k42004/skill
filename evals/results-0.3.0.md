# Kiểm tra Custom Dev Skills 0.3.0 · 19/12/2026

Đã chạy trên Windows trong workspace. Giữ [kết quả 0.2.0](results-0.2.0.md) để so sánh.

- `python tools/validate.py --upstream` xác nhận hai checkout khớp commit khóa, 28 liên kết và sáu profile hợp lệ. Core có tám điểm vào, 29 hướng dẫn và 24 bản lưu.
- `python -m unittest discover -s evals -v` đạt 25/25. Kiểm byte nguồn và đoạn trích, thay đổi trái phép, nhánh trùng, sai vai trò, build lặp lại, bỏ skill, cài trong fixture, kiểm drift và phục hồi sau lỗi ghi.
- quick_validate.py của skill-creator xác nhận cả tám SKILL.md hợp lệ. Đã tạo sáu gói cục bộ bằng `python tools/build-release.py`.

## Chi phí hướng dẫn

Chạy `python tools/measure.py dist/custom-dev-0.3.0-core.zip` với tiktoken o200k_base. Tổng token từng file được chọn, tính cả YAML file đã mở. Loại assets, mã dự án, tin nhắn, công cụ và chi phí host. Giả định đã biết lệnh test trong các ca liên quan.

|Phần đọc|0.2.0|0.3.0|
|---|---:|---:|
|YAML của tám skill|255|255|
|Tám SKILL.md|2.156|1.801|
|Tra code|239|296|
|Lập kế hoạch cơ bản|185|601|
|Review diff|344|531|
|Lỗi chập chờn|581|581|
|Đối chiếu thiết kế|409|416|
|Thêm tính năng kèm TDD|578|788|
|Sửa lỗi logic kèm TDD|700|1.306|
|Chỉ chạy test|Chưa đo|356|
|Thiết kế test|Chưa đo|709|

Tổng văn bản hướng dẫn Core gồm cả references là 7.644 token. Quy tắc tùy chọn cho Codex thêm 100 token khi được nạp. File đầu vào gọn hơn nhưng một số tác vụ đọc nhiều hơn do dùng hướng dẫn chi tiết. Đây là phép đo tĩnh. Chưa đo độ trễ, token thực tế, tỉ lệ tự chọn đúng trên từng ứng dụng hay mức tương đương với plugin gốc. Các thử nghiệm hành vi phiên bản trước chỉ áp dụng cho phiên bản đó.
