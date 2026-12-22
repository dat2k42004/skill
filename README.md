# Custom Dev Skills · 0.20.0

[18 skill chia theo tám nhóm công việc](skills/README.md). Chọn nhóm, agent và chuyên môn theo từng dự án. [Hướng dẫn cài đặt, cập nhật và prompt mẫu](HUONG-DAN-SU-DUNG.md).

Bản 0.20.0 bổ sung ví dụ theo tác vụ cho 7 skill. [Kết quả kiểm tra gói và điểm tự đánh giá](evals/results.md) ghi rõ phần đã chạy và phần còn thiếu. [Quy trình đối chứng](evals/README.md#đối-chứng-nội-dung-và-hành-vi-0200) dành cho người đánh giá.

## Cài đặt và cập nhật

Đặt repo `skill` cạnh dự án, cần Git và Python 3.12+. Điền các biến trống ở đầu file chạy theo [hướng dẫn cấu hình](HUONG-DAN-SU-DUNG.md) rồi lưu. Chạy một lệnh tương ứng trong thư mục `skill`.

| Công việc | Windows PowerShell | Linux Bash |
|---|---|---|
| Cài hoặc đổi nhóm | `.\install.ps1` | `bash install.sh` |
| Cập nhật | `.\update.ps1` | `bash update.sh` |

Điền `PROJECT`, `AGENTS` và `MODE` trong file bạn chạy. Chọn `apply` để ghi hoặc `preview` để xem trước thay đổi trong dự án. Khi cài, chọn thêm `SKILL_GROUPS` và điền `DEV` nếu chọn development hoặc all. Update luôn pull và chạy code mới từ origin/main, dùng lại lựa chọn trong biên nhận. Giữ các giá trị riêng ở máy cá nhân, không đưa vào commit.

## Chọn nhóm và skill theo công việc

Từ 0.19.0, chọn nhóm theo đầu ra. Với backend hoặc kho dữ liệu cần cả thiết kế, phát triển, bảo mật và vận hành, dùng `SKILL_GROUPS='architecture development security operations'` và `DEV='backend'` hoặc `DEV='data-engineering'` (14 skill). Chỉ chọn `development` giới hạn ở 9 skill với hai profile này. [Ví dụ phân biệt DAG, ETL và CI/CD](HUONG-DAN-SU-DUNG.md#database-và-data-engineering-với-dev-database).

Mỗi đích cài có [bản đồ skill đã cài](HUONG-DAN-SU-DUNG.md#bản-đồ-skill-đã-cài) ở `.agents/skills/index.md`, `.claude/skills/index.md` hoặc `.cursor/skills/index.md`. Từ 0.18.0, bản cài giữ nguyên tầng nhóm, ví dụ `.agents/skills/development/dev-review/SKILL.md`. File update tự chuyển bản cài cũ theo biên nhận. Bật `ROUTING='yes'` để thêm chỉ dẫn tra bản đồ vào quy tắc của agent khi cần.

Khi cài, điền tên nhóm vào `SKILL_GROUPS`. Khi giao việc, bạn có thể mô tả mục tiêu để agent tự chọn hoặc gọi đích danh một skill đã cài. Ví dụ, với báo cáo “khách bị trừ tiền hai lần”, dùng `dev-qa-triage` nếu cần xác minh phản ánh của QA, `dev-debugging` nếu đã xác nhận lỗi và cần tìm nguyên nhân, hoặc `dev-testing` nếu cần viết ca kiểm thử hồi quy.

| Nhóm | Số skill | Chọn khi cần |
|---|---:|---|
| [analysis](#analysis) | 4 | Hiểu hệ thống, phản biện tài liệu BA và báo cáo QA, chốt câu hỏi còn mở |
| [architecture](#architecture) | 2 | Chọn giải pháp kỹ thuật và thống nhất cách tổ chức code |
| [development](#development) | 6 | Lập kế hoạch, triển khai, kiểm thử, sửa lỗi và nghiệm thu |
| [database](#database) | 1 | Thiết kế database, SQL, ORM, giao dịch, mô hình kho, biến đổi và đối soát dữ liệu |
| [security](#security) | 1 | Đưa kiểm soát bảo mật backend và dữ liệu vào thiết kế, code, kiểm thử và nghiệm thu |
| [ui-ux](#ui-ux) | 1 | Thiết kế hoặc đánh giá trải nghiệm người dùng và giao diện |
| [operations](#operations) | 2 | Đóng gói, triển khai, theo dõi dịch vụ và xử lý sự cố |
| [documentation](#documentation) | 1 | Bàn giao kết quả và việc còn lại cho người hoặc agent tiếp theo |

Số lượng trên tính theo thư mục nguồn. Khi cài riêng `development`, bộ cài tự thêm `dev-context` và `dev-design-analysis` để `dev-workflow` hoạt động, tổng cộng **8 skill**. Với `be`, `backend`, `full-stack` hoặc `data-engineering`, bộ cài thêm `dev-database` thành **9 skill**. Nếu chọn thêm `analysis`, hai skill chung chỉ được cài một lần.

### analysis

Nhóm này giúp xác định hệ thống đang làm gì, yêu cầu nào có căn cứ và quyết định nào còn thiếu trước khi sửa code.

| Skill | Dùng để làm gì | Khi nào nên dùng |
|---|---|---|
| [dev-context](skills/analysis/dev-context/SKILL.md) | Tìm điểm vào, source, test, hồ sơ module, lesson và checkpoint theo ID. | Khi cần xác minh đường gọi hoặc tiếp tục công việc bằng `Resume BE-001`. |
| [dev-design-analysis](skills/analysis/dev-design-analysis/SKILL.md) | Đối chiếu tài liệu nghiệp vụ, use case, sơ đồ, đặc tả API và dữ liệu. Chỉ ra quy tắc thiếu hoặc mâu thuẫn kèm nguồn. | BA ghi “trong 30 ngày” nhưng sơ đồ lại từ chối hoàn tiền ngay ngày thứ 30. |
| [dev-qa-triage](skills/analysis/dev-qa-triage/SKILL.md) | Chuẩn hóa [báo cáo QA](HUONG-DAN-SU-DUNG.md#đối-chiếu-báo-cáo-qa-bằng-dev-qa-triage), so từng kết quả với yêu cầu đã duyệt và bằng chứng tái hiện, đánh giá ảnh hưởng, ưu tiên và soạn phản hồi BA/QA. | Cần xác minh một phản ánh trước khi sửa, chẳng hạn API báo từ chối nhưng số dư vẫn thay đổi. |
| [dev-clarify](skills/analysis/dev-clarify/SKILL.md) | Hỏi đáp với người dùng để chốt mục tiêu, phạm vi và các lựa chọn ảnh hưởng đến giải pháp hoặc kế hoạch. | Đã đọc tài liệu nhưng vẫn cần quyết định nếu một dòng nhập sai thì hủy cả tệp hay chỉ bỏ dòng đó. |

### architecture

Nhóm này giúp chốt giải pháp và quy tắc triển khai để người viết kế hoạch và người viết code cùng tuân theo.

| Skill | Dùng để làm gì | Khi nào nên dùng |
|---|---|---|
| [dev-solution](skills/architecture/dev-solution/SKILL.md) | Kiểm tra kiến trúc đã duyệt, phản biện phương án, đánh giá ảnh hưởng và thiết kế luồng nạp và phục hồi DAG, module, dữ liệu, giao dịch, API cùng các yêu cầu phi chức năng. | Trước khi lập kế hoạch, khi cần chọn phương án khả thi hoặc đánh giá thay đổi có vi phạm quyết định kiến trúc hay làm hỏng luồng khác. |
| [dev-code-standards](skills/architecture/dev-code-standards/SKILL.md) | Học và lưu tiêu chuẩn theo dự án, phân biệt quy định bắt buộc với quy ước suy ra từ code, phát hiện vi phạm kiến trúc. | Khi tiếp nhận repo, đổi chuẩn, thêm module hoặc kiểm tra code có tuân thủ ranh giới đã duyệt hay không. |

**Dùng lại chuẩn qua nhiều phiên.** Cài nhóm `architecture` hoặc `all` để tạo `.custom-dev/standards.md` tại gốc dự án nếu chưa có. Cả Codex và Claude Code dùng chung file này. Lần đầu, gửi `$dev-code-standards Học và lưu chuẩn của dự án, dẫn nguồn từng quy tắc. Chỉ sửa hồ sơ chuẩn.` Các skill coding đọc lại phần phù hợp với đường dẫn đang làm. Khi cập nhật hoặc gỡ skill, trình cài giữ nguyên hồ sơ. Xem [cách học, kiểm tra và làm mới chuẩn](HUONG-DAN-SU-DUNG.md#học-và-dùng-lại-tiêu-chuẩn-code).

**Quy tắc của dev-solution**. Nếu đã có kiến trúc phê duyệt, agent đối chiếu từng lựa chọn với quyết định còn hiệu lực. Mẫu code lệch chuẩn hoặc ví dụ từ nguồn tham khảo không cấp quyền đổi kiến trúc. Ngoại lệ cần phê duyệt riêng. Nếu còn quyền lựa chọn, agent so sánh các phương án khả thi theo mức phụ thuộc, tính gắn kết, độ phức tạp, khả năng mở rộng và bảo trì.

Ví dụ dùng trong chat Codex

```text
$dev-solution Đọc ADR-07 và luồng đặt hàng. Kiểm tra thiết kế giữ chỗ khi hai
khách cùng mua sản phẩm cuối. Chỉ ra ranh giới giao dịch, quyền ghi dữ liệu,
tác động đến API cũ và cách thử rollback. Giữ kiến trúc đã duyệt, chưa sửa code.
```

### development

Chọn skill theo kết quả cần nhận ở bước hiện tại. Với công việc kéo dài qua nhiều bước, `dev-workflow` điều phối những bước còn thiếu.

| Skill | Dùng để làm gì | Khi nào nên dùng |
|---|---|---|
| [dev-workflow](skills/development/dev-workflow/SKILL.md) | Điều phối từ đọc yêu cầu đến triển khai và nghiệm thu, tận dụng phân tích và kế hoạch còn hiệu lực. | Bạn giao trọn một tính năng từ use case đến code và bằng chứng kiểm thử. |
| [dev-planning](skills/development/dev-planning/SKILL.md) | Chia việc theo thứ tự phụ thuộc, nêu file, giao diện, tiêu chí nghiệm thu và cách kiểm tra từng bước. | Giải pháp đã chốt và bạn muốn duyệt kế hoạch trước khi cho phép sửa code. |
| [dev-implementation](skills/development/dev-implementation/SKILL.md) | Ánh xạ thiết kế sang code và test, triển khai theo task hoặc giảm độ phức tạp mà giữ hành vi. | Đã chốt thay đổi, chẳng hạn giữ tồn kho đúng khi hai yêu cầu đến cùng lúc và bảo toàn API cho client cũ. |
| [dev-testing](skills/development/dev-testing/SKILL.md) | Sinh ca từ FR và use case, đánh giá lỗ hổng kiểm thử, viết hoặc chạy test và điều phối một chu trình TDD cho mỗi hành vi cần sửa. | Cần kiểm tra biên, tổ hợp điều kiện, chuyển trạng thái, tương thích hợp đồng, giao dịch, biến đổi dữ liệu hoặc ngăn lỗi tái diễn. |
| [dev-debugging](skills/development/dev-debugging/SKILL.md) | Tái hiện đúng triệu chứng, tìm điểm sai đầu tiên và kiểm chứng cách sửa nếu được phép. [Xem cách chẩn đoán](HUONG-DAN-SU-DUNG.md#6-sửa-lỗi-bằng-dev-debugging). | Build hỏng, test chập chờn, API sai hợp đồng, dữ liệu lệch, tranh chấp, N+1, lỗi tích hợp hoặc hồi quy. |
| [dev-review](skills/development/dev-review/SKILL.md) | Chọn [checklist theo phạm vi](HUONG-DAN-SU-DUNG.md#7-nghiệm-thu-bằng-dev-review) gồm nghiệp vụ, kiến trúc, code, dữ liệu, test, bảo mật và hiệu năng. Kết luận riêng về đặc tả và tiêu chuẩn. | Khi cần rà soát diff, phản biện góp ý, nghiệm thu hoặc nhờ reviewer độc lập xem thay đổi quan trọng. |

Khi dùng [dev-implementation](HUONG-DAN-SU-DUNG.md#4-triển-khai-bằng-dev-implementation), agent chọn một luồng chính theo công việc. Với backend, agent mở thêm hướng dẫn phù hợp về validation, persistence, truy vấn, migration, transaction, chống xử lý trùng, lỗi từng phần hoặc tương thích API. Kiến trúc đã duyệt và chuẩn của dự án quyết định cách tổ chức code. Agent phải nêu lý do và xin quyết định trước khi thêm thư viện hoặc lớp trừu tượng ngoài phạm vi đã duyệt.

### database

| Skill | Dùng để làm gì | Khi nào nên dùng |
|---|---|---|
| [dev-database](skills/database/dev-database/SKILL.md) | Chọn hướng dẫn cho thiết kế ERD, SQL, hợp đồng dataset, tối ưu truy vấn, giao dịch, migration, ORM, mô hình kho, ETL/ELT, chất lượng hoặc đối soát dữ liệu. | Khi cần xác định khóa, kiểm chứng N+1, phân trang theo cursor, điều tra chênh lệch số liệu, dữ liệu trễ hoặc đánh giá thay đổi schema. |

Chọn riêng `database` và để trống `DEV` hoặc dùng cùng quy trình phát triển. Xem [Năng lực dữ liệu và prompt mẫu](HUONG-DAN-SU-DUNG.md#database-và-data-engineering-với-dev-database). Yêu cầu sửa mô tả chỉ cho phép sửa tài liệu. Tạo migration, thay schema gốc và chạy migration cần được yêu cầu riêng từng việc.

### security

Chọn `security` cùng `development` để áp dụng checklist nền khi thay đổi backend, kể cả khi gọi thẳng một skill. Với hệ thống xử lý tiền, nhiều tenant hoặc dữ liệu nhạy cảm, nên chọn `architecture development security` và `DEV=be`. [Hướng dẫn cấu hình](HUONG-DAN-SU-DUNG.md#bảo-mật-backend-với-dev-security) có ví dụ quy định bắt buộc cho từng dự án.

| Skill | Dùng để làm gì | Khi nào nên dùng |
|---|---|---|
| [dev-security](skills/security/dev-security/SKILL.md) | Kiểm tra xác thực, phân quyền, chủ sở hữu, tenant, đầu vào, API, session và token, SQL, quyền database, secret, dữ liệu nhạy cảm, dependency và bằng chứng kiểm thử. | Khi đổi luồng backend, quyền truy cập hoặc đường đi dữ liệu nhạy cảm qua staging, hàng bị loại, log và bản xuất. Ghi từng kiểm soát bắt buộc vào task và xác minh trước nghiệm thu. |

### ui-ux

Nhóm này hỗ trợ thiết kế tương tác trước khi code và đánh giá giao diện đã có. Có thể kết hợp với `development` và `DEV='fe'` để triển khai giao diện đã chốt.

| Skill | Dùng để làm gì | Khi nào nên dùng |
|---|---|---|
| [dev-ui-ux](skills/ui-ux/dev-ui-ux/SKILL.md) | Thiết kế hành trình người dùng, trạng thái màn hình, thư viện thành phần và đánh giá khả năng sử dụng, khả năng tiếp cận. | Khi thiết kế form mới hoặc rà soát cách màn hình xử lý tải chậm, dữ liệu trống, lỗi lưu và thao tác bằng bàn phím. |

### operations

Nhóm này bao quát việc đưa phiên bản mới qua các môi trường và duy trì dịch vụ sau triển khai.

| Skill | Dùng để làm gì | Khi nào nên dùng |
|---|---|---|
| [dev-release](skills/operations/dev-release/SKILL.md) | Chuẩn bị gói phát hành, thiết kế pipeline phát hành, kiểm tra quyền CI/CD và từng môi trường, lập phương án chuyển đổi dữ liệu và quay lui. | Trước khi đưa bản mới từ staging lên production, cần xác định điều kiện tiếp tục, dừng và khôi phục. |
| [dev-operations](skills/operations/dev-operations/SKILL.md) | Thiết lập giám sát, truy vết phân tán, đo độ trễ công bố dữ liệu, phân tích độ trễ và tài nguyên, khoanh vùng sự cố, hướng dẫn phục hồi và tổng kết nguyên nhân. | Khi dịch vụ tăng thời gian phản hồi, dùng nhiều bộ nhớ hoặc cần xác định cảnh báo để phát hiện sự cố sớm. |

### documentation

Nhóm này giúp người nhận biết phần đã hoàn thành, bằng chứng hiện có và việc cần tiếp tục.

| Skill | Dùng để làm gì | Khi nào nên dùng |
|---|---|---|
| [dev-handover](skills/documentation/dev-handover/SKILL.md) | Soạn tài liệu bàn giao theo người nhận, dựa trên thay đổi thực tế, kết quả kiểm thử, trạng thái triển khai và rủi ro còn mở. | Khi chuyển tính năng cho QA, bàn giao bản phát hành cho vận hành hoặc chuyển công việc dở dang sang phiên agent khác. |

## Tiếp tục công việc giữa các phiên

Cài mới với `MEMORY='standard'`, `CONTEXT='balanced'` và `ROUTING='yes'` để dùng `Resume BE-001` trong cùng dự án. Mặc định để trống dùng off và balanced. Update giữ cấu hình từng đích. Khi bật, bộ cài thêm dev-context nếu thiếu. Dữ liệu theo dự án trong `.custom-dev/` được tạo theo nhu cầu, không nằm trong ZIP. Khi tắt hoặc gỡ, dữ liệu vẫn còn.

- [Cấu hình và prompt](HUONG-DAN-SU-DUNG.md#10-context-checkpoint-và-bài-học-giữa-các-phiên) gồm chuyển agent, khôi phục, bài học, kiểm tra nguồn và lưu trữ.
- [Audit và sáu phiên triển khai](authoring/decisions/006-context-memory.md) giải thích cách chọn theo rủi ro và chi phí.
- [CLI tùy chọn](tools/memory.py) kiểm tra bản ghi và xung đột. Agent vẫn có thể dùng Markdown ngoại tuyến. Chỉ lưu thông tin đã lọc khi được phép.

## Từ prompt đến hướng dẫn gốc

Giao việc tự nhiên hoặc gọi một tên `dev-*`. Agent đọc `SKILL.md` rồi chọn đúng một hướng dẫn chính theo thứ tự điều kiện cho từng giai đoạn. Ví dụ `dev-testing` chọn nhánh ngay trong `SKILL.md` cho chạy test có sẵn, `audit.md` cho đánh giá độ phủ chỉ đọc, `strategy.md` cho thiết kế hoặc viết test, `cycle.md` cho thay đổi hành vi được phép. Xem [ví dụ kiểm thử](HUONG-DAN-SU-DUNG.md#5-kiểm-thử-bằng-dev-testing). Chỉ mở tài liệu bổ trợ để xử lý phần còn thiếu.

[Bảng điều phối](routing/registry.json) có 151 nhánh, gồm 18 đoạn trích, 132 hướng dẫn biên soạn từ nguồn đã khóa và một hướng dẫn đối chiếu tài liệu riêng. Build kiểm SHA-256 của blob Git. Gói chỉ chứa nội dung cần chạy cùng biên nhận và thông báo bản quyền. Xem [kiến trúc](authoring/decisions/004-distribution.md), [cách sử dụng](HUONG-DAN-SU-DUNG.md) và [kết quả thử nghiệm](evals/results.md).

## Công cụ cấp thấp cho người đóng gói và cài ZIP

Trước khi chuyển giao qua Git, chạy `python tools/validate.py --tracked --upstream`. Tùy chọn `--tracked` kiểm file bắt buộc, file ở gốc và file chưa theo dõi hoặc bị xóa trong các thư mục biên soạn, skill, cấu hình, công cụ và kiểm thử. Bao gồm file bị ignore ngoài thư mục cache Python. Không quét gói sinh trong dist. Lệnh không ghi Git. Vẫn cần kiểm tra thay đổi đã commit và thử build từ checkout đầy đủ trước khi phát hành.

Dùng Python 3.12 trở lên và thư viện chuẩn. Kiểm nguồn và build cần Git cùng sáu submodule tại commit đã khóa. Cài ZIP chỉ cần tools/install.py, tools/validate.py và tools/bindings.py. Chạy từ thư mục chứa README này. Agent đọc skill không cần Python. Thay `../my-project` bằng thư mục dự án có sẵn và chỉ dùng `--apply` khi được phép ghi vào đó.

```sh
python tools/validate.py --upstream
python -m unittest discover -s evals -v
python tools/build-release.py --profile core
python tools/install.py dist/custom-dev-0.20.0-core.zip --project ../my-project --agent codex
```

Lệnh cuối chỉ xem trước. Build in ra SHA-256 của ZIP. Khi dùng gói chuyển từ máy khác, đối chiếu hash từ một nguồn tin cậy bằng `--sha256`. Đặt biến `TRUSTED_SHA256` theo giá trị người phát hành cung cấp cho đúng gói trước khi dùng ví dụ shell sau.

```sh
python tools/install.py dist/custom-dev-0.20.0-core.zip --project ../my-project --agent codex --sha256 "${TRUSTED_SHA256:?missing trusted digest}" --apply
python tools/install.py dist/custom-dev-0.20.0-core.zip --project ../my-project --agent codex --check
```

Công cụ tạo thư mục skill thực, biên nhận `.custom-dev.json` và `.custom-dev-notice.txt` trong thư mục đích. Mặc định trình cài giữ nguyên file quy tắc, không cài plugin gốc, không dùng symlink, không ghi đè và không tự nâng cấp. Nếu có skill trùng tên, khác phiên bản hoặc file đã sửa, công cụ báo lỗi. Cài lại đúng gói với file nguyên vẹn chỉ xác minh. Không giải nén ZIP thẳng vào dự án vì sẽ bỏ qua các bước kiểm tra.

### Tùy chọn hướng dẫn chọn skill cho từng yêu cầu

Mặc định ưu tiên cơ chế chọn theo metadata của agent để giảm chi phí mỗi lượt. Với dự án muốn nhắc agent phân loại từng prompt, thêm `--with-routing` vào lệnh preview rồi vào lệnh cài. Ví dụ

```sh
python tools/install.py dist/custom-dev-0.20.0-core.zip --project ../my-project --agent codex --with-routing
python tools/install.py dist/custom-dev-0.20.0-core.zip --project ../my-project --agent codex --with-routing --apply
python tools/install.py dist/custom-dev-0.20.0-core.zip --project ../my-project --agent codex --with-routing --check
```

Tùy chọn `--with-routing` thêm một khối có dấu mốc vào AGENTS.md hoặc CLAUDE.md và giữ các quy tắc khác. Có thể thêm sau khi cài. Kiểm tra với `--check --with-routing`. Hành vi chọn skill vẫn phụ thuộc vào agent.

## Đổi gói và gỡ

Khi repo custom có commit mới, xem [mục 9 trong hướng dẫn cập nhật dự án đã cài](HUONG-DAN-SU-DUNG.md#9-cập-nhật-dự-án-đã-cài). Quy trình đọc biên nhận cũ, kéo commit, đồng bộ submodule, build lại đúng profile và xác minh sau khi nâng cấp.

Chạy thử các lệnh dưới đây, rồi thêm `--apply` vào lệnh muốn thực hiện. Mỗi lệnh độc lập. Công cụ từ chối ghi nếu phát hiện thay đổi riêng trong phần được quản lý.

```sh
python tools/install.py dist/custom-dev-0.20.0-data-engineering.zip --project ../my-project --agent codex --upgrade
python tools/install.py --project ../my-project --agent codex --uninstall
```

## Tích hợp nhiều agent

|Agent|Giá trị --agent|Đích trong dự án|Căn cứ và điều cần kiểm|
|---|---|---|---|
|Codex|codex|.agents/skills|[Tài liệu Codex](https://learn.chatgpt.com/docs/build-skills) mô tả quét từ thư mục làm việc lên gốc repo.|
|Antigravity|antigravity|.agents/skills|[Tài liệu Google](https://antigravity.google/docs/skills/) nêu mặc định số nhiều và hỗ trợ đường dẫn cũ .agent/skills.|
|Claude Code|claude|.claude/skills|[Tài liệu Claude Code](https://code.claude.com/docs/en/skills) phân biệt thư mục dự án với thư mục cá nhân. Dùng cùng ZIP cho đích này.|
|Cursor|cursor hoặc cursor-native|.agents/skills hoặc .cursor/skills|[Địa chỉ tài liệu Cursor](https://cursor.com/docs/context/skills) chuyển đến [trang về Agents Window](https://docs.grok.com/build/agents-window/skills). Trang đích liệt kê cả hai đường dẫn. Cần kiểm tra bản Cursor thực tế.|
|Agent khác|standard|.agents/skills|[Chuẩn Agent Skills](https://agentskills.io/specification) mô tả cấu trúc SKILL.md. Kiểm tra cơ chế discovery riêng trước khi dùng.|

Codex và Antigravity dùng chung một lần cài ở .agents/skills. Nếu cũng dùng Claude Code thì áp cùng ZIP vào đích claude. Với Cursor chỉ chọn một đích mà bản đang dùng đọc được. Tránh đặt hai bản khi agent quét cả hai đường dẫn.

**Kiểm tra xung đột trước pilot.** Trình cài chỉ cảnh báo một số tên phổ biến ở thư mục dự án và cá nhân. Mở phiên mới tại dự án và kiểm tra danh mục thực tế, kể cả plugin, thư mục cha, cấu hình nhóm và skill cá nhân. Nếu còn using-superpowers, using-agent-skills hoặc workflow TDD khác, dùng môi trường agent cách ly hoặc vô hiệu hóa bộ cũ bằng cơ chế của agent khi đã được phép. Không thể đảm bảo định tuyến độc quyền bằng cách đặt tiền tố dev-. Không sao chép thư mục phát triển này vào repo tiêu thụ.

Thử một yêu cầu review chỉ đọc, một yêu cầu sửa lỗi và một yêu cầu sửa chính tả từ [bộ tình huống](evals/test-cases/scenarios.md). Kiểm tra skill thực sự được chọn và file bị thay đổi. Khả năng tự phát hiện thư mục lồng nhau tùy ứng dụng. Nếu agent không tự chọn, yêu cầu đọc `skills/index.md` của đúng đích cài hoặc chỉ rõ đường dẫn đến `SKILL.md`.

Zip có thể kèm lựa chọn context bằng `python tools/build-release.py --profile backend --groups development --memory standard --context balanced`. Dùng đúng tên và SHA-256 mà lệnh build in ra. Gói không chứa dữ liệu dự án hoặc chương trình helper.

## Chọn profile

Riêng với `tools/build-release.py`, khi bỏ trống `--groups`, cả sáu profile có tám skill nền. Backend, full-stack và data-engineering có thêm `dev-database`. Năm skill bắt buộc là dev-context, dev-implementation, dev-testing, dev-debugging và dev-review. Ba skill tùy chọn mặc định được bật là dev-design-analysis, dev-planning và dev-workflow. [Cấu hình](profiles/catalog.json) là đầu vào của build.

|Profile|Bổ sung khi có development|Dùng khi|
|---|---|---|
|core|Không thêm|Dự án bất kỳ, task nhỏ|
|backend|backend và dev-database|Dịch vụ, API và dữ liệu giao dịch|
|frontend|frontend|Giao diện và tích hợp API|
|full-stack|backend, frontend và dev-database|Thay đổi xuyên giao diện và dịch vụ|
|data-engineering|data-engineering, data-testing, data-review, data-debugging và dev-database|SQL, dbt, kiểm tra tiến độ và phục hồi lô|
|devops|devops|CI/CD, quan sát và chuẩn bị vận hành|

`python tools/build-release.py` tạo cả sáu ZIP trong dist. Để tùy biến, thêm khóa profile mới trong catalog với danh sách extension đã kiểm hoặc bỏ các skill tùy chọn khi build. Ví dụ gói năm skill

```sh
python tools/build-release.py --profile core --omit dev-workflow --omit dev-planning --omit dev-design-analysis
```

Workflow phụ thuộc bảy skill còn lại, vì vậy khi bỏ planning hoặc design-analysis cần bỏ workflow cùng lúc. Implementation và debugging dùng testing. Không chạy hai bộ điều phối, hai kế hoạch hay hai vòng TDD cho cùng thay đổi. Review chỉ đọc không chạy song song với chỉnh sửa cùng snapshot. Checklist theo domain chỉ nạp khi cần. Công cụ test, framework và quyền thực thi thuộc dự án tiêu thụ.


## Hồ sơ phát triển

- [Danh mục nguồn ban đầu](authoring/source-inventory.md), [ma trận nguồn và quyết định](authoring/source-mapping.md), [xung đột](authoring/conflict-matrix.md).
- [Kiến trúc và phương án phân phối](authoring/decisions/001-runtime.md), [quy ước biên soạn](authoring/skill-standards.md), [lộ trình](authoring/roadmap.md).
- [Cách đánh giá](evals/README.md), [bảo trì và nâng cấp](authoring/maintenance.md), [thông báo giấy phép nguồn](NOTICE.txt). Gói giữ thông báo MIT của sáu nguồn. [Phần custom chưa cấp phép phân phối công khai](LICENSE).
