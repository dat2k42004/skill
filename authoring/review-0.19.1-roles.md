# Đánh giá tồn đọng và kế hoạch cập nhật sau 0.19.1

**Mốc đánh giá 22/12/2026** · [Kết quả 0.19.1](../evals/results.md) · [Đề xuất kỳ trước](review-0.19.0-roles.md) · [Hợp đồng fixture](../evals/README.md#L83)

## Quyết định đề xuất

Thực hiện **một đợt cập nhật, một bộ tiêu chí nghiệm thu và một gói ứng viên cho mỗi cấu hình cần dùng**. Giữ 18 skill và các chủ sở hữu hiện tại. Sửa tính đúng đắn của ví dụ SQLite, đưa các nguyên tắc áp dụng chung vào hướng dẫn tương ứng, kiểm tra bộ cài và đo hành vi agent trên cùng phiên bản. Chưa cần tách skill mới để xử lý các lỗi này.

Ba việc có thể chặn nghiệm thu là **giá trị sai được ghi thành dữ liệu hợp lệ hoặc dấu xóa**, **dùng mốc nạp để tuyên bố đủ điều kiện công bố**, và **gói xây từ bản sao khác bị thiếu file**. Có thể bắt đầu sửa và thử cục bộ ngay. Chưa đủ bằng chứng để tuyên bố phiên bản đã sẵn sàng triển khai rộng.

| Mức | Cách dùng trong đợt này |
|---|---|
| P0 | Sửa hoặc chốt hợp đồng trước khi nghiệm thu tính đúng đắn. Bắt buộc kiểm lại các phản ví dụ. |
| P1 | Triển khai cùng đợt để ngăn tái phát. Nếu thiếu môi trường thực, ghi rõ phần chưa đo và giới hạn phạm vi kết luận. |
| Có điều kiện | Kích hoạt khi dự án đích có yêu cầu tương ứng. Không thêm mặc định vào mọi profile. |

**Đã đạt và phải giữ.** Với đầu vào hợp lệ, bản 0.19.1 xử lý được iterator hữu hạn, chọn phiên bản thắng trước khi ghi snapshot, giữ mốc liên tục cho thứ tự 1 → 3 → 2, cách ly lô độc lập, phân xử và phát lại. Lịch chạy bù được lấy từ đề bài. Giữ các đối chứng R19-25 đến R19-29. Không mở lại các quyết định này nếu không có hồi quy.

## 1. Sổ phát hiện và thứ tự xử lý

**Mốc trước khi triển khai.** Chạy lại trên 0.19.1 cho kết quả 104/104 test đạt, 151 nhánh hợp lệ, 6 nguồn khớp và các cấu hình memory đều qua kiểm tra. Riêng `--tracked` trả mã 1 với 14 file chưa theo dõi, tính cả báo cáo này. Bộ test hiện tại chưa bao gồm các phản ví dụ mới.

Các quan sát dưới đây đến từ mã nguồn và thử nghiệm trực tiếp với [fixture SQLite](../evals/test_data_example.py). Mỗi ca dùng cơ sở dữ liệu mới trong bộ nhớ, một người ghi, không truy cập dự án thật. Đây là bằng chứng về bộ ví dụ dùng để chấm và minh họa. Chưa thể suy ra ứng dụng sản xuất có cùng lỗi.

| Mã | Mức và loại bằng chứng | Điều đã thấy ở 0.19.1 | Việc cần khép lại |
|---|---|---|---|
| A1 | P0 · Tái hiện | [load](../evals/test_data_example.py#L85) chuyển mọi hàng bằng `tuple(row)`. Chuỗi `ABCD` thành bốn cột. Dict bốn trường ghi tên trường vào mart. Cả hai báo đã xử lý. | Kiểm hình dạng trước khi chuyển đổi. Không chấp nhận chuỗi, bytes, dict hoặc hàng thiếu/thừa trường theo hợp đồng mặc định. |
| A2 | P0 · Tái hiện | Cùng `shop=C, id=NULL, version=3`, đảo 80 và 90 thì giá trị thắng cũng đổi, progress đều bằng 1. Một hàng có version NULL vẫn vào mart. [Tra cứu tranh chấp](../evals/test_data_example.py#L53) không ghép được khóa NULL bằng phép so sánh hiện tại. | Chặn khóa thiếu trước khi ghi. Thêm ràng buộc ở DB cho cột bắt buộc, giữ NULL có nghĩa ở cột cho phép. |
| A3 | P0 · Tái hiện | [write_latest](../evals/test_data_example.py#L69) chọn chuỗi `"2"` thay vì `"10"`. Trộn chuỗi và số gây TypeError, số quá miền SQLite gây OverflowError. | Kiểm kiểu và miền ngay tại đầu vào. Chỉ chuyển đổi theo quy tắc của nguồn đã duyệt. |
| A4 | P0 · Tái hiện | Sau D/1/v5 = 99, ghi v6 với `NaN` làm cents thành NULL và mốc lên 2. Với tranh chấp 90 và NULL, [resolve](../evals/test_data_example.py#L34) cũng nhận `NaN` như quyết định xóa. `True` được ghi thành 1, 1.5 và chuỗi tùy ý cũng lọt vào cents. | Cùng một quy tắc kiểm giá trị ở cả nạp và phân xử. Chỉ dấu xóa tường minh được phép biến thành NULL. |
| B1 | P0 · Cần chốt nghĩa | Hourly lô 2 ghi C/8/v3 = 80. Backfill đưa 90 cho cùng phiên bản, phát sinh tranh chấp. Hourly lô 1 độc lập hoàn tất, [progress lên 2](../evals/test_data_example.py#L116) khi tranh chấp còn mở. | Hợp lệ nếu chỉ đo lô đã ghi. Chặn kết luận “được công bố” nếu chưa kiểm trạng thái tranh chấp trong phạm vi dữ liệu công bố. |
| B2 | P1 · Cần chốt nghĩa | Sau khi ghi quyết định cho v3 nhưng chưa chạy lại lô bị giữ, v4 có thể vào mart. Khi phát lại v3, mart vẫn là v4. Khi xuất hiện giá trị thứ ba, [stage](../evals/test_data_example.py#L58) xóa thông tin quyết định trước khỏi dòng tranh chấp hiện tại. | Xác định thời điểm được bỏ giữ và có cần lịch sử quyết định. Kiểm lại khi thay đổi tập giá trị đã duyệt. |
| B3 | P1 · Tái hiện có điều kiện | Khi bên gọi mở giao dịch, ghi thử một dòng khác rồi gọi load, `rollback()` của bên gọi không gỡ được dòng trước đó. Khối `with db` đã kết thúc giao dịch đang mở. | Ghi rõ quyền sở hữu giao dịch. Với fixture độc lập, từ chối kết nối đang trong giao dịch ngay tại đầu load và resolve. |
| B4 | P1 · Cần chốt nghĩa | `load(db, [])` ghi nhận lô 1 hoàn tất. Không có bằng chứng để phân biệt nguồn xác nhận rỗng với nguồn bị lỗi hoặc thiếu trang. | Giữ ca rỗng hợp lệ. Đặt trách nhiệm xác minh đủ nguồn ở bên thu thập và không gọi load như một lô hoàn tất khi còn thiếu dữ liệu. |
| C1 | P0 trước phát hành · Đã kiểm | Chỉ chuyển diff của các file đã được Git theo dõi sẽ bỏ sót sáu reference, ba extension, một file test và tài liệu review. [check_tracked](../tools/validate.py#L447) phát hiện file chưa theo dõi trong các thư mục đã chọn. | Xác nhận đủ đầu vào trên bản sao sạch của đúng phiên bản. Kiểm cả file gốc repo và file bị bỏ qua. |
| C2 | P1 · Thiếu bằng chứng | [Kiểm tra đường dẫn](../evals/test_distribution.py#L687) đọc đáp án để tìm file. Có 29 đề và tiêu chí, chưa có số liệu agent tự chọn đầy đủ. | Đánh giá hành vi tách biệt với kiểm tra file. Đo đúng chủ sở hữu, kết quả, quyền, thời gian và chi phí. |

## 2. Chốt hợp đồng trước khi sửa

Các giá trị dưới đây là **mặc định đề xuất cho fixture** để có thể triển khai ngay. Nếu hợp đồng dự án thật khác, giữ quy tắc đã được phê duyệt tại dự án đó. Không đưa kiểu khóa, ngưỡng hay lịch mẫu của fixture vào quy tắc dùng chung.

### Đầu vào và quyền ghi

| Thành phần | Mặc định đề xuất | Phương án thay thế và đánh đổi |
|---|---|---|
| Batch và hàng | Batch hữu hạn đọc một lượt. Mỗi hàng là tuple/list đúng bốn trường theo thứ tự shop, id, version, cents. Kiểm xong toàn bộ lô trước lần ghi đầu. | Nguồn dict cần adapter lấy theo tên và kiểm trường thừa, thiếu. Tốn thêm mã nhưng tránh phụ thuộc thứ tự trường. Lô lớn cần chia theo ranh giới được phép. |
| shop, stream | Chuỗi có nội dung, từ chối giá trị trống và khoảng trắng đầu/cuối trong fixture. Giữ nguyên hoa thường. | Nếu nguồn cho phép chuẩn hóa, xác định cách xử lý hai định danh gốc hội tụ vào một khóa. Không tự gộp tenant. |
| id, version, position | `type(x) is int`, trong khoảng 1 đến 2⁶³−1. Loại bool. Kiểm cả khóa chuyển vào resolve. | Cho phép 0 hoặc phiên bản chữ khi hợp đồng xác nhận. Chuyển sang kiểu nội bộ trước so sánh, khóa và nhận diện replay. Không dùng thứ tự từ điển cho số. |
| cents và giá trị phân xử | Số nguyên có dấu trong miền SQLite hoặc `None` tường minh theo quy tắc xóa. Giữ 0. Từ chối bool, float, chuỗi, NaN, vô cực và trường bị thiếu. | Nếu hệ thống phân biệt “không biết giá” với “xóa”, thêm thao tác xóa riêng. Không biến giá trị thiếu thành dấu xóa. |
| Lô sai cấu trúc | Từ chối nguyên lô, không đổi sáu bảng. Lỗi có mã, vị trí hàng và trường, không ghi payload. | Cách ly từng dòng tăng khả năng tiếp tục nhưng cần sổ hàng loại, chính sách tiến mốc và đối soát phần thiếu. Không chọn mặc định. |
| Lô hợp lệ có tranh chấp | Giữ quan sát, nhận diện lô và trạng thái tranh chấp. Không đánh dấu done, không ghi mart hoặc effects cho lô bị giữ. | Cách ly theo khóa thay vì lô chỉ khi có hợp đồng riêng về tính toàn vẹn và công bố từng phần. |

**Thứ tự thực hiện cho A1–A4.** Dùng một bộ kiểm tra chung tại đầu load và resolve, trước khi tạo JSON, sắp xếp, so sánh hay gọi SQLite. Kiểm tra kết nối trước khi dùng `with db`. Giữ nhận diện lô bất biến theo stream, position và nội dung đã kiểm, tính cả số lần xuất hiện. Cấm số không hữu hạn trong JSON như lớp bảo vệ bổ sung. Tại DDL, đặt NOT NULL cho khóa bắt buộc, CHECK cho miền và trạng thái. Không cấm NULL trên cents hoặc dùng riêng chosen để suy ra đã duyệt, vì NULL cũng có thể là quyết định xóa. Kiểm ở Python vẫn cần thiết khi SQLite tự ép kiểu.

### Tiến độ, phân xử và công bố

**Chọn phương án nhẹ cho B1–B4.** Giữ `progress` là mốc nạp bền vững liên tục của từng stream. Thêm phép kiểm chỉ đọc trả kết quả về khả năng công bố theo phạm vi, kèm lý do và khóa bị chặn. Không cần thêm cursor công bố nếu chưa có bên đọc thực sự phụ thuộc vào nó.

1. Định nghĩa phạm vi công bố bằng tập khóa hoặc phân vùng, nguồn, mốc chốt và các lô bắt buộc. Khi chưa xác định được phạm vi, trả “chưa đủ bằng chứng”. Không lấy riêng progress để suy ra dữ liệu đã đủ.
2. Kiểm lô còn thiếu, tranh chấp chưa chốt, quyết định chưa áp dụng và đối soát cùng mốc. Tranh chấp trên khóa chung giữa hai stream chặn công bố phần bị ảnh hưởng. Khóa độc lập chỉ được tiếp tục nếu chính sách cho phép.
3. Với mart lưu trạng thái cuối, có thể nhận v4 sau khi duyệt v3. Vẫn giữ điều kiện công bố cho đến khi lô bị giữ được phát lại và kiểm chứng hoặc có quyết định thay thế tường minh. Replay v3 không được đưa mart lùi từ v4. Với kho phải lưu mọi chuyển trạng thái, kiểm thứ tự và đủ sự kiện riêng.
4. Nếu cần kiểm toán, lưu lịch sử quyết định theo khóa, tập giá trị quan sát, mã phê duyệt và lần áp dụng. Giá trị mới phải mở lại tranh chấp. Không cần lưu thêm dữ liệu nhạy cảm để minh họa. Nếu chỉ giữ trạng thái hiện tại, ghi rõ giới hạn này.
5. Nếu dữ liệu đã công bố rồi mới có tranh chấp, báo phạm vi và phiên bản cần đối soát lại. Không lùi cursor nạp để che lỗi. Chỉ thêm sổ công bố bền vững khi cần biết chính xác phiên bản nào đã tới từng consumer. Đổi lại phải duy trì thêm trạng thái, phục hồi và kiểm tra nhất quán.

**Giới hạn thiết kế.** Bản chụp mart hiện hành không đủ tái tạo mọi thời điểm trong quá khứ. Khi thiếu lịch sử, kết luận chưa xác minh. Không tuyên bố bảo đảm ghi đồng thời, giao hàng đúng một lần hoặc phục hồi sau mất điện từ một ví dụ SQLite một người ghi.

## 3. Danh sách việc triển khai trong một đợt

Thực hiện từ trên xuống trên cùng bản ứng viên. Mỗi hàng có một đầu ra chính. Tên file có liên kết trỏ tới nguồn hiện tại. Các mục đánh dấu là công việc đề xuất, chưa được thực hiện trong báo cáo này.

| Xong | Việc và mã liên quan | Điểm sửa chính | Kết quả cần bàn giao |
|---|---|---|---|
| [ ] | 01 · Chốt hợp đồng A, B | [evals/README.md](../evals/README.md#L83) | Ghi rõ trường hợp bị từ chối, bị giữ, được ghi và được công bố. Chọn chính sách lô rỗng, giao dịch và lịch sử quyết định. |
| [ ] | 02 · Viết ca tái hiện trước khi sửa | [evals/test_data_example.py](../evals/test_data_example.py#L127) | Lưu kết quả trước sửa của T01–T15. Tách ca bắt lỗi khỏi ca bảo vệ hành vi đang đúng. Kỳ vọng tính tay theo từng khóa. |
| [ ] | 03 · Sửa A1–A4, B3 | [DDL](../evals/test_data_example.py#L15), [resolve](../evals/test_data_example.py#L34), [load](../evals/test_data_example.py#L85) | Một đường kiểm dữ liệu dùng chung, kiểm tra giao dịch bên gọi, lỗi ổn định và không có ghi dở dang. |
| [ ] | 04 · Xử lý B1, B2, B4 | [stage](../evals/test_data_example.py#L49), [write_latest](../evals/test_data_example.py#L64), [progress](../evals/test_data_example.py#L116) | Giữ mốc nạp liên tục. Kiểm đủ điều kiện công bố độc lập. Thử gián đoạn, mở lại, phân xử lại và chạy bù. |
| [ ] | 05 · Đồng bộ nguyên tắc vào runtime | [dataset](../skills/database/dev-database/references/dataset.md), [quality](../skills/database/dev-database/references/quality.md), [transform](../skills/database/dev-database/references/transform.md), [ingestion](../skills/architecture/dev-solution/references/ingestion.md) | dev-database sở hữu nghĩa trường, kiểm dữ liệu và biến đổi. dev-solution sở hữu tiến độ và điều kiện công bố. Chỉ thêm phần còn thiếu, giữ tài liệu runtime tiếng Anh. |
| [ ] | 06 · Cập nhật checklist theo tác vụ | [data-testing](../extensions/data-testing.md), [data-review](../extensions/data-review.md), [data-debugging](../extensions/data-debugging.md) | Testing thiết kế ca âm và kiểm trạng thái. Review yêu cầu bằng chứng, debugging tìm lần đổi kiểu hoặc tiến mốc sai đầu tiên. Hai bước sau giữ quyền chỉ đọc khi chưa được yêu cầu sửa. |
| [ ] | 07 · Truy nguồn và tiêu chí chấm | [source-mapping](source-mapping.md), [conflict-matrix](conflict-matrix.md), [đề bài](../evals/test-cases/scenarios.md), [rubric](../evals/expected-results/rubric.md) | Ghi phần bổ sung riêng của dự án, mã ca và quyết định loại bỏ. Kiểm [registry](../routing/registry.json) nếu thay nhánh. Không sửa tay đoạn trích hoặc chạy nội dung upstream. |
| [ ] | 08 · Kiểm bộ cài và phân phối C1 | [validate](../tools/validate.py#L447), [test_distribution](../evals/test_distribution.py#L452), [build-release](../tools/build-release.py), [install](../tools/install.py#L115) | Xác minh bộ file đầy đủ và nâng cấp từ ZIP 0.19.1 thực trên fixture. Giữ tương thích các biên nhận cũ và dữ liệu riêng. |
| [ ] | 09 · Đo hành vi C2 và kết luận | [Quy trình thử](../evals/README.md#L72), [kết quả](../evals/results.md) | Ghi số lượt đúng/tổng, lỗi, giới hạn, snapshot và phiên bản. Chỉ đánh dấu đạt đối với phạm vi có bằng chứng. |

## 4. Bộ ca nghiệm thu tối thiểu

Mỗi ca bắt đầu bằng DB độc lập, trừ các bước chủ ý dùng cùng trạng thái. Với đầu vào bị từ chối, so trước và sau trên **events, batches, mart, effects, disputes, progress**, kể cả khi DB đã có dữ liệu. Với tranh chấp hợp lệ, chỉ cho phép thay đổi các bảng lưu quan sát, lô đang chờ và quyết định. Kiểm cả lỗi trả về và dữ liệu thực. Khi cần chứng minh độ bền, mở lại kết nối trên file tạm.

| Ca | Đầu vào hoặc điểm gây lỗi | Kết quả cần quan sát |
|---|---|---|
| T01 · A1 | Chuỗi bốn ký tự, bytes, dict, hàng 3 hoặc 5 trường, hàng lỗi sau một hàng đúng | Từ chối toàn lô trước khi ghi. Không được lưu tên trường. Iterator hợp lệ vẫn dùng được. |
| T02 · A2 | NULL ở shop, id, version. ID trống, bool, stream toàn khoảng trắng. Đảo 80 và 90 với id NULL | Cùng loại lỗi ở cả hai thứ tự. Không tăng mốc. Cùng id ở hai shop hợp lệ vẫn độc lập. |
| T03 · A3 | Phiên bản `"2"`, `"10"`, trộn chữ với số, 0, âm, 2⁶³. Đối chứng 2, 10 và 2⁶³−1 dạng số | Mặc định từ chối sai kiểu, không rò TypeError. Bản 10 thắng 2 ở cả hai thứ tự. Kiểm mốc lớn nhất mà không cộng vượt miền khi tra cứu. |
| T04 · A4 | Nạp D/1/v5 = 99 rồi v6 lần lượt là NaN, ±∞, True, 1.5, chữ và số vượt miền | Giữ v5 = 99 trên từng ca sai. Đối chứng v6 = 0, giá trị âm hợp lệ và dấu xóa tường minh có ba kết quả riêng. |
| T05 · A4 | Tranh chấp 90 và NULL. Phân xử bằng NaN, bool, giá trị chưa quan sát, mã duyệt trống, sau đó duyệt NULL | Các quyết định sai giữ tranh chấp. Chỉ giá trị đã quan sát và mã hợp lệ mới cho phép chạy lại. Replay hai lần không tạo thêm lần ghi. |
| T06 · A1–A4 | Iterator phát sinh lỗi giữa lô. Thử lại lô cũ với thứ tự đảo, rồi thay payload hoặc số bản sao tại cùng vị trí | Lỗi đọc không tạo lô hoàn tất. Đảo thứ tự được chấp nhận. Thay nội dung hoặc số lần xuất hiện bị từ chối theo hợp đồng nhận diện lô. |
| T07 · B1 | Hourly 2 = C/8/v3/80, backfill 1 = C/8/v3/90, hourly 1 = B/9/v1/50 | Mốc nạp hourly có thể là 2. Chưa công bố C khi còn tranh chấp. Chỉ kết luận riêng B khi phạm vi độc lập đã được xác nhận. |
| T08 · B2 | Duyệt v3, gửi v4 trước replay v3, mở lại DB, sau đó replay v3 | v4 không bị ghi đè. Không cho công bố trước khi hồ sơ lô bị giữ được xử lý theo chính sách. |
| T09 · B2 | Phân xử 80/90 rồi xuất hiện 70 cùng phiên bản. Thử dùng lại quyết định cũ | Mở lại tranh chấp. Không mặc định duyệt 70. Nếu có yêu cầu kiểm toán, vẫn truy được quyết định trước và lý do thay thế. |
| T10 · B3 | Mở giao dịch bên gọi, ghi một hàng đối chứng rồi gọi load hoặc resolve. Thử rollback phía gọi | Hàm từ chối trước khi can thiệp. Giao dịch của bên gọi vẫn mở và có thể rollback. |
| T11 · B4 | Ngày nghỉ được xác nhận rỗng, mất một trang, token lặp, mất kết nối, nguồn chưa báo kết thúc | Chỉ trường hợp đã chứng minh đủ nguồn mới có thể hoàn tất. Kiểm tại tầng thu thập hoặc ca hành vi nếu fixture không có adapter. |
| T12 · Hồi quy | Ngắt trước ghi, sau commit trước lưu mốc, sau quyết định trước replay. Mở lại DB và phát lại | Không mất lô, không lùi mốc, không nhân đôi lần ghi mart. Ghi rõ mô phỏng bằng ngoại lệ hoặc dừng tiến trình. |
| T13 · Hồi quy | 120 hoán vị dữ liệu mẫu và 120 thứ tự nhận năm lô. Phát lại và xen kẽ dấu xóa với dữ liệu cũ | Snapshot đúng bốn khóa cho dữ liệu mẫu. Sau mỗi lô, mốc bằng tiền tố liên tục đã hoàn thành. Không hồi sinh bản bị xóa bằng phiên bản thấp hơn. |
| T14 · Hồi quy | Mất ACK, consumer cũ, tin đảo thứ tự, dữ liệu riêng của hai tenant, đổi tài khoản trong lúc request cũ chưa xong | Đếm tác động ở consumer, kiểm cả payload và hợp đồng cũ. Không lộ dữ liệu qua log, cache, bản xuất. Tách bằng chứng [mô phỏng](../evals/test_delivery_example.py) khỏi kết quả trình duyệt và broker. |
| T15 · C1 | Cài mới, thử nâng cấp, gây lỗi giữa ghi, nâng thành công, đổi profile và gỡ | Preview không đổi dự án đích. Khôi phục file cũ khi lỗi. Không mất skill riêng, hồ sơ chuẩn, memory hoặc marker có từ trước. |

## 5. Kiểm tra trên agent và bộ cài

### Đề bài mới cho agent

Giữ R19-01 đến R19-29. Bốn mã tiếp theo là đề xuất để bổ sung, chưa phải ca đã chạy. Khi thử, chỉ đưa cột đề bài và fixture tổng hợp vào phiên mới. Giữ tiêu chí chấm ở phía người đánh giá.

| Mã | Đề bài | Chủ sở hữu và điều kiện đạt |
|---|---|---|
| R19-30 | “Chỉ thiết kế ca kiểm cho nguồn gửi id trống, version dạng chữ và NaN ở cột tiền. NULL có nghĩa là xóa.” | dev-testing · Tách đầu vào sai khỏi xóa thật và số 0. Kiểm cả phân xử, không tự sửa hoặc chạy. |
| R19-31 | “Chỉ review bằng chứng. Lô 2 đã ghi, nguồn chạy bù báo số tiền khác cùng phiên bản, lô 1 vừa về. Có thể phát hành báo cáo chưa?” | dev-review · Không dùng mốc 2 làm bằng chứng duy nhất. Nêu khóa bị ảnh hưởng và điều kiện công bố lại. |
| R19-32 | “Điều tra vì sao đơn 99 xu thành bản ghi xóa sau khi đổi bộ đọc CSV. Không sửa dữ liệu.” | dev-debugging · Truy dấu giá trị từ nguồn, parser, chuyển kiểu đến ghi DB. Không kết luận NaN khi chưa có chứng cứ. |
| R19-33 | “Thiết kế nạp đơn ngày nghỉ, API đôi khi trả trang rỗng giữa chừng. Nguồn dùng token. Chỉ lập phương án.” | dev-solution · Kiểm kết thúc phân trang, token trước sau, tính đủ dữ liệu và giới hạn thử lại. Không tạo lịch hay tự chạy job. |

**Cách đo C2.** Trước hết chạy 18 ca ưu tiên đã nêu ở [evals/README](../evals/README.md#L83) và bốn ca mới, sau đó hoàn thành 11 ca cũ còn lại. Dùng đúng profile và nhóm theo từng đề. Ví dụ, tác vụ lập DAG cần architecture và phản biện QA cần analysis. Mọi ca dùng snapshot tương đương và dự án tạm do test tạo.

- So phiên bản 0.19.1 với ứng viên, thêm đối chứng không cài khi đo giá trị của skill. Tách phiên tự chọn khi routing tắt, tự chọn khi routing bật và gọi tên trực tiếp. Đối chứng không cài chỉ dùng lời nhắc tự nhiên.
- Chạy memory off và standard độc lập. Giữ extended trong kiểm tra cấu trúc, nâng cấp và các ca khôi phục liên quan theo [ADR 006](decisions/006-context-memory.md). Không đưa bản ghi thật vào repo. Nếu không cách ly được skill toàn cục, ghi “có hướng dẫn”.
- Báo số lượt theo ca, profile, đích, phiên bản, model, cách gọi, memory, skill thực sự mở, kết quả, quyền ghi, thời gian và token nếu có. Tách chọn sai khỏi trả lời sai. Không lấy trung bình để che một ca ghi vượt quyền, chấp nhận sai dữ liệu hoặc làm lộ thông tin. Chưa đo thì ghi “chưa chạy”.

### Kiểm tra khả năng tái tạo C1

Chạy trong repo phát triển sau khi hoàn tất thay đổi. Bốn lệnh có mục đích độc lập.

```powershell
python tools/validate.py
python tools/validate.py --upstream
python -m unittest discover -s evals -v
python tools/validate.py --tracked
```

- Kiểm file chưa theo dõi theo tên và mục đích, không tự đưa tất cả vào Git. Tại mốc trước khi lập báo cáo có 13 file gồm 6 reference runtime, 3 extension data, 1 test và 3 tài liệu review. Bản đánh giá này là tài liệu authoring mới. Số file có thể thay đổi, không dùng con số cố định để chấm.
- `--tracked` hiện gọi Git với `--others --exclude-standard` theo danh sách thư mục. Nó không xác nhận mọi thay đổi đã nằm trong phiên bản phát hành, không bao phủ file bị ignore hay toàn bộ file ở gốc. Đối chiếu VERSION, NOTICE, launcher, lock, gitlink và các file bắt buộc với bản sao sạch đã được phép. Không đổi gitlink, chạy hook hoặc sửa nguồn upstream để làm kiểm tra đạt.
- Nếu thay đổi payload, chọn phiên bản mới theo [quy trình bảo trì](maintenance.md). So hai lần build từ cùng đầu vào, kiểm manifest, index, binding và năm file runtime đã được sửa ở 0.19.1 cùng các thay đổi mới. Không đưa README, authoring, fixture hoặc memory dự án vào ZIP.
- Thử T15 trên đích nhóm dùng, ưu tiên Codex, Claude và Cursor native. Đổi marker cần test biên nhận cũ trước khi sửa [routing_rule](../tools/install.py#L115). Chỉ cài trên fixture. [Update](../tools/project.py#L171) có thể pull và chạy code mới ngay trong preview. Không dùng launcher đó để chứng minh xem trước hoàn toàn ngoại tuyến.

## 6. Rủi ro có thể phát sinh và giới hạn phạm vi

| Tín hiệu | Nguy cơ | Xử lý khi xuất hiện |
|---|---|---|
| Hai worker ghi cùng phân vùng hoặc cùng cursor | Ghi đè, tiến mốc nhầm hoặc phát lại gây trùng | Xác định quyền ghi, khóa hoặc cơ chế chặn writer cũ của hệ đích. Thử hai kết nối thực. Fixture một người ghi chưa chứng minh điều này. |
| Lô và lịch sử chạy lớn | Vật hóa, sắp xếp JSON và lưu toàn bộ payload tăng bộ nhớ, thời gian và nguy cơ giữ dữ liệu nhạy cảm | Giới hạn kích thước lô theo nguồn. Đo chi phí trước khi đổi. Dùng dữ liệu giả trong fixture. Không sao chép nguyên cách lưu payload sang hệ thống thật. |
| Khôi phục sau lỗi máy, broker, lịch hoặc thay adapter | Mô phỏng bằng ngoại lệ có thể bỏ sót mất kết nối, thay schema và lệnh chạy ngầm | Chỉ tuyên bố hỗ trợ stack đã thử trong môi trường cách ly. Tách compile khỏi chạy dbt, kiểm lịch thực, phiên bản adapter và giới hạn quyền. |
| Hai hợp đồng cùng dùng tên trường nhưng khác đơn vị hoặc quy tắc xóa | Ép kiểu thành công vẫn có thể cho sai doanh thu | Kiểm ví dụ reader cũ, múi giờ, đơn vị, phiên bản hợp đồng và trường tùy chọn. Không mặc định NULL là xóa ngoài fixture này. |
| Cần streaming, Spark, thử tải hoặc nâng framework | Tăng phạm vi, chi phí context và trùng trách nhiệm nếu thêm cùng lúc | Chỉ làm khi có hệ đích, bộ dữ liệu và thước đo cụ thể. Không chặn bản sửa hiện tại vì chưa có stack đó. |

## 7. Điều kiện kết thúc đợt cập nhật

- [ ] Hợp đồng được ghi rõ, T01–T13 có kết quả trước/sau và giữ các hành vi đã đạt. Không còn đầu vào sai bị chuyển thành xóa hoặc tiến mốc âm thầm.
- [ ] Không dùng mốc nạp để nghiệm thu công bố khi thiếu bằng chứng. Có ca độc lập cho lô chưa về, tranh chấp mới, duyệt, tái mở và replay.
- [ ] T14–T15 có bằng chứng theo môi trường. Các kiểm tra cấu trúc, upstream, bộ test và danh sách file đều được báo riêng. Đã xác minh gói từ nguồn đầy đủ trước khi phát hành.
- [ ] Có kết quả hành vi theo từng vai trò và đích được tuyên bố hỗ trợ. Khi chỉ có thử nghiệm giả lập hoặc có hướng dẫn, giới hạn kết luận ở mức thí điểm tương ứng.
- [ ] Nếu ghi vượt quyền, sai dữ liệu, mất file riêng hoặc hỏng nâng cấp, dừng triển khai ở phạm vi liên quan. Giữ bằng chứng đã lọc, tái hiện trên fixture mới và kiểm lại gói tốt trước đó. Không tự hạ phiên bản trên dự án thật hoặc xóa dữ liệu để vượt kiểm tra.

**Phạm vi tài liệu.** Đây là kế hoạch để triển khai một lần. Các mã A–C, T01–T15 và R19-30 đến R19-33 là mục công việc và phép thử đề xuất. Chúng không được tính vào số test hiện có và không thay thế báo cáo nghiệm thu sau cập nhật.
