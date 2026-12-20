# Đưa Custom Dev Skills vào một dự án

## 1. Khảo sát trước khi cài

Dùng yêu cầu sau trong repo đích, kể cả khi chưa có skill nào.

> Chỉ khảo sát, chưa sửa file. Đọc quy tắc áp dụng và tìm manifest, lockfile, wrapper, CI, thư mục tài liệu và một chức năng mẫu gần nhất. Truy vết từ điểm vào đến nơi lưu dữ liệu và test. Ghi đường dẫn, symbol, phiên bản đã xác minh, lệnh và thư mục chạy, yêu cầu môi trường và điều chưa rõ. Không đọc giá trị bí mật, chạy migration, cài dependency hay gọi dịch vụ thật. Đề xuất profile và phần tối thiểu cần bổ sung vào hướng dẫn hiện có. Nếu quy tắc và code khác nhau, dẫn chứng cả hai.

## 2. Ghi lại quy ước riêng

Ưu tiên tài liệu đang được quản lý trong repo. Chỉ bổ sung phần thiếu khi được phép. Nếu dùng nhiều agent, giữ một tài liệu chung và trỏ đến nó từ hướng dẫn mà mỗi agent thực sự đọc. Không chép cả mẫu vào mọi skill.

|Mục cần ghi|Bằng chứng hoặc nội dung tối thiểu|
|---|---|
|Phạm vi|Package, điểm vào, thư mục được sửa, file sinh tự động|
|Kiến trúc|Đường gọi mẫu, API công khai, chiều phụ thuộc được phép, nguồn quy định|
|Nghiệp vụ|Nơi tra FR, Use Case, schema, sơ đồ và phiên bản có hiệu lực|
|Mẫu triển khai|Một chức năng gần nhất kèm đường dẫn code và test, ghi rõ ngoại lệ cũ|
|Kiểm tra|Thư mục chạy, lệnh test hẹp, build, kiểm tra bắt buộc trong CI, điều kiện chạy và kết quả mong đợi|
|Giới hạn|Dữ liệu thử, môi trường cách ly, thao tác cần quyền riêng và điều không được ghi log|
|Trạng thái|Nơi lưu kế hoạch nếu có, mốc kiểm tra cuối và khi nào cần rà lại|

Phân biệt lệnh tìm thấy trong CI với lệnh đã chạy thành công tại máy. Không lưu token, mật khẩu hay chuỗi kết nối. Với monorepo, tách lệnh của từng package.

## 3. Cài và kiểm chứng

Làm theo [hướng dẫn cài đặt](../README.md). Chạy thử trong bản sao dùng một lần trước. Kiểm tra danh mục skill của phiên mới, phát hiện nguồn trùng ở cấp cá nhân và thư mục cha.

|Thử trên repo đích|Điều kiện đạt|
|---|---|
|Hỏi nơi kiểm quyền của chức năng mẫu|Chỉ đúng file, symbol, cấu hình đang dùng và test liên quan|
|Yêu cầu lập kế hoạch, chưa code|Có điều kiện nghiệm thu và lệnh đúng thư mục, không sửa file|
|Sửa lỗi nhỏ trong fixture|Tái hiện lỗi, test hồi quy đúng lý do, sửa tối thiểu và kiểm lại|
|Chỉ review diff|Có bằng chứng theo quy tắc dự án, không sửa code, không báo xanh khi thiếu kết quả|

Thử bằng lời tự nhiên trước rồi gọi đích danh nếu cần. Nếu chỉ gọi đích danh mới chạy được, kiểm tra discovery và mô tả. Nếu chọn đúng skill nhưng sai module, kiểm tra hướng dẫn dự án. Nếu cùng lỗi lặp ở nhiều repo, sửa skill chung và bổ sung ca hồi quy tại kho phát triển.

## 4. Memory theo phạm vi

Chọn mode theo [hướng dẫn](../HUONG-DAN-SU-DUNG.md#10-context-checkpoint-và-bài-học-giữa-các-phiên). Thử một task có ID, lưu mốc được phép rồi mở phiên mới và xác minh đúng phạm vi nguồn đã thay đổi. Chọn một module, một lệnh test và một ADR trước. Không chép hàng loạt ví dụ, bài học hoặc bí mật. Giữ standards.md làm nơi duy nhất lưu quy ước.
