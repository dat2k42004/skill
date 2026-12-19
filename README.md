# Custom Dev Skills · 0.6.0

[17 skill chia theo bảy nhóm công việc](skills/README.md). Chọn nhóm, agent và chuyên môn theo từng dự án. [Hướng dẫn cài đặt, cập nhật và prompt mẫu](HUONG-DAN-SU-DUNG.md).

## Cài đặt và cập nhật

Đặt repo `skill` cạnh dự án, cần Git và Python 3.12+. Điền các biến trống ở đầu file chạy theo [hướng dẫn cấu hình](HUONG-DAN-SU-DUNG.md) rồi lưu. Chạy một lệnh tương ứng trong thư mục `skill`.

| Công việc | Windows PowerShell | Linux Bash |
|---|---|---|
| Cài hoặc đổi nhóm | `.\install.ps1` | `bash install.sh` |
| Cập nhật | `.\update.ps1` | `bash update.sh` |

Điền `PROJECT`, `AGENTS` và `MODE` trong file bạn chạy. Chọn `apply` để ghi hoặc `preview` để xem trước thay đổi trong dự án. Khi cài, chọn thêm `SKILL_GROUPS` và điền `DEV` nếu chọn development hoặc all. Update luôn pull và chạy code mới từ origin/main, dùng lại lựa chọn trong biên nhận. Giữ các giá trị riêng ở máy cá nhân, không đưa vào commit.

## Chọn nhóm và skill theo công việc

Khi cài, điền tên nhóm vào `SKILL_GROUPS`. Khi giao việc, bạn có thể mô tả mục tiêu để agent tự chọn hoặc gọi đích danh một skill đã cài. Ví dụ, với báo cáo “khách bị trừ tiền hai lần”, dùng `dev-qa-triage` nếu cần xác minh phản ánh của QA, `dev-debugging` nếu đã xác nhận lỗi và cần tìm nguyên nhân, hoặc `dev-testing` nếu cần viết ca kiểm thử hồi quy.

