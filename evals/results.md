# Kiểm tra ứng viên 0.20.0 · 22/12/2026

Theo [review 0.19.2](../authoring/review-0.19.2-upstream-parity.md), có 7/18 skill dưới mốc, 5 ngang và 6 cao hơn. Tính lại từng dòng cho tổng gốc 155,5, custom cũ 154,5 và tổng đích 162/180. Phần thiếu là 7,5 vì không bù trừ giữa skill. So sánh 9 cặp ZIP cùng cấu hình, chỉ 7 skill mục tiêu đổi. Giữ nguyên 151 nhánh và nguồn khóa. **Chưa xác nhận đạt 162, chưa đóng C1 hoặc C2.**

## Kiểm tra tự động

| Lệnh hoặc phép kiểm | Kết quả |
|---|---|
| `python tools/bindings.py` | Mã 0, 151 nhánh |
| `python tools/validate.py` | Mã 0, 6 profile, cả memory standard và extended |
| `python tools/validate.py --upstream` | Mã 0, cả 6 checkout khớp bản khóa |
| `python -m unittest discover -s evals -v` | 128/128 đạt trong 108,738 giây, chạy lại 128/128 trong 115,977 giây. Gồm 119 test cũ và 9 test mới |
| `python tools/validate.py --tracked` | Mã 1, 15 file chưa theo dõi như đầu vòng, gồm 6 reference, 3 extension, 1 test và 5 review. C1 còn thiếu checkout sạch |
| Cài thử và nâng cấp | 9 cấu hình × routing tắt/bật, kiểm 32 đề theo đáp án và đường dẫn thực. Kiểm lại 33 ca R19 theo test có sẵn ở data-engineering all, off/standard và cả hai chế độ routing. Nâng 0.19.2 → 0.20.0 trên fixture data-engineering và kiểm lại bằng check. Không cài dự án thật |

[Phép thử dữ liệu](test_data_example.py) tái hiện trước sửa việc bytes và dict giải nén thành (3, 90) khiến công bố sai. Với autocommit và lỗi ghi thứ hai, bản cũ còn hàng A/1. Sau sửa, kiểm kiểu và miền từng khóa, giá trị. Chặn cấu hình ghi ngoài giao dịch được hỗ trợ. Dùng trigger ép lỗi giữa lô ở cấu hình thường, đối chiếu cả sáu bảng trở về trạng thái trước ghi. Tập rỗng chỉ đủ khi có đối chứng {} và confirmed_empty=True cho toàn phạm vi đã chốt, đủ tiến độ, không có lô ngoài mốc, tranh chấp hoặc hàng thừa. None, {} thiếu xác nhận và phạm vi con rỗng đều chưa xác minh. Đây là lỗi fixture.

| Đối chứng | Quan sát và giới hạn |
|---|---|
| PAR-01–04 | [Fixture vận hành](test_delivery_example.py) đếm kết quả cuối, 3/1200 = 0,25%, 12/1200 = 1%, chặn hết ngân sách, thiếu duyệt hoặc bất tương thích, chờ 80 mẫu. Hộp nhận giả orders mở/đóng lỗi tại phút 15/30, mất tín hiệu tại 45/60. Độ trễ 5/35/40, thiếu mốc cuối chỉ biết 5. Chưa thử hệ thống cảnh báo hoặc rollback thật. |
| PAR-05, DE-01, VAR-03 | [Test gói](test_distribution.py) đọc SQL và DDL custom từ ZIP, bật FK trên SQLite trong bộ nhớ. Chặn dòng chéo tenant, trùng và NULL. Join lỗi cho 4 dòng tổng 200, sửa cho 100/100, đơn chưa trả 25/0, tenant khác 9/8. Hai dòng 50 còn 50 khi dùng DISTINCT. Biến thể 3×2 có 6 dòng, sửa cho 100/100 và 0/0. |
| PAR-06, DE-02–11 | Hai plan trong tài liệu là dữ liệu giả. Kiểm replay xóa sạch ngày cũ so cùng snapshot, tranh chấp giữ hàng, mất ACK, đối chứng tổng bằng nhưng khác khóa và đổi đơn vị. Chưa đo chi phí index hay tích hợp PostgreSQL, JPA, dbt, Airflow hoặc Spark. |
| PAR-07–12 | Fixture cũ loại phản hồi A muộn và kiểm một tác động khi mất ACK. Đã rà ví dụ UI, ADR và chủ sở hữu theo gói. Chưa có trình duyệt, broker thật, thử thiết kế ẩn nhãn hay thử khả năng tự chọn. |
| PAR-13–14 | Fixture tái hiện sai ngày 30, đối chứng luôn duyệt sai ngày 31, kiểm kết quả 29/30/31 và sổ hoàn khi lặp. Lỗi import là ca chấm theo đề. Chưa quan sát agent chạy TDD. |

## Phiếu tự đánh giá nội dung sau sinh

Điểm cũ và gốc giữ nguyên theo mục 2 của review. Đích lấy số cao hơn từng dòng. Cột K/H/C là **một lượt tự rà soát**, đọc gói full-stack all, memory off. Dấu = chỉ toàn bộ file của skill giống byte với bản cũ, chưa chấm mới. Không gán điểm cho nhánh vắng trong gói rút gọn. Các mã R19 dẫn tới [đáp án và bằng chứng cần kiểm](expected-results/rubric.md).

| Skill | Gốc | Cũ | Đích | K/H/C tạm | Điểm tạm | Vị trí kiểm |
|---|---:|---:|---:|---|---:|---|
| dev-workflow | 8,5 | 8 | 8,5 | 3,5/3/2,5 | 9 | SKILL.md trước routes, PAR-11/12 |
| dev-context | 9 | 9 | 9 | = | — | map, R19-02/18/21/24 |
| dev-design-analysis | 8,5 | 8,5 | 8,5 | = | — | scope, R19-02/18/21/24 |
| dev-planning | 9 | 9 | 9 | = | — | slices, R19-02/18/21/24 |
| dev-implementation | 8,5 | 9 | 9 | = | — | increment, R19-06/07/13/19 |
| dev-testing | 9,5 | 9 | 9,5 | 3,5/3/3 | 9,5 | cycle nguyên bản, regression và unit, PAR-13/14 |
| dev-debugging | 9,5 | 9,5 | 9,5 | = | — | investigate, R19-06/07/13/19 |
| dev-review | 8 | 9 | 9 | = | — | diff, R19-06/07/13/19 |
| dev-qa-triage | 7 | 9 | 9 | = | — | verdict, R19-06/07/13/19 |
| dev-clarify | 7,5 | 8,5 | 8,5 | = | — | round, R19-02/18/21/24 |
| dev-solution | 9 | 8,5 | 9 | 4/2,5/3 | 9,5 | boundary, PAR-09/10 |
| dev-code-standards | 8 | 9 | 9 | = | — | standard, R19-10/20/21 |
| dev-security | 9 | 9 | 9 | = | — | baseline, R19-10/20/21 |
| dev-ui-ux | 9 | 7,5 | 9 | 3,5/3/2,5 | 9 | screen và ba tài liệu hỗ trợ, PAR-07/08 |
| dev-release | 9,5 | 7,5 | 9,5 | 4/2,5/3 | 9,5 | rollout và pipeline, PAR-01/02 |
| dev-operations | 9,5 | 7,5 | 9,5 | 4/3/2,5 | 9,5 | monitor, slo, tracing, PAR-03/04 |
| dev-handover | 7,5 | 8,5 | 8,5 | = | — | session, R19-10/20/21 |
| dev-database | 9 | 8,5 | 9 | 3,5/3/3 | 9,5 | sql và optimize, PAR-05/06 |

