# Kiến trúc và trình tự triển khai 0.1.0

Chọn một bộ Markdown chuẩn, tám chủ sở hữu nghiệp vụ và bộ đóng gói Python 3.12+ dùng thư viện chuẩn. Tiếng Anh cho hướng dẫn agent để dùng chung, tiếng Việt cho vận hành. Một skill lớn sẽ luôn mang theo workflow thừa. Tách nhỏ hơn theo framework làm tăng số mô tả phải chọn và phát sinh hai quy trình implementation. Tám skill giữ được sự phân biệt giữa phân tích bằng chứng thiết kế, lập kế hoạch và thay đổi code. Thư mục agent cụ thể chỉ xuất hiện ở công cụ cài.

1. Khóa nguồn và đối chiếu ma trận trước khi viết. Không chạy plugin, script hay hook từ nguồn.
2. Viết từng skill, kiểm tra tác vụ dương và âm. Workflow trỏ một chiều tới chuyên môn. Implementation và debugging dùng chung testing. Không có đường gọi ngược.
3. Chọn profile, ghép checklist tùy lĩnh vực vào references của implementation và thêm liên kết khi build. Cùng một nội dung cho mọi agent. Không tạo bản sao skill riêng cho từng nền tảng.
4. Kiểm đầu vào và đồ thị, đóng gói file cho phép theo thứ tự cố định, kèm NOTICE, phiên bản và hash. Toàn bộ bước này độc lập checkout nguồn.
5. Kiểm thử cài trong thư mục tạm và đối chiếu từng byte. Chỉ phân phối sau khi review hành vi, không tự push hay phát hành.

|Cơ chế|Chi phí thực thi|Bảo trì và rủi ro|
|---|---|---|
|Nhánh runtime|Checkout hoặc fetch thêm|Dễ lẫn nhánh, phải đồng bộ lịch sử và kiểm soát quyền ghi.|
|ZIP phiên bản theo profile, mặc định|Sao chép cục bộ một lần, không cần Git lúc cài|Tái lập và rà file được. Cần giữ gói cùng hash tin cậy và chủ động nâng cấp.|
|Repo runtime sinh tự động|Thêm CI và luồng đồng bộ|Tách quyền đọc tốt nhưng thêm credential ghi và nguy cơ lệch phiên bản.|
|Submodule runtime|Gitlink chốt commit, cần init ở mỗi clone|Hợp cho nguồn nghiên cứu. Trỏ vào kho phát triển sẽ mang theo file thừa và phụ thuộc Git.|
|Installer theo profile kết hợp ZIP|Kiểm tra hash và xung đột trước khi ghi|Tốn thêm công cụ Python trên máy cài. Không cần Python khi agent đọc Markdown. Đồng bộ tự ghi đè có thể phá bản sửa cục bộ nên không hỗ trợ.|

Profile là đầu vào build. Gói chỉ chứa nội dung đã chọn và metadata, tách khỏi tools, evals, authoring và upstream. Cài mới hoặc xác minh đúng bản, không đồng bộ nền. Quy tắc dự án vẫn có hiệu lực khi skill chưa được nạp. Việc chọn skill là quyết định của agent, không có hook cưỡng chế. Không thể vô hiệu hóa plugin cá nhân đã có từ một gói cấp dự án.
