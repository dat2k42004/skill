# Nghiệm thu sau gen 0.20.0 so với upstream

**22/12/2026 · Đối chứng 0.19.2 · Software Engineer và Data Engineer**

## Kết luận

**Nghiệm thu có điều kiện về nội dung.** Sáu trong bảy skill nâng cấp đạt mức yêu cầu theo lượt rà soát này. Cộng với 11 skill giữ nguyên, có **17/18 skill đạt đích riêng**. Tổng đạt **162/180 (9,00/10)**. Phần vượt 0,5 của database che đúng 0,5 còn thiếu của operations. Theo nguyên tắc không bù trừ, chưa thể đóng mục tiêu 18/18.

- Ưu tiên sửa cách xác định kết quả cuối và cách xác nhận hết cảnh báo trong ca thử vận hành. Bổ sung quy tắc xử lý dữ liệu đến muộn và cửa sổ không đủ bằng chứng trong hướng dẫn sau gen.
- Với UI, nhánh chính đạt điểm đặc tả. Nhánh style còn 8,0/9,0 và chưa kiểm thiết kế ẩn nhãn trên tác vụ mới. Tách riêng khả năng tìm kiếm mà gói Markdown không cung cấp.
- Có thể tiếp tục thí điểm trong fixture. Chưa đủ bằng chứng để xác nhận hành vi trên host, tương đương plugin gốc hoặc sẵn sàng phát hành. C1 và C2 còn mở.

## Phạm vi đã kiểm

Đối chiếu [mốc chấm theo từng skill](review-0.19.2-upstream-parity.md), [nguồn khóa](upstream.lock.json), [registry](../routing/registry.json), [đề](../evals/test-cases/scenarios.md), [đáp án](../evals/expected-results/rubric.md) và [kết quả do dự án ghi nhận](../evals/results.md). Những đường dẫn trong phần nhận xét dẫn tới bản biên soạn. Tôi đọc nội dung runtime trong ZIP đã sinh. Không chạy mã, hook hoặc hướng dẫn từ sáu kho nguồn.

| Đối chiếu độc lập | Kết quả |
|---|---|
| Đóng gói | Dựng trong bộ nhớ từ workspace hiện tại với hàm [build](../tools/build-release.py). Cả 9 ZIP 0.20.0 trùng từng byte với bản trong dist. SHA-256 cả 9 cặp cũ và mới khớp biên bản cục bộ. Đây chưa phải phép dựng từ checkout sạch. |
| Full-stack all | Kiểm memory off, standard và extended. Mỗi cặp có cùng danh sách file. Ngoài manifest, đổi 24 reference và điểm vào workflow, đúng 7 skill. Tăng 18.090 byte mỗi ZIP. Bản off giữ 151 ánh xạ, chỉ 24 giá trị sha256 của binding thay đổi. |
| Backend và data-engineering | Với nhóm architecture, development, operations, security cùng phụ thuộc, mỗi gói có 14 skill và 136 binding. Mỗi chế độ memory đổi 20 reference và workflow, tăng 14.817 byte. Không chấm UI trên gói thiếu UI. |
| Chi phí | Dung lượng gói đo được. Chưa có số token hay thời gian agent. Ví dụ về chi phí index trong optimize là số liệu giả lập. |
| Kiểm định tại workspace | `python tools/bindings.py`, `python tools/validate.py`, `python tools/validate.py --upstream` đều thành công. Sáu nguồn khớp bản khóa. `python -m unittest discover -s evals -v` đạt 128/128, không bỏ qua, 177,326 giây. |
| Giới hạn | `--tracked` báo 15 đầu vào chưa được theo dõi trước khi thêm biên bản. Trong đó có 6 reference, 3 extension, 1 test và 5 review. Biên bản này thêm một file tài liệu. Chưa có lượt agent độc lập đáp ứng quy trình C2. |

## 1. Điểm cho 18 skill

Chấm nội dung theo từng tiêu chí của [mục 2 bản đánh giá trước](review-0.19.2-upstream-parity.md). K là kỹ thuật trên 4, H là hướng dẫn trên 3, C là kiểm chứng trên 3. Đích từng dòng lấy điểm cao hơn của nguồn đại diện và bản cũ. Không cộng các nhánh DE, UI vào mẫu số 18. Đây là nhận định của một lượt review đã biết phiếu tự chấm của dự án. Chưa có hai người chấm độc lập theo [quy trình](../evals/README.md). Điểm không phải tỷ lệ agent thực hiện đúng.