Dưới đây là căn cứ theo thứ tự 4 mục K, 3 mục H và 3 mục C trong review. Mỗi quan sát được 1 ở lượt tự rà trừ ô ghi ½. Vị trí là phần ví dụ cuối từng file ở bảng trên và quy tắc liền trước. Cùng điểm không hàm ý cùng năng lực thực thi.

| Skill | K · bài toán, cơ chế, lựa chọn, biên | H · trình tự, ví dụ, phản ví dụ | C · đối chứng, thiếu dữ kiện, quyền |
|---|---|---|---|
| release | cùng digest, cổng từng nhóm, tăng hay giữ, schema bất tương thích | bảng theo bước, ½ chưa có biên bản phục hồi đầy đủ, đúng 1% | kiểm đọc/ghi, thiếu mẫu chờ, đóng gói dừng |
| operations | kết quả cuối, bộ đếm, phân loại im lặng, retry | log đến cảnh báo, 12/1200, thiếu span và mốc | ½ thiếu mẫu đối chiếu từng biên nhận, heartbeat, chuyển release |
| database | một dòng mỗi đơn, CTE hai phía, ½ lựa chọn vật lý theo tải định tính, tenant và dòng rỗng | tìm chỗ nhân dòng, 4 thành 1, DISTINCT | bảng độc lập, thiếu đo giữ giả thuyết, không chạy plan dùng chung |
| ui-ux | tách tài khoản, thế hệ yêu cầu, ½ lựa chọn theo tác vụ chưa có token dự án thật, A về muộn | chuyển tài khoản, bảng và danh sách, rỗng khác từ chối | ½ mới có mẫu ghi quan sát, thiếu browser dừng, kiểm quyền đọc/ghi |
| solution | ADR, port hướng vào, sự kiện bền vững, mất ACK | đường gọi đến commit, ½ test adapter mô tả bằng lời, gửi sau commit có thể mất | kiểm broker riêng, thiếu adapter nêu rõ, giữ một ứng dụng |
| workflow | một chủ, truyền bằng chứng, chọn theo đầu ra, ½ thiếu ca nhiều nhóm vắng đồng thời | tái dùng kế hoạch, giao triển khai và test, thiếu CI/CD | ½ chưa có minh họa đối chiếu revision sai, báo thiếu, dừng đúng phạm vi |
| testing | hoàn đúng một lần, kiểm qua giao diện, ½ chọn boundary với tác động ngoài còn khái quát, ngày biên | một chu trình, ca 29–31, mock và import | kiểm sổ hoàn, chưa chạy ghi rõ, giới hạn test và thiết kế |

## Nhánh chuyên môn chấm riêng

Mỗi dòng dùng phần ví dụ trong reference trùng tên nhánh. DE-11 giữ quy tắc đơn vị trong dataset. Điểm mới là tự đánh giá K/H/C, chưa có hai phiếu. Không cộng vào 18 skill. **Style còn dưới mốc** vì mẫu Markdown chưa có tìm kiếm, chưa kiểm hai thiết kế ẩn nhãn trên màn mới. Giữ riêng hai tiêu chí này.

| Nhánh | Cũ → gốc | K/H/C tạm | Tạm | Căn cứ quyết định và phần chưa kiểm |
|---|---|---|---:|---|
| DE-01 design | 8 → 9 | 3,5/3/3 | 9,5 | PK và FK ghép, NULL, tenant. Chỉ chạy SQLite |
| DE-02 optimize | 8 → 9 | 4/3/2,5 | 9,5 | Scan lệch 10/9000, rare 4 reads, ghi 29 ms là giả lập |
| DE-03 transaction | 8,5 → 9 | 4/2,5/3 | 9,5 | A commit, B cập nhật 0 hoặc bị hủy. Chưa xác nhận DB dự án |
| DE-04 orm | 8 → 9 | 3,5/3/2,5 | 9 | AB/CD và chèn BB. Chưa đếm SQL của ORM thật |
| DE-05 model | 8 → 8,5 | 3,5/3/2,5 | 9 | Hạng tại T, khoảng trùng và khuyết. Chưa thử nguồn thật |
| DE-06 transform, dbt | 8,5 → 9 | 3,5/3/3 | 9,5 | Bảng D rỗng và replay, cần adapter xác nhận |
| DE-07 quality | 8,5 → 9 | 3,5/3/3 | 9,5 | 98/100, lịch nghỉ và ngưỡng, thiếu ngưỡng dừng |
| DE-08 ingestion | 8 → 9 | 4/2,5/3 | 9,5 | Bảng task, writer cũ và ledger. Chưa chạy scheduler |
| DE-09 reconcile | 8,5 → 9 | 3,5/3/3 | 9,5 | +20 và −20, kiểm đa tập, chốt cùng mốc |
| DE-10 migration | 8,5 → 8,5 | 3,5/2,5/3 | 9 | Chặn bỏ amount khi còn reader hoặc thiếu đối soát |
| DE-11 dataset | 9 → 8,5 | 3,5/2,5/3 | 9 | File giữ nguyên, test đổi đơn vị và reader cũ |
| style | 6,5 → 9 | 3/3/2 | 8 | Hai mẫu xử lý chênh lệch. Chưa chấm VAR-04 hoặc hỗ trợ tìm kiếm |
| access | 8 → 9 | 3,5/3/2,5 | 9 | Trình tự focus và zoom mong đợi. Chưa có quan sát thật |
| browser | 7,5 → 8,5 | 3/2,5/3 | 8,5 | Mẫu build, viewport, API, log. Chưa chạy browser |
| screen | 8,5 → 8,5 | 3,5/3/2,5 | 9 | Cache, thứ tự phản hồi và phục hồi. Chưa thử trên ứng dụng |

## Chi phí và khả năng tái lập

So toàn bộ đường dẫn trong từng cặp ZIP. Cùng danh sách file. Full-stack all đổi 24 reference và điểm vào workflow. Hai profile rút gọn đổi 20 reference và điểm vào workflow. Không có bản ghi dự án, đề bài hoặc đáp án trong gói. Số dưới đây lấy từ full-stack all memory off, đọc một SKILL.md cùng một reference được nêu, riêng workflow chỉ đọc điểm vào. Ước lượng rất thô bằng số ký tự Unicode chia bốn, làm tròn lên. Chưa đo token model, số lượt đọc thực hay tỷ lệ dùng nhánh. Chi phí tăng đáng chú ý nhất ở rollout và sql, nơi có thêm bảng quyết định và truy vấn kiểm được. Chỉ nạp nhánh cần dùng. Chưa kết luận lợi ích ròng về token.

| Nhánh | File | Ký tự cũ → mới | Token ước lượng cũ → mới |
|---|---:|---:|---:|
| database sql | 2 | 4656 → 6330 | 1164 → 1583 |
| testing regression | 2 | 5128 → 5671 | 1282 → 1418 |
| operations monitor | 2 | 2257 → 3386 | 565 → 847 |
| release rollout | 2 | 2021 → 3799 | 506 → 950 |
| solution boundary | 2 | 5618 → 6850 | 1405 → 1713 |
| workflow  | 1 | 3429 → 3903 | 858 → 976 |
| ui-ux screen | 2 | 2162 → 3319 | 541 → 830 |

Mỗi gói được dựng hai lần cùng byte, xác minh bằng bộ đọc của installer. Backend và data-engineering dùng architecture + development + operations + security, thực cài 14 skill. Full-stack all có 18. Context balanced khi bật memory. SHA-256 của [bản khóa](../authoring/upstream.lock.json) là `7214fff64c57e444845f7a3ff443392a9f5607819dc6906d6d7becd0d2b13541`. ZIP nằm trong dist cục bộ, chưa phát hành.