| Nhóm | Số skill | Chọn khi cần |
|---|---:|---|
| [analysis](#analysis) | 4 | Hiểu hệ thống, phản biện tài liệu BA và báo cáo QA, chốt câu hỏi còn mở |
| [architecture](#architecture) | 2 | Chọn giải pháp kỹ thuật và thống nhất cách tổ chức code |
| [development](#development) | 6 | Lập kế hoạch, triển khai, kiểm thử, sửa lỗi và nghiệm thu |
| [security](#security) | 1 | Xác định biện pháp bảo vệ ứng dụng, dữ liệu và môi trường triển khai |
| [ui-ux](#ui-ux) | 1 | Thiết kế hoặc đánh giá trải nghiệm người dùng và giao diện |
| [operations](#operations) | 2 | Đóng gói, triển khai, theo dõi dịch vụ và xử lý sự cố |
| [documentation](#documentation) | 1 | Bàn giao kết quả và việc còn lại cho người hoặc agent tiếp theo |

Số lượng trên tính theo thư mục nguồn. Khi cài riêng `development`, bộ cài tự thêm `dev-context` và `dev-design-analysis` để `dev-workflow` hoạt động, tổng cộng **8 skill**. Nếu chọn thêm `analysis`, hai skill chung chỉ được cài một lần.

### analysis

Nhóm này giúp xác định hệ thống đang làm gì, yêu cầu nào có căn cứ và quyết định nào còn thiếu trước khi sửa code.

| Skill | Dùng để làm gì | Khi nào nên dùng |
|---|---|---|
| [dev-context](skills/analysis/dev-context/SKILL.md) | Lần theo luồng xử lý, tìm module, hàm, mẫu code, phụ thuộc và lệnh kiểm thử. | Vừa tiếp nhận repo hoặc cần tìm nơi kiểm quyền đơn hàng trước khi sửa. |
| [dev-design-analysis](skills/analysis/dev-design-analysis/SKILL.md) | Đối chiếu tài liệu nghiệp vụ, use case, sơ đồ, đặc tả API và dữ liệu. Chỉ ra quy tắc thiếu hoặc mâu thuẫn kèm nguồn. | BA ghi “trong 30 ngày” nhưng sơ đồ lại từ chối hoàn tiền ngay ngày thứ 30. |
| [dev-qa-triage](skills/analysis/dev-qa-triage/SKILL.md) | Đối chiếu báo cáo QA với yêu cầu, bước tái hiện, phiên bản và môi trường. Phân loại lỗi, yêu cầu thay đổi hoặc điểm còn thiếu bằng chứng. | QA yêu cầu sửa một hành vi nhưng chưa rõ bản đang thử có đúng phiên bản hoặc kỳ vọng có đúng đặc tả hay không. |
| [dev-clarify](skills/analysis/dev-clarify/SKILL.md) | Hỏi đáp với người dùng để chốt mục tiêu, phạm vi và các lựa chọn ảnh hưởng đến giải pháp hoặc kế hoạch. | Đã đọc tài liệu nhưng vẫn cần quyết định nếu một dòng nhập sai thì hủy cả tệp hay chỉ bỏ dòng đó. |

### architecture

Nhóm này giúp chốt giải pháp và quy tắc triển khai để người viết kế hoạch và người viết code cùng tuân theo.

| Skill | Dùng để làm gì | Khi nào nên dùng |
|---|---|---|
| [dev-solution](skills/architecture/dev-solution/SKILL.md) | So sánh phương án, xác định ranh giới module, hợp đồng API, tính nhất quán dữ liệu và cách chuyển đổi hệ thống. | Trước khi lập kế hoạch chi tiết, cần chọn xử lý nhập tệp ngay trong API hay chuyển sang tác vụ nền. |
| [dev-code-standards](skills/architecture/dev-code-standards/SKILL.md) | Tìm mẫu code phù hợp trong repo, quy định cách chia lớp, đặt file, hướng phụ thuộc và cách kiểm tra việc tuân thủ. | Trước khi giao agent thêm API backend, cần thống nhất nơi đặt validation, logic nghiệp vụ và truy cập dữ liệu. |

### development

Chọn skill theo kết quả cần nhận ở bước hiện tại. Với công việc kéo dài qua nhiều bước, `dev-workflow` điều phối những bước còn thiếu.

| Skill | Dùng để làm gì | Khi nào nên dùng |
|---|---|---|
| [dev-workflow](skills/development/dev-workflow/SKILL.md) | Điều phối từ đọc yêu cầu đến triển khai và nghiệm thu, tận dụng phân tích và kế hoạch còn hiệu lực. | Bạn giao trọn một tính năng từ use case đến code và bằng chứng kiểm thử. |
| [dev-planning](skills/development/dev-planning/SKILL.md) | Chia việc theo thứ tự phụ thuộc, nêu file, giao diện, tiêu chí nghiệm thu và cách kiểm tra từng bước. | Giải pháp đã chốt và bạn muốn duyệt kế hoạch trước khi cho phép sửa code. |
| [dev-implementation](skills/development/dev-implementation/SKILL.md) | Triển khai thay đổi có phạm vi rõ, thực hiện một phần kế hoạch hoặc tái cấu trúc mà vẫn giữ hành vi. | Đã có task cụ thể, chẳng hạn thêm bộ lọc trạng thái đơn hàng và giữ tương thích API. |
| [dev-testing](skills/development/dev-testing/SKILL.md) | Thiết kế ca kiểm thử, viết test trước khi thay đổi hành vi, bổ sung test hồi quy hoặc chỉ chạy bộ test có sẵn. | Cần kiểm tra dữ liệu biên, quyền truy cập hay kết quả khi gửi lại cùng một yêu cầu. |
| [dev-debugging](skills/development/dev-debugging/SKILL.md) | Tái hiện lỗi, khoanh vùng nguyên nhân và kiểm chứng cách sửa nếu được phép. | Build thất bại, test lúc đạt lúc lỗi hoặc chức năng từng hoạt động nay trả sai kết quả. |
| [dev-review](skills/development/dev-review/SKILL.md) | Rà soát thay đổi, phản biện góp ý và đối chiếu bằng chứng với tiêu chí nghiệm thu. Giữ chế độ chỉ đọc khi review. | Trước khi hợp nhất code, khi nhận góp ý trái chiều hoặc cần xác nhận tính năng đã hoàn thành đến đâu. |

### security

Nhóm này giúp đưa yêu cầu bảo mật vào thiết kế, quá trình phát triển và kiểm tra trước triển khai.

| Skill | Dùng để làm gì | Khi nào nên dùng |
|---|---|---|
| [dev-security](skills/security/dev-security/SKILL.md) | Xác định ranh giới tin cậy, kiểm tra phân quyền, cách ly dữ liệu, tích hợp và quyền của quy trình triển khai. Nêu bằng chứng cần có cho từng biện pháp. | Khi thêm đăng nhập, xuất báo cáo cho nhiều khách hàng, tích hợp dịch vụ ngoài hoặc đổi quyền CI/CD. |

### ui-ux

Nhóm này hỗ trợ thiết kế tương tác trước khi code và đánh giá giao diện đã có. Có thể kết hợp với `development` và `DEV='fe'` để triển khai giao diện đã chốt.

| Skill | Dùng để làm gì | Khi nào nên dùng |
|---|---|---|
| [dev-ui-ux](skills/ui-ux/dev-ui-ux/SKILL.md) | Thiết kế hành trình người dùng, trạng thái màn hình, thư viện thành phần và đánh giá khả năng sử dụng, khả năng tiếp cận. | Khi thiết kế form mới hoặc rà soát cách màn hình xử lý tải chậm, dữ liệu trống, lỗi lưu và thao tác bằng bàn phím. |

### operations

Nhóm này bao quát việc đưa phiên bản mới qua các môi trường và duy trì dịch vụ sau triển khai.

| Skill | Dùng để làm gì | Khi nào nên dùng |
|---|---|---|
| [dev-release](skills/operations/dev-release/SKILL.md) | Chuẩn bị gói phát hành, thiết kế pipeline, kiểm tra từng môi trường, lập phương án chuyển đổi dữ liệu và quay lui. | Trước khi đưa bản mới từ staging lên production, cần xác định điều kiện tiếp tục, dừng và khôi phục. |
| [dev-operations](skills/operations/dev-operations/SKILL.md) | Thiết lập giám sát, phân tích độ trễ và tài nguyên, khoanh vùng sự cố, hướng dẫn phục hồi và tổng kết nguyên nhân. | Khi dịch vụ tăng thời gian phản hồi, dùng nhiều bộ nhớ hoặc cần xác định cảnh báo để phát hiện sự cố sớm. |

### documentation

Nhóm này giúp người nhận biết phần đã hoàn thành, bằng chứng hiện có và việc cần tiếp tục.

| Skill | Dùng để làm gì | Khi nào nên dùng |
|---|---|---|
| [dev-handover](skills/documentation/dev-handover/SKILL.md) | Soạn tài liệu bàn giao theo người nhận, dựa trên thay đổi thực tế, kết quả kiểm thử, trạng thái triển khai và rủi ro còn mở. | Khi chuyển tính năng cho QA, bàn giao bản phát hành cho vận hành hoặc chuyển công việc dở dang sang phiên agent khác. |

## Từ prompt đến hướng dẫn gốc

Giao việc tự nhiên hoặc gọi một tên `dev-*`. Agent đọc `SKILL.md` rồi chọn đúng một hướng dẫn chính theo thứ tự điều kiện cho từng giai đoạn. Ví dụ `dev-testing` chọn nhánh ngay trong `SKILL.md` cho chạy test có sẵn, `strategy.md` cho thiết kế test hoặc `cycle.md` cho TDD. Chỉ mở tài liệu bổ trợ để xử lý phần còn thiếu.

[Bảng điều phối](routing/registry.json) có 60 nhánh, gồm 21 đoạn trích, 38 hướng dẫn biên soạn từ nguồn đã khóa và một hướng dẫn đối chiếu tài liệu riêng. Build kiểm SHA-256 của blob Git. Gói chỉ chứa nội dung cần chạy cùng biên nhận và thông báo bản quyền. Xem [kiến trúc](authoring/decisions/004-distribution.md), [cách sử dụng](HUONG-DAN-SU-DUNG.md) và [kết quả thử nghiệm](evals/results.md).

## Công cụ cấp thấp cho người đóng gói và cài ZIP

Dùng Python 3.12 trở lên và thư viện chuẩn. Kiểm nguồn và build cần Git cùng sáu submodule tại commit đã khóa. Cài ZIP chỉ cần tools/install.py, tools/validate.py và tools/bindings.py. Chạy từ thư mục chứa README này. Agent đọc skill không cần Python. Thay `../my-project` bằng thư mục dự án có sẵn và chỉ dùng `--apply` khi được phép ghi vào đó.

```sh
python tools/validate.py --upstream
python -m unittest discover -s evals -v
python tools/build-release.py --profile core
python tools/install.py dist/custom-dev-0.6.0-core.zip --project ../my-project --agent codex
```

Lệnh cuối chỉ xem trước. Build in ra SHA-256 của ZIP. Khi dùng gói chuyển từ máy khác, đối chiếu hash từ một nguồn tin cậy bằng `--sha256`. Đặt biến `TRUSTED_SHA256` theo giá trị người phát hành cung cấp cho đúng gói trước khi dùng ví dụ shell sau.

```sh
python tools/install.py dist/custom-dev-0.6.0-core.zip --project ../my-project --agent codex --sha256 "${TRUSTED_SHA256:?missing trusted digest}" --apply
python tools/install.py dist/custom-dev-0.6.0-core.zip --project ../my-project --agent codex --check
```

Công cụ tạo thư mục skill thực, biên nhận `.custom-dev.json` và `.custom-dev-notice.txt` trong thư mục đích. Mặc định trình cài giữ nguyên file quy tắc, không cài plugin gốc, không dùng symlink, không ghi đè và không tự nâng cấp. Nếu có skill trùng tên, khác phiên bản hoặc file đã sửa, công cụ báo lỗi. Cài lại đúng gói với file nguyên vẹn chỉ xác minh. Không giải nén ZIP thẳng vào dự án vì sẽ bỏ qua các bước kiểm tra.

### Tùy chọn hướng dẫn chọn skill cho từng yêu cầu

Mặc định ưu tiên cơ chế chọn theo metadata của agent để giảm chi phí mỗi lượt. Với dự án muốn nhắc agent phân loại từng prompt, thêm `--with-routing` vào lệnh preview rồi vào lệnh cài. Ví dụ

```sh
python tools/install.py dist/custom-dev-0.6.0-core.zip --project ../my-project --agent codex --with-routing
python tools/install.py dist/custom-dev-0.6.0-core.zip --project ../my-project --agent codex --with-routing --apply
python tools/install.py dist/custom-dev-0.6.0-core.zip --project ../my-project --agent codex --with-routing --check
```

Tùy chọn `--with-routing` thêm một khối có dấu mốc vào AGENTS.md hoặc CLAUDE.md và giữ các quy tắc khác. Có thể thêm sau khi cài. Kiểm tra với `--check --with-routing`. Hành vi chọn skill vẫn phụ thuộc vào agent.

## Đổi gói và gỡ

Khi repo custom có commit mới, xem [mục 9 trong hướng dẫn cập nhật dự án đã cài](HUONG-DAN-SU-DUNG.md#9-cập-nhật-dự-án-đã-cài). Quy trình đọc biên nhận cũ, kéo commit, đồng bộ submodule, build lại đúng profile và xác minh sau khi nâng cấp.

Chạy thử các lệnh dưới đây, rồi thêm `--apply` vào lệnh muốn thực hiện. Mỗi lệnh độc lập. Công cụ từ chối ghi nếu phát hiện thay đổi riêng trong phần được quản lý.

```sh
python tools/install.py dist/custom-dev-0.6.0-data-engineering.zip --project ../my-project --agent codex --upgrade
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

Thử một yêu cầu review chỉ đọc, một yêu cầu sửa lỗi và một yêu cầu sửa chính tả từ [bộ tình huống](evals/test-cases/scenarios.md). Kiểm tra skill thực sự được chọn và file bị thay đổi. Nếu agent không tự chọn, thử yêu cầu trực tiếp bằng tên skill để phân biệt lỗi discovery và lỗi nội dung.

## Chọn profile

Riêng với `tools/build-release.py`, khi bỏ trống `--groups`, cả sáu profile mặc định có tám skill. Năm skill bắt buộc là dev-context, dev-implementation, dev-testing, dev-debugging và dev-review. Ba skill tùy chọn mặc định được bật là dev-design-analysis, dev-planning và dev-workflow. [Cấu hình](profiles/catalog.json) là đầu vào của build.

|Profile|Reference bổ sung|Dùng khi|
|---|---|---|
|core|Không thêm|Dự án bất kỳ, task nhỏ|
|backend|backend|Dịch vụ, API và dữ liệu giao dịch|
|frontend|frontend|Giao diện và tích hợp API|
|full-stack|backend và frontend|Thay đổi xuyên giao diện và dịch vụ|
|data-engineering|data-engineering|SQL, dbt, pipeline|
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
