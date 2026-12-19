# Custom Dev Skills · 0.3.0

Bộ tám skill coding dùng chung cho nhiều dự án. Bản thử cục bộ có sáu profile, hướng dẫn agent bằng tiếng Anh và tài liệu vận hành bằng tiếng Việt. Có thể dùng mà không cần cài Superpowers hay Agent Skills. [Kết quả và giới hạn kiểm thử](evals/results.md).

**Nên bắt đầu với Core** nếu chưa biết dự án thuộc nhóm nào. Với Spring Boot, React và PostgreSQL chọn Full-stack. Với Python, SQL và dbt chọn Data Engineering. Profile chọn tài liệu bổ trợ được đóng gói. Agent chỉ thấy các thư mục skill đã cài.

## Từ prompt đến hướng dẫn gốc

Giao việc tự nhiên hoặc gọi một tên `dev-*`. Agent đọc `SKILL.md` rồi chọn đúng một hướng dẫn chính theo thứ tự điều kiện cho từng giai đoạn. Ví dụ `dev-testing` chọn `run.md` cho chạy test có sẵn, `strategy.md` cho thiết kế test hoặc `cycle.md` cho TDD. Chỉ mở tài liệu bổ trợ để xử lý phần còn thiếu.

[Bảng điều phối](routing/registry.json) có 28 liên kết nguồn và một nhánh riêng cho đối chiếu thiết kế. Bản cài giữ nguyên các file Markdown nguồn đã chọn trong `assets/` để đối chiếu. Agent làm việc với đoạn đã duyệt ở `references/`, không cần mạng hay skill cài toàn máy. Xem [quyết định kiến trúc](authoring/decisions/003-routing.md), [hướng dẫn sử dụng](HUONG-DAN-SU-DUNG.md) và [chi phí đọc theo tác vụ](evals/results.md).

## Tạo gói và xem trước

Dùng Python 3.12 trở lên và thư viện chuẩn. Kiểm nguồn và build cần Git cùng hai submodule tại commit đã khóa. Cài ZIP chỉ cần tools/install.py, tools/validate.py và tools/bindings.py. Chạy từ thư mục chứa README này. Agent đọc skill không cần Python. Thay `../my-project` bằng thư mục dự án có sẵn và chỉ dùng `--apply` khi được phép ghi vào đó.

```sh
python tools/validate.py --upstream
python -m unittest discover -s evals -v
python tools/build-release.py --profile core
python tools/install.py dist/custom-dev-0.3.0-core.zip --project ../my-project --agent codex
```

Lệnh cuối chỉ xem trước. Build in ra SHA-256 của ZIP. Khi dùng gói chuyển từ máy khác, đối chiếu hash từ một nguồn tin cậy bằng `--sha256`. Ví dụ cho bản Core đã kiểm tra ở đây

```sh
python tools/install.py dist/custom-dev-0.3.0-core.zip --project ../my-project --agent codex --sha256 caa522222d377864f64b412d1cd03fd2f966275f818f7be0617a26c6ae1ad648 --apply
python tools/install.py dist/custom-dev-0.3.0-core.zip --project ../my-project --agent codex --check
```

Công cụ tạo thư mục skill thực, biên nhận `.custom-dev.json` và `.custom-dev-notice.txt` trong thư mục đích. Mặc định trình cài giữ nguyên file quy tắc, không cài plugin gốc, không dùng symlink, không ghi đè và không tự nâng cấp. Nếu có skill trùng tên, khác phiên bản hoặc file đã sửa, công cụ báo lỗi. Cài lại đúng gói với file nguyên vẹn chỉ xác minh. Không giải nén ZIP thẳng vào dự án vì sẽ bỏ qua các bước kiểm tra.

### Tùy chọn hướng dẫn chọn skill cho từng yêu cầu

Mặc định ưu tiên cơ chế chọn theo metadata của agent để giảm chi phí mỗi lượt. Với dự án muốn nhắc agent phân loại từng prompt, thêm `--with-routing` vào lệnh preview rồi vào lệnh cài. Ví dụ

```sh
python tools/install.py dist/custom-dev-0.3.0-core.zip --project ../my-project --agent codex --with-routing
python tools/install.py dist/custom-dev-0.3.0-core.zip --project ../my-project --agent codex --with-routing --apply
python tools/install.py dist/custom-dev-0.3.0-core.zip --project ../my-project --agent codex --with-routing --check
```

Tùy chọn tạo AGENTS.md hoặc CLAUDE.md nếu chưa có. Có thể thêm sau khi đã cài cùng gói. Nếu file đã tồn tại, công cụ chỉ in đoạn gợi ý để chủ dự án cân nhắc hợp nhất. Khi dùng cùng --check, thiếu hoặc sửa đoạn gợi ý sẽ làm bước kiểm tra quy tắc báo lỗi. Bỏ --with-routing để chỉ xác minh gói. Đây là hướng dẫn cho model, không phải hook chạy bắt buộc. Nếu đổi profile, kiểm lại các tên skill và đường dẫn ghi trong quy tắc dự án.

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

Mặc định cả sáu gói có đủ tám skill. Năm skill bắt buộc là dev-context, dev-implementation, dev-testing, dev-debugging và dev-review. Ba skill tùy chọn mặc định được bật là dev-design-analysis, dev-planning và dev-workflow. [Cấu hình](profiles/catalog.json) là đầu vào của build.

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

## Dùng skill theo mục tiêu

|Yêu cầu mẫu|Điểm bắt đầu|
|---|---|
|Tìm nơi kiểm quyền đơn hàng và test liên quan|[dev-context](skills/dev-context/SKILL.md)|
|Đọc FR, Use Case và Sequence, chỉ ra rule vênh nhau|[dev-design-analysis](skills/dev-design-analysis/SKILL.md)|
|Chia thay đổi đã chốt thành task có nghiệm thu|[dev-planning](skills/dev-planning/SKILL.md)|
|Làm task 2 của kế hoạch, giữ nguyên API|[dev-implementation](skills/dev-implementation/SKILL.md)|
|Viết test biên và phân quyền, giữ nguyên code nghiệp vụ|[dev-testing](skills/dev-testing/SKILL.md)|
|Tìm và sửa lỗi tính phí khi gửi lại yêu cầu|[dev-debugging](skills/dev-debugging/SKILL.md)|
|Review diff theo thiết kế, chưa sửa file|[dev-review](skills/dev-review/SKILL.md)|
|Đọc hồ sơ, lập kế hoạch, triển khai và nghiệm thu|[dev-workflow](skills/dev-workflow/SKILL.md)|

## Hồ sơ phát triển

- [Danh mục 41 skill và phiên bản](authoring/source-inventory.md), [ma trận nguồn và quyết định](authoring/source-mapping.md), [xung đột](authoring/conflict-matrix.md).
- [Kiến trúc và phương án phân phối](authoring/decisions/001-runtime.md), [quy ước biên soạn](authoring/skill-standards.md), [lộ trình](authoring/roadmap.md).
- [Cách đánh giá](evals/README.md), [bảo trì và nâng cấp](authoring/maintenance.md), [thông báo giấy phép nguồn](NOTICE.txt). Hai bản MIT được giữ lại. Chưa đặt giấy phép phân phối công khai cho phần custom.
