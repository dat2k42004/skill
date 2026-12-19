# 002 · Điều phối bằng các đoạn nguồn có thể đối chiếu (0.2.0)

Thay quyết định build không cần nguồn trong ADR 001. Mục tiêu là tận dụng trực tiếp quy trình có sẵn, chỉ duy trì một lớp mỏng chọn công việc, giới hạn quyền và nối các bước. Phần đối chiếu FR, class diagram, sequence, DB và checklist ngành vẫn cần bổ sung riêng vì không có một skill nguồn bao phủ trọn yêu cầu.

## Cách chọn

Ưu tiên đoạn đưa ra hành động có thể kiểm chứng, phù hợp với phạm vi đang xử lý, ít phụ thuộc nền tảng và không yêu cầu quyền ngoài yêu cầu. Đây là lựa chọn kỹ thuật có lý do, chưa có benchmark chứng minh là tối ưu cho mọi tác vụ. Tên S và A theo [danh mục](../source-inventory.md). [Danh sách binding](bindings-0.2.0.json) quy định chính xác nguồn chạy, thay cho các nhãn tổng quan trong ma trận nghiên cứu nếu có khác biệt.

|Điểm vào|Nội dung gốc luôn có|Điều kiện mở thêm|
|---|---|---|
|dev-workflow|A using-agent-skills xác định giai đoạn. Ánh xạ tên dev-* do repo này quản lý.|S dispatching-parallel-agents khi có quyền và công việc độc lập. Loại lệnh điều phối trước mọi câu hỏi.|
|dev-context|A context-engineering chọn file mục tiêu, test, ví dụ và kiểu liên quan.|Cùng nguồn cho tiếp quản phiên, tránh nạp lịch sử khi chỉ dò symbol.|
|dev-design-analysis|A using-agent-skills xử lý mâu thuẫn, giới hạn vào phần bị chặn.|A spec-driven-development tách nhiều khả năng. Mẫu trace riêng khi cần đối soát chéo.|
|dev-planning|A planning-and-task-breakdown kiểm phụ thuộc và nghiệm thu trong chế độ chỉ đọc.|S writing-plans kiểm kích cỡ task, chữ ký và độ phủ khi nhiều task chia sẻ interface. Không áp nơi lưu hay commit.|
|dev-implementation|A incremental-implementation giữ phạm vi, build ổn định và tránh chạy lại vô ích.|A code-simplification khi refactor, A source-driven-development khi API chưa chắc, checklist theo profile.|
|dev-testing|S test-driven-development cung cấp các bước Red, Green và Refactor.|A test-driven-development cho chọn tầng test, mock hoặc tìm lệnh chạy. Không kích hoạt hai vòng test.|
|dev-debugging|S systematic-debugging tái hiện và kiểm một giả thuyết.|A debugging-and-error-recovery khi lỗi chập chờn hoặc chưa xác định tầng lỗi. Không tự bisect hay thiết lập cảnh báo.|
|dev-review|A code-review-and-quality kiểm diff và bằng chứng.|Cùng nguồn khi kiểm ranh giới. S receiving-code-review khi nhận phản hồi và S verification-before-completion khi chốt nghiệm thu.|

## Tại sao chọn đoạn thay vì gọi cả plugin

- Gọi trực tiếp cả skill gốc khi chạy giúp tiếp cận toàn văn nhưng phải mang theo hai cây dependency, các chỉ thị Git, hook và hai bộ điều phối. Mỗi dự án phải truy cập nguồn đúng phiên bản.
- Tự viết lại toàn bộ dễ rút gọn nhưng khó chứng minh còn giữ nguyên quy trình gốc. Đây là giới hạn của 0.1.0.
- Cách chọn hiện tại giữ nguyên câu chữ trong những khoảng dòng đã duyệt, chuẩn hóa xuống dòng LF và ngăn cách các đoạn bằng dòng trống. Dùng thêm dung lượng gói để giảm việc tải file từ xa và đọc nội dung không liên quan. Đổi lại, người duy trì phải kiểm lại số dòng và ngữ nghĩa khi đổi commit. Không tự chạy script, plugin hoặc SKILL.md gốc.

## Hai thời điểm chọn

1. Khi phát triển, chạy `python tools/bindings.py` để xem và đối soát. Với nguồn dạng `repo/name`, đường dẫn là `upstream/repo/skills/name/SKILL.md`. Đọc blob của commit trong upstream.lock.json bằng Git. Không lấy nội dung từ checkout chưa commit. Mỗi SKILL.md có một đoạn giữa hai chú thích source để kiểm tra. Reference có binding được tạo hoàn toàn từ nguồn. `python tools/bindings.py --write` chỉ dùng sau khi review phạm vi, thay các đoạn và reference được quản lý. Đọc lại diff, kiểm liên kết và loại bỏ tham chiếu không còn dùng. Build thông thường từ chối thay đổi chưa đồng bộ, bỏ marker khỏi payload, ghi source, commit, khoảng dòng và SHA-256 của đoạn vào manifest.json và biên nhận. Không đưa manifest vào prompt.
2. Khi sử dụng, agent quyết định từ tên và mô tả có sẵn, đọc trực tiếp bước chính và mở đúng reference theo điều kiện. Không gọi một model phân loại riêng. Nếu thiếu dữ liệu hoặc quyền, dừng phần bị ảnh hưởng. Nếu đã có repro, dùng nó cho TDD. Tránh nạp toàn bộ profile.

Cơ chế chọn theo metadata được mô tả trong [Codex](https://learn.chatgpt.com/docs/build-skills), [Claude Code](https://code.claude.com/docs/en/skills) và [Antigravity](https://antigravity.google/docs/skills/). Để nhắc chọn mỗi lượt có thể dùng hướng dẫn dự án theo [Codex](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [Claude](https://code.claude.com/docs/en/memory), [Antigravity](https://antigravity.google/docs/rules/) hoặc [tài liệu được chuyển hướng từ Cursor](https://cursor.com/docs/context/rules). Kiểm tra discovery trên bản cài thực tế, đặc biệt với Cursor và các host không dùng hai tên file quy tắc này.