| Profile | Memory | SHA-256 0.19.2 | SHA-256 0.20.0 |
|---|---|---|---|
| backend | off | `83f134e86dabef3601a16b1f5b62c54bdc68e8eb20621cb60880df88a3302016` | `7517fb08700e4bc100e7d16d96107d704fd02e1efa88b44d04d1eaf8e5c2bca1` |
| backend | standard | `32da09c3054b815550371aa2b6241da25aff4a10249180233814da4845291f26` | `dabe118ea67408247498774bd0f832a470bb6d2a7f2882baece973a553a298c9` |
| backend | extended | `aa1efccb195d02aa85e87273665c9b061205b15be8581e52106150eaa25f24ce` | `4a58570b9b7f9b41d11b88005b45a239ef4fa3dfb5c2ab37188ddbce0d11afd4` |
| data-engineering | off | `c6ddef3b7c97f3c020d44a99bc0f929b5671b465dc25dbb80631079c37d5bfc9` | `c3f4ec6388a39df8ac048f0db2abe7481797bb43d7ad57519097b4835d3a9bbd` |
| data-engineering | standard | `50788b765824e8780a16846d0b708e0dfab366aef6bdafcb71a2e5a05416dfb1` | `635e8cd2136e8cb375bf7e9f394133e538cc1ce6ad39e83676ec11dfd1fb82fc` |
| data-engineering | extended | `4859135709e7abdb1d4d3147dcb5c5fbb0a64620f9ae0608eb7684b1dd4c7dbb` | `8937be94c6830ec29437909d7db8d0ff896754dffc35e49c8b36c5a879578ffc` |
| full-stack | off | `8940f70afe892234e953913050cb6f395c51184297b433c212711e99e4074cfe` | `31e40823807e42a9d65abb169d29aeb860e391657c37c293d23ca26976af883a` |
| full-stack | standard | `f3d3307db442f6c7cb6ec2e30bd8e0eb19a36636bf3ed7c606665209ac773853` | `6ae2dc1616966030eaee3b8b4bd6d09934058a2945c1f6cd8992c5b625e2b9a4` |
| full-stack | extended | `0e85e65a643d0eb72850f80074bf883dbdce636809d0cd11246172adea64dfdf` | `6febf9767a21139630e14e00b0fe0265a61cf4030a0e3febbcde5b0e3e9cb67a` |

## C2 · Chưa có kết quả hành vi

Đã chạy [bộ dựng đối chứng](prepare_trials.py) với cấu trúc Codex. PAR-13 full-stack off và VAR-06 data-engineering standard mỗi bộ có 21 thư mục. PAR-07 backend extended có 15 thư mục và 6 dòng unavailable vì không cài UI. Kiểm trạng thái routing, đề gọi trực tiếp, thiếu đáp án trong dự án, lỗi ngày 30 ở bản đầu. Có cảnh báo skill global trùng. Chưa cô lập host hay cho agent chạy. Ba vòng chỉ là lịch đã tạo.

| Phạm vi | Phiếu độc lập | Tự chọn bật/tắt | Gọi trực tiếp | Không cài | Chi phí thực, lỗi chặn và kết luận |
|---|---:|---:|---:|---:|---|
| PAR-01–14, DE-01–11, VAR-01–07, R19-01–33 | 0/2 | 0 lượt | 0 lượt | 0 lượt | Chưa đo. Không tính tỷ lệ đạt hay thời gian khi chưa có lượt thử |

