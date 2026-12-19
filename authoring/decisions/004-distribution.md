# 004 · Đóng gói hướng dẫn đã duyệt và quản lý cài đặt

Từ phiên bản 0.4.0, thay [003](003-routing.md). [Registry](../../routing/registry.json) xác định thứ tự, điều kiện và vai trò. [Catalog](../../profiles/catalog.json) chọn checklist và chủ sở hữu. Quy tắc đầu tiên khớp được ưu tiên, sau đó dùng default. Aid chỉ giải quyết thông tin thiếu trong phạm vi cho phép.

|Kiểu|Cách kiểm chứng|Đánh đổi|
|---|---|---|
|Trích nguyên văn theo dòng|Kiểm blob tại commit khóa, SHA-256 và nội dung trích đã sinh|Dễ đối chiếu nhưng cần duyệt lại khi nguồn đổi|
|custom kèm derived_from|Đối chiếu commit, đường dẫn, hash nguồn và hash nội dung đầu ra riêng|Viết mạch lạc, loại được thao tác vượt quyền. Vẫn cần review ngữ nghĩa|
|project|Tài liệu do dự án tự viết, hiện có trace|Không gán nhầm nguồn ngoài cho quy tắc riêng|

Dùng kiểu custom cho route, run, execute, tracing, clarify, scope và diff. Route và run nằm trực tiếp trong SKILL.md để bỏ lượt đọc riêng. Chọn cách này vì tiêu đề Markdown có thể trùng, thay đổi hoặc chứa cả bước sửa file không được phép. Chưa hỗ trợ trích theo tiêu đề. Khi đổi commit cần duyệt lại trường derived_from. Không sửa các đoạn được sinh bằng tay.

Công cụ build kiểm tra nguồn trong repo phát triển. Bản cài giữ SHA-256 và thông tin xuất xứ, bỏ toàn bộ assets. Khi cần kiểm toán nguyên văn phải có blob Git đã khóa. ZIP 0.3.0 vẫn được kiểm theo cơ chế cũ để nâng cấp. Danh mục xung đột lấy từ cây Git ở hai commit, gồm 41 mục với 40 tên phân biệt. Công cụ không quét mọi plugin hay cấu hình của agent.

Đổi gói và gỡ dựa trên biên nhận, kiểm đường dẫn và nội dung trước khi ghi. File gốc được đổi tên tạm để khôi phục nếu ghi lỗi. Chọn dừng khi phát hiện chỉnh sửa riêng thay cho cung cấp chế độ ép ghi. Không bảo đảm nguyên tử khi mất điện, khi có tiến trình khác cùng sửa hoặc khi biên nhận bị giả mạo. Chỉ dùng trong dự án tin cậy. Với kho không chắc chắn, đối chiếu gói cũ có SHA-256 tin cậy trước khi thay đổi.

Kiểm tra hình thức phát hiện bước nhảy số, đoạn quá ngắn, dấu hai chấm ở cuối và một số thuật ngữ thiếu giải thích. Kiểm tra này không xác nhận mọi hướng dẫn đều hoàn chỉnh hay agent sẽ chọn đúng nhánh. Xem [kết quả](../../evals/results.md).