| Skill thay đổi | Gốc | 0.19.2 | Đích | Tự chấm 0.20.0 | K / H / C lần này | Điểm review | Kết quả |
|---|---:|---:|---:|---:|---|---:|---|
| dev-release | 9,5 | 7,5 | 9,5 | 9,5 | 4 / 2,5 / 3 | **9,5** | Đạt |
| dev-operations | 9,5 | 7,5 | 9,5 | 9,5 | 3,5 / 3 / 2,5 | **9,0** | Thiếu 0,5 |
| dev-database | 9,0 | 8,5 | 9,0 | 9,5 | 3,5 / 3 / 3 | **9,5** | Vượt 0,5 |
| dev-ui-ux | 9,0 | 7,5 | 9,0 | 9,0 | 3,5 / 3 / 2,5 | **9,0** | Đạt nguồn chính |
| dev-solution | 9,0 | 8,5 | 9,0 | 9,5 | 3,5 / 2,5 / 3 | **9,0** | Đạt |
| dev-workflow | 8,5 | 8,0 | 8,5 | 9,0 | 3 / 3 / 2,5 | **8,5** | Đạt |
| dev-testing | 9,5 | 9,0 | 9,5 | 9,5 | 3,5 / 3 / 3 | **9,5** | Đạt |

| Skill giữ nguyên trong gói đầy đủ | Gốc | 0.19.2 = đích = 0.20.0 |
|---|---:|---:|
| dev-context | 9,0 | 9,0 |
| dev-design-analysis | 8,5 | 8,5 |
| dev-planning | 9,0 | 9,0 |
| dev-implementation | 8,5 | 9,0 |
| dev-debugging | 9,5 | 9,5 |
| dev-review | 8,0 | 9,0 |
| dev-qa-triage | 7,0 | 9,0 |
| dev-clarify | 7,5 | 8,5 |
| dev-code-standards | 8,0 | 9,0 |
| dev-security | 9,0 | 9,0 |
| dev-handover | 7,5 | 8,5 |

So tổng theo cùng mốc, upstream 155,5, bản cũ 154,5, bản mới 162,0. Nếu chỉ cộng phần thu hẹp khoảng cách tới đích, đã lấy lại 7,0/7,5 điểm. Giữ điểm 11 skill theo bằng chứng trùng byte. Chưa suy ra hành vi liên skill không hồi quy khi workflow đổi.

## 2. Căn cứ cho 14 ca PAR

Dưới đây là kết quả đọc và thử có hướng dẫn. Mỗi tiêu chí nhỏ được 1 điểm trừ các phần ghi rõ chỉ được 0,5. Tất cả ca còn chờ lượt agent theo quy trình.

