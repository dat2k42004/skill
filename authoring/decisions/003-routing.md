# 003 · Điều phối nguồn theo từng giai đoạn

Áp dụng từ 0.3.0, thay [002](002-binding.md). [Bảng điều phối](../../routing/registry.json) quyết định nhánh đang dùng. [Ma trận nghiên cứu](../source-mapping.md) ghi lại các lựa chọn ban đầu.

## Quy tắc thực thi

Agent chọn một điểm vào theo mô tả hoặc yêu cầu đích danh. Trong từng giai đoạn, chọn điều kiện primary đầu tiên khớp theo thứ tự khai báo, nếu không khớp dùng default duy nhất. Mở support khi thiếu đúng thông tin ghi ở điều kiện. Giữ giới hạn của người dùng và quy tắc dự án. Bỏ lời khuyên bổ trợ trái với hướng dẫn chính. Dừng phần phụ thuộc nếu vẫn còn mâu thuẫn. Bước chuyển tiếp truyền bằng chứng và kết quả cần đạt, tránh chạy lại vòng test.

|Điểm vào|Nhánh chính theo thứ tự, cuối cùng là mặc định|Bổ trợ|
|---|---|---|
|workflow|route|parallel|
|context|resume → map|—|
|design-analysis|scope → clarify → trace|—|
|planning|interfaces → slices|—|
|implementation|refactor → execute → increment|api và checklist profile|
|testing|run → strategy → cycle|runner, quality, patterns|
|debugging|intermittent → localize → investigate|tracing, waiting, defense|
|review|feedback → acceptance → diff|architecture|

Ví dụ lỗi chỉ xuất hiện khi chạy cả suite dùng intermittent. Lỗi import ổn định khi build dùng localize. Nếu chỉ chẩn đoán thì dừng trước khi sửa. Khi được phép sửa, chuyển ca tái hiện sang testing một lần. Review diff kèm đánh giá nghiệm thu dùng diff và tổng hợp bằng chứng cùng báo cáo.

## Bảo toàn nguồn

1. [Công cụ sinh](../../tools/bindings.py) đọc blob tại commit trong [lock](../upstream.lock.json), kiểm [SHA-256](../../routing/source-hashes.json) trước khi cắt theo dòng. Khi đổi nguồn phải duyệt lại khoảng dòng, phụ thuộc và tác dụng phụ. Không tự chấp nhận hash mới.
2. Chạy `python tools/bindings.py --write` để sinh phần routes và từng hướng dẫn một nguồn. Mỗi đoạn giữ nội dung, chuẩn hóa LF và nối các khoảng bằng dòng trống. Công cụ báo lỗi nếu bản sinh lệch khi build. Riêng trace do dự án định nghĩa để đối chiếu FR, Use Case và sơ đồ.
3. Build chép nguyên byte Markdown gốc vào assets của skill sở hữu với tên riêng. 23 file khác nhau tạo 24 bản lưu vì testing và review cùng dùng verification-before-completion. Một số liên kết trong bản lưu nằm ngoài gói. Không thực thi chúng. Bỏ một skill khi build cũng bỏ bản lưu thuộc skill đó.
4. Trình cài kiểm hash, tạo lại đoạn từ bản lưu và kiểm khối điều phối. Dùng `--sha256` từ kênh tin cậy để kiểm gói. Hash nội bộ không xác thực người phát hành. Xem [bảo trì](../maintenance.md).

## Đánh đổi

- Chạy toàn bộ plugin giữ được nhiều hành vi gốc hơn nhưng có thể kéo theo yêu cầu commit, hook, công cụ và nhiều vòng điều phối. Cần kiểm quyền riêng cho từng nền tảng.
- Ghép hai quy trình vào một file giảm số lượt đọc nhưng dễ tạo hai vòng TDD hoặc chỉ dẫn trái nhau, khó tách lỗi khi nâng phiên bản.
- Đọc một nhánh đã duyệt giúp truy vết và giới hạn phạm vi. Chi phí là thêm lượt đọc, dung lượng lưu và công duyệt lại khi nguồn đổi. Nội dung được chọn có thể thiếu bước hoặc ví dụ của bản gốc. Xem [số đo](../../evals/results.md).

Bộ kiểm tra phát hiện lỗi cấu trúc, điều kiện trùng nguyên văn sau chuẩn hóa và lệch nội dung. Agent diễn giải ngôn ngữ tự nhiên. Không có bộ chặn truy cập file, bộ phân loại bắt buộc hay bằng chứng tương đương toàn bộ plugin. Khi đổi agent, thử các tình huống trên và kiểm nhật ký đọc file trước khi áp dụng rộng.
