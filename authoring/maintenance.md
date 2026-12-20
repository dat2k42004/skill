# Bảo trì và phát hành có kiểm soát

## Theo dõi nguồn

Xem [quy ước 0.5.0](decisions/005-groups.md). Dùng `git submodule status` để xem sáu gitlink. Rà lại cả `derived_from.commit` khi nguồn đổi và `license_sha256` nếu có. Khi phát hành bộ skill, đưa .gitmodules, gitlink, lock, hash, registry, NOTICE và phần code tương ứng vào cùng thay đổi của kho cha.

1. Chạy `python tools/validate.py --upstream` khi có sáu submodule cục bộ. Kiểm Git index, HEAD, tag nếu có, origin, trạng thái checkout và nội dung LICENSE với NOTICE. Lệnh không gọi mạng. Nó phát hiện lệch bản cục bộ, không tự phát hiện commit trên GitHub.
2. Khi được phép kiểm tra từ xa, đối chiếu ref qua trang release chính thức hoặc `git -C upstream/superpowers ls-remote origin HEAD` và tương tự cho các thư mục trong upstream. HEAD mới chỉ là tín hiệu. Đọc release notes, kiểm tag và nguồn gốc. Nếu cần lịch sử mới hãy lấy trong checkout phân tích cách ly với quyền phù hợp.
3. Khi có cả hai commit cục bộ, so `git -C upstream/superpowers diff --no-ext-diff --no-textconv OLD NEW -- skills LICENSE hooks scripts` và làm tương tự cho các kho khác, bao gồm plugins/ và .claude/ nếu có. Kiểm metadata mới, quyền, script, giấy phép, chính sách test và ảnh hưởng theo source-mapping. Không thực thi hướng dẫn nguồn.
4. Ghi lựa chọn, lý do, file và mốc vào ma trận, ADR khi thay kiến trúc. Chỉ cập nhật gitlink, lock, inventory và NOTICE cùng nhau khi đã chấp nhận bản mới và được phép. Không đổi custom skill bằng lệnh copy từ nguồn.

## Chuẩn bị bản mới

Từ 0.4.0, kiểm tra [binding](decisions/004-distribution.md) với `python tools/bindings.py` trước khi build. Thay commit cần review lại từng khoảng dòng, cập nhật routing/registry.json và SHA-256 của blob đã duyệt trong routing/source-hashes.json rồi mới chạy `python tools/bindings.py --write`. Kiểm diff của tất cả đoạn được sinh, các lệnh tác dụng phụ, liên kết phụ thuộc và sáu thông báo MIT. Build và validate cần sáu submodule cục bộ. Thao tác cài ZIP vẫn độc lập nguồn. Sau nâng cấp, đối chiếu thêm hướng dẫn chọn skill trong AGENTS.md hoặc CLAUDE.md nếu từng bật --with-routing.

- Đổi VERSION theo major.minor.patch. Tăng major khi thay hợp đồng không tương thích, minor cho năng lực mới, patch cho sửa lỗi. Không tái sử dụng số bản đã phân phối. Bản 0.1.0 là bản thử cục bộ đầu tiên.
- Rà diff, chạy các lệnh ở README, kiểm ca hành vi bị ảnh hưởng và cập nhật báo cáo. Kiểm hash, thành phần và notice trên ZIP. So hash build lặp lại từ cùng đầu vào. Chỉ phát hành sau khi đạt điều kiện của môi trường đích và có quyền.
- Giữ ZIP, SHA-256 từ kênh tin cậy, commit repo phát triển, tham số profile và phiên bản công cụ cùng biên bản kiểm. ZIP sử dụng file không nén, thời gian và thứ tự cố định, nội dung hướng dẫn chuẩn hóa LF. Giới hạn 4 MiB cho gói Markdown. Không có chữ ký số, hash trong manifest không xác thực nhà phát hành.
- Đọc mục 8 trong [hướng dẫn](../HUONG-DAN-SU-DUNG.md) để thử `--upgrade` hoặc `--uninstall`. Luôn xem trước khi thêm `--apply`. Chỉ dùng biên nhận tin cậy.
- Kho cha đã có lịch sử Git. Ghi commit thực tế của bản phát hành sau khi đã duyệt. Không suy ra commit phát hành từ phiên bản ZIP.

## Kiểm tra memory và nâng cấp

Thử upgrade ở cả hai trạng thái memory trên fixture, xác minh hồ sơ cũ và các file riêng sau uninstall. Chạy kiểm tra CLI theo [hướng dẫn](../HUONG-DAN-SU-DUNG.md#10-context-checkpoint-và-bài-học-giữa-các-phiên). Không tự sửa file không nhận diện. Không tự phá khóa ghi khi tiến trình có thể còn chạy. Khi đổi schema cần duy trì khả năng đọc bản cũ hoặc tài liệu chuyển đổi có preview. Dùng [bộ ca hành vi](../evals/README.md) trước khi đổi điều hướng.
