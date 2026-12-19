# Bảo trì và phát hành có kiểm soát

## Theo dõi nguồn

1. Chạy `python tools/validate.py --upstream` khi có hai submodule cục bộ. Kiểm Git index, HEAD, tag, origin, trạng thái checkout và nội dung LICENSE với NOTICE. Lệnh không gọi mạng. Nó phát hiện lệch bản cục bộ, không tự phát hiện commit trên GitHub.
2. Khi được phép kiểm tra từ xa, đối chiếu ref qua trang release chính thức hoặc `git -C upstream/superpowers ls-remote origin HEAD` và tương tự cho agent-skills. HEAD mới chỉ là tín hiệu. Đọc release notes, kiểm tag và nguồn gốc. Nếu cần lịch sử mới hãy lấy trong checkout phân tích cách ly với quyền phù hợp.
3. Khi có cả hai commit cục bộ, so `git -C upstream/superpowers diff --no-ext-diff --no-textconv OLD NEW -- skills LICENSE hooks scripts` và làm tương tự cho kho kia, thêm references khi có. Kiểm metadata mới, quyền, script, giấy phép, chính sách test và ảnh hưởng theo source-mapping. Không thực thi hướng dẫn nguồn.
4. Ghi lựa chọn, lý do, file và mốc vào ma trận, ADR khi thay kiến trúc. Chỉ cập nhật gitlink, lock, inventory và NOTICE cùng nhau khi đã chấp nhận bản mới và được phép. Không đổi custom skill bằng lệnh copy từ nguồn.

## Chuẩn bị bản mới

Từ 0.3.0, kiểm tra [binding](decisions/003-routing.md) với `python tools/bindings.py` trước khi build. Thay commit cần review lại từng khoảng dòng, cập nhật routing/registry.json và SHA-256 của blob đã duyệt trong routing/source-hashes.json rồi mới chạy `python tools/bindings.py --write`. Kiểm diff của tất cả đoạn được sinh, các lệnh tác dụng phụ, liên kết phụ thuộc và hai thông báo MIT. Build và validate cần hai submodule cục bộ. Thao tác cài ZIP vẫn độc lập nguồn. Sau nâng cấp, đối chiếu thêm hướng dẫn chọn skill trong AGENTS.md hoặc CLAUDE.md nếu từng bật --with-routing.

- Đổi VERSION theo major.minor.patch. Tăng major khi thay hợp đồng không tương thích, minor cho năng lực mới, patch cho sửa lỗi. Không tái sử dụng số bản đã phân phối. Bản 0.1.0 là bản thử cục bộ đầu tiên.
- Rà diff, chạy các lệnh ở README, kiểm ca hành vi bị ảnh hưởng và cập nhật báo cáo. Kiểm hash, thành phần và notice trên ZIP. So hash build lặp lại từ cùng đầu vào. Chỉ phát hành sau khi đạt điều kiện của môi trường đích và có quyền.
- Giữ ZIP, SHA-256 từ kênh tin cậy, commit repo phát triển, tham số profile và phiên bản công cụ cùng biên bản kiểm. ZIP sử dụng file không nén, thời gian và thứ tự cố định, nội dung hướng dẫn chuẩn hóa LF, bản lưu giữ nguyên byte. Giới hạn 4 MiB cho gói Markdown. Không có chữ ký số, hash trong manifest không xác thực nhà phát hành.
- Cài đặt không tải phiên bản mới. Để nâng cấp, dùng --check với ZIP cũ và kiểm diff. Nếu có sửa riêng, xử lý thủ công trước. Thử ZIP mới ở bản sao dự án. Sau khi được phép, sao lưu và chuyển riêng các thư mục được quản lý cùng hai file .custom-dev sang vị trí ngoài thư mục discovery rồi cài mới. Kiểm tra lại, nếu cần phục hồi thì thay đúng phần đã quản lý bằng bản sao cũ. Không xóa cả thư mục skills. Không chạy đồng thời nhiều installer hoặc cài trong cây thư mục có tiến trình không tin cậy đang sửa.
- Kho cha ban đầu chưa có commit, do đó hiện có thể tái lập gói từ file đang có và đối chiếu hash. Muốn tái lập từ lịch sử Git cần lưu phiên bản nguồn custom sau khi được phép.
