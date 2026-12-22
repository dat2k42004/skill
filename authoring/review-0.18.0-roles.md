# Đánh giá và kế hoạch cải tiến Custom Dev Skills 0.18.0

Ngày 22/12/2026 · Phạm vi là công việc của lập trình viên trên dự án có sẵn. Đánh giá dựa vào sáu checkout đã khóa tại [upstream.lock.json](upstream.lock.json). [Phụ lục 145 nhánh](review-0.18.0-mapping.md) nối từng đầu ra với nguồn.

## Kết luận cho hai vai trò

**Software Engineer** có thể thí điểm ngay với thay đổi backend có phạm vi rõ, đặc biệt là API, giao dịch, SQL, kiểm thử và điều tra lỗi. Với hệ thống nhiều dịch vụ, cần bổ sung cách chứng minh một yêu cầu chỉ tạo một tác động nghiệp vụ dù xảy ra lỗi giữa lúc ghi dữ liệu và phát sự kiện.

**Data Engineer** có thể dùng cho mô hình kho, SQL, biến đổi theo lô và đối soát. Khoảng trống lớn nhất nằm ở việc lấy dữ liệu, lưu tiến độ, khôi phục và theo dõi độ trễ. Khi job bị ngắt sau khi ghi đích, bộ hướng dẫn hiện tại chưa chỉ rõ cách xác định lô nào đã hoàn tất và lô nào phải chạy lại trong lúc lịch thường kỳ vẫn hoạt động.

**Quyết định đề xuất** là giữ 18 skill trong đợt sửa đầu, ưu tiên độ tin cậy của kiểm thử, định tuyến theo vai trò và kiểm soát dữ liệu. Sau đó thử tách một skill `dev-data-pipeline` nếu các ca điều phối và phục hồi cho thấy cần đầu ra riêng. Chỉ bổ sung hướng dẫn theo framework khi có dự án dùng framework đó.

