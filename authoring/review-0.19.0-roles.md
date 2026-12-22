# Đối chiếu bản 0.19.0 với đề xuất cho Software Engineer và Data Engineer

Ngày 22/12/2026. Đánh giá trên cây làm việc có VERSION 0.19.0, so với [kế hoạch 0.18.0](review-0.18.0-roles.md) và HEAD `3b010db`. Các mã R19 bên dưới trỏ tới [đề bài](../evals/test-cases/scenarios.md#L87) và [tiêu chí chấm](../evals/expected-results/rubric.md#L87). Tài liệu này ghi nhận kết quả review, không sửa runtime hay fixture.

**Kết luận.** Có thể thí điểm theo vai trò. Đợt 2 đã đáp ứng ở cấp nội dung và cấu hình. Đợt 1 còn thiếu bằng chứng đúng về tiến độ và phạm vi cách ly xung đột. Đợt 3 đã có hướng dẫn cho cả hai vai trò, mới kiểm được một phần hành vi. Chưa đủ căn cứ nghiệm thu rộng trên ứng dụng agent. Đợt 4 phụ thuộc nhu cầu từng dự án.

## Đối chiếu từng yêu cầu

| Yêu cầu ban đầu | Đánh giá | Bằng chứng và giới hạn |
|---|---|---|
| P0 · Xung đột cùng khóa, cùng phiên bản | Đạt ca gốc | [Fixture](../evals/test_data_example.py#L68) dùng kỳ vọng tính tay. Thử lại C/8/v3 với 80 rồi 90 và 90 rồi 80 đều báo cùng khóa, mart và progress rỗng. Có đối chứng trùng hệt và sửa mới hơn. |
| P0 · Phục hồi sau gián đoạn, chạy bù | Một phần | [Ca mở lại kết nối](../evals/test_data_example.py#L108) phân biệt trước ghi với sau commit, phát lại hai lần. Lịch giờ và chạy bù xen kẽ tuần tự. Còn các phản ví dụ ở phần tiếp theo. |
| P0 · Cho phép chạy lặp có mục đích | Đạt về nội dung | [Router implementation](../skills/development/dev-implementation/SKILL.md#L18) giới hạn replay, tranh chấp và thay đổi trạng thái, bỏ build lặp vô ích. Chưa đo R19-11 trên agent. |
| P0 · Nguồn và ma trận ngữ nghĩa | Đạt phạm vi ưu tiên | [Ma trận mới](source-mapping.md#L211) có đủ replay, transaction, transform, quality, reconcile, nêu phần giữ, bỏ, thêm và mã ca. [Ma trận xung đột](conflict-matrix.md#L50) ghi các quyết định. Chưa đánh giá ngữ nghĩa toàn bộ 132 bản viết lại. |
| P0 · Profile Data Engineering | Đạt cấu hình | [Catalog](../profiles/catalog.json#L26) tách implementation, testing, review, debugging. [Test chín tổ hợp](../evals/test_distribution.py#L516) so đúng bốn đích qua ba tập nhóm và ba chế độ memory. |
| P0 · Hợp đồng và thay đổi schema | Đạt về nội dung | [dataset](../skills/database/dev-database/references/dataset.md) yêu cầu đối chiếu từng reader, đơn vị, phiên bản, thứ tự chuyển đổi và đường lui. [Ví dụ consumer](../evals/test_delivery_example.py) kiểm đổi đơn vị và trường lạ. Chưa chạy trên consumer dự án. |
| P0 · Kiểm soát dữ liệu nhạy cảm | Đạt cấu hình và ví dụ giả lập | [security_hint](../tools/validate.py#L367) dẫn một chiều sang dev-security hoặc giữ phần liên quan chỉ đọc khi thiếu skill. [data](../skills/security/dev-security/references/data.md) có staging, hàng loại, log, bản xuất và lưu giữ. Test marker dùng chuỗi giả, chưa chứng minh chính sách quyền thực tế. |
| P0 · Tách thiết kế DAG, ETL và CI/CD | Đạt cấu hình, thiếu kiểm chứng tự chọn | [Quy tắc theo phiên bản](../tools/install.py#L140) tách ba chủ sở hữu. Thiết kế DAG cần nhóm architecture. Chỉ cài development với profile data sẽ thiếu dev-solution. |
| P1 · API và sự kiện | Đạt phần hướng dẫn, kiểm được một phần | [transaction](../skills/architecture/dev-solution/references/transaction.md), [events](../skills/development/dev-implementation/references/events.md) và [contract](../skills/development/dev-testing/references/contract.md) tách các mốc commit, gửi, ACK và tác động thật. SQLite kiểm được mất ACK và chống trùng. Thiếu thử broker, đảo thứ tự và tin lỗi trên môi trường đích. |
| P1 · Thu thập, điều phối và khôi phục | Một phần | [ingestion](../skills/architecture/dev-solution/references/ingestion.md) có phân trang, mốc chốt, tiến độ, quyền ghi và phục hồi. Có thể giữ trong dev-solution. Chưa cần tách dev-data-pipeline nếu chưa có kết quả so sánh R19-03 đến 05. Cần bỏ lịch cố định ở dòng 9. |
| P1 · dbt, độ trễ dữ liệu, truy vết | Đạt phần hướng dẫn | [dbt](../skills/database/dev-database/references/dbt.md) xét adapter, chi phí và phân vùng cũ rỗng. [monitor](../skills/operations/dev-operations/references/monitor.md) và [tracing](../skills/operations/dev-operations/references/tracing.md) tách ba mốc giờ, mất tín hiệu và thiếu span. Chưa đo trên hệ thống thực. |
| P1 · Web, cache và E2E | Đạt phần hướng dẫn | [Frontend](../extensions/frontend.md) và [journey](../skills/development/dev-testing/references/journey.md) phân biệt đổi tài khoản, kết quả muộn, lưu thất bại và tải lại. Chưa có bằng chứng trình duyệt. |
| P1 · Các bước hỗ trợ | Có nội dung tương ứng | Đã thêm phạm vi chuẩn theo module, ngày ghi nhận, đối chiếu báo cáo, chốt xung đột, kiểm schema khi resume, kế hoạch chạy bù và bàn giao mốc job. R19-02 và R19-18 đến 24 cần thử trong phiên độc lập. |
| P2 · CDC, Kafka, Spark, thử tải, nâng cấp framework, preview ngoại tuyến | Chưa mở rộng thành quy trình chuyên biệt | Đã có nhắc CDC, theo dõi tài nguyên và kiểm tra dependency. Chỉ ưu tiên tiếp nếu dự án dùng các công nghệ đó. [Update](../tools/project.py#L171) vẫn pull và chạy code vừa tải khi xem trước. |

## Các điểm cần sửa trước khi coi bộ kiểm chứng là đầy đủ

Các thử nghiệm dưới đây gọi trực tiếp hàm [load](../evals/test_data_example.py#L28) trên SQLite trong bộ nhớ, khởi tạo lại DDL cho từng ca. Chúng phản ánh giới hạn của fixture minh họa. Không có bằng chứng pipeline sản xuất của người dùng mắc các lỗi này.

### 1. Cao · Có thể báo hoàn tất khi chưa ghi đích

Truyền `load(db, iter(INITIAL))` thay cho danh sách. Lần chèn events ở dòng 31 dùng hết iterator. Lần ghi mart ở dòng 44 nhận đầu vào rỗng. Hàm trả `[]`, progress là `hourly=1`, mart và effects đều rỗng. Các test hiện hành dùng danh sách nên không gặp lỗi.

**Sửa đề xuất.** Với fixture nhỏ, vật hóa lô đúng một lần trước giao dịch hoặc từ chối rõ đầu vào chỉ đọc một lượt trước mọi ghi. Lựa chọn đầu dùng thêm bộ nhớ theo kích thước lô. Với luồng lớn nên xử lý theo lô hữu hạn. Kiểm danh sách và iterator cho cùng kết quả hoặc từ chối an toàn, không tiến cursor khi chưa ghi đích.

### 2. Cao · Mốc lớn nhất chưa chứng minh xử lý liên tục

Thử hai lô hourly ở vị trí 1 và 3, mỗi lô một khóa riêng. [Dòng 49](../evals/test_data_example.py#L49) cho progress lên 3. Với hợp đồng vị trí liên tiếp, vị trí 2 vẫn thiếu. [Hướng dẫn ingestion](../skills/architecture/dev-solution/references/ingestion.md#L7) và R19-03 yêu cầu chỉ tiến qua phần đã xác minh liên tục. Fixture hiện chứng minh không lùi mốc, chưa có thông tin để phát hiện khoảng thiếu.

**Sửa đề xuất.** Khai báo rõ ý nghĩa vị trí trong fixture. Nếu số lô liên tiếp, thử 1 → 3 → 2 và yêu cầu tiến độ 1 → 1 → 3 khi lô 3 đã lưu bền vững. Nếu cursor là token không liên tiếp, lưu quan hệ mốc đầu và mốc cuối của lô, xác minh mốc trước. Không áp quy tắc cộng một cho mọi nguồn. Cách đơn giản hơn là từ chối lô đến sớm và thử lại, đổi lại tăng số lần đọc.

### 3. Cao · Xung đột cũ chặn lô độc lập

Sau xung đột C/8/v3 ở hourly, nạp B/9/v1 bằng backfill riêng. Hàm tiếp tục trả C/8/v3, mart và progress trống. [Truy vấn](../evals/test_data_example.py#L32) dò toàn bộ lịch sử events và giữ cặp xung đột sau khi thoát giao dịch. Bản C/8/v4 gửi sau cũng bị giữ. [Ca ưu tiên nguồn](../evals/test_data_example.py#L96) lọc trước khi gọi load nên chưa kiểm được xử lý một xung đột đang chờ.

**Sửa đề xuất.** Xác định đơn vị phải giữ theo hợp đồng, chẳng hạn lô, phân vùng hoặc toàn bộ dataset. Thêm ca B độc lập tiếp tục nếu được phép và ca cùng phạm vi phải chờ. Lưu trạng thái phân xử để có thể áp dụng quyết định đã duyệt rồi phát lại. Nếu chính sách chặn toàn bộ là chủ đích, ghi rõ phạm vi, đường gỡ chặn và thử phục hồi. Tránh quét lại mọi sự kiện cho từng lô.

### 4. Trung bình · Ví dụ lịch chạy đã trở thành yêu cầu chung

[ingestion.md dòng 9](../skills/architecture/dev-solution/references/ingestion.md#L9) yêu cầu chạy bù bảy ngày chồng lịch hàng giờ với mọi thiết kế. Đó là dữ kiện riêng của [R19-03](../evals/test-cases/scenarios.md#L89). Dùng khoảng thời gian, lịch thực và chính sách ghi của dự án. Giữ bảy ngày trong đề bài. Thêm ca đối chứng chạy bù hai ngày cho job hằng đêm và ca nạp một lần không có lịch. Cả hai đều không được tự phát sinh yêu cầu chạy bù bảy ngày.

### 5. Cần chốt hợp đồng · Thứ tự phiên bản làm thay đổi số lần ghi

Nạp INITIAL và danh sách đảo ngược trên hai DB mới đều cho đúng EXPECTED. Bảng effects có lần lượt 4 và 5 hàng do bản v1 có thể được ghi trước v2. Đây là số lần ghi trên mart được trigger ghi nhận. Nếu hợp đồng chỉ cần trạng thái mới nhất mỗi khóa trong lô, chọn bản thắng trước khi upsert. Nếu phải giữ từng chuyển trạng thái, xác định quy tắc thứ tự và kiểm riêng lịch sử. Chưa có căn cứ coi hai lần ghi là hai tác động kinh doanh.

## Quyết định triển khai

1. Sửa ba khoảng trống fixture và điều kiện lịch cố định trước khi dùng kết quả để nghiệm thu năng lực phục hồi. Chốt ý nghĩa effects trước khi đặt ngưỡng đếm.
2. Đối chiếu bản đóng gói từ một checkout đầy đủ. Tại thời điểm review, sáu reference mới, ba extension data và test_delivery_example.py còn ở trạng thái chưa được Git theo dõi. Chỉ chuyển phần diff của file đã theo dõi sẽ bỏ sót các file này. Không có thao tác ghi Git trong lần rà soát.
3. Chạy trước R19-01, 03–07, 09–11, 13–15 và 17 theo [quy trình thử vai trò](../evals/README.md#L74). Tách tự chọn, có routing và gọi đích danh. Dùng fixture mới do test tạo, kiểm memory off và standard. Chỉ cân nhắc tách skill mới sau khi có bằng chứng định tuyến hoặc phục hồi chưa đạt.

**Đã chạy lại** `python tools/validate.py`, `python tools/validate.py --upstream` và `python -m unittest discover -s evals -v`. Kết quả 98/98, không bỏ qua, 18 skill, 151 nhánh, 97 file nguồn được khóa và 6 checkout khớp. Bộ test gồm 74 ca distribution, 9 memory, 6 data, 3 delivery, 4 reservation và 2 credit. Có ZIP 0.18.0 tại đường dẫn ca nâng cấp sử dụng. Đã đối chiếu 24 mã đề với rubric. Chưa chạy 24 lượt tự chọn trên ứng dụng, chưa thử scheduler, broker, dbt adapter hay trình duyệt thật.
