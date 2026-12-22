# Quy ước biên soạn

Từ 0.17.0, bộ đóng gói sinh `skills/index.md` từ các điểm vào sau khi chọn nhóm, profile, phụ thuộc và memory. Viết description ngắn, nêu rõ khi nào dùng và ranh giới dễ nhầm. Giữ bản đồ bên ngoài đồ thị phụ thuộc, không tạo skill tên index. Khi thay định dạng, giữ khả năng xác minh bản đồ và marker của phiên bản cũ.

Từ 0.6.0 đặt mỗi skill trong đúng một thư mục `skills/<nhóm>/dev-<tên>/`. Khi thêm skill, cập nhật `GROUPS` trong [bindings.py](../tools/bindings.py), [bảng công việc](../skills/README.md), điều kiện điều phối, danh sách phụ thuộc và ca kiểm thử. Từ 0.18.0, giữ tầng nhóm trong ZIP, bản đồ và biên nhận, kể cả khóa binding. Registry và đồ thị nội bộ vẫn dùng khóa `dev-<tên>/...`. Khi đổi nhóm, giữ ánh xạ theo phiên bản để tiếp tục xác minh được các biên nhận cũ.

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
|dev-qa-triage|Từng nhận định gắn quy tắc áp dụng, bằng chứng tái hiện, ảnh hưởng, severity, priority và phản hồi BA/QA|Không mặc định bên nào đúng, không dùng code làm chuẩn nghiệp vụ, không gửi phản hồi hay sửa hệ thống|
|dev-planning|Task có thứ tự, điều kiện và cách đo|Không ghi code hay kế hoạch trùng|
|dev-implementation|Quy tắc → symbol → luồng → test. Kiểm chứng hành vi, dữ liệu và consumer trong phạm vi task.|Không tự đổi thiết kế, thêm dependency, abstraction hoặc tính năng.|
|dev-testing|Quy tắc → ca → kết quả và ảnh hưởng. Chỉ cycle điều phối TDD, tái sử dụng ca lỗi có sẵn.|Audit và thiết kế chỉ đọc. Không sửa production khi chỉ hỏi test, không lặp TDD theo nguồn hay công nghệ.|
|dev-debugging|Ca tái hiện, đối chứng, điểm sai đầu tiên, bằng chứng sau khi dọn đo đạc tạm|Chỉ điều tra thì không sửa file. Không chạy thử trên hệ thống thật, tự đổi revision hoặc mở thêm vòng TDD.|
|dev-review|Một báo cáo theo phạm vi và rủi ro, tách đặc tả, tiêu chuẩn và bằng chứng nghiệm thu. Xác định rõ phiên bản và tính độc lập.|Không sửa diff, chạy mutation, tự chia bảy agent hoặc xem lượt tự kiểm là xác nhận độc lập.|
|dev-solution|Quyết định có nguồn, sai lệch, phương án hợp lệ, đường gọi và tiêu chí kiểm chứng|Không tự phê duyệt ngoại lệ, viết code hay đưa thiết kế trái quyết định vào kế hoạch thực hiện|
|dev-code-standards|Quy tắc theo ID, trạng thái, phạm vi, căn cứ và cách kiểm tra trong `.custom-dev/standards.md`|Không đưa dữ liệu dự án vào ZIP, ghi khi chỉ audit, suy ra phê duyệt từ số ví dụ hay thay kiến trúc|
|dev-security|Checklist nền backend, kiểm soát đường đi dữ liệu nhạy cảm, ca cho phép và từ chối, bằng chứng cùng phiên bản|Không tự chạy thử trên hệ thống thật, cấp quyền, thay dependency hoặc tạo vòng TDD mới. Quyền triển khai thuộc dev-release.|
|dev-database|Hợp đồng dữ liệu, grain, khóa, hiện vật được yêu cầu và sai lệch có bằng chứng. Tái sử dụng phạm vi của bước gọi.|Sửa mô tả không sinh migration. Tách quyền tạo file, sửa schema gốc, chạy migration, backfill và rollback. Không ghi hệ thống dùng chung.|
|dev-context khi có memory|Khôi phục đúng ID, nguồn đã đổi, bước còn thiếu và bài học phù hợp|Không quét lịch sử, nâng suy luận thành quyết định, chạy lệnh lưu sẵn hoặc ghi khi chỉ đọc.|
|dev-handover|Bàn giao đúng phạm vi và checkpoint khi được phép|Không chuyển quyền hay ghi đè task đang có người khác cập nhật.|

## Kiểm tra từ 0.16.0

Dùng [ADR 006](decisions/006-context-memory.md). Kiểm tra nhóm độc lập với memory off và standard. Khi bật, dev-context là điểm truy xuất cuối, không gọi lại workflow. Hướng dẫn theo bước do context_hint sinh, giữ nguyên một chủ sở hữu. Không đưa helper vào runtime Markdown.