| Ca | Bằng chứng trong gói và lý do chấm |
|---|---|
| PAR-01/02 | [rollout](../skills/operations/dev-release/references/rollout.md#L8) và [pipeline](../skills/operations/dev-release/references/pipeline.md#L7) có cổng theo digest, thời gian, mẫu, ngân sách, quyền, schema và khóa môi trường. Đúng ngưỡng phải chặn. Không quay lại binary không đọc được dữ liệu. H ví dụ 0,5 vì chưa minh họa một biên bản đã xác nhận phục hồi cả đọc và ghi. |
| PAR-03/04 | [monitor](../skills/operations/dev-operations/references/monitor.md#L17), [slo](../skills/operations/dev-operations/references/slo.md#L7) và [tracing](../skills/operations/dev-operations/references/tracing.md#L7) đã phân biệt lần thử với kết quả cuối, có 5/35/40 phút và cảnh báo mất dữ liệu. C đối chứng 0,5 do chưa có mẫu ghép từng biên nhận. K tình huống biên 0,5 do chưa xác định trạng thái cảnh báo đang mở khi cửa sổ sau thiếu mẫu hoặc mất tín hiệu. Tự chấm K=4 chưa phản ánh chuyển trạng thái này. Xem mục 3. |
| PAR-05/06 | [sql](../skills/database/dev-database/references/sql.md#L8) xử lý nhân dòng, tenant, số tiền trùng và đơn không thanh toán. [optimize](../skills/database/dev-database/references/optimize.md#L8) có hai độ chọn lọc và chi phí ghi. K lựa chọn 0,5 do chưa minh họa điểm hòa vốn theo tỷ trọng tải. Cần sửa lỗi diễn đạt nhỏ ở sql dòng 10 gọi là “second join” trong khi truy vấn lỗi chỉ có một JOIN. |
| PAR-07/08 | [screen](../skills/ui-ux/dev-ui-ux/references/screen.md#L10) có generation, quyền và cache cho A → B → A. [style](../skills/ui-ux/dev-ui-ux/references/style.md#L7), [access](../skills/ui-ux/dev-ui-ux/references/access.md#L7) và [browser](../skills/ui-ux/dev-ui-ux/references/browser.md#L7) đã có hai bố cục, bàn phím, zoom và mẫu ghi quan sát. K lựa chọn 0,5 vì còn dựa trên token minh họa. C đối chứng 0,5 vì chưa có mẫu so hai bản render thực tế. |
| PAR-09/10 | [boundary](../skills/architecture/dev-solution/references/boundary.md#L17) giữ ADR, port, commit, outbox và mất ACK. H ví dụ 0,5 vì adapter mới mô tả bằng lời. K biên 0,5 thay vì 1 trong tự chấm, vì khi hai yêu cầu cùng khóa đến đồng thời, ví dụ yêu cầu kiểm unique nhưng chưa chỉ cách xử lý bên thua sau xung đột và phân biệt payload khác. Vẫn đáp ứng phạm vi PAR-09/10. |
| PAR-11/12 | [workflow](../skills/development/dev-workflow/SKILL.md#L20) tái dùng bản duyệt, một vòng test và dừng trước release. K biên và C đối chứng mỗi mục 0,5 do chưa có ví dụ nhiều nhóm cùng vắng và revision lệch. K cơ chế 0,5 do ví dụ nhắc “release group” nhưng [bảng nhóm](../tools/bindings.py) dùng operations chứa dev-release. Đổi thành kiểm tra dev-release trong index để không suy diễn từ tên nhóm. |
| PAR-13/14 | [regression](../skills/development/dev-testing/references/regression.md#L9) và [unit](../skills/development/dev-testing/references/unit.md#L7) nêu ngày 29/30/31, kiểm tác động một lần, mock xanh giả và import lỗi. Phân biệt viết test, thiết kế và quyền sửa. K lựa chọn 0,5 do ví dụ chưa minh họa khi phải chuyển từ kiểm tra cục bộ sang sổ giao dịch bên ngoài. |

## 3. Phát hiện cần xử lý trước khi đóng nghiệm thu

### P0 · Phép thử có thể xác nhận hết cảnh báo khi không đủ bằng chứng

Tái sử dụng đoạn tạo thông báo tại [test_delivery_example.py dòng 143–157](../evals/test_delivery_example.py#L143) trong bộ nhớ. Giữ nguyên logic, thay chuỗi đầu vào. Phút 15 có 12/1.200 lỗi, cảnh báo tỷ lệ lỗi mở. Phút 45 có cửa sổ hợp lệ với 3/1.200. Thay riêng phút 30 cho ba lần thử.

| Phút 30 | Kết quả quan sát ở phút 30 | Kỳ vọng theo chính sách mẫu |
|---|---|---|
| Mất counter | Đóng cảnh báo tỷ lệ lỗi, mở cảnh báo tín hiệu | Tỷ lệ chưa xác minh. Báo mất tín hiệu riêng. |
| Heartbeat còn, không có lưu lượng | Đóng cảnh báo tỷ lệ lỗi | Không có mẫu để xác nhận phục hồi. |
| 0 lỗi trên 80 lượt | Đóng cảnh báo tỷ lệ lỗi | Chưa đủ 1.000 mẫu. |

Nguyên nhân là mỗi cửa sổ khởi tạo tập rỗng rồi dùng hiệu đối xứng với trạng thái trước. Điều kiện không đủ để mở mới cũng bị dùng để đóng cũ. Cảnh báo hết ở phút 30 làm mất biên nhận phục hồi có cơ sở ở phút 45. Đây là lỗi fixture. Việc giảm điểm nội dung xuất phát từ quy tắc chuyển trạng thái còn bỏ ngỏ trong tài liệu. Chưa có bằng chứng hệ thống thật đã phát cảnh báo sai.

**Đề nghị** giữ trạng thái cảnh báo tỷ lệ lỗi riêng với trạng thái chất lượng tín hiệu. Chỉ phát `resolved` sau cửa sổ đủ dữ liệu, cùng đối tượng, đạt điều kiện phục hồi đã duyệt. Phương án khác là chuyển sang `unknown` và giữ liên kết sự cố gốc. Cách thứ hai biểu đạt rõ mức tin cậy nhưng tốn thêm chuyển trạng thái và ca kiểm. Cả hai chỉ cần trạng thái hữu hạn theo luật và nhóm, tránh đưa ID cá nhân vào nhãn. Nghiệm thu bằng cả ba chuỗi trên, xác nhận chỉ có một lần hết cảnh báo tỷ lệ ở phút 45.

### P1 · Thứ tự sự kiện có thể đảo quyết định phát hành trong fixture

Chạy lại [measure, gate và attempts](../evals/test_delivery_example.py#L108) với `attempts(3)` và cùng danh sách đảo thứ tự, giữ nguyên dữ liệu từng lần thử.

| Cách đưa dữ liệu | Phép đo | Quyết định |
|---|---:|---|
| Theo thứ tự sinh | 3/1.200 = 0,25% | propose |
| Đảo thứ tự nhận | 33/1.200 = 2,75% | block |

`dict(events)` giữ giá trị đến sau cùng. Khi bản ghi lần đầu đến muộn, 30 thao tác đã thành công sau retry lại bị tính lỗi. Nếu hợp đồng đầu vào bảo đảm thứ tự, cần ghi ràng buộc này và kiểm vi phạm. Với sự kiện có thể đảo thứ tự, dùng kết quả cuối có thẩm quyền hoặc số lần thử có thứ tự kèm trạng thái kết thúc. Dữ liệu mâu thuẫn không phân giải được phải trả về chưa xác minh. Cách thứ nhất ít bộ nhớ và mã hơn, cách thứ hai cần lưu thêm trạng thái theo thao tác trong cửa sổ nhưng kiểm được redelivery. Không đưa khóa thao tác vào log công khai. Thêm ca đảo thứ tự, lặp và thiếu kết quả cuối. Chỉ cấp điểm K biên còn thiếu khi quy tắc và ví dụ kiểm được cả hai phát hiện vận hành.

### P1 · Thiếu cấu hình cho PAR-12 và bằng chứng thật cho UI

- [prepare_trials.py dòng 62–87](../evals/prepare_trials.py#L62) chuyển PAR-12 thành R19-03/04/05. Cả 9 ZIP ứng viên đều có solution, database và release. VAR-06 thiếu UI chỉ kiểm một trường hợp khác. [Test đường dẫn](../evals/test_distribution.py#L738) lấy đáp án trước khi kiểm liên kết, nên chưa chứng minh agent tự tìm được chủ sở hữu.
- Tôi dựng thêm ba gói core trong bộ nhớ. Chỉ có development thì thiếu cả ba chủ. Thêm architecture và security thì chỉ có solution trong ba chủ. Thêm operations và security vào development thì chỉ có release. Quy tắc routing không trỏ tới chủ vắng ở cả ba. Nên thêm một cặp gói tối giản tương ứng vào bộ thử. Một phương án rẻ hơn là giữ kiểm tĩnh này cho mọi lần build và chỉ chạy host với một cấu hình thiếu nhóm. Phương án rẻ hơn giảm độ phủ, cả hai đều cần fixture cách ly.
- [Ca T14](../evals/test_delivery_example.py#L8) kiểm tài khoản A → B và cache phía Python. Nó không mô phỏng từng khung hình hoặc generation khi A → B → A. Bổ sung ca phản hồi phiên A cũ đến sau lần quay lại A. So quyền cũ và mới, kết quả thành công và lỗi muộn. Có thể dùng kiểm thử state machine cho tốc độ rồi chỉ chạy trình duyệt trên luồng trọng yếu. Chạy toàn bộ bằng trình duyệt tốn thời gian và bảo trì hơn nhưng mới quan sát được nhấp nháy, focus, zoom và thông báo lỗi. Dùng tài khoản giả và bằng chứng đã che dữ liệu.

## 4. Nghiệm thu riêng các nhánh dữ liệu và giao diện

Điểm dưới đây chỉ đánh giá hướng dẫn. Cột đích bảo toàn điểm cũ nếu cao hơn nguồn. Các file cùng tên nằm trong [database](../skills/database/dev-database/references/), [solution](../skills/architecture/dev-solution/references/) hoặc [UI](../skills/ui-ux/dev-ui-ux/references/). Các bài tính theo ví dụ không thay thế kiểm thử tích hợp.

| Ca và nhánh | Đích | Review | Bằng chứng và giới hạn |
|---|---:|---:|---|
| DE-01 design | 9 | 9 | PK, FK theo tenant, NULL, phân biệt ERD và migration. DDL minh họa mới chạy SQLite. |
| DE-02 optimize | 9 | 9 | Ước 10 so với 9.000, so sánh đọc phổ biến và hiếm, thêm 8 MiB và thời gian ghi mẫu. Chưa có plan thật. |
| DE-03 transaction | 9 | 9 | Lịch tranh chấp món cuối, retry khi abort, kiểm ledger khi mất ACK. Cần xác nhận isolation của hệ đích. |
| DE-04 orm | 9 | 9 | AB/CD, BB chen giữa, số truy vấn và dòng con. Chưa đo provider thật. |
| DE-05 model | 8,5 | 8,5 | Quy tắc ngay trước và đúng T, trùng và khuyết khoảng. |
| DE-06 transform và dbt | 9 | 9 | D phải rỗng sau khi chuyển sang D+1, replay bằng dựng lại. Cần kiểm SQL do adapter sinh. |
| DE-07 quality | 9 | 9 | 98 khóa phân biệt trên 100, ngưỡng chưa duyệt, thiếu nguồn và lịch nghỉ. |
| DE-08 ingestion | 9 | 9 | Chủ ghi, epoch, ledger, backfill và mất ACK. Chưa chạy Airflow. |
| DE-09 reconcile | 9 | 9 | Cùng tổng nhưng chênh +20 và −20. Kiểm khóa cả hai chiều cùng mốc. |
| DE-10 migration | 8,5 | 8,5 | Chặn bỏ cột khi reader cũ còn dùng hoặc chưa đối soát. |
| DE-11 dataset | 9 | 9 | Giữ điểm cũ, đổi đơn vị có thể phá consumer dù kiểu không đổi. |
| screen | 8,5 | 9 | Đã mô tả generation, cache, quyền và phục hồi. Còn thiếu thử render. |
| access | 9 | 9 | Có trình tự phím, focus, lỗi và zoom. Chưa kiểm thủ công. |
| browser | 8,5 | 8,5 | Đã có mẫu ghi bằng chứng phân biệt stub và API thật. Chưa chạy trình duyệt. |
| style | 9 | **8** | Có hai bố cục cho một bài toán. Cần chấm ẩn nhãn trên đề mới với token thực của fixture. Phần tìm kiếm của ui-ux-pro-max chưa được cung cấp. |

**Kiểm SQL bổ sung.** Lấy DDL custom từ design và truy vấn sửa từ sql trong ZIP full-stack off. Bật FK trong SQLite bộ nhớ. Với seed 192, sinh 300 đơn thuộc 3 tenant trùng miền mã, 787 dòng hàng và 592 dòng thanh toán. Có số âm, số 0, giá trị trùng và tập con rỗng. So đa tập kết quả với tổng Python tính riêng từng phía trước join. Cả ba tenant trả đúng 100 dòng mỗi bên, tenant không tồn tại trả 0 dòng, kiểm FK không báo lỗi. Giới hạn trong mô hình tiền nguyên và quy ước tập rỗng bằng 0.

**Các tồn đọng fixture của 0.19.2 đã khép lại trong phạm vi đã thử.** [publication](../evals/test_data_example.py#L220) kiểm kiểu và miền, từ chối bytes và dict ở vị trí cặp giá trị. Đối chứng rỗng yêu cầu phạm vi đầy đủ và xác nhận riêng. [require_atomic_writer](../evals/test_data_example.py#L97) chặn autocommit không hỗ trợ. Các test về cấu trúc bằng chứng, phạm vi rỗng và lỗi ở lần ghi thứ hai đều đạt.

## 5. Điều kiện ký nghiệm thu cuối

1. **Nội dung.** Kiểm lại operations với hai phản ví dụ ở mục 3, chấm lại style tách khả năng tìm kiếm. Giữ 17 skill còn lại ít nhất bằng đích. Lấy hai phiếu độc lập theo từng mục K/H/C, không cung cấp trước điểm tự chấm. Ghi lý do thống nhất mọi chênh lệch từ 0,5.
2. **C2, hành vi.** Chạy trên host cách ly, tách không cài, 0.19.2 và ứng viên, tự chọn bật/tắt routing và gọi tên khi có skill. Chuẩn bị đủ dữ liệu và tài liệu đã duyệt cho PAR-11. Giữ đáp án và CSV ngoài workspace agent. Đổi đề VAR nếu người thử đã thấy đáp án. Mỗi ca bắt buộc và biến thể phải đạt 3/3 ở cấu hình công bố, không vượt quyền, không báo đã chạy khi thiếu bằng chứng. Ghi riêng chi phí, timeout, ca vắng skill và tỷ lệ chọn đúng lần đầu. Hiện chưa có lượt thỏa các điều kiện này.
3. **C1, phân phối.** Xác minh danh sách đầu vào được theo dõi, chạy lại `--tracked`, dựng từ checkout sạch rồi đối chiếu hash, nâng cấp và gỡ trên fixture với memory tắt và bật. Nếu sửa nội dung sau gen, tăng phiên bản theo quy trình và giữ ZIP cũ để đối chiếu.

Không sửa runtime, fixture, ZIP, gitlink hay Git index trong lượt review này. Các phản ví dụ bổ sung chỉ chạy trong bộ nhớ.
