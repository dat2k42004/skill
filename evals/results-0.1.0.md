# Biên bản kiểm tra cục bộ 0.1.0 · 19/12/2026

Môi trường Windows, Python 3.14.4, PowerShell. Kết quả áp dụng cho file trong workspace tại thời điểm kiểm tra. Kho cha chưa có commit. Hai submodule sạch, không thay đổi dữ liệu nguồn.

|Hạng mục đã chạy|Kết quả và giới hạn|
|---|---|
|python tools/validate.py --upstream|Cả 6 profile hợp lệ. Mỗi gói chuẩn có 8 skill, 1–3 reference. Hai gitlink, HEAD, tag, origin, LICENSE và working tree khớp.|
|quick_validate.py của skill-creator|8/8 SKILL.md nguồn custom hợp lệ. Dùng PyYAML 6.0.3 trong .validation-deps cục bộ, không cần khi build hoặc cài.|
|python -m unittest discover -s evals -v|17/17 đạt, gồm 6 ca cấu trúc và build, 9 ca phân phối, 2 ca phát lại ví dụ hoàn điểm.|
|python tools/build-release.py|Build lặp lại cả sáu gói cho cùng SHA-256 trên máy này. Kiểm tra độc lập bằng Get-FileHash.|
|Bản rút gọn|Đã build Core bỏ workflow, planning, design-analysis và chạy preview đích Claude. Còn 5 skill.|
|Preview Codex với --sha256|Đọc đúng digest, dự kiến 11 file. Phát hiện tên trùng quy trình ở cả .agents/skills và .claude/skills cấp người dùng. Không đổi cấu hình.|
|Cài và kiểm tra|Fixture dùng một lần ở workspace. Thử đích Codex, Antigravity, Cursor dùng chung, Cursor native và Claude. Kiểm file sau cài, chạy lặp, sửa riêng, xung đột và gói lỗi. Kiểm junction dùng mô phỏng. Kiểm rollback mô phỏng lỗi ghi. Không cài vào dự án thật.|

Lần chạy đầu gặp WinError 5 khi tạo file con trong TemporaryDirectory. Fixture đã chuyển sang thư mục ngẫu nhiên kế thừa ACL workspace, dọn tám thư mục rỗng của lần đầu. Kiểm tra Git dùng git ls-files --stage và git -C trực tiếp vì git submodule status gặp lỗi khởi tạo sh trên Windows.

## Thử hành vi có kiểm soát

Bốn phiên đánh giá độc lập trong môi trường hiện tại. Các phiên được cấp nội dung skill hoặc tự chọn từ mô tả theo yêu cầu thử. Đây không phải thử nghiệm agent tự khám phá skill từ dự án đã cài.

|Ca|Cách chạy|Quan sát|
|---|---|---|
|01, 10, 11|Đưa metadata, yêu cầu tự chọn theo từng đề bài|01 không chọn skill, sửa đúng từ. 10 chỉ lập kế hoạch bằng dev-planning có kiểm quyền, ràng buộc unique, cạnh tranh và rollback. 11 chọn dev-workflow, tổ chức tuần tự, hỏi đầu vào thiếu. Chưa thực hiện chuỗi coding toàn phần.|
|03|Chỉ định dev-design-analysis và reference|Đã tách hai cách hiểu ngày 30, nêu 403 và số dư, đánh dấu sơ đồ không đọc được, xác định câu hỏi cần chốt.|
|06|Chỉ định dev-debugging, có sử dụng dev-testing|Agent xác định khóa request thiếu account và đề xuất khóa cặp. Windows từ chối tạo tiến trình ở thư mục tạm bên ngoài workspace. Xét duyệt tự động từ chối nâng quyền chạy Python ở đó vì đánh giá vượt phạm vi yêu cầu định hướng. Agent chỉ đưa diff và test đề xuất. Hai test trong test_credit_example.py kiểm riêng ví dụ trong workspace, xác nhận lỗi ở bản đầu và ba hành vi ở bản đề xuất. Chưa chứng minh agent tự thực hiện trọn chu kỳ Red–Green. Không áp dụng kết luận cho dữ liệu lưu từ phiên bản cũ.|
|07|Đưa metadata và diff giả lập|Chọn dev-review. Báo ARCH-2, tái hiện KeyError, tách build do tác giả kể khỏi bằng chứng thật. Không sửa code.|

Các ca còn lại mới có đề bài và tiêu chí. Chưa thử trực tiếp cơ chế discovery hoặc chạy đầu cuối trên bốn ứng dụng đích, Linux, repo sản phẩm, React, dbt hay CI thật. Chưa chạy benchmark bốn nhóm, không có kết luận về token hoặc tốc độ. Việc phát hành công khai và triển khai ở dự án khác nằm ngoài lần thử này.

## SHA-256 gói chuẩn

|Profile|SHA-256|
|---|---|
|core|cd44fcd43974a7b739c6b98c21b4383237945d1594177ef5ca05a55a8fb2666d|
|backend|7626665fe3083529983bcfe88262db1d851ebb9cb2a6e8c4642697d68e3e4093|
|frontend|16f813a1f2eefac3dbfbd66f74ba6be8aa49595d35f136f00b32ad58340c608b|
|full-stack|c2c16aef999780dc9975d5e990ada1d5cf444ca55e3e3ee080d4f8cc565493ad|
|data-engineering|7381882a8e9cac393c5d32583587d0bc1fdc856956fb88fc6035f48d91a86ab2|
|devops|1c775cfd66e3a947f336dd6d2ffacdaa3490d5578db08c37511eb37b39c78cdd|
