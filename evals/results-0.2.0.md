# Kiểm tra Custom Dev Skills 0.2.0 · 19/12/2026

Windows, Python 3.14.4. Đối chiếu [bản 0.1.0](results-0.1.0.md). Đã thử trong workspace, không cài vào dự án thật.

## Nội dung và phân phối

- `python tools/validate.py --upstream` đối chiếu 21 binding từ 16 skill nguồn, 8 skill custom, 6 profile và hai submodule. Core có 14 reference gồm 13 đoạn nguồn và một mẫu truy vết. Gói Full-stack thêm 2 checklist. Mỗi skill có đoạn chính từ nguồn.
- `quick_validate.py` của skill-creator đạt 8/8. PyYAML chỉ phục vụ bước kiểm riêng này.
- `python -m unittest discover -s evals -v` đạt 22/22. Kiểm nguồn bằng cách so đoạn thực trong ZIP với dòng tương ứng ở hai checkout, thử nguồn sai, sai khoảng dòng, bỏ skill tùy chọn, bảo toàn quy tắc cũ và chỉ tạo quy tắc khi bật tùy chọn. Bao gồm hai test minh họa hoàn điểm từ bản trước. Các ca này không đo hành vi chọn skill của model.
- `python tools/build-release.py` chạy được cho sáu profile. Đã thử preview, cài và --check với --with-routing trên fixture Core. Đã sửa lỗi ký tự mũi tên khi xuất quy tắc qua console Windows. Sau khi đánh giá đã dọn fixture.

## Kiểm tra lựa chọn với hai phiên độc lập

Phiên 1 chỉ nhận tên và mô tả của bản cài Core. Cả 9 lựa chọn khớp dự kiến khi yêu cầu chọn một skill đầu tiên hoặc bỏ qua. Đây là thử nghiệm phân loại có hướng dẫn, chưa phải tỷ lệ thành công trên sản phẩm.

|Prompt rút gọn|Kết quả|
|---|---|
|Chỉ kiểm tra diff|dev-review|
|Tìm nguyên nhân và sửa lỗi ghi trùng đơn|dev-debugging|
|Viết test biên, giữ nguyên hàm|dev-testing|
|Chỉ lập kế hoạch xuất đơn|dev-planning|
|Code task 3 theo kế hoạch|dev-implementation|
|Từ hồ sơ đến kế hoạch, coding và nghiệm thu|dev-workflow|
|Locate the handler that calculates tax and its tests|dev-context|
|Đối chiếu class diagram và use case|dev-design-analysis|
|Sửa typo README|Bỏ qua|

Phiên 2 được hướng dẫn đọc quy tắc dự án mẫu và tự chọn file theo từng yêu cầu. Agent báo các file sau và trả kết quả phù hợp.

|Yêu cầu|Skill và reference|Quan sát|
|---|---|---|
|Sửa câu tiếng Anh|Không dùng skill|Chỉ sửa sleeping.|
|FR-42 và UC-7 khác mốc hoàn ngày 30|design-analysis, trace|Nêu đúng ranh giới, yêu cầu chốt phần bị ảnh hưởng.|
|Review UI import DB nội bộ và chốt nghiệm thu|review, architecture, acceptance|Phân biệt import với bằng chứng gọi DB, không kết luận hoàn thành khi thiếu CI.|
|Lỗi chỉ xảy ra khi chạy chung test|debugging, intermittent|Đề xuất kiểm trạng thái dùng chung và cô lập thứ tự trước khi đổi concurrency, không sửa code.|

## Đo văn bản tĩnh

Dùng tiktoken 0.14.0, bảng mã o200k_base. Chạy `python tools/measure.py dist/custom-dev-0.2.0-core.zip` trong môi trường có tiktoken. Có thể cần tải bảng mã lần đầu. Không cần thư viện này khi sử dụng skill. Công cụ đếm riêng từng file UTF-8 rồi cộng, bao gồm YAML của file đã mở. Không cộng thêm metadata toàn bộ danh mục vào các ca bên dưới. Khi so sánh hai bản, tải cùng nhóm file nếu cả hai có đủ.

|Phần đọc|0.1.0|0.2.0|
|---|---:|---:|
|Tổng 8 YAML|344|255|
|Tổng 8 SKILL.md|2.839|2.156|
|Toàn bộ Markdown của bộ Core|3.047|4.297|
|Lập kế hoạch cơ bản|326|185|
|Tra codebase|318|239|
|Review thông thường|397|344|
|Phân tích nhiều tài liệu kèm trace|555|409|
|Thêm tính năng, đã biết runner, implementation + testing|721|578|
|Sửa lỗi, đã biết runner, debugging + testing|729|700|
|Lỗi chập chờn gồm intermittent|Không có reference|581|
|Review ranh giới và nghiệm thu|Không có reference|656|
|Quy tắc tùy chọn --with-routing cho Codex|Chưa có|100|

Nếu nạp toàn bộ file, 0.2.0 tốn nhiều token hơn. Không pre-load references. Hướng dẫn chọn bổ sung có chi phí mỗi lần host đưa nó vào ngữ cảnh. Lựa chọn tối giản là discovery theo metadata. Các số này không đo token hóa riêng của từng host, cache, system prompt, trả lời, số lượt gọi công cụ hoặc độ trễ. Chưa chứng minh mức tối thiểu toàn cục. Chưa chạy đối chứng bốn nhóm, Linux, end-to-end trong ứng dụng Codex, Antigravity, Claude Code hay Cursor. Không suy hiệu suất thực tế từ phép đo tĩnh.

## SHA-256 bản build

|Profile|SHA-256|
|---|---|
|core|02d399c44e37697f8a4c24ae3f5b1a24485c7ce275d06d4a8f470cffd469f530|
|backend|e976ef7a69b802382b610360124fe74a0702fe37697221d1388d81136f0f8a65|
|frontend|0fe5ce62bf4e06a68bd0a6177ef798f8fd455013c086defb1aaf05c9b37e9c66|
|full-stack|1bb5ad3aedbabf68fa0b2cdd909e7b0e6d8d7080562c804d511336c99ddac5aa|
|data-engineering|894f1abe3fb198f4a678e9c64ba4abe717c7e6a5dbd50a9d5d795efafb520dbf|
|devops|4f9062e99b8d225fb129b3b0f359663534af55232ba6a129bd849c5960570b5c|