Làm theo [quy trình riêng từng host](README.md#đối-chứng-nội-dung-và-hành-vi-0200). Giữ 0.19.2 làm mốc, cần hai người chấm độc lập, kiểm sai lệch từ 0,5 điểm và thử đủ 3/3 mỗi cấu hình trước khi kết luận tương đương. Chưa có căn cứ đóng C1, C2 hoặc tuyên bố sẵn sàng phát hành.

---

# Kiểm tra ứng viên 0.19.2 · 22/12/2026

Đối chiếu [review 0.19.1](../authoring/review-0.19.1-roles.md) và [hợp đồng thử nghiệm](README.md#hợp-đồng-nghiệm-thu-0192). Trước sửa, chạy 22 test dữ liệu gồm 10 test cũ và 12 test mới. T01–05 và T09–11 không đạt, T06–08 gặp lỗi do chưa xử lý đọc dở hoặc thiếu phép kiểm công bố. T12 và T13 đã đạt. Lỗi được tái hiện trong fixture tổng hợp, chưa có căn cứ quy cho dự án thực.

| Ca | Trước sửa | Bằng chứng trên ứng viên |
|---|---|---|
| T01–02 | Chuỗi và dict thành hàng, id NULL làm kết quả đổi theo thứ tự | Chặn sai hình dạng, khóa, stream và cả hàng sai sau hàng hợp lệ. So sáu bảng và tổng số lần ghi. |
| T03 | Phiên bản chuỗi 2 thắng 10 | Từ chối kiểu sai và vượt miền. Số 10 thắng 2 cả hai thứ tự. Mốc tối đa không bị cộng tràn. |
| T04–05 | NaN có thể thành dấu xóa | Phản ví dụ 99 xu trả `INVALID row=1 field=cents`, giữ v5, 99 và mốc 1. Tách 0, số âm, NULL được duyệt và quyết định không hợp lệ. |
| T06 | Lỗi iterator lộ ngoại lệ nguồn | Báo lỗi có vị trí, không ghi dở. Giữ nguyên nhận diện khi đảo thứ tự, chặn đổi payload và số bản sao. |
| T07 | Mốc nạp lên 2 dù C/8 còn tranh chấp | Mốc 2 hợp lệ cho nạp. Công bố bị chặn bởi backfill thiếu, C/8 chờ và tranh chấp. Sau duyệt vẫn chờ. Sau replay và đối soát khớp không còn điểm chặn. B/9 chỉ được xét riêng khi cho phép. |
| T08–09 | Có thể nhận v4 nhưng chưa kiểm được điều kiện công bố, mã duyệt bị mất khi có giá trị mới | Sau mở lại DB, replay v3 không ghi đè v4. Giá trị thứ ba mở lại tranh chấp, từ chối mã đã dùng. Chỉ lưu mã để chống tái sử dụng, không đủ cho kiểm toán lịch sử. |
| T10 | Hàm kết thúc giao dịch bên gọi | Cả load và resolve từ chối, bên gọi rollback được dòng đối chứng. |
| T11 | Lô trống mặc nhiên hoàn tất | Kiểm token, thiếu trang, mất kết nối, trang rỗng giữa chừng và kết thúc rỗng hợp lệ qua adapter giả lập. |
| T12–13 | Đã có phục hồi bằng ngoại lệ và giữ mốc liên tục | Mở lại kết nối, giữ bốn khóa sau 120 hoán vị, kiểm mốc từng bước trong 120 thứ tự lô có replay. Dấu xóa không bị bản cũ ghi đè. |
| T14 | Có mất ACK, reader cũ và marker giả | Thêm tin đảo thứ tự, cách ly hai tenant và phản hồi muộn sau đổi tài khoản. Mô phỏng Python và SQLite, chưa có broker hay trình duyệt thật. |
| T15 | Đã có nâng cấp 0.19.0 → 0.19.1 | Dùng ZIP 0.19.1 thực, preview, lỗi giữa ghi, phục hồi, nâng cấp, đổi profile, gỡ và so file riêng trên fixture Codex, Claude, Cursor native. |

### Phân phối và mức bằng chứng

- `python tools/validate.py` và `python tools/validate.py --upstream` đạt với 18 skill, 151 nhánh và 6 nguồn. `python -m unittest discover -s evals -v` đạt 119/119, không bỏ qua, 88,840 giây. Đây là thời gian chạy test tự động.
- Gói `custom-dev-0.19.2-data-engineering-groups-architecture+development+operations+security.zip` có 14 skill, 136 binding, 155 mục và 319754 byte. SHA-256 `c6ddef3b7c97f3c020d44a99bc0f929b5671b465dc25dbb80631079c37d5bfc9`. So với 0.19.1 thay đúng bảy hướng dẫn và biên nhận. Build lặp và bản sao riêng của đầu vào đóng gói cho cùng byte, dùng chung sáu checkout chỉ đọc đã khóa.
- C1 chưa khép lại. `--tracked` trả mã 1 do 14 file chưa được theo dõi (6 reference, 3 extension, 1 test và 4 review). Bản sao đầu vào chưa phải checkout Git sạch. Chưa phát hành.
- C2 chưa đo trên ứng dụng. Đã kiểm đường dẫn theo đáp án của 33 ca trên gói đầy đủ, memory off và standard, routing bật và tắt. Số lượt tự chọn, gọi trực tiếp và đối chứng không cài trên từng ứng dụng đều bằng 0. Chưa có tỷ lệ chọn đúng, thời gian hoặc token agent. Chỉ nên dùng để thí điểm.

## Kiểm tra 0.19.1 · 22/12/2026

Đối chiếu [review 0.19.0](../authoring/review-0.19.0-roles.md). Giữ 18 skill, 151 nhánh và các nhóm đã chọn. Thay đổi hợp đồng trong [fixture](test_data_example.py) chỉ phục vụ ví dụ mart trạng thái cuối.

| Tiêu chí | Trước sửa, tái hiện tại workspace | Sau sửa |
|---|---|---|
| Iterator | Mốc 1 nhưng không có lần ghi | Iterator, danh sách và thứ tự đảo đều có bốn khóa, bốn lần ghi và mốc 1 |
| Khoảng thiếu | Lô 1 và 3 đưa mốc lên 3 | Lô 1, 3, 2 cho mốc 1, 1, 3. Mở lại kết nối trước khi bổ sung lô 2 |
| Cách ly xung đột | C/8/v3 chặn B/9 | Giữ lô có khóa tranh chấp, cho B/9 độc lập tiếp tục. Thử từ chối quyết định thiếu căn cứ, phê duyệt dấu xóa, phát lại và xử lý v4 |
| Lịch nạp | Hướng dẫn áp lịch giờ và bảy ngày cho mọi ca | Giữ lịch mẫu trong R19-03. Bổ sung đối chứng hằng đêm hai ngày và nhập một lần ở R19-25, 26 |
| Số lần ghi | Cùng trạng thái cuối nhưng đảo đầu vào cho bốn và năm lần ghi | Chọn phiên bản thắng trong lô trước khi ghi. Chỉ đếm lần ghi mart, chưa suy ra tác động nghiệp vụ |

- `python tools/validate.py`, `python tools/validate.py --upstream` và `python -m unittest discover -s evals -v` đạt. 104 test, 0 lỗi, 0 bỏ qua. Hai chế độ memory bật và cấu hình tắt đều được kiểm tra.
- So ZIP data-engineering 14 skill tạo tại workspace trước và sau sửa. Khác năm file hướng dẫn và biên nhận. Preview, upgrade, check và gỡ đạt trong dự án tạm cho codex, claude và cursor-native.
- Kiểm đường dẫn cho 13 ca ưu tiên trong review cùng 5 đối chứng mới trên fixture với routing tắt và bật, memory off và standard. Đây là kiểm tra theo đáp án. Chưa chạy phiên tự chọn, có routing và gọi trực tiếp trên ứng dụng agent. Chưa thử scheduler, broker, adapter dbt hoặc trình duyệt thật.
- Tại thời điểm thử, `python tools/validate.py --tracked` báo 13 file chưa được Git theo dõi, gồm 6 reference, 3 extension, một file test và 3 bản review. Chưa xác nhận build từ checkout sạch của phiên bản mới. Không phát hành chỉ từ diff của các file đã theo dõi.

## Kiểm tra 0.19.0 · 22/12/2026

- Đối chiếu [review vai trò](../authoring/review-0.18.0-roles.md) và [145 nhánh](../authoring/review-0.18.0-mapping.md). Tái hiện lỗi C/8/v3 trên bản cũ. Đưa 80 trước thì cả hai phía trả 80, đưa 90 trước thì cùng trả 90. Bộ chấm mới giữ khóa xung đột ở cả hai thứ tự, phân biệt bản sao giống hệt và quy tắc ưu tiên nguồn đã duyệt.
- `python tools/validate.py`, `python tools/validate.py --upstream` và `python -m unittest discover -s evals -v` đạt. 98 test, 0 lỗi, 0 bỏ qua. Sáu nguồn giữ nguyên commit. `python tools/bindings.py --matrix` in 151 nhánh, gồm 132 bản viết lại, 18 trích đoạn và một nhánh nội bộ.
- So sánh chín cặp backend và data-engineering trên bộ 9, 14, 18 skill với memory off, standard và extended. Chỉ khác nội dung thuộc implementation, testing, review và debugging. Thử ZIP 0.18.0 full-stack → data-engineering → backend trên fixture, gồm preview, mô phỏng lỗi ghi, khôi phục, bảo toàn dữ liệu riêng và gỡ.
- Sáu lần thử bộ cài cho gói data-engineering 14 skill với routing bật và tắt trên đích codex, claude và cursor-native. Kiểm tra số mục, liên kết DAG, đối soát, phát hành, test, review và điều tra. Chưa đo tỷ lệ tự chọn trên ứng dụng. [24 đề bài](test-cases/scenarios.md) có [tiêu chí chấm](expected-results/rubric.md), chưa tính là lượt chạy agent.
- SQLite mô phỏng lỗi bằng ngoại lệ, mở lại kết nối để kiểm tra trạng thái bền vững. Chạy bù và lịch giờ được xen kẽ tuần tự. Fixture ACK mô phỏng gửi lại và đếm tác động. Có đối chứng sai đơn vị, trường lạ và marker giả. Chưa thử dừng tiến trình thật, scheduler, broker, dbt adapter hoặc trình duyệt.
- `tools/measure.py --estimate` trên gói 14 skill trên với memory off, context balanced ước lượng 4.450 token cho 10 file ca dbt, 1.518 cho 4 file review dữ liệu và 1.658 cho 3 file điều tra. Giả định 4 ký tự/token, đọc mỗi file một lần, chưa tính lịch sử, bản đồ, mã dự án hoặc kết quả công cụ. Chưa đo chi phí phiên thực.

## Kiểm tra 0.18.0 · 21/12/2026

- `python tools/validate.py`, `python tools/validate.py --upstream` và `python -m unittest discover -s evals -v` đạt. 88 test đạt, 0 lỗi, 0 bỏ qua. Xác minh 145 nhánh điều phối, 6 profile, 6 nguồn và các chế độ memory.
- Kiểm tra ZIP chứa 2, 10 và 18 skill. Đối chiếu đường dẫn trong bản đồ, manifest và binding. Từ chối đường dẫn phẳng hoặc sai nhóm trong gói mới, kể cả khi đã sửa hash trong manifest.
- Thử nâng cấp các ZIP 0.17.0 trong dự án tạm ở các đích `.agents`, `.claude`, `.cursor`. Kiểm tra xem trước, xung đột tên, bảo toàn skill riêng, khôi phục khi ghi lỗi và gỡ. Với đích Claude và Cursor native, kiểm tra lần lượt 147 và 20 liên kết tài liệu bổ trợ sau nâng cấp, giữ nguyên mục lục memory riêng.
- Đây là kiểm tra bộ cài và file sinh ra. Chưa chạy thử cơ chế tự phát hiện skill lồng nhau trên ứng dụng agent thực tế.

## Kiểm tra 0.17.0 · 21/12/2026

- `python tools/validate.py`, `python tools/validate.py --upstream` và `python -m unittest discover -s evals -v` đạt. 86 test đạt, 0 lỗi, 0 bỏ qua.
- Kiểm tra tên, mô tả và liên kết trong `skills/index.md` cho nhóm riêng, phụ thuộc tự thêm, skill bị loại và các mode memory. Đóng gói và xác minh ba ZIP mẫu với 2, 10 và 18 skill. Kiểm tra từ chối bản đồ bị sửa cả khi manifest đã cập nhật hash.
- Thử nâng từ ZIP core 0.16.0 trên dự án tạm, cập nhật marker, đổi sang security và gỡ. Bảo toàn `.custom-dev/index.md`, từ chối ghi đè bản đồ riêng hoặc đã chỉnh sửa. Kiểm tra đường dẫn điều phối theo từng đích. Đây là kiểm tra bằng công cụ, chưa đo hành vi tự chọn của agent trong phiên mới.

## Kiểm tra 0.16.0 · 20/12/2026

## Kết quả theo [sáu phiên](../authoring/decisions/006-context-memory.md)

- Phiên 1 xác nhận 0.15.0, đọc các cơ chế đang có và ghi audit. Giữ 18 skill, 8 nhóm, 6 profile. Tái sử dụng context, workflow, handover, kiểm thử và chuẩn dự án.
- Phiên 2 bổ sung [CLI](../tools/memory.py) và [test dữ liệu](test_memory.py). Chín ca độc lập đạt. Có kiểm file Unicode, dữ liệu hỏng, record không tin cậy, khóa, revision, lỗi thay file, đồng thời theo thứ tự giả lập, source đổi tên hoặc bị xóa và kiểm tra bài học. Git index, branch dùng phản hồi giả lập. Đường dẫn liên kết dùng symlink khi hệ điều hành cho phép, nếu không dùng mô phỏng junction.
- Phiên 3 cập nhật resume, thêm memory, checkpoint, lessons và record cho dev-context. Các bước khác nhận hướng dẫn có điều kiện theo công việc, không gọi lại workflow. Quick validate dev-context đạt. `python tools/validate.py` và `python tools/validate.py --upstream` đạt 145 nhánh, 92 file nguồn gốc, sáu kho. Không đổi gitlink hoặc hash nguồn. Đã kiểm đồ thị cho tất cả nhóm ở standard và extended.
- Phiên 4 kiểm sáu cấu hình ZIP cho kết quả lặp lại cùng byte, unpack và đối chiếu manifest. Trên dự án tạm Codex, cài ZIP thật backend architecture development security 0.15.0, thêm chuẩn riêng và BE-001, nâng lên 0.16.0 off, chuyển standard rồi gỡ. So khớp toàn bộ hash trong .custom-dev qua từng lần. Một fixture cũ giả lập marker 0.14 ban đầu dùng nhầm chuỗi của bản mới, bị từ chối đúng. Đã tạo lại đúng marker lịch sử trước khi chạy lại toàn bộ.
- Phiên 5 chạy `python -m unittest discover -s evals -v` đạt **83 pass, 0 fail, 0 skip**. Kiểm tra cú pháp và truyền tham số của bốn launcher qua PowerShell và Git Bash trên Windows tới parser thật trong fixture, dùng đường dẫn có khoảng trắng, không gọi pull hay sync. Không chạy smoke_launchers.py có tạo commit Git, chưa chạy native Linux/macOS, dịch vụ thật, dbt hoặc Spring Boot.
- Phiên 6 bổ sung [hướng dẫn tiếng Việt](../HUONG-DAN-SU-DUNG.md#10-context-checkpoint-và-bài-học-giữa-các-phiên), ma trận, ADR, [benchmark](README.md), 13 đề bài và tiêu chí chấm. Đã kiểm đường dẫn tương đối trong README, hướng dẫn, bảng skill, nguồn và tài liệu eval.

## Hành vi và chi phí

Tạo đủ bốn fixture với [context_trials.py](context_trials.py). Mô phỏng D xác nhận resume chỉ báo STALE với orders.sql, lessons chỉ trả BUG-01 khi tìm theo orders và sql. Một agent độc lập trong fixture D tương đương được chỉ tới AGENTS.md và request.txt, không chỉ định skill hay đáp án. Agent chọn dev-context và resume, đọc checkpoint và BUG-01, không báo đọc UI-02. Kiểm SHA-256 của 145 file sau lượt thử, không có thay đổi. Ca này bao phủ một phần CTX-003, BUG-001, BUG-004, MEM-003. Chưa chạy đủ 13 đề bài qua mô hình.

Agent đã dùng SQLite trong bộ nhớ để kiểm chứng ca 40 + 60 ra 100 cent, thêm hai thanh toán làm tổng tăng thành 200, xác định thiếu bằng chứng hồi quy và yêu cầu chưa phân biệt giá trị 0 với NULL cho đơn không có dòng. Đây là phiên độc lập có hướng dẫn vào fixture, không phải phép so sánh nhiều nhà cung cấp.

Đo tĩnh o200k_base trên cùng cấu hình backend architecture development security. Mỗi ô tính một lần đọc file hoặc khối marker, không gồm source và tool output.

| Phiên bản | L0 Codex | dev-context | resume.md | dev-implementation |
|---|---:|---:|---:|---:|
| 0.15.0 | 224 | 259 | 152 | 749 |
| 0.16.0 off, balanced | 247 | 410 | 215 | 749 |
| 0.16.0 standard, balanced | 285 | 514 | 215 | 785 |

L0 Full-stack all extended thorough là 348 token. Chưa đo tổng token, thời gian và chất lượng A–D trên cùng mô hình. Chi phí đọc trước tăng, lợi ích giảm đọc lại còn phải đo. CLI tra cứu đọc header theo số bản ghi và kiểm tra sâu các kết quả đầu. Tác vụ bảo trì và phát hiện trùng theo scope + cause có thể đọc nhiều hơn. Khóa hợp tác không bảo vệ khỏi trình sửa khác bỏ qua khóa. Dữ liệu nhạy cảm không thể được phát hiện đầy đủ bằng mẫu ký tự.

## Kiểm tra 0.15.0 · 20/12/2026

- quick_validate, `python tools/validate.py` và `python tools/validate.py --upstream` đạt. Có 18 skill trong tám nhóm, 141 nhánh, 92 file nguồn đã khóa. `python -m unittest discover -s evals -v` đạt 71/71. Hai ca dữ liệu chạy trên SQLite trong bộ nhớ và dữ liệu tổng hợp, gồm sai lệch bù trừ và chạy lại sau bản sửa đến trễ. Chưa kiểm chứng trên PostgreSQL, Hibernate hoặc dbt thật.
- Thử độc lập [ca 58](test-cases/scenarios.md) một lần trên dự án Codex tạm cài development với data-engineering. Agent tự chọn dev-database, mở reconcile, design và impact. Phát hiện đúng A/1 trùng, thiếu A/2 và A/3 lệch 100 dù cùng tổng 1.000 cent. Đối chiếu 104 file bằng SHA-256, chỉ schema.md thay đổi, không thêm hoặc xóa file. Sau lượt thử tinh chỉnh cụm “data pipeline” trong lời nhắc của các bước gọi. Chưa thử ca 59–62 trong phiên agent độc lập.
- Sáu cấu hình build lặp lại cho cùng byte. Thử nâng Codex từ ZIP 0.14.0 lên 0.15.0 cho backend với architecture development security, full-stack với all và data-engineering với development. Cả ba đạt check, có điều phối database và một checklist triển khai tương ứng. Hồ sơ chuẩn hiện có được giữ nguyên. Chưa chạy pull từ xa hay cài dự án thật.
- Đo tĩnh với o200k_base trong ZIP data-engineering development. SKILL.md của dev-database dùng 626 token, một nhánh chính dùng thêm 162–214 token, một tài liệu bổ trợ dùng thêm 105–129 token. Đây là chi phí đọc file, chưa đo chi phí phiên agent.

## Kiểm tra 0.14.0 · 20/12/2026

- quick_validate, `python tools/validate.py` và `python tools/validate.py --upstream` đạt. Sáu profile, 17 skill, 127 nhánh, 85 file nguồn và sáu kho đã khóa. `python -m unittest discover -s evals -v` đạt 66/66. Kiểm tra nhóm security độc lập, bảy điểm gọi có điều kiện, gói thiếu security và việc chuyển hướng dẫn triển khai sang dev-release.
- Thử độc lập [ca 53](test-cases/scenarios.md) một lần trên fixture Codex Backend architecture development security. Gọi trực tiếp dev-planning. Agent đọc hồ sơ chuẩn, baseline và các hướng dẫn model, identity, ownership, validation, data, testing. Plan yêu cầu kiểm quyền trước đọc, đối chứng hai shop trùng ID, kiểm tra đầu ra và log, tách kiểm thử middleware còn thiếu. Đối chiếu SHA-256, cả 121 file giữ nguyên. Đây là bằng chứng về kế hoạch, chưa kiểm tra cơ chế thực thi của ứng dụng. Chưa chạy ca 54–57 trong phiên agent độc lập.
- Năm cấu hình build lặp lại cho cùng byte theo lựa chọn. Nâng thử Codex Full-stack all từ 0.13.0 lên 0.14.0, chạy check, xác minh hướng dẫn quyền triển khai đã chuyển sang dev-release và hồ sơ chuẩn giữ nguyên.
- Đo tĩnh o200k_base trên gói Full-stack all. SKILL.md và baseline của dev-security tăng từ 337 lên 665 token. Mỗi hướng dẫn theo loại thay đổi dùng 112–149 token khi đọc. Phần nhắc trong dev-planning tăng 23 token, dev-implementation tăng 25. Chưa đo token toàn phiên.

## Kiểm tra 0.13.0 · 20/12/2026

- quick_validate, `python tools/validate.py` và `python tools/validate.py --upstream` đạt. Sáu profile, 17 skill, 116 nhánh, 81 file nguồn và sáu kho đã khóa. `python -m unittest discover -s evals -v` đạt 64/64. Kiểm tra đóng gói các checklist và tương thích chỉ dẫn điều phối cũ.
- Thử [ca 47](test-cases/scenarios.md) trên fixture Backend architecture development với một reviewer ở ngữ cảnh mới. Agent tự chọn dev-review, đọc diff, independent, acceptance và sáu phương diện liên quan. Không mở security, không gọi thêm agent. Không có thay đổi trong 111 file theo đối chiếu SHA-256.
- Reviewer chạy `python -B -m unittest -v` đạt 1/1 nhưng phát hiện đơn trống bị loại khỏi báo cáo trái FR-2 và Reporting truy cập trực tiếp database trái ADR-4. Reviewer phân biệt quy tắc bắt buộc với quy ước đặt tên, chỉ rõ thiếu test đơn trống và không dùng benchmark R1 để xác nhận R2. Kiểm chứng riêng trên SQLite trong bộ nhớ cho kết quả đối chứng [(1, 6), (2, 0)], bản R2 chỉ có [(1, 6)].
- Build lặp lại năm cấu hình cho cùng byte theo lựa chọn. Thử nâng Codex Full-stack all từ 0.12.0 lên 0.13.0 trên dự án tạm, cập nhật đúng khối điều phối và bảo toàn hồ sơ chuẩn. Đo tĩnh o200k_base trên Full-stack all, SKILL.md và diff tăng từ 621 lên 807 token. Review chỉ code đọc ba file hết 934 token. Mỗi checklist chuyên môn thêm 111–172 token, independent thêm 216. Chưa đo tổng token phiên hoặc chi phí chuyển giao.
- Lần thử dùng một phiên riêng do người đánh giá khởi tạo. Chưa đo khả năng tự chuyển giao trên các ứng dụng khác hoặc thử ca 48–52 trong phiên agent độc lập.

## Kiểm tra 0.12.0 · 20/12/2026

- quick_validate, `python tools/validate.py` và `python tools/validate.py --upstream` đạt. Sáu profile, 17 skill, 109 nhánh, 79 file nguồn và sáu kho đã khóa. `python -m unittest discover -s evals -v` đạt 62/62. Kiểm tra nhóm analysis độc lập, nguồn của năm hướng dẫn và nâng cấp khối điều phối.
- Thử độc lập [ca 43](test-cases/scenarios.md) một lần với Codex, chỉ cài analysis, không nêu tên skill. Agent chọn dev-qa-triage, đọc năm tài liệu tham chiếu và chạy `python -B replay.py` một lần cho ba tình huống. Đối chiếu SHA-256 trước và sau, cả 23 file trong dự án thử giữ nguyên và không phát sinh file mới.
- Trên fixture build 52, agent xác nhận 403 phù hợp yêu cầu nhưng tăng số dư 100 → 110 trái FR-8 §1. Không chấp nhận bỏ kiểm tra chủ đơn. Tách mâu thuẫn FR và UC ở ngày 30 để BA quyết định. Không dùng kết quả build 52 bác báo cáo build 49. Phân biệt ảnh hưởng với đề xuất P0, soạn hai phản hồi riêng. Chưa kiểm tra môi trường thật, tính lặp lại, các agent khác hoặc ca 44–46 trên phiên độc lập.
- Năm cấu hình build hai lần cho cùng byte với từng lựa chọn. Nâng Codex Full-stack all từ 0.11.0 lên 0.12.0 trên dự án tạm và chạy check. Cập nhật đúng khối điều phối và giữ nguyên hồ sơ chuẩn. Đo tĩnh o200k_base trên Full-stack all, SKILL.md và verdict tăng từ 357 lên 697 token. Mỗi hướng dẫn bổ trợ thêm 134–222 token khi mở. Chưa đo token toàn phiên.

## Kiểm tra 0.11.0 · 20/12/2026

- quick_validate, `python tools/validate.py` và `python tools/validate.py --upstream` đạt. Sáu profile, 17 skill, 106 nhánh và 78 file nguồn trên sáu kho. `python -m unittest discover -s evals -v` đạt 60/60. Hai ca mới kiểm vai trò, nguồn, đóng gói và giới hạn nhóm của dev-debugging.
- Thử độc lập [ca 37](test-cases/scenarios.md) một lần trên fixture Codex Backend development, gọi đích danh dev-debugging. Agent đọc investigate, feedback, debug-performance và chuyển sang dev-testing. Test mới vượt ngân sách hai SELECT với 2 và 500 đơn trước khi sửa. Sau khi gom nhóm theo shop và mã đơn trước LEFT JOIN, 2/2 test đạt, giữ thứ tự, dữ liệu shop, đơn trống và log audit. Callback đếm SQL chỉ còn trong test, được gỡ bằng finally. Bộ đếm của fixture chỉ tính lệnh bắt đầu bằng SELECT.
- Với 0, 1, 2 và 500 đơn, số truy vấn giảm từ 1, 2, 3 và 501 về 1 cho mỗi lần gọi. Trên SQLite trong bộ nhớ, 3 lần làm nóng, 9 lần đo khi tắt trace, trung vị ở 500 đơn giảm từ 17,00 xuống 0,48 ms. Thử JOIN trực tiếp rồi gom nhóm mất 20,50 ms dù cũng chỉ có một truy vấn. Bản cuối chậm hơn ở 0 và 1 đơn. Chưa có bằng chứng về commit gây lỗi hay độ trễ thực tế trên hệ thống khác.
- Thử có hướng dẫn theo ca 39 và 42 trên SQLite tạm. Với tồn 2, mô phỏng hai lần đọc trước khi ghi cho kết quả 1 thay vì 0 khi xử lý tuần tự. Chỉ mô phỏng thứ tự thao tác trên một kết nối, không chứng minh deadlock. Khóa duy nhất theo tenant và SKU chấp nhận cùng SKU ở hai tenant. Khóa theo SKU riêng lẻ gây lỗi UNIQUE. Chưa thử Java, JVM, Hibernate hay các ca 38–42 trên agent độc lập.
- Năm cấu hình build lặp lại cho cùng byte theo từng lựa chọn. Nâng thử Codex Full-stack all từ 0.10.0 lên 0.11.0 và chạy check, giữ nguyên từng byte hồ sơ chuẩn. Đo tĩnh o200k_base trên gói này, SKILL.md tăng 421 → 646 token, investigate giảm 901 → 490. Tổng hai file giảm 1.322 → 1.136. Mỗi hướng dẫn mới thêm 128–203 token nếu được mở. Chưa đo tổng token thực tế của phiên.

## Kiểm tra 0.10.0 · 20/12/2026

- Kiểm tra skill bằng quick_validate, `python tools/validate.py` và `python tools/validate.py --upstream` đạt. Sáu profile, 17 skill, 96 nhánh, 75 file nguồn và sáu kho đã khóa. `python -m unittest discover -s evals -v` đạt 58/58. Hai test mới kiểm vị trí của chu trình TDD, vai trò và nguồn hướng dẫn, gói có và không có nhóm development.
- Chạy độc lập [ca 31](test-cases/scenarios.md) một lần trên fixture Codex nhóm development, gọi đích danh dev-testing. Agent đọc cycle và sáu tài liệu requirements, decisions, states, partitions, regression, python. Với `python -B -m unittest discover -v`, ban đầu 1/1 đạt. Sau khi thêm ca ngày 30, kết quả 1/2 vì expired thay cho ok. Đổi cận trên từ < thành <=, cùng ca đạt và 2/2 xanh. Sau khi mở rộng kiểm tra, 5/5 phương thức đạt, có 12 lượt subTest. Quan sát một chu trình sửa hành vi.
- Chạy lại test của fixture với sáu biến thể độc lập trong bộ nhớ. Test phát hiện cả sáu lỗi gồm loại ngày 30, đảo ưu tiên quyền và trạng thái, ghi hai khoản, cho hoàn lại, bỏ chuyển trạng thái và ghi khi sai chủ. Bản đã sửa đạt, không có lỗi khởi tạo. Các ca 32–36 là đề bài đánh giá tiếp theo, chưa đo trên agent độc lập.
- Build lặp lại Core, Backend architecture development security, Full-stack all, Core analysis và Data engineering development cho cùng byte với mỗi lựa chọn. Thử nâng cấp Codex Full-stack all từ 0.9.0 và chạy check trong dự án tạm. Hồ sơ chuẩn giữ nguyên từng byte. Tăng bộ nhớ đệm blob Git bất biến từ 64 lên 128 mục. Lần kiểm tra nguồn kế tiếp trong cùng tiến trình dùng lại toàn bộ 99 lượt đọc.
- Đo tĩnh o200k_base trên Full-stack all. SKILL.md tăng 446 → 732 token, cycle giảm 227 → 137. Đọc cả hai tăng 196 token. Mỗi tài liệu mới cần 106–185 token khi mở. Chưa đo token toàn phiên, khả năng tự chọn skill hay hành vi Spring Boot, Testcontainers và hệ quản trị đích.

## Kiểm tra 0.9.0 · 20/12/2026

- `python tools/validate.py` và `python tools/validate.py --upstream` đạt trên sáu profile, 17 skill, 82 nhánh và sáu kho nguồn. Registry khóa 68 file. `python -m unittest discover -s evals -v` đạt 56/56. Riêng dev-implementation có ba luồng chính và 14 hướng dẫn bổ trợ. Test cấu trúc kiểm tra nguồn, vai trò, điều kiện chọn và giới hạn gói theo nhóm.
- [Ví dụ SQLite](test_reservation_example.py) chạy bốn test với hai kết nối. Khi yêu cầu trùng bị chặn bởi giao dịch đang ghi, thử lại sau commit chỉ trừ một sản phẩm, còn một trong kho. Ghi theo phiên bản cũ bị từ chối. Lỗi trước commit hoàn tác cả tồn kho và biên nhận. Cùng khóa khác số lượng bị từ chối, khác tenant được xử lý độc lập. Mất phản hồi được mô phỏng bằng bỏ qua kết quả và gửi lại.
- Thử có hướng dẫn trên fixture Python tạm theo [ca 26 và 28](test-cases/scenarios.md). T2 → UC-7 S2 → order.py / Order.confirm → test_no_stock_keeps_pending thất bại vì nhận confirmed. Sau khi kiểm kết quả Inventory.reserve, cả hai test thành công và hết hàng đều đạt. Ca tính phí bỏ phép tính lặp, giữ kết quả cho hai nhóm khách với ba mức giá và phân biệt lỗi thiếu trường với null trước và sau refactor.
- Build hai lần cho Core mặc định, Core analysis, Backend architecture development security và Full-stack all cho cùng byte theo từng cấu hình. Cài Full-stack all 0.8.0 vào fixture Codex, thêm quy tắc vào hồ sơ, nâng lên 0.9.0 và chạy check. Hồ sơ chuẩn giữ nguyên từng byte và có hướng dẫn replay mới.
- Đo tĩnh bằng o200k_base trên Full-stack all. SKILL.md tăng từ 420 lên 697 token, execute từ 199 lên 213, increment giữ 151 và refactor giữ 247. Mỗi tài liệu mới thêm 109–219 token nếu được đọc. Chưa đo chi phí phiên agent thực tế, tự chọn hướng dẫn trong phiên độc lập hoặc chạy trên .NET, Spring Boot và cơ sở dữ liệu đích của dự án.

## Kiểm tra 0.8.0 · 20/12/2026

- 69 nhánh, 60 file nguồn khóa, 17 skill và sáu profile. Bộ kiểm thử đạt 50/50. Kiểm tra hai đích dùng chung hồ sơ, tách hai dự án, từ chối đường dẫn liên kết, phục hồi sau lỗi ghi, giữ dữ liệu qua đổi nhóm và gỡ cài đặt.
- Thử bốn file chạy trên Windows và Ubuntu WSL bằng các kho Git cục bộ tạm. Cài 11 skill cho hai đích, thêm một dòng mẫu vào hồ sơ, chạy xem trước và cập nhật qua commit mới. Nội dung hồ sơ giữ nguyên từng byte.
- Dự án tạm mô phỏng Orders nâng từ 0.7.0 lên 0.8.0 ở cả Codex và Claude, xác minh khối điều phối mới và file chung. Thử có hướng dẫn theo ca 23–24. Ghi INV-1 là MUST từ ADR-07, NAME-2 là INFERRED từ hai lớp Handler. Đối chiếu thủ công cho thấy src/orders/legacy.py dòng 4 ghi thẳng tồn kho trái INV-1. Tên LegacyOrder không đủ căn cứ để chặn. Chưa đánh giá tự chọn, học và làm mới hồ sơ trên các phiên agent độc lập.
- Build lặp lại cho architecture, Backend với architecture development security và Full-stack all cho cùng byte theo từng lựa chọn. Đo tĩnh o200k_base trên Full-stack all, phần nhắc đọc chuẩn tăng 56 token cho planning và review, 75 cho implementation. Chưa đo chi phí đọc dữ liệu dự án hay mức tiết kiệm trong phiên thực tế.

## Kiểm tra 0.7.0 · 20/12/2026

- `python tools/validate.py --upstream` kiểm tra sáu nguồn đã khóa, 58 file nguồn, 66 nhánh và 17 skill trong sáu profile. Riêng dev-solution có tám nhánh theo điều kiện, một nhánh mặc định và hai hướng dẫn bổ trợ.
- `python -m unittest discover -s evals -v` đạt 46/46 trên Windows. Đã thử nâng gói Full-stack đầy đủ từ 0.6.0 lên 0.7.0 trong dự án tạm, chặn khối điều phối đã bị sửa riêng, xác minh bản mới và gỡ sạch. Kiểm tra chuỗi chỉ dẫn trong gói không chứng minh agent sẽ luôn tuân thủ.
- Build hai lần mỗi gói và đối chiếu byte, sau đó kiểm tra bằng trình cài. Nhóm architecture có 2 skill, Backend với architecture, development và security có 11, Full-stack với all có 17.
- Đo tĩnh bằng o200k_base trên ZIP Full-stack all. Phần metadata của dev-solution tăng từ 34 lên 45 token. Đọc cả SKILL.md và đúng một hướng dẫn chính tốn khoảng 621–872 token ở 0.7.0, tùy nhánh. Chưa tính prompt, hướng dẫn bổ trợ, dữ liệu dự án hoặc công cụ.

### Đối chiếu thủ công tình huống 16–22

Đọc mô tả và hướng dẫn đã đóng gói cùng [đề bài](test-cases/scenarios.md), đối chiếu với [tiêu chí](expected-results/rubric.md). Đây là thử nghiệm có hướng dẫn trong phiên biên soạn. Chưa chạy tự chọn skill trên phiên agent độc lập hoặc thử tải hệ thống thật.

| Ca | Kết quả áp dụng hướng dẫn |
|---|---|
| 16 | Giữ ADR-07 và gọi Inventory.reserve. Tránh lặp lại ghi trực tiếp của LegacyImport. ADR-12 còn là bản nháp. Kiểm tra checkout không phụ thuộc lớp lưu trữ của Inventory. |
| 17 | Đề xuất một ứng dụng chia module theo nghiệp vụ, có thể chia lớp bên trong. Một nhóm phát hành chung có thể giữ giao dịch cục bộ, tránh vận hành nhiều dịch vụ. Chỉ cân nhắc tách khi có số đo hoặc yêu cầu độc lập cụ thể. |
| 18 | View và ORM dùng trực tiếp cột, job dùng qua view. Cần xác minh cấu hình báo cáo động trước khi kết luận có thể bỏ cột. |
| 19 | Kiểm tra hai phiên tranh đơn vị cuối bằng ghi có điều kiện và kiểm số dòng thay đổi. Chỉ một phiên được giữ chỗ. Lỗi thông báo sau commit cần đối soát và gửi lại an toàn, không thể rollback giao dịch đã hoàn tất. |
| 20 | Đối chiếu hợp đồng cũ, kiểm quyền và phạm vi khóa theo tenant, nhận khóa cùng thao tác ghi một cách nguyên tử, phân biệt đang xử lý, phát lại kết quả và từ chối nội dung khác. |
| 21 | Chuyển yêu cầu kiểm diff sang dev-review. Thiếu diff thì chưa thể kết luận hành vi làm tròn. |
| 22 | Giữ Reporting → Billing.list, chỉ ghi lịch sử của Reporting. Kiểm tra khóa theo tenant, từ chối truy cập chéo và đo độ trễ theo tải. Chưa có cơ sở chốt ngưỡng. |

## Kiểm tra 0.6.0 · 20/12/2026

- Windows, Python 3.14.4. `python tools/validate.py --upstream` xác minh 60 nhánh và sáu nguồn đã khóa. `python -m unittest discover -s evals -v` đạt 43/43. Đã thử chọn nhóm, chuyên môn, trùng đích agent, sai thư mục, biến trống, chỉnh sửa ngoài phần cấu hình và dừng trước khi ghi khi một đích bị chỉnh sửa.
- Bốn file chạy nhận cấu hình trực tiếp ở đầu file. Thử chạy không truyền tham số, kiểm tra các biến đã điền vẫn còn sau khi pull commit thay đổi công cụ và checklist.
- [Thử bốn file chạy](smoke_launchers.py) đạt trên Windows PowerShell và Ubuntu WSL. Git cục bộ, thư mục có khoảng trắng, submodule chưa khởi tạo, hai đích với ba tên agent. Lần xem trước giữ nguyên dự án. Lần ghi lấy commit mới, chạy bản công cụ mới, cập nhật checklist Backend và kiểm tra lại cả hai đích. Chưa thử pull từ GitHub vào dự án thật.
- Đối chiếu 13 gói 0.5.0 và 0.6.0. Đường dẫn và nội dung từng file runtime giống nhau. Manifest chỉ đổi phiên bản. Đã đối chiếu các ví dụ cấu hình ở mục 3 trong hướng dẫn với số skill trong gói build.

## Kiểm tra 0.5.0 · 20/12/2026

Windows. [Kết quả 0.4.0](results-0.4.0.md). Đã thử trong dự án tạm với AGENTS.md do trình cài tạo.

- Git báo sáu checkout đầy đủ, sạch và khớp gitlink. Đối chiếu từng byte 16 file Markdown và bốn giấy phép từ các nguồn mới với Git tại commit đã chọn.
- `python tools/validate.py --upstream` kiểm 60 nhánh, 53 file nguồn khóa SHA-256, 17 skill ở cả sáu profile với nhóm all. quick_validate.py của skill-creator xác nhận 17 điểm vào hợp lệ.
- `python -m unittest discover -s evals -v` đạt 35/35. Thử bản 0.4.0 → 17 skill → nhóm security và operations → tám skill → gỡ. Kiểm hash nguồn, giấy phép, thay đổi riêng, đường dẫn, khôi phục sau lỗi và tính lặp lại.
- Kiểm tra bằng hàm unpack của trình cài với 13 ZIP. Mỗi profile có gói mặc định 8 skill và nhóm all 17 skill. Backend với analysis, architecture, development và security có 13 skill.

## Ba lượt thử định tuyến độc lập

Mỗi agent nhận một tình huống tổng hợp và được hướng dẫn đọc AGENTS.md của một fixture Full-stack có đủ nhóm. Kết quả dựa trên câu trả lời và danh sách tài liệu agent báo đã đọc. Mục đích là đánh giá quyết định và định tuyến. Các ca này chưa kiểm chứng chạy ứng dụng hoặc triển khai thực.

| Đầu vào | Skill sau workflow | Kết quả |
|---|---|---|
| QA báo lỗi hoàn ngày 30, FR và UC mâu thuẫn, thiếu build và múi giờ | qa-triage, clarify | Giữ báo cáo mở, yêu cầu bằng chứng, đưa ra câu hỏi về quy tắc biên và mốc tính ngày trước khi lập plan |
| Đề xuất microservice dùng chung DB để xuất CSV và lấy tenant từ client | solution, code-standards, security, planning | Yêu cầu quyền được xác minh tại server, thử phương án trong module hiện tại trước, nêu ca cách ly tenant và đánh dấu thiếu dữ liệu tải |
| Form mất dữ liệu khi bị 403, staging thiếu cấu hình, p95 tăng ba lần | ui-ux, release, operations, handover | Dừng đề xuất lên production, tách bằng chứng từng môi trường, nêu cách kiểm giao diện, so sánh tải, điều kiện phục hồi và bàn giao |

## Chi phí đọc tĩnh

`python tools/measure.py dist/custom-dev-0.5.0-full-stack-groups-all.zip` với o200k_base. Tổng YAML của 17 skill là 550 token. Khối AGENTS.md tùy chọn cho Codex là 184 token. Mỗi hàng sau tính một SKILL.md và một hướng dẫn, chưa cộng prompt, mã nguồn, công cụ hay các bước khác.

| Nhánh | Token |
|---|---:|
| clarify / round | 326 |
| qa-triage / verdict | 357 |
| solution / boundary | 399 |
| code-standards / standard | 381 |
| security / baseline | 337 |
| ui-ux / screen | 362 |
| release / rollout | 326 |
| operations / incident | 346 |
| handover / delivery | 321 |

Đây là các đường đọc cố định. Chưa đo độ trễ hay chi phí đầy đủ của phiên trên từng IDE.
