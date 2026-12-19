# Quy ước biên soạn

Từ 0.6.0 đặt mỗi skill trong đúng một thư mục `skills/<nhóm>/dev-<tên>/`. Khi thêm skill, cập nhật `GROUPS` trong [bindings.py](../tools/bindings.py), [bảng công việc](../skills/README.md), điều kiện điều phối, danh sách phụ thuộc và ca kiểm thử. Công cụ build bỏ tầng nhóm khi tạo ZIP để giữ nguyên đường dẫn biên nhận và discovery của agent.

Từ 0.4.0, [binding](decisions/004-distribution.md) là bắt buộc cho từng điểm vào. Chỉ viết điều kiện chọn, ghép bước và giới hạn đặc thù ngoài khối routes. Không sửa thủ công nội dung sinh từ sáu nguồn. Reference được đọc theo tình huống. Không thêm metadata binding vào prompt. Hướng dẫn cần viết lại phải có `derived_from`. Nhánh ngắn dùng `inline`. Mỗi nhánh chỉ dựa trên một nguồn chính.

Áp dụng [Agent Skills Specification](https://agentskills.io/specification). Dự án chọn tập con hẹp hơn để kiểm định bằng thư viện chuẩn. SKILL.md mã hóa UTF-8, dùng LF. Frontmatter gồm đúng name rồi description, cách nhau bằng dòng mới, description viết dưới dạng chuỗi JSON có dấu ngoặc kép, hợp lệ trong YAML. Tên trùng thư mục, dạng dev- với chữ thường ASCII, số, dấu gạch ngang đơn, tổng tối đa 64 ký tự. Description nêu đúng đối tượng và thời điểm sử dụng, tối đa 1024 ký tự. Phần thân dùng Markdown tiếng Anh. Không cần cấu hình giao diện riêng.

- Mỗi skill có một sản phẩm quan sát được. Tạo ca dễ chọn nhầm trước khi thêm skill. Không thêm chỉ vì đổi ngôn ngữ hay framework.
- Viết đường dẫn Markdown nội bộ dạng `[tên](references/ten-file.md)` ngay trong SKILL.md tại bước cần đến. Runtime phiên bản này chỉ cho Markdown và một cấp references. Chưa có script runtime cần quyền thực thi. Nếu cần sau này, mở rộng allowlist kèm test, quyền và điều kiện chạy rõ ràng.
- Tên dev-* trong thân bài và reference là cạnh phụ thuộc. Không nhắc tên skill khác để minh họa. Dùng tên đúng khi cần chuyển giao. Kiểm tra đồ thị sau khi bỏ skill tùy chọn. Mô tả hoặc thân bài giống hệt sau chuẩn hóa khoảng trắng và hoa thường bị chặn. Trùng ý nghĩa, đường dẫn viết tự do và hành vi tự gọi bằng ngôn ngữ tự nhiên vẫn cần review.
- Ưu tiên mô tả ngắn, tham chiếu đúng điểm. Không phụ thuộc hook, lệnh gọi riêng, đường dẫn cố định, upstream hoặc hành động có tác dụng phụ để bắt đầu.
- Dùng một ca dương và một ca âm theo [bộ đánh giá](../evals/README.md). Với thay đổi rủi ro cần kiểm độc lập trên tình huống thật hoặc fixture cách ly. Cập nhật phiên bản nếu payload khác.

Từ 0.5.0 [quy tắc phản biện chung](engineering-principles.md) được sinh vào từng điểm vào. Xem [các nhóm bổ sung](decisions/005-groups.md).

## Ranh giới cần review thủ công

|Skill|Đầu ra cần kiểm|Tình huống không mở rộng|
|---|---|---|
|dev-workflow|Lộ trình tối thiểu, trạng thái chuyển giao|Việc một bước|
|dev-context|Bản đồ file, symbol, phiên bản và giả định|Không sửa quy tắc dự án|
|dev-design-analysis|Quy tắc kèm nguồn, điểm chặn|Không tái thiết kế|
|dev-planning|Task có thứ tự, điều kiện và cách đo|Không ghi code hay kế hoạch trùng|
|dev-implementation|Lát cắt chạy được, kiểm chứng|Không làm thêm tính năng|
|dev-testing|Ca kiểm tra và kết quả thực|Không sửa production khi chỉ hỏi test|
|dev-debugging|Nguyên nhân và bằng chứng hồi quy|Không sửa nếu chỉ hỏi nguyên nhân|
|dev-review|Finding có tác động và trạng thái nghiệm thu|Không sửa diff|
