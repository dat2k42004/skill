# Ưu tiên mở rộng

P0 đã có trong gói hoặc công cụ phát triển. P1 ưu tiên sau pilot. P2 chỉ tách khi có tình huống lặp và kiểm thử riêng. Tên công nghệ trong bảng là ví dụ theo dự án.

|Năng lực|Biểu diễn và ưu tiên|Tiêu chí kiểm hoặc lý do|
|---|---|---|
|Refactor|P0 chế độ implementation|Giữ contract bằng test đặc trưng trước và sau.|
|Kiểm kiến trúc|P0 review và luật import của repo, P1 checklist|Đối chiếu dependency với quy tắc của chính dự án.|
|Security audit|P0 rà diff, P2 quy trình riêng cho rà soát phòng thủ có phạm vi|Cần ranh giới tin cậy, bằng chứng quyền truy cập và kế hoạch khắc phục.|
|Performance|P0 review, P1 checklist đo|Cùng dữ liệu, tải và cấu hình trước và sau, tránh kết luận từ cảm giác.|
|Backend, API contract|P0 reference backend|Test schema, lỗi, quyền và tương thích consumer.|
|DB migration|P0 checklist, P1 ứng viên skill độc lập|Cần dry-run trên dữ liệu cô lập, thứ tự backfill, xác minh và phục hồi.|
|DB optimization|P1 reference theo hệ quản trị|So execution plan và cardinality, đo chi phí ghi.|
|Frontend, test UI và tích hợp API|P0 reference frontend, dùng chung testing|Kiểm trạng thái, stale response, bàn phím, lỗi mạng và contract.|
|Pipeline, data modeling, data quality|P0 reference data-engineering, P1 test template|Kiểm grain, duplicate, late data, tính lặp và đối soát.|
|SQL và dbt|P0 reference data-engineering, P1 tài liệu dialect theo dự án|So incremental với full trên tập nhỏ, bảo đảm target an toàn.|
|Git và worktree|P0 quyền của dự án, P2 checklist|Không tự đổi branch hay xóa dữ liệu chưa commit.|
|Observability, CI/CD và deployment|P0 reference devops, P2 quy trình chuẩn bị phát hành nếu cần|Bằng chứng job lỗi, tín hiệu dừng và phục hồi. Phát hành cần quyền độc lập.|
|Dependency management|P0 implementation và review, P1 checklist|Kiểm lockfile, API thay đổi, giấy phép, phạm vi và hồi quy.|
|Đổi PDF, DOCX, XLSX sang Markdown|P1 adapter converter tùy chọn|Giữ trang, bảng và tham chiếu sơ đồ gốc. Kiểm chất lượng trích xuất trước khi tin.|
|Lập danh mục, tìm file và tìm nội dung|P0 tìm theo symbol, P1 công cụ index tài liệu|Giới hạn thư mục, loại bí mật, lưu vị trí nguồn. Đo số lần đọc trước khi thêm index.|
|Cache chuyển đổi|P1 script theo SHA-256 nội dung, phiên bản converter và tùy chọn|Loại cache khi đổi bất kỳ đầu vào, không đẩy dữ liệu riêng vào Git.|
|Kiểm chất lượng và thử skill|P0 validator, unittest, fixture, P1 chạy nhiều agent|Đo cả chọn nhầm và bỏ sót. Không suy hành vi từ cú pháp.|
|Theo dõi upstream|P0 lock và kiểm Git cục bộ, P1 báo cáo diff theo ma trận|Chỉ tiếp nhận thay đổi đã review. Không tự đồng bộ.|

Thứ tự pilot đề xuất là Core trên repo nhỏ, Full-stack có tài liệu chéo, rồi Data Engineering có job chạy lặp. Đánh giá lại P1 từ các lỗi thu được. Tách extension thành skill chỉ khi có trigger khác biệt, đầu ra riêng, ca âm và ca dương, không tranh quyền với workflow hiện có.
