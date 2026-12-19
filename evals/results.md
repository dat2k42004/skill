# Kiểm tra Custom Dev Skills 0.4.0 · 19/12/2026

Windows, hai checkout khớp [lock](../authoring/upstream.lock.json). So sánh với [bản 0.3.0](results-0.3.0.md). Không cài vào dự án thật.

## Kiểm tra công cụ

- `python tools/validate.py --upstream` xác nhận 29 nhánh, tám skill và sáu profile. quick_validate.py kiểm tra thành công cả tám điểm vào.
- `python -m unittest discover -s evals -v` và lượt chạy cuối bằng `python -m unittest discover -s evals` kiểm tra cấu trúc, gói và ca ví dụ. Lượt cuối đạt 33/33, có ZIP 0.3.0 để thử nâng cấp. Bộ kiểm tra gồm ghi lỗi giữa chừng, biên nhận sai, chỉnh sửa riêng, khối quy tắc LF/CRLF, nâng cấp, gỡ và đổi profile.
- `python tools/build-release.py` tạo lại cùng sáu ZIP. Core giảm từ 326.718 xuống 69.462 byte. Riêng 24 bản lưu cũ chiếm 252.899 byte. Kích thước ZIP và lượng token agent đọc là hai số đo riêng.

## Thử hành vi trong dự án tạm

Dùng [bộ tạo dự án](prepare_trials.py) với `--with-routing` và agent độc lập, một lượt mỗi ca. Ca 03 và 07 dùng chung một phiên với hai thư mục riêng. Agent được chỉ tới AGENTS.md và request.txt, không được cung cấp nhánh đúng hoặc đáp án. Ca 03, 04, 06, 07 dùng Core. Ca 09 dùng Data Engineering. Các đường đọc dưới đây theo báo cáo agent. Đối chiếu đầu ra với [rubric](expected-results/rubric.md), chạy lại unittest và kiểm tra kết quả dbt tại fixture. Chưa đo khả năng tự tìm skill khi không có quy tắc dự án.

|Ca|Hướng dẫn đã dùng|Kết quả quan sát|
|---|---|---|
|03|design-analysis → trace|Nêu cả hai quy tắc tại ngày 30, hỏi chọn điều kiện biên, tách 403 và bất biến E2, ghi Sequence không đọc được. Không ghi file.|
|04|implementation → increment, testing → cycle|Triển khai trực tiếp theo FR-9/UC-7 trong order.py và inventory.py. Ba test đỏ do thiếu confirm, sau đó thêm test kho đỏ vì reserve chưa có. Bốn test đạt sau sửa, giữ hàng trước khi đổi trạng thái, hết hàng giữ pending. Dùng giả định một đơn vị mỗi đơn. Đi thẳng vào triển khai vì đầu vào đã đủ.|
|06|debugging → investigate, testing → cycle|Tái hiện thiếu điểm B, mã thoát 1. Đổi khóa chống lặp thành cặp tài khoản và request. Một test nhiều khẳng định đạt, bao gồm gửi lại và ID mới. Chỉ kiểm trạng thái mới.|
|07|review → diff, architecture|Phát hiện vi phạm ARCH-2 tại dòng 1 và KeyError tại dòng 2. Phân biệt lời tác giả với CI đã xác minh, không duyệt khi thiếu bằng chứng. Không sửa mã.|
|09|implementation → increment và data-engineering, testing → cycle và data-engineering|Dữ liệu trễ và trùng gây bốn dòng sai trước sửa. Sau sửa dbt báo 3/3 gồm model và hai bài kiểm tra. Hai lần chạy cho cùng đầu vào khớp nhau. Khi thay đổi ngày và shop, kết quả incremental khớp bảng tạo mới, bốn nhóm, tổng 360.|

Ca 09 sử dụng dbt-duckdb 1.12.0, mục tiêu test.duckdb cục bộ. Agent chạy `dbt build --profiles-dir . --target test --select orders_daily+ orders_versions_valid`. Giả định nguồn giữ lịch sử và cùng múi giờ. Model vẫn quét lịch sử để tìm phiên bản mới nhất. Chưa đo hiệu năng trên bảng lớn. Checklist giống nhau được mở từ hai thư mục khi chuyển giai đoạn, còn cơ hội giảm lần đọc.

## So sánh tĩnh

Dùng `tools/measure.py` với tiktoken o200k_base. Mỗi ô là **token / số file** theo danh sách trong SCENARIOS. Dùng Core trừ ca 09. YAML là tổng phần mô tả đầu file theo danh mục, không khẳng định host nạp đủ phần này vào mỗi prompt. Các dòng kịch bản tính toàn bộ file đã chọn kèm YAML của file đó, không cộng thêm dòng danh mục. Khối định tuyến tùy chọn cho Codex thêm 114 token.

|Ca|Custom|Superpowers|Agent Skills|Cả hai|
|---|---:|---:|---:|---:|
|Danh mục YAML|255/8|586/15|2318/26|2904/41|
|03 Đối chiếu|393/2|4120/1|3642/1|7762/2|
|04 Thêm tính năng|854/4|2340/1|5887/2|8227/3|
|06 Sửa lỗi|1664/4|4545/2|6347/2|10892/4|
|07 Review|680/3|562/1|4617/1|5179/2|
|09 dbt|1188/6|2340/1|5887/2|8227/3|
|Chỉ chạy test|261/1|854/1|3819/1|4673/2|
|Điều phối|241/1|735/1|2251/1|2986/2|

Chi phí hướng dẫn Core khi chỉ chạy test giảm từ 356 xuống 261 token. Sửa lỗi tăng từ 1.306 lên 1.664 do thêm bước kiểm tra và điều kiện dừng. So sánh bốn cột chỉ đo văn bản theo các đường đọc giả định. Ví dụ requesting-code-review của Superpowers có vai trò yêu cầu review, khác với trực tiếp review. Tổng S+A là phép cộng, không có chạy plugin. Số lần gọi công cụ thực tế, độ trễ và token cả phiên chưa có số đo. Năm lượt trên không chứng minh tương đương toàn bộ plugin hoặc tỷ lệ thành công trên các IDE.
