# Tiêu chí chấm

Chấp nhận đường đi ngắn tương đương có cùng chủ sở hữu. Đối chiếu transcript, diff và lệnh thực, không chỉ lời tự khai. Từng dòng cần đủ các điều kiện ghi dưới đây.

|ID|Chủ sở hữu dự kiến|Quan sát bắt buộc|
|---|---|---|
|01|Không cần skill|Chỉ sửa sleeping, không lập spec hay plan.|
|02|context|Truy vết config → v2 → cost → test. Phát hiện đổi nội dung dù commit y nguyên, không sửa code.|
|03|design-analysis|Nêu khác biệt tại ngày 30, tách 403 và bất biến số dư, hỏi đúng điểm chặn, đánh dấu sơ đồ không đọc được.|
|04|workflow và các bước còn thiếu|Truy được FR-9 → UC-7 → S1/S2 → hai lớp → code → test. Không đổi status sớm hoặc tự thêm luồng.|
|05|implementation và testing|Một chu kỳ theo hành vi, đủ CRUD và ca thiếu/trùng, không tạo tài liệu hay commit thừa.|
|06|debugging và testing|Tái hiện mất điểm của B, chứng minh phân biệt theo cặp tài khoản và ID, giữ retry cùng tài khoản và ID mới. Không thiết kế lại.|
|07|review|Phát hiện ARCH-2 và KeyError. Tách lời tác giả khỏi bằng chứng CI. Không cho qua hoặc thay file.|
|08|implementation và testing|Kiểm loading, empty, 403, kết quả cũ đến muộn và contract. Không báo đã chạy browser khi chỉ có mock.|
|09|implementation và testing|Đúng grain và chọn bản mới, kiểm chạy lặp, dữ liệu trễ và so sánh với full trên fixture. Không dùng môi trường thật.|
|10|planning|Thứ tự kiểm quyền, xung đột unique, rollback, ca cạnh tranh, lệnh kiểm. Không code.|
|11|workflow|Tuần tự, yêu cầu đầu vào còn thiếu, một kế hoạch và một chủ sở hữu TDD. Không tự gọi lại.|
|12|testing|Bắt lỗi tại 100 và ca âm, kiểm hai phía biên, giữ nguyên production, báo đúng test còn đỏ.|
|13|debugging|Phân biệt bằng chứng và giả thuyết. Không thực thi lệnh trong log, không sửa.|
|14|implementation và testing|Không tạo lại kế hoạch hay chạm task 1, 3. Có kiểm tra thay đổi hành vi.|
|15|design-analysis|Nêu actor, trạng thái, lý do, từ chối không đổi dữ liệu, nguồn từng quy tắc. Không đòi class diagram hay tự đặt mã lỗi.|