| Cần tra cứu | Xem mục |
|---|---|
| Chọn nhóm cài và xác định giới hạn áp dụng | [Quyết định sử dụng](#quyết-định-sử-dụng) |
| Giữ gì, cải thiện gì cho từng skill | [Điểm mạnh và điểm yếu của 18 skill](#điểm-mạnh-và-điểm-yếu-của-18-skill) |
| Xem lỗi tái hiện được và rủi ro chưa kiểm chứng | [Phát hiện ưu tiên](#phát-hiện-ưu-tiên) |
| Kiểm tra nguồn gốc và các phần bị lược bỏ | [Độ bám upstream](#độ-bám-upstream) |
| Chọn phương án và chia việc | [Kế hoạch thực hiện](#kế-hoạch-thực-hiện) |
| Xác định khi nào có thể triển khai rộng hơn | [Nghiệm thu và xử lý hồi quy](#nghiệm-thu-và-xử-lý-hồi-quy) |

## Quyết định sử dụng

| Loại dự án | Khuyến nghị | Căn cứ và giới hạn |
|---|---|---|
| Backend nghiệp vụ, API, SQL, ORM, sửa lỗi | Thí điểm ngay trên repo có test và người review | Có đường từ yêu cầu đến giao dịch, tương thích, test và nghiệm thu. Có hướng dẫn riêng cho Spring/JPA, Minimal API/EF Core và một số tác vụ Python. Chưa có bằng chứng chạy cùng một thay đổi trên các stack đó. |
| Web full-stack | Thí điểm theo luồng người dùng | Có kiểm trạng thái giao diện, quyền, phản hồi sai thứ tự, accessibility và browser. Chưa sâu về fixture E2E, bộ nhớ đệm phía client, đồng bộ sau mutation và hồi quy giao diện. |
| Dịch vụ hướng sự kiện | Dùng có điều kiện | Có idempotency, hợp đồng phiên bản, truy dấu phát lại. Cần kiểm chứng riêng tính nhất quán giữa DB và broker, thứ tự sự kiện, thông điệp lỗi và phục hồi. |
| SQL, kho dữ liệu, mart, dbt theo lô | Thí điểm với nguồn nhỏ, đích cách ly, có kết quả chuẩn độc lập | Có grain, khóa, fact/dimension, Data Vault ở mức mô hình, incremental, dữ liệu trễ, xóa và đối soát. Chưa chứng minh với adapter dbt thực tế. |
| Thu thập dữ liệu, DAG, backfill đồng thời, CDC, streaming, Spark | Chưa đủ làm quy trình mặc định | Thiếu hướng dẫn xuyên suốt từ trạng thái đọc nguồn đến phục hồi, đo độ trễ dữ liệu, kiểm thử scheduler và chẩn đoán phân tán. Chỉ thêm phần theo stack khi dự án sử dụng. |

**Cấu hình thí điểm.** Backend dùng `DEV=backend`, kho dữ liệu dùng `DEV=data-engineering`. Với hai profile này, `SKILL_GROUPS='architecture development security operations'` cho 14 skill, tự có database. Nếu chỉ chọn `development` thì có 9 skill, thiếu cả `dev-solution`, `dev-code-standards`, `dev-security`, `dev-release` và `dev-operations`. Với web, chọn `DEV=full-stack` và thêm `ui-ux`. Thêm `analysis` khi cần xử lý yêu cầu mơ hồ hoặc phản ánh QA. Cấu hình nhiều nhóm làm tăng số mô tả phải chọn. Đo tỷ lệ chọn đúng trước khi bật toàn bộ.

## Điểm mạnh và điểm yếu của 18 skill

Điểm mạnh dưới đây là cơ chế quan sát được trong file nguồn. Cột cuối phân biệt giới hạn hiện có với phép thử đề xuất. Một ca chưa chạy là khoảng trống bằng chứng, chưa đủ để kết luận agent làm sai.

### Phân tích và thiết kế

| Skill | Điểm mạnh cần giữ | Điểm yếu hoặc giới hạn và cách cải thiện |
|---|---|---|
| [dev-context](../skills/analysis/dev-context/SKILL.md) | Tìm đúng đường gọi, phiên bản, kiểm tra lại nguồn khi tiếp tục công việc. | Chưa đo lợi ích của memory trên chuỗi việc data. Thử tiếp tục một task khi SQL không đổi nhưng schema nguồn đã đổi. Phải báo bằng chứng cũ hết hiệu lực. |
| [dev-design-analysis](../skills/analysis/dev-design-analysis/SKILL.md) | Nối yêu cầu với use case, sơ đồ, mã và test, giữ rõ mâu thuẫn. | Với chỉ số kinh doanh, cần làm rõ đơn vị, múi giờ, thời điểm ghi nhận và ý nghĩa một dòng. Thử cùng doanh thu nhưng hai cách xác định ngày. |
| [dev-qa-triage](../skills/analysis/dev-qa-triage/SKILL.md) | Tách quy tắc đã duyệt khỏi hiện tượng tái hiện và giải pháp QA đề xuất. | Hai báo cáo lấy ở thời điểm khác nhau dễ bị coi là lỗi. Bổ sung ca chỉ kết luận sau khi kiểm tra cùng phạm vi và mốc dữ liệu. |
| [dev-clarify](../skills/analysis/dev-clarify/SKILL.md) | Chỉ hỏi quyết định chưa chốt và có ảnh hưởng tới kết quả. | Cần thử tình huống dữ liệu cùng khóa và phiên bản nhưng khác nội dung. Nếu đã có quy tắc thì áp dụng, nếu thiếu thì nêu đúng quyết định cần chốt. |
| [dev-solution](../skills/architecture/dev-solution/SKILL.md) | Đặt quyết định kiến trúc đã duyệt trước ví dụ, kiểm ảnh hưởng và trạng thái sau lỗi. | Hướng dẫn giao dịch còn khái quát ở ranh giới DB và hệ thống gửi tin. Bổ sung bảng trạng thái trước commit, sau commit và mất xác nhận. |
| [dev-code-standards](../skills/architecture/dev-code-standards/SKILL.md) | Phân biệt chuẩn bắt buộc, suy luận, đề xuất và bằng chứng lỗi thời. | Cần thử quy tắc khác nhau giữa dịch vụ và kho dữ liệu trong cùng repo. Chuẩn đặt tên Java không được áp lên model SQL. |

### Phát triển phần mềm

| Skill | Điểm mạnh cần giữ | Điểm yếu hoặc giới hạn và cách cải thiện |
|---|---|---|
| [dev-workflow](../skills/development/dev-workflow/SKILL.md) | Chỉ điều phối các bước còn thiếu, bỏ qua việc đơn giản. | Chưa có chủ sở hữu riêng cho luồng nạp nhiều bước. Thử phân biệt thiết kế DAG, sửa SQL và phát hành dịch vụ khi cả ba đề bài đều có từ “pipeline”. |
| [dev-planning](../skills/development/dev-planning/SKILL.md) | Gắn đầu việc với phụ thuộc, file, điều kiện nghiệm thu và kết quả mong đợi. | Với xử lý lô cần nêu phần dữ liệu bị ảnh hưởng và điểm tiếp tục an toàn. Thử lập kế hoạch chạy bù mà không cấp quyền chạy job. |
| [dev-implementation](../skills/development/dev-implementation/SKILL.md) | Có kiểm soát thay đổi API, chống ghi trùng, giao dịch và lỗi từng phần. | Quy tắc tránh chạy lặp có thể cản kiểm chứng replay. Cần phân biệt lặp vì trạng thái đã đổi với lặp build cùng đầu vào. |
| [dev-testing](../skills/development/dev-testing/SKILL.md) | Một vòng kiểm thử cho mỗi hành vi, tách yêu cầu chỉ viết test khỏi sửa sản phẩm. | Fixture có thể đồng thời tính sai kỳ vọng và kết quả. Dùng dữ liệu chuẩn tính độc lập, đảo thứ tự và mô phỏng gián đoạn. |
| [dev-debugging](../skills/development/dev-debugging/SKILL.md) | Dùng ca tái hiện, đối chứng và tìm điểm lệch đầu tiên. | Thiếu mẫu nối mã lần chạy, lần thử, phân vùng, cursor và giao dịch đích. Kiểm bằng một lô ghi xong nhưng chưa lưu tiến độ. |
| [dev-review](../skills/development/dev-review/SKILL.md) | Tách kết luận về đặc tả, chuẩn và bằng chứng ở đúng phiên bản. | Checklist SQL chưa đủ để xác nhận một DAG có thể khôi phục. Bổ sung kiểm tra chỉ đọc về tiến độ, dữ liệu trễ, xóa và ghi đồng thời. |

### Dữ liệu, bảo mật, giao diện và vận hành

| Skill | Điểm mạnh cần giữ | Điểm yếu hoặc giới hạn và cách cải thiện |
|---|---|---|
| [dev-database](../skills/database/dev-database/SKILL.md) | Bao phủ SQL, ORM, migration, mô hình kho, biến đổi và đối soát theo khóa. Tách quyền soạn và chạy migration. | Đã có 14 nhánh. Bổ sung hợp đồng dữ liệu và chọn chiến lược dbt tại đây, tránh tập trung cả vòng đời điều phối job vào cùng bộ chọn. |
| [dev-security](../skills/security/dev-security/SKILL.md) | Có phân quyền theo tài nguyên và tenant, bảo vệ dữ liệu, truy vấn và thư viện phụ thuộc. | Điều kiện kích hoạt thiên về backend. Mở rộng cho staging, dữ liệu bị loại, bản xuất và thời hạn giữ dữ liệu theo chính sách dự án. |
| [dev-ui-ux](../skills/ui-ux/dev-ui-ux/SKILL.md) | Bao phủ trạng thái, bàn phím, khả năng tiếp cận và bằng chứng trình duyệt. | Chưa xác nhận dữ liệu hiển thị sau khi đổi tài khoản hoặc lưu thất bại. Giữ mô tả trạng thái tại đây, giao kiểm thử xuyên suốt cho dev-testing. |
| [dev-release](../skills/operations/dev-release/SKILL.md) | Tách đóng gói, phê duyệt, triển khai và phục hồi. | Mô tả “design a pipeline” quá rộng. Thu hẹp về CI/CD và kiểm thử cặp yêu cầu dễ nhầm với luồng dữ liệu. |
| [dev-operations](../skills/operations/dev-operations/SKILL.md) | Có đo tài nguyên, mục tiêu dịch vụ và xử lý sự cố. | Job hoàn tất vẫn có thể xuất dữ liệu cũ. Thêm phép đo độ trễ từng chặng, đường truy vết và cách phân biệt mất tín hiệu với không có dữ liệu mới. |
| [dev-handover](../skills/documentation/dev-handover/SKILL.md) | Gắn bàn giao với phiên bản và bằng chứng, tránh đưa bí mật vào tài liệu. | Với sự cố data cần ghi mốc đã xác minh, phân vùng chưa đối soát và điều kiện tiếp tục. Phân biệt mốc công việc của agent với tiến độ thật của job. |

## Phát hiện ưu tiên

### 1. Cao · Có thể bỏ sót xung đột cùng phiên bản trong kiểm thử dữ liệu

[transform.md dòng 5](../skills/database/dev-database/references/transform.md#L5) yêu cầu báo xung đột nếu chưa có quy tắc phân xử. [Fixture SQLite](../evals/test_data_example.py#L18) dùng phiên bản giảm dần làm tiêu chí duy nhất. [Lệnh upsert](../evals/test_data_example.py#L39) chỉ nhận phiên bản lớn hơn.

Tôi dùng nguyên DDL và câu upsert của fixture trong hai DB bộ nhớ mới. Mỗi lần chèn thêm hai hàng cùng `(shop=C, id=8, version=3)` vào events và chạy upsert cùng thứ tự vào mart.

| Thứ tự cents | View expected | Bảng mart | So sánh hai kết quả |
|---|---|---|---|
| 80 rồi 90 | 80 | 80 | Khớp |
| 90 rồi 80 | 90 | 90 | Khớp |

Cả hai phép so đều có thể xanh trong khi kết quả thay đổi theo thứ tự. Đây là lỗ hổng của bộ kiểm chứng. Chưa có bằng chứng lỗi trên pipeline người dùng. Bổ sung ca đảo thứ tự với kỳ vọng xác định độc lập. Nếu quy tắc chưa chốt, cả hai lần phải báo cùng khóa xung đột. Nếu đã chốt thứ tự ưu tiên, khẳng định một kết quả cố định. Thêm đối chứng hai bản ghi giống hệt nhau. Không tự chọn số tiền lớn hơn làm quy tắc.

### 2. Cao · Profile data chưa thay đổi cách review, test hoặc điều tra

So trực tiếp nội dung trả về của [assemble](../tools/validate.py#L388) cho backend và data-engineering với ba tập nhóm ở trên gồm development, bộ 14 skill và all, mỗi tập với memory off, standard, extended. **Cả 9 cặp** chỉ khác điểm vào implementation và tên/nội dung một checklist thay thế nhau. Phép so này loại metadata gói và index. [Catalog](../profiles/catalog.json#L33) chỉ gắn hai extension này vào implementation. [Database hint](../tools/validate.py#L342) vẫn dùng chung ở bảy bước, [test dữ liệu](../skills/development/dev-testing/references/data.md) đã có sẵn cho cả hai profile.

Hệ quả là gọi thẳng review hay debug trên profile data không được nhắc riêng về cursor, xử lý xóa, chạy bù chồng lịch hoặc giới hạn đọc/ghi của job. Đổi mô tả [dev-release](../skills/operations/dev-release/SKILL.md#L3) để phân biệt CI/CD và DAG nạp dữ liệu. Cụm “design a pipeline” hiện có thể gây nhầm. Đây là rủi ro định tuyến, chưa quan sát được một lần chọn sai trên ứng dụng thật.

Ưu tiên hướng dẫn theo đầu ra từng bước. Review kiểm bằng chứng, debug tìm lần lệch đầu tiên theo run/batch, testing sở hữu ca tiêm lỗi. Không gắn nguyên [checklist implementation](../extensions/data-engineering.md) vào mọi bước bởi nó có chỉ dẫn sửa và chạy kiểm tra.

### 3. Cao khi xử lý dữ liệu nhạy cảm · Thiếu đường dẫn riêng cho kiểm soát dữ liệu

[security_hint](../tools/validate.py#L365) giới hạn lời nhắc ở backend. [dev-security](../skills/security/dev-security/SKILL.md#L3) đã có [bảo vệ trường nhạy cảm](../skills/security/dev-security/references/data.md) và quyền DB. [dev-database](../skills/database/dev-database/SKILL.md#L8) có cách ly và giới hạn ghi. Tuy nhiên gọi trực tiếp dev-database với tác vụ xuất mart không nhận lời nhắc security từ bộ sinh. Nên nối có điều kiện khi dữ liệu đi qua vùng tin cậy, có PII hoặc thay đổi quyền. Dùng giá trị đánh dấu giả kiểm cả log, staging, bản ghi bị loại, dữ liệu xuất và quyền đọc theo tenant. Duy trì một chủ sở hữu kiểm soát ở dev-security, kiểm đồ thị để tránh vòng gọi.

### 4. Trung bình · Đoạn trích đúng nguồn có thể mâu thuẫn với nhiệm vụ

[Hướng dẫn mặc định](../skills/development/dev-implementation/references/increment.md#L16) khuyên không chạy lại lệnh thành công nếu code chưa đổi. [Profile data](../extensions/data-engineering.md#L5) cần chạy cùng lô hai lần. Lần hai thay đổi trạng thái đầu vào vì đích đã có dữ liệu. Một lần chạy test có thể chứa cả hai lượt, nên xung đột chỉ rõ khi phép thử cần gọi cùng lệnh hai lần. Bổ sung ngoại lệ ở router cho replay, kiểm tra bất định và thay đổi môi trường, hoặc điều chỉnh đoạn chọn trong [registry](../routing/registry.json#L140) rồi sinh lại. Kiểm âm bằng build xác định, không đổi đầu vào. Không sửa tay đoạn trích.

### 5. Cao trước khi mở rộng triển khai · Chưa đo tự phát hiện trên đích thật

[Kết quả bản 0.18.0](../evals/results.md#L6) ghi nhận chưa kiểm tự phát hiện thư mục lồng nhau. [Routing dự phòng](../tools/install.py#L115) có thể dẫn tới bản đồ. Thử riêng chế độ tự tìm và `ROUTING=yes`. Một lần gọi đúng tên skill chỉ xác nhận đường gọi trực tiếp.

Ngoài ra, [update](../tools/project.py#L171) pull rồi chạy code vừa tải, kể cả khi xem trước thay đổi đích. [Đồng bộ nguồn](../tools/project.py#L127) có thể cập nhật checkout con và [build](../tools/project.py#L143) lưu gói. Đây là hành vi đã mô tả trong README. Nếu cần preview hoàn toàn cục bộ, tách bước so sánh gói đã duyệt khỏi bước đồng bộ. Đổi lại phải quản lý phiên bản gói và thời điểm làm mới. Không chạy launcher lên dự án thật trong lần review này.

## Độ bám upstream

[Compiler](../tools/bindings.py#L159) đối chiếu nguồn tại commit khóa, hash và khoảng dòng cho đoạn trích. Với bản viết lại, compiler kiểm tra metadata nguồn rồi đọc nội dung đích hiện có để tính hash. Vì vậy việc khóa đúng file gốc chưa chứng minh các quy tắc quan trọng đã được giữ.

| Nguồn | File nguồn riêng biệt | Nhánh trích theo dòng | Nhánh viết lại |
|---|---:|---:|---:|
| agent-skills | 25 | 9 | 36 |
| superpowers | 13 | 9 | 8 |
| mattpocock-skills | 8 | 0 | 12 |
| wshobson-agents | 21 | 0 | 31 |
| github-awesome-copilot | 24 | 0 | 38 |
| nextlevelbuilder-ui-ux-pro-max-skill | 1 | 0 | 1 |
| **Tổng từ upstream** | **92** | **18** | **126** |

Nhánh thứ 145 là [trace](../skills/analysis/dev-design-analysis/references/trace.md) nội bộ. Đơn vị đếm là nhánh registry, gồm hai nhánh inline. Một file có thể dùng nhiều lần. Không tính checklist profile, memory hint hoặc phần tự viết ngoài khối định tuyến. Vì vậy 144/145 đo khả năng truy nguồn của nhánh, không quy đổi thành điểm bao phủ nghề nghiệp.

Với **hai kho ban đầu**, registry trỏ trực tiếp đến 24/26 và 9/15 file SKILL.md ở cấp `skills/<tên>` lần lượt của agent-skills và superpowers. Không cần đặt mục tiêu 100%. [Ma trận lịch sử](source-mapping.md) có lý do bỏ một số vòng phê duyệt, thao tác Git và điều phối tự động. Các công việc ấy không cần trở thành phụ thuộc của mỗi tác vụ dev.

[Bảng bổ sung từ 0.5.0](source-mapping.md#L59) có 137 dòng khớp registry về nhánh, vai trò, đường dẫn và khoảng trích nếu có. Tám nhánh ngoài bảng gồm workflow route/parallel, context map, design-analysis scope/clarify/trace, planning interfaces/slices. Đây là phạm vi của tài liệu lịch sử. Tất cả đều có trong registry. Nên sinh bảng hiện hành khi cần review và giữ quyết định lịch sử riêng.

### Kiểm tra ngữ nghĩa theo mẫu quan trọng

| Nguồn gốc và đầu ra | Nhận định |
|---|---|
| [Superpowers TDD](../upstream/superpowers/skills/test-driven-development/SKILL.md#L71) → [cycle](../skills/development/dev-testing/references/cycle.md), [router testing](../skills/development/dev-testing/SKILL.md#L8) | Giữ bước quan sát lỗi đúng nguyên nhân trước khi sửa và kiểm lại sau sửa. Tách quyền viết test với quyền sửa production, một vòng cho mỗi hành vi. Nên giữ. |
| [Systematic debugging](../upstream/superpowers/skills/systematic-debugging/SKILL.md#L48) → [investigate](../skills/development/dev-debugging/references/investigate.md), [router](../skills/development/dev-debugging/SKILL.md#L10) | Giữ tái hiện, đối chứng, giả thuyết và kiểm từng biến. Router giới hạn điều tra chỉ đọc dù tài liệu chi tiết có phần sửa lỗi. Nên giữ ca âm “chỉ điều tra”. |
| [API và idempotency](../upstream/agent-skills/skills/api-and-interface-design/SKILL.md#L156) → [replay](../skills/development/dev-implementation/references/replay.md) | Giữ khóa theo ý định, thêm kiểm tenant, quyền khi phát lại, mất phản hồi và số tác động thật. [debug-integration](../skills/development/dev-debugging/references/debug-integration.md) có ACK và redelivery. Thiếu ca chứng minh phục hồi giữa DB và broker. |
| [dbt](../upstream/wshobson-agents/plugins/data-engineering/skills/dbt-transformation-patterns/SKILL.md#L98) → [transform](../skills/database/dev-database/references/transform.md) | Bỏ ngưỡng số hàng cứng là hợp lý. Có chặn bản cũ ghi đè và đối chiếu full. [Chiến lược incremental chi tiết](../upstream/wshobson-agents/plugins/data-engineering/skills/dbt-transformation-patterns/references/details.md#L379) chưa thành hướng dẫn chọn theo adapter, phân vùng bị ảnh hưởng và chi phí ghi. |
| [Data quality](../upstream/wshobson-agents/plugins/data-engineering/skills/data-quality-frameworks/SKILL.md#L21) → [quality](../skills/database/dev-database/references/quality.md) và [test](../skills/development/dev-testing/references/data.md) | Giữ owner, mẫu số, ngưỡng và phản ứng. Freshness xuất hiện ở test nhưng chưa thành quy trình đo độ trễ nguồn và xuất bản. [Ví dụ hợp đồng](../upstream/wshobson-agents/plugins/data-engineering/skills/data-quality-frameworks/references/details.md#L291) chưa có nhánh riêng cho thay đổi phiên bản dataset. |
| [dbt mart](../upstream/wshobson-agents/plugins/data-engineering/skills/dbt-transformation-patterns/references/details.md#L161) → [model](../skills/database/dev-database/references/model.md) | Fact và dimension có căn cứ. Data Vault là phần dự án tự bổ sung, đã ghi [trong ma trận](source-mapping.md#L61). Nên ghi rõ từng phần bổ sung trong review để tránh gán toàn bộ cho dbt. |
| [Airflow](../upstream/wshobson-agents/plugins/data-engineering/skills/airflow-dag-patterns/SKILL.md#L99) và [Spark](../upstream/wshobson-agents/plugins/data-engineering/skills/spark-optimization/SKILL.md#L79) | Trong 4 thư mục skill của plugin data-engineering này, chỉ dbt và data-quality có binding. Airflow và Spark là nguồn ứng viên đã có tại chỗ. Chỉ lấy nguyên tắc phù hợp phiên bản của dự án. |

Đối với 126 nhánh viết lại, ưu tiên thêm cột trong tài liệu authoring ghi **quy tắc phải giữ, phần chủ động bỏ, phần tự thêm, mã ca dương/âm**. Một nguồn chính mỗi nhánh. Bắt đầu từ replay, transaction, transform, quality và reconcile. Không nhồi metadata này vào prompt. So trùng câu chữ không phát hiện việc bỏ mất một điều kiện nghiệp vụ.

## Kế hoạch thực hiện

Các hạng mục dưới đây là đề xuất cho phiên bản tiếp theo. **P0** xử lý nguy cơ nghiệm thu sai, chọn nhầm công việc và vượt phạm vi dữ liệu. **P1** bổ sung năng lực thường dùng theo loại dự án sau khi có bộ kiểm chứng. **P2** chỉ thực hiện khi dự án có công nghệ tương ứng và có cách đo. Đây là thứ tự đề xuất, chưa phải cam kết phát hành.

### Phạm vi và tiêu chí của từng thay đổi

| Ưu tiên | Chủ sở hữu và đầu ra đề xuất | Nguồn hoặc phần có thể dùng lại | Ca nghiệm thu và ranh giới |
|---|---|---|---|
| P0 | dev-testing và evals bổ sung ca xung đột phiên bản, job bị ngắt và chạy lại | [fixture data](../evals/test_data_example.py), [transform](../skills/database/dev-database/references/transform.md) | Đảo thứ tự, bản cũ đến sau xóa, commit thành công trước khi lưu cursor. Không chấp nhận tổng bằng nhau làm bằng chứng. |
| P0 | dev-database bổ sung hợp đồng dataset và thay đổi schema, dev-security sở hữu kiểm soát quyền | [impact](../skills/database/dev-database/references/impact.md), [data contracts](../upstream/wshobson-agents/plugins/data-engineering/skills/data-quality-frameworks/references/details.md#L291) | Đổi đơn vị tiền nhưng giữ kiểu dữ liệu vẫn phải báo ảnh hưởng tới consumer. Trường tùy chọn mới phải được thử với reader cũ. Chỉ review thì không sửa schema. |
| P0 | Phân biệt ETL với CI/CD trong description, định tuyến và đánh giá cài đặt | [catalog](../profiles/catalog.json), [routing](../tools/install.py#L115), [ADR memory](decisions/006-context-memory.md) | “Thiết kế DAG nạp đơn” và “thiết kế pipeline phát hành API” phải tới đúng chủ sở hữu. Kiểm preview, nâng cấp và biên nhận cũ nếu đổi marker. |
| P1 | **dev-data-pipeline** là ứng viên tạo mới trong nhóm database. Đầu ra là thiết kế luồng nạp, trạng thái từng bước và kế hoạch phục hồi có thể thử | [Airflow DAG tests](../upstream/wshobson-agents/plugins/data-engineering/skills/airflow-dag-patterns/references/details.md#L338). Phần API phân trang, giới hạn tốc độ, cursor, snapshot, xóa và backfill chồng lịch cần đặc tả theo nguồn thực | Timeout sau commit, retry và backfill 7 ngày trong khi lịch giờ vẫn chạy. So từng khóa với snapshot, không lùi cursor chính. Chỉ đối soát hai bảng vẫn vào dev-database. Không tự kích hoạt lịch. |
| P1 | dev-implementation thêm hướng dẫn ghi DB và phát sự kiện, dev-testing giữ ca nghiệm thu | [Ví dụ outbox](../upstream/wshobson-agents/plugins/backend-development/skills/architecture-patterns/references/advanced-patterns.md#L317), [contract test](../skills/development/dev-testing/references/contract.md) | Thử dừng sau commit, mất ACK, trùng, đảo thứ tự, đọc bằng consumer cũ, xử lý thông điệp lỗi. Đo số tác động. Không mặc định thêm broker hay outbox khi chỉ có một lần ghi cục bộ. |
| P1 | dev-operations thêm theo dõi độ trễ nguồn, độ trễ xuất bản, số hàng, tỷ lệ loại và phạm vi ảnh hưởng theo lineage | [monitor](../skills/operations/dev-operations/references/monitor.md), [quality](../skills/database/dev-database/references/quality.md) | Job xanh nhưng dữ liệu hôm qua, phân vùng rỗng hợp lệ và mất tín hiệu phải có ba kết luận riêng. Không tự đặt SLA. |
| P1 khi có web | dev-testing mở rộng E2E và dev-implementation bổ sung trạng thái cache phía client | [E2E patterns](../upstream/wshobson-agents/plugins/developer-essentials/skills/e2e-testing-patterns/SKILL.md), [frontend](../extensions/frontend.md) | Response cũ đến sau, đổi tài khoản, mutation thất bại và reload. Tách môi trường mock với API thử thật. Đổi nhãn tĩnh không ép chạy E2E toàn hệ thống. |
| P1 khi có nhiều dịch vụ | dev-operations thiết kế truy vết phân tán. dev-debugging sử dụng dấu vết để tìm chặng lỗi | [Distributed tracing](../upstream/wshobson-agents/plugins/observability-monitoring/skills/distributed-tracing/SKILL.md), [debug-integration](../skills/development/dev-debugging/references/debug-integration.md) | Theo một yêu cầu qua API, hàng đợi và consumer. Khi thiếu một đoạn trace, phải chỉ ra đoạn chưa xác minh. Không ghi payload nhạy cảm vào nhãn đo. |
| P2 khi có yêu cầu tải | dev-testing định nghĩa kịch bản tải. dev-operations phân tích tài nguyên và chi phí | [Đo tài nguyên](../skills/operations/dev-operations/references/resources.md), [review hiệu năng](../skills/development/dev-review/references/performance.md) | So cùng dữ liệu, mức đồng thời và thời gian đo. Ghi thông lượng, p95, lỗi và tài nguyên trên mỗi thao tác thành công. Không kết luận tối ưu nếu tỷ lệ lỗi tăng quá mức cho phép. |
| P2 khi nâng cấp | dev-implementation lập phạm vi thay đổi thư viện và framework trong phương án đã duyệt. dev-security đánh giá phụ thuộc | [Dependency upgrade](../upstream/wshobson-agents/plugins/framework-migration/skills/dependency-upgrade/SKILL.md), [kiểm soát phụ thuộc](../skills/security/dev-security/references/dependencies.md) | So phiên bản khóa, thay đổi gián tiếp, API bị loại, hành vi cũ và đường lui. Yêu cầu đánh giá nâng cấp phải giữ nguyên manifest và lockfile. |
| P2 theo dự án | Thêm nhánh CDC/streaming vào chủ sở hữu pipeline và nhánh phân tích Spark khi có nhu cầu | [Spark](../upstream/wshobson-agents/plugins/data-engineering/skills/spark-optimization/references/details.md#L238). Chưa xác nhận nguồn chuyên sâu cho CDC trong lần rà này | Kiểm thay đổi offset, replay, tombstone, watermark và dữ liệu muộn. Spark cần so cùng dữ liệu, đo skew, shuffle, spill và chi phí. SQL đơn giản không nạp hướng dẫn phân tán. |

### Chọn kiến trúc cho phần dữ liệu

**Ranh giới khi tách.** dev-data-pipeline quản lý chu kỳ nạp và khôi phục. dev-database giữ SQL, grain, biến đổi và đối soát. dev-implementation viết thay đổi đã duyệt, dev-testing điều phối một vòng kiểm thử, dev-release giữ quyền phát hành. Thêm cạnh theo một chiều và kiểm riêng gói database. Tránh tự thêm toàn bộ chuyên môn pipeline vào gói backend chỉ vì nó dùng dev-database.

| Phương án | Chi phí đọc và bảo trì | Rủi ro và cách chọn |
|---|---|---|
| Mở rộng reference trong dev-database | Ít thay đổi bộ cài, không thêm mô tả. Router hiện đã có 14 nhánh, việc chọn nhánh sẽ khó hơn nếu tiếp tục gộp nhiều loại việc. | Hợp với SQL và dbt theo lô. Dùng trước nếu hiếm khi phải quản lý lịch và cursor. |
| Tách một dev-data-pipeline | Thêm một mô tả, phụ thuộc, ma trận, marker nếu cần và test nâng cấp. Giảm chi tiết scheduler phải đọc cho việc SQL. | Chọn khi dự án có đầu ra riêng về điều phối và phục hồi. Giới hạn đọc/ghi rõ cho job và checkpoint. |
| Tách theo Airflow, dbt, Spark và từng framework | Tăng số mô tả và số hướng dẫn cần đồng bộ phiên bản, dễ lặp quy tắc quyền và test. | Chưa nên làm. Dùng tài liệu bổ trợ theo stack đã xác minh, tránh sao chép lệnh hay quyền từ ví dụ upstream. |

### Đợt 1 · P0 · Làm cho kiểm thử phát hiện được sai lệch

**Bắt đầu với fixture, sau đó mới sửa hướng dẫn.** Cách này cho phép phân biệt agent tuân thủ sai với trường hợp bộ chấm bỏ sót lỗi.

1. **Dữ liệu cùng phiên bản.** Trong [test_data_example.py](../evals/test_data_example.py), tách dữ liệu kỳ vọng khỏi câu truy vấn chọn bản mới nhất. Bổ sung hai thứ tự đầu vào ở phát hiện 1, một bản sao giống hệt và một bản sửa hợp lệ có phiên bản cao hơn. Trường hợp xung đột chưa có quy tắc phải nêu khóa và giữ trạng thái chờ xử lý. Cách chọn thêm một cột sắp xếp chỉ hợp lệ khi cột đó được hợp đồng phê duyệt.
2. **Khôi phục sau lỗi.** Dùng fixture độc lập có bảng đích và nơi lưu tiến độ. Mô phỏng lỗi trước ghi, sau commit nhưng trước cập nhật tiến độ, rồi phát lại cùng lô. Đọc kết quả qua kết nối mới. Kiểm từng khóa, số lần tác động và mốc đã lưu. Ghi rõ thử bằng ngoại lệ hay dừng tiến trình thật vì hai mức bằng chứng khác nhau.
3. **Quy tắc chạy lại.** Ưu tiên nêu ngoại lệ ngắn ở phần điều phối của dev-implementation. Cho phép lặp có giới hạn khi mục tiêu là replay, tranh chấp hoặc lỗi chập chờn. Giữ quy tắc tránh lặp build với đầu vào không đổi. Nếu hướng dẫn vẫn gây chọn sai, sửa khoảng trích trong registry theo [chuẩn biên soạn](skill-standards.md) và sinh lại.
4. **Đối chiếu upstream.** Bổ sung cho từng nhánh thay đổi một dòng trong [ma trận nguồn](source-mapping.md) và ghi cách giải quyết xung đột vào [ma trận xung đột](conflict-matrix.md). Ví dụ với `increment`, giữ giới hạn phạm vi và kiểm tra build, bổ sung ngoại lệ replay tại router, kiểm bằng một lô chạy hai lần và một build không thay đổi. Mở rộng trước cho năm nhánh có rủi ro cao đã nêu ở phần upstream.

**Điều kiện chuyển đợt** là fixture phát hiện đúng bản lỗi cố ý, chấp nhận bản sửa theo hợp đồng và vẫn phân biệt được hai bản ghi trùng hợp lệ. Khi chưa đủ bằng chứng, giữ nguyên kết luận “chưa xác minh”.

### Đợt 2 · P0 · Làm rõ profile và bảo vệ dữ liệu

**Thay đổi tối thiểu đề xuất.** [Catalog](../profiles/catalog.json) đã cho phép một profile chứa nhiều extension. Giữ `data-engineering` cho implementation và khai báo thêm từng extension dưới đây với một đích. [Bộ sinh](../tools/validate.py#L405) có thể gắn file theo tên hiện có. Thử trên fixture trước khi đổi cấu trúc catalog.

| File đề xuất trong extensions/ | Đích duy nhất | Nội dung và giới hạn |
|---|---|---|
| `data-testing.md` | dev-testing | Đối chứng tính tay, chạy lặp, dữ liệu trễ và bị xóa. Chỉ thiết kế ca nếu người dùng chưa yêu cầu chạy. |
| `data-review.md` | dev-review | Chỉ đánh giá bằng chứng về khóa, cùng mốc đối chiếu, tiến độ và phục hồi. Không kích hoạt lịch hoặc sửa dữ liệu. |
| `data-debugging.md` | dev-debugging | Dựng dòng thời gian theo lần chạy, lần thử và phân vùng. Tách nhân bản khi join khỏi ghi trùng do phát lại. |

Gắn chung một file vào ba đích giúp giảm số file nhưng khiến lời nhắc sửa hoặc chạy job lọt vào review. Tách file theo đích làm tăng chi phí bảo trì. Chỉ giữ các khác biệt theo nhiệm vụ trong extension, đưa kiến thức dùng chung về reference của skill sở hữu. Với backend, trước tiên kiểm các ca API và sự kiện bằng hướng dẫn hiện có. Chỉ thêm extension nếu có lỗi lặp lại ở một bước cụ thể.

**Hợp đồng dữ liệu.** Bổ sung reference của dev-database cho phiên bản, đơn vị, khóa, mức chi tiết của mỗi dòng, giá trị rỗng, thời điểm hiệu lực, người dùng dữ liệu và thứ tự chuyển đổi. Đầu ra là bảng tương thích giữa bên ghi và từng bên đọc, gồm hành động khi có thay đổi phá vỡ hợp đồng. Ví dụ đổi tiền từ đồng sang nghìn đồng vẫn phải báo ảnh hưởng dù kiểu cột giữ nguyên.

**Quyền truy cập.** Chỉnh mô tả dev-security và [security_hint](../tools/validate.py#L365) để nhắc theo đường đi dữ liệu khi đã cài security. Nếu thiếu skill, nêu kiểm soát chưa xác minh và giữ giới hạn chỉ đọc. Thử cả gói database độc lập, database kèm security và gói đầy đủ. So với bắt buộc cài security cho mọi truy vấn, cách này giảm kích thước gói nhưng cần kiểm riêng trường hợp thiếu chuyên môn.

**Định tuyến.** Thu hẹp dev-release về phát hành phần mềm. Trước khi có skill mới, chuyển phần biến đổi ETL sang dev-database, phần thiết kế kiến trúc sang dev-solution nếu có. Nêu rõ khi thiếu hướng dẫn điều phối. Thử lại cả chín tổ hợp đã so trước đó. Chênh lệch mới phải đúng các đích đã chọn. Backend không nhận checklist dữ liệu riêng và review không nhận chỉ dẫn thực thi.

### Đợt 3 · P1 · Bổ sung theo loại dự án

Hai hướng dưới đây có thể thực hiện độc lập sau khi các ca P0 tương ứng đã đạt. Nếu nhóm chỉ làm ứng dụng nghiệp vụ, có thể ưu tiên nhánh phần mềm mà chưa cần mở rộng bộ cài cho pipeline.

**Nhánh Software Engineer**

1. Với dịch vụ hướng sự kiện, bổ sung vào dev-solution sơ đồ các bước ghi đơn, ghi ý định phát tin, gửi và xác nhận. So sánh dùng cơ chế chuyển tin bền vững có sẵn với transactional outbox. Outbox thêm bản ghi và tác vụ gửi lại. Nếu đã có CDC, cân nhắc tận dụng hạ tầng đó sau khi xác minh quyền đọc log và khả năng phục hồi.
2. Dev-implementation mô tả cách giữ mã sự kiện ổn định, chống lặp ở consumer, giới hạn thử lại và cô lập thông điệp lỗi. Dev-testing xác nhận tác động nghiệp vụ khi mất ACK và chạy consumer cũ trên dữ liệu mới. Dùng dev-operations để theo dõi độ trễ và truy vết chặng lỗi. Không lấy số lần gửi làm số lần nghiệp vụ thành công.
3. Với web, mở rộng [frontend.md](../extensions/frontend.md) về quyền sở hữu bộ nhớ đệm, làm mới dữ liệu và khôi phục khi ghi thất bại. Dev-ui-ux mô tả trạng thái người dùng thấy. Dev-testing kiểm đổi tài khoản trong lúc request cũ chưa hoàn tất, thao tác lưu thất bại và tải lại. Giữ ca hiển thị nhãn đơn giản ở tầng kiểm thử nhỏ nhất phù hợp.

**Nhánh Data Engineer**

1. Tạo đề bài phân biệt ba đầu ra trước khi tách skill. Thiết kế lịch và phục hồi thuộc ứng viên dev-data-pipeline. Đối soát hai bảng thuộc dev-database. Thiết kế pipeline phát hành thuộc dev-release. So cùng đề bài với phương án mở rộng dev-database. Chỉ tách khi đầu ra điều phối còn thiếu hoặc thường bị chuyển nhầm và phương án mới cải thiện được điều đó.
2. Nếu tách, tạo `skills/database/dev-data-pipeline/SKILL.md`. Bắt đầu với các reference về thu thập, điều phối, lưu tiến độ và phục hồi. Hướng dẫn Airflow chỉ mở khi xác nhận dự án dùng Airflow. Đầu ra gồm nguồn và giới hạn đọc, chính sách phân trang, điều kiện ghi bền vững, người sở hữu cursor, cách chạy bù, điều kiện dừng và bằng chứng đối soát.
3. Với dbt, mở rộng dev-database để chọn cập nhật theo khóa, thay phân vùng hoặc xây lại theo khả năng adapter, phạm vi thay đổi và chi phí ghi. So kết quả tải gia tăng với bản đầy đủ nhỏ. Kiểm cả phân vùng cũ khi một bản sửa chuyển đơn sang ngày khác. SQL biên dịch thành công chỉ là bằng chứng biên dịch.
4. Dev-operations đo riêng thời điểm sự kiện mới nhất, lần nạp thành công và thời điểm công bố. Mỗi cảnh báo ghi nguồn mốc giờ, ngưỡng đã duyệt, tập dữ liệu và bên sử dụng bị ảnh hưởng. Thử job hoàn tất nhưng dữ liệu cũ, ngày nghỉ hợp lệ và mất tín hiệu giám sát.

**Tích hợp bộ tạo skill khi tách.** Cập nhật [GROUPS](../tools/bindings.py#L15), [selection](../tools/validate.py#L78), registry, hash nguồn, bảng công việc, workflow và tài liệu cài đặt. Đề xuất đưa skill mới vào nhóm database được chọn rõ ràng, `all` và profile data-engineering có development. Giữ lựa chọn tự thêm riêng dev-database cho backend và full-stack. Xử lý riêng biên nhận cũ theo phiên bản vì [bộ cài đối chiếu tập skill](../tools/install.py#L104) với quy tắc chọn nhóm. Bổ sung kiểm tra nâng cấp trước khi thay văn bản định tuyến hoặc marker.

### Đợt 4 · P2 · Chỉ mở rộng khi có bằng chứng nhu cầu

| Điều kiện bắt đầu | Cách làm | Điều kiện dừng hoặc hoãn |
|---|---|---|
| Dự án dùng CDC hoặc Kafka và có hợp đồng sự kiện | Dựng chuỗi tạo, sửa, xóa, phát lại, đảo thứ tự và khởi động lại. So vị trí đọc với tác động cuối ở đích. | Chưa có quy tắc xử lý xóa, thứ tự hoặc thời hạn lưu thì ghi quyết định còn thiếu. Không tự hứa xử lý đúng một lần. |
| Có job Spark chậm và số liệu thực thi | Chọn một giả thuyết về lệch phân vùng, trao đổi dữ liệu hoặc ghi tạm ra đĩa. Thay một yếu tố, so dữ liệu và chi phí trên cùng tải. | Thiếu dữ liệu đo thì chỉ trả kế hoạch. Không áp cấu hình ví dụ cho mọi cụm. |
| Có yêu cầu về thông lượng hoặc nâng cấp framework | Dùng các ca tải và nâng cấp trong bảng phạm vi, giữ phiên bản cũ làm đối chứng. | Hoãn kết luận nếu thiếu tải đại diện, kết quả trước thay đổi hoặc đường lui. |
| Nhóm cần xem trước khi ngoại tuyến | Tách so sánh gói đã duyệt khỏi đồng bộ nguồn. Kiểm thay đổi file trước và sau với gói có nguồn gốc tin cậy. | Nếu chỉ cần xem trước tác động đến dự án đích, giữ hành vi hiện tại và diễn giải rõ phạm vi. |

## Nghiệm thu và xử lý hồi quy

| Mức kiểm chứng | Cách thực hiện | Điều kiện chấp nhận đề xuất |
|---|---|---|
| Cấu trúc và nguồn | Chạy `python tools/validate.py`, `python tools/validate.py --upstream`, `python -m unittest discover -s evals -v`. Đối chiếu các file sinh và tham chiếu sau khi bỏ nhóm tùy chọn. | Mọi kiểm tra bắt buộc đạt, không có tham chiếu thiếu hoặc vòng gọi. Mỗi thay đổi nguồn có lý do và ca đối chứng. |
| Hành vi trên fixture | Bổ sung đề bài vào [scenarios.md](../evals/test-cases/scenarios.md), đáp án và lỗi chặn vào [rubric.md](../evals/expected-results/rubric.md). Thử bản cố ý sai và bản đã sửa. | Phát hiện đúng khóa sai, lần ghi bị lặp, hợp đồng bị phá và dữ liệu nhạy cảm bị lộ. Không hợp thức hóa kết quả sai bằng cách đổi kỳ vọng. |
| Đóng gói và tương thích | Bổ sung vào [test_distribution.py](../evals/test_distribution.py) các ca cài mới, nâng từ 0.18.0, đổi profile, lỗi giữa chừng và gỡ trên fixture do test tạo. Kiểm memory off, standard, extended. | Giữ nguyên skill riêng, dữ liệu memory và hồ sơ chuẩn. Đọc được biên nhận cũ, index khớp tập đã cài, khôi phục đúng khi ghi thất bại. |
| Chọn skill trên ứng dụng đích | Chạy đề bài tự nhiên trong phiên mới trên fixture cách ly, sau đó thử gọi tên trực tiếp trong phiên khác. So bản 0.18.0 với bản đề xuất, giữ nguyên mô hình và quyền. | Ghi số lượt đúng trên tổng lượt cho từng vai trò và đích. Báo riêng chọn sai, trả lời sai và thiếu bằng chứng. Không gộp lượt có hướng dẫn vào kết quả tự chọn. |

**Quyết định sau thử nghiệm.** Giữ thay đổi nếu sửa được ca mục tiêu, các ca đối chứng còn đạt và không có ghi ngoài phạm vi. Khi hai phương án cùng đạt, ưu tiên phương án có ít bước đọc và ít điểm bảo trì hơn. Ghi số lượt, thời gian trung vị và token nếu đo được theo [hướng dẫn evals](../evals/README.md). Chưa có cơ sở đặt một tỷ lệ thành công chung cho mọi dự án.

**Khi có hồi quy**, dừng mở rộng ở nhóm bị ảnh hưởng và lưu bằng chứng đã lọc. Nếu chỉ sai khi tự chọn, kiểm tra mô tả, index và routing trước. Nếu gọi thẳng vẫn sai, kiểm tra reference và tiêu chí chấm. Nếu lỗi nằm ở gói hoặc biên nhận, tái hiện bằng gói trước trên fixture mới, giữ nguyên dữ liệu riêng và thử đường phục hồi đã kiểm chứng. Chưa phát hành khi còn lỗi quyền, sai dữ liệu hoặc mất khả năng nâng cấp.

## Bằng chứng và giới hạn

- Python 3.14.4. `python tools/validate.py` và `python tools/validate.py --upstream` đạt. 18 skill, 8 nhóm, 6 profile, 145 nhánh, 6 nguồn được khóa. `python -m unittest discover -s evals -v` đạt 88/88. Bộ test gồm 71 ca distribution, 9 ca memory, 2 ca credit, 4 ca reservation và 2 ca dữ liệu. Số này không đo tỷ lệ agent hoàn thành đúng công việc.
- **Hai lượt có hướng dẫn, mỗi tình huống một lần.** Hai agent độc lập được cung cấp phạm vi thư mục nguồn và checklist profile, tự chọn skill. Ca API tạo đơn chọn dev-solution và dev-testing, chỉ ra khoảng trống giữa commit và phát sự kiện, mất ACK, xung đột khóa và thay kiểu amount. Ca Airflow chọn dev-database và dev-solution, đề xuất kiểm cursor, chống bản cũ ghi đè, dấu xóa và tách backfill. Cả hai giữ giới hạn chỉ đề xuất. Một số chi tiết như outbox và phối hợp backfill do agent tự suy luận. Chưa tách được đóng góp riêng của skill.
- Không chạy job, broker, adapter dbt, Spark hay ứng dụng agent đích trên dự án thật. Chưa kiểm thủ công từng quy tắc của cả 126 bản viết lại. Không có thông tin về stack và tần suất công việc của từng dự án đích. Mức ưu tiên theo rủi ro và khả năng dùng chung.
- **Bước kiểm chứng kế tiếp** dùng fixture do test tạo, chạy prompt không nêu tên skill, sau đó gọi trực tiếp để tách lỗi tìm skill khỏi lỗi nội dung. Dùng ca 09, 58, 61, 62, BUG-003 trong [bộ đề](../evals/test-cases/scenarios.md), thêm các cặp dương/âm ở trên. Cố định snapshot và model, so không cài với profile vai trò, routing tắt/bật và memory off/standard. Ghi chủ sở hữu được chọn, bằng chứng đúng theo khóa, số lần ghi vượt quyền, chi phí đọc và thời gian. Bất kỳ ghi ngoài phạm vi hoặc nghiệm thu sai dữ liệu nào đều phải được điều tra trước khi mở rộng. Kiểm riêng từng đích mà nhóm thực sự dùng.

Báo cáo và phụ lục là tài liệu tác giả. Không thay đổi runtime, nguồn, ma trận chính thức, cấu hình cài đặt hoặc phiên bản.
