# Cài đặt và sử dụng Custom Dev Skills 0.20.0

**Mở file chạy của hệ điều hành bạn dùng, điền các biến ở đầu file rồi lưu và chạy file đó.** Không truyền tham số trên dòng lệnh. Xem [ví dụ cài đặt](#3-cài-vào-dự-án) và [ví dụ cập nhật](#9-cập-nhật-dự-án-đã-cài).

| Công việc | Windows PowerShell | Linux Bash |
|---|---|---|
| Cài mới hoặc đổi cấu hình | [install.ps1](install.ps1) | [install.sh](install.sh) |
| Kéo code và cập nhật bản đã cài | [update.ps1](update.ps1) | [update.sh](update.sh) |

## 1. Chuẩn bị hai thư mục cùng cấp

Ví dụ bạn đã có dự án `sales-management` và repo skill bên cạnh.

```text
workspace/
├── skill/                 ← chạy các lệnh ở đây
│   ├── install.ps1        update.ps1
│   ├── install.sh         update.sh
│   ├── tools/             skills/
│   └── upstream/
└── sales-management/      ← mở IDE và chat với agent ở đây
```

Cần Git, Python 3.12 trở lên và quyền đọc các kho Git. Windows dùng `py -3` khi máy có Python Launcher, nếu thiếu sẽ dùng `python.exe`. Linux dùng `python3`. Không cần pip, plugin nguồn hay API key riêng cho bộ skill. Chỉ chạy code từ repo mà bạn tin cậy.

Nếu chưa clone, mở terminal tại `workspace` và chạy một lần. Nếu đã clone thì chỉ cần chuyển vào thư mục repo.

```sh
git clone https://github.com/dat2k42004/skill.git skill
cd skill
```

Kiểm tra bằng `git --version` và `py -3 --version`, `python --version` hoặc `python3 --version` theo máy. Lần đầu file cài tự tải sáu submodule theo commit đã khóa. Hãy để đủ dung lượng và kết nối mạng. Dùng bản clone Git để có thể cập nhật về sau.

## 2. Điền biến cấu hình

Mọi biến ban đầu đều để trống. Chỉ sửa nội dung giữa hai dấu nháy đơn ở đầu file. Giữ nguyên tên biến và cú pháp. Dùng chữ thường cho các lựa chọn, phân cách nhiều tên bằng khoảng trắng. Giữ nguyên định dạng xuống dòng LF của file Bash.

| Biến | File | Giá trị cần điền |
|---|---|---|
| `PROJECT` | Cả hai | Thư mục dự án cùng cấp, ví dụ `../sales-management` hoặc `../Sales Management`. Đường dẫn tính từ repo skill. |
| `AGENTS` | Cả hai | Một hoặc nhiều agent, ví dụ `codex claude`. Xem bảng agent bên dưới. |
| `MODE` | Cả hai | `apply` để ghi và kiểm tra ngay. `preview` để chỉ xem trước thay đổi ở dự án. Cả hai chế độ đều có thể tải nguồn và tạo ZIP, riêng update vẫn pull và chạy code mới. |
| `SKILL_GROUPS` | Install | Một hoặc nhiều nhóm trong bảng dưới, hoặc `all` đứng riêng để cài đủ 18 skill. |
| `MEMORY` | Install | `off`, `standard` hoặc `extended`. Xem [hướng dẫn memory](#10-context-checkpoint-và-bài-học-giữa-các-phiên). |
| `CONTEXT` | Install | `lean`, `balanced` hoặc `thorough`. |
| `DEV` | Install | Chọn một chuyên môn nếu có nhóm `development` hoặc `all`. Để trống khi chọn các nhóm khác. |
| `ROUTING` | Install | `yes` thêm hướng dẫn tự chọn skill vào file quy tắc. `no` hoặc trống giữ nguyên cơ chế hiện tại. |
| `RECONFIGURE` | Install | `yes` để thay cấu hình đang cài. `no` hoặc trống để cài mới. |

Không đưa mật khẩu hay token vào file. Giữ thay đổi cấu hình trên máy cá nhân, tránh đưa các file đã điền vào commit.

### Chọn nhóm skill

Xem [bảng tra từng skill và công việc](skills/README.md). Các thư mục trong `skills/` trùng tên nhóm.

| Nhóm | Skill | Prompt thử |
|---|---|---|
| analysis | dev-context, dev-design-analysis, dev-qa-triage, dev-clarify | QA báo lỗi ở ngày 30, FR và UC ghi khác nhau. Đối chiếu với code và hỏi tôi các điểm cần chốt trước plan. |
| architecture | dev-solution, dev-code-standards | So sánh hai phương án xử lý import, tìm module mẫu và đề xuất chuẩn backend kèm cách kiểm tra. |
| development | dev-workflow, dev-planning, dev-implementation, dev-testing, dev-debugging, dev-review | Tạo plan theo quyết định đã chốt. Chỉ rõ file, giới hạn thay đổi và test. |
| database | dev-database | Đối soát doanh thu từng đơn giữa nguồn và báo cáo, chỉ ra khóa thiếu, thừa, trùng và sai giá trị. |
| security | dev-security | Xác định yêu cầu phân quyền theo tenant và kiểm tra bảo vệ dữ liệu cho chức năng xuất báo cáo. |
| ui-ux | dev-ui-ux | Thiết kế form nhập hàng, xử lý lỗi quyền, dữ liệu chưa lưu và thao tác bàn phím. |
| operations | dev-release, dev-operations | Xác minh trạng thái theo môi trường, điều kiện dừng và cách khoanh vùng độ trễ tăng. |
| documentation | dev-handover | Soạn bàn giao cho QA và vận hành từ diff, artifact và kết quả kiểm tra. |

Nhóm `development` có sáu skill và tự thêm `dev-context`, `dev-design-analysis` để chạy workflow. Nếu chọn thêm `analysis` thì các skill chung chỉ xuất hiện một lần. Những nhóm khác có thể cài độc lập.

### Chọn chuyên môn phát triển

| Giá trị `DEV` | Khi nên chọn | Hướng dẫn bổ sung |
|---|---|---|
| `core` | Dự án nhỏ, chưa rõ công nghệ hoặc mới dùng thử | Giữ nguyên các nhóm đã chọn, không thêm checklist |
| `backend` hoặc `be` | API, dịch vụ, database | Contract, phân quyền, giao dịch, migration |
| `frontend` hoặc `fe` | React, Vue, Angular hoặc giao diện khác | Trạng thái giao diện, tích hợp API, kiểm tra trình duyệt |
| `full-stack` | Ví dụ Spring Boot + React + PostgreSQL | Cả backend và frontend |
| `data-engineering` | Python, SQL, dbt, pipeline | Khóa dữ liệu, dữ liệu đến trễ, kiểm tra chạy lặp |
| `devops` | Pipeline, CI/CD, vận hành | Quyền, tín hiệu lỗi, phục hồi |

Khi chọn `development`, các chuyên môn `be`, `backend`, `full-stack` và `data-engineering` tự thêm `dev-database` một lần. Checklist backend chỉ đặt trong `dev-implementation`. Profile data-engineering có bốn checklist riêng cho triển khai, thiết kế kiểm thử, review chỉ đọc và điều tra lỗi. Frontend và devops giữ checklist cho cả triển khai, kiểm thử và review. Ví dụ `DEV` bằng `fe` thêm checklist frontend. Chọn thêm nhóm `ui-ux` nếu cần skill thiết kế giao diện. Tương tự, `DEV devops` và nhóm `operations` phục vụ hai nhu cầu riêng.

### Chọn agent

| Agent | Giá trị `AGENTS` | Đường dẫn trong dự án | File quy tắc tùy chọn |
|---|---|---|---|
| Codex | `codex` | `.agents/skills/` | `AGENTS.md` |
| Google Antigravity | `antigravity` | `.agents/skills/` | `AGENTS.md` |
| Claude Code | `claude` | `.claude/skills/` | `CLAUDE.md` |
| Cursor | `cursor` hoặc `cursor-native` | `.agents/skills/` hoặc `.cursor/skills/` | `AGENTS.md` |
| Agent khác | `standard` | `.agents/skills/` | `AGENTS.md` |

Các tên trỏ đến cùng thư mục dùng chung một cấu hình và chỉ ghi một lần. Codex và Claude có thể dùng hai cấu hình riêng bằng cách cài từng đích. Nếu dùng Cursor cùng Codex, chọn `cursor`. Tránh ghép `cursor-native` với các agent dùng `.agents` vì cùng quản lý `AGENTS.md` và có thể bị nhận diện trùng.

## 3. Cài vào dự án

Ví dụ cài 12 skill cho mỗi đích Codex và Claude Code. Chọn một trong hai hệ điều hành bên dưới. Điền vào phần biến có sẵn, giữ phần lệnh phía dưới. Chạy tại `workspace/skill`.

**Windows** — mở [install.ps1](install.ps1), điền và lưu.

```powershell
$PROJECT = '../sales-management'
$AGENTS = 'codex claude'
$SKILL_GROUPS = 'architecture development security'
$DEV = 'be'
$ROUTING = 'yes'
$MEMORY = 'standard'
$CONTEXT = 'balanced'
$RECONFIGURE = ''
$MODE = 'apply'
```

Chạy trong PowerShell.

```powershell
.\install.ps1
```

**Linux** — mở [install.sh](install.sh), điền và lưu. Không thêm khoảng trắng quanh dấu bằng.

```bash
PROJECT='../sales-management'
AGENTS='codex claude'
SKILL_GROUPS='architecture development security'
DEV='be'
ROUTING='yes'
MEMORY='standard'
CONTEXT='balanced'
RECONFIGURE=''
MODE='apply'
```

Chạy trong Bash.

```bash
bash install.sh
```

### Gợi ý chọn cấu hình

Các số lượng dưới đây áp dụng cho cấu hình mặc định. Khi bật memory và chưa có dev-context, bộ cài bổ sung một skill.

| Công việc | SKILL_GROUPS | DEV | Số skill mỗi đích |
|---|---|---|---:|
| Phản biện BA và QA | `analysis` | Để trống | 4 |
| Backend và tổ chức code | `development architecture` | `backend` | 11 |
| Backend có yêu cầu bảo mật | `architecture development security` | `be` | 12 |
| Pipeline và đối soát | `development` | `data-engineering` | 9 |
| Chỉ làm việc với dữ liệu | `database` | Để trống | 1 |
| Frontend và UI/UX | `development ui-ux` | `fe` | 9 |
| Triển khai, vận hành, bàn giao | `operations documentation` | Để trống | 3 |
| Đủ bộ | `all` | `full-stack` | 18 |

Nếu muốn xem trước, đặt `MODE` thành `preview`, chạy file và kiểm tra `Target`, `CREATE`, `UPDATE`, `REMOVE`. Đổi sang `apply` rồi chạy lại để ghi. Bộ chạy đồng bộ nguồn, kiểm tra binding, đóng gói, kiểm tra các đích trước khi ghi và xác minh lại từng đích. Khi thành công, mỗi đích báo `Verified existing package.`

Từ 0.18.0, mỗi đích dùng cấu trúc `skills/<nhóm>/<tên-skill>/SKILL.md`. Nhóm lấy theo danh mục ở mục 2. Không cần thêm biến cấu hình. Ví dụ rút gọn cho Codex với `SKILL_GROUPS='development security'` và `DEV='backend'` (chỉ liệt kê một số skill).

```text
.agents/skills/
├── index.md
├── .custom-dev.json
├── .custom-dev-notice.txt
├── analysis/
│   └── dev-context/SKILL.md
├── development/
│   ├── dev-review/SKILL.md
│   └── dev-testing/
│       ├── SKILL.md
│       └── references/cycle.md
├── database/
│   └── dev-database/SKILL.md
└── security/
    └── dev-security/SKILL.md
```

Mỗi skill nằm trong nhóm gốc của nó, kể cả khi được tự thêm theo phụ thuộc hoặc chuyên môn. Ví dụ trên có thêm nhóm `analysis` và `database`. Tài liệu bổ trợ nằm trong `references/` của từng skill. Giữ biên nhận `.custom-dev.json` để cập nhật.

### Bản đồ skill đã cài

Từ 0.17.0, bộ cài tự tạo `index.md` trong từng thư mục skill kể cả khi `ROUTING` hoặc `MEMORY` tắt. Không cần thêm biến. Với dự án đã cài bản cũ, chạy update theo mục 9 khi phiên bản mới có trên repo.

| Agent | Bản đồ trong dự án |
|---|---|
| Codex, Antigravity, Cursor dùng chung và standard | `.agents/skills/index.md` |
| Claude Code | `.claude/skills/index.md` |
| Cursor native | `.cursor/skills/index.md` |

Bản đồ ghi profile, chế độ memory và context, số skill, nhóm, công dụng, khi nào nên dùng và liên kết đến từng `SKILL.md`. Liên kết tương đối theo thư mục chứa bản đồ. Ví dụ với Codex, `development/dev-review/SKILL.md` mở `.agents/skills/development/dev-review/SKILL.md`. Chỉ có skill của gói đang cài, kể cả phụ thuộc tự thêm. Skill riêng của dự án không được đưa vào.

Nên đặt `ROUTING='yes'` để khối trong `AGENTS.md` hoặc `CLAUDE.md` chỉ agent tới bản đồ. Khả năng tự tìm skill qua nhiều tầng thư mục tùy ứng dụng và phiên bản. Nếu chưa thấy tên skill trong danh sách, có thể giao việc bằng đường dẫn như sau.

```text
Đọc .agents/skills/index.md và chọn skill phù hợp để review thay đổi SQL
trong orders.sql. Chỉ đọc, nêu rủi ro và bằng chứng cần kiểm tra.
```

Khi đổi nhóm hoặc cập nhật, bộ cài tạo lại bản đồ. Khi gỡ, bộ cài chỉ xóa bản đồ do nó quản lý nếu còn khớp biên nhận. Nếu có `index.md` riêng hoặc bản đồ đã sửa thủ công, bộ cài dừng để tránh ghi đè. Hãy giữ nội dung riêng ở file khác rồi khôi phục bản do bộ cài quản lý nếu có. `.custom-dev/index.md` là mục lục memory độc lập, không bị thay đổi.

## 4. Cấu hình theo dự án và thử lần đầu

Mở **dự án đích** trong IDE, bắt đầu phiên chat mới. Với Codex, dùng `/skills` hoặc gõ `$` và tìm tên một skill vừa cài. Nếu chưa thấy, xem mục 7.

Nếu đã cài `dev-context`, thử prompt khảo sát chỉ đọc bên dưới. Với nhóm khác, dùng prompt tương ứng ở mục 2.

```text
Sử dụng dev-context khảo sát dự án này. Chỉ đọc, chưa sửa file.
Xác định module chính, công nghệ và phiên bản, kiến trúc, vị trí tài liệu,
một chức năng mẫu, test liên quan và các lệnh build/test của dự án.
Dẫn đường dẫn và tên hàm làm bằng chứng. Phân biệt lệnh tìm thấy
trong tài liệu với lệnh đã chạy. Nêu những gì chưa xác minh được.
```

Sau đó, nếu cần, bổ sung thông tin đã xác nhận vào file quy tắc của dự án hoặc trỏ đến tài liệu hiện có. Mẫu dưới đây là nội dung gợi ý, hãy thay các phần trong ngoặc vuông bằng dữ liệu thực.

```markdown
## Quy ước dự án
- Module và điểm vào chính nằm tại [đường dẫn và symbol].
- Tham khảo [chức năng mẫu và test] khi thêm chức năng tương tự.
- Tra yêu cầu và thiết kế tại [đường dẫn, phiên bản áp dụng].
- Chạy test hẹp bằng [lệnh] từ [thư mục].
- Trước nghiệm thu, chạy [lệnh build và bộ test bắt buộc].
- Không sửa [file sinh tự động]. Chỉ dùng [môi trường test].
```

Không đưa mật khẩu, token hay chuỗi kết nối vào hướng dẫn.

### Học và dùng lại tiêu chuẩn code

**Lần đầu.** Chọn `SKILL_GROUPS` là `architecture development` và chọn `DEV` phù hợp, ví dụ `be`. Nếu chỉ muốn học và kiểm tra tiêu chuẩn, chọn `architecture` và để trống `DEV`. Khi dùng `all`, hai nhóm này đã có sẵn. Với dự án đã cài thiếu nhóm, dùng mục 8 và giữ lại các nhóm bạn đang dùng.

Ở chế độ `apply`, bộ cài tạo bảng trống tại `<dự án>/.custom-dev/standards.md` nếu file chưa tồn tại. Bước cài không phân tích code. Mở dự án trong agent và gửi yêu cầu sau để học toàn bộ chuẩn một lần.

```text
$dev-code-standards Học và lưu tiêu chuẩn của dự án vào .custom-dev/standards.md.
Đọc quy định dự án, ADR đã duyệt, cấu hình lint, CI, code mẫu và test.
Tách chuẩn chung, backend, frontend và từng module. Ghi phạm vi, nguồn,
cách kiểm tra, ngoại lệ và điểm thiếu bằng chứng. Chỉ sửa file tiêu chuẩn.
```

Skill khảo sát cách chia package, module và layer, cách đặt tên class, method, biến và đối tượng database, trách nhiệm từng thành phần, dependency và thành phần dùng chung. Phần backend gồm validation, xử lý ngoại lệ, logging, giao dịch, SQL và migration. Phần kiểm thử tách unit test và integration test.

| Trạng thái | Cách dùng |
|---|---|
| `MUST` | Quy định đã được phê duyệt hoặc kiểm tra bắt buộc có nguồn xác minh. Chỉ áp dụng đúng phạm vi. |
| `INFERRED` | Quy ước rút ra từ các ví dụ tương đồng. Dùng để giữ nhất quán, không chặn nghiệm thu chỉ vì khác mẫu. |
| `PROPOSED` | Đề xuất đang chờ quyết định. |
| `STALE` | Căn cứ đã đổi, mất hoặc mâu thuẫn. Kiểm tra lại trước khi dùng. |

Ví dụ minh họa cho một dự án giả định

| ID | Status | Scope | Rule | Evidence | Verification |
|---|---|---|---|---|---|
| ARCH-01 | MUST | src/orders/** | Chỉ truy cập tồn kho qua Inventory.reserve | docs/adr/07.md §2 đã duyệt | Kiểm tra import và các lệnh ghi trực tiếp vào bảng tồn kho |
| NAME-02 | INFERRED | src/orders/** | Tên lớp xử lý lệnh kết thúc bằng Handler | CreateOrderHandler và CancelOrderHandler trong src/orders/ | So với lớp cùng trách nhiệm, báo khác biệt dưới dạng gợi ý |

**Các phiên sau.** Giao việc bình thường. Khi skill coding được gọi, agent đọc quy tắc chung và phần liên quan đến file đang làm, kiểm tra căn cứ còn hiệu lực và chỉ khảo sát phần thiếu. Khi cả hai nhóm được cài và phạm vi cho phép sửa code cùng tài liệu, agent có thể bổ sung phần thiếu. Lập kế hoạch, tra cứu và review chỉ đọc. `ROUTING='yes'` thêm lời nhắc vào file quy tắc của agent. Dù tắt tùy chọn này, bản thân các skill coding đã có hướng dẫn tra cứu.

**Kiểm tra vi phạm** trong phiên mới

```text
$dev-code-standards Audit src/orders theo hồ sơ đã lưu. Truy vết chiều phụ
thuộc và nơi ghi dữ liệu. Nêu ID quy tắc, file, vị trí, tác động và cách sửa.
Tách vi phạm bắt buộc khỏi khác biệt quy ước. Không sửa file.
```

**Khi quy định thay đổi**, ví dụ dự án đã thay ADR-07

```text
$dev-code-standards Đối chiếu ADR-07 mới với hồ sơ và chỉ cập nhật các
quy tắc bị ảnh hưởng. Giữ nguyên ghi chú thủ công và các module khác.
Báo ID đã đổi và những điểm còn cần xác nhận.
```

Hồ sơ thuộc dự án. Update, đổi nhóm và gỡ skill giữ nguyên file này. Các phiên dùng chung thư mục dự án thấy cùng nội dung. Nếu cần chia sẻ qua máy hoặc bản clone khác, quản lý hồ sơ trong repo dự án theo quy trình review của nhóm. Trình cài không tự commit, đồng bộ từ xa hay tự đánh giá đúng sai từng dòng. Giữ lint, kiểm thử kiến trúc và CI làm cơ chế chặn vi phạm thực tế.

### Database và data-engineering với dev-database

**Cài hoặc cập nhật.** Trong file install, chọn `SKILL_GROUPS='development'` và `DEV='data-engineering'` cho pipeline hoặc `DEV='be'` cho backend. Nếu chỉ cần làm việc với dữ liệu, chọn `SKILL_GROUPS='database'` và `DEV=''`. Trên PowerShell giữ dấu `$` trước tên biến. Chạy file như mục 3. Khi dự án đã cài `development` với backend, full-stack, data-engineering hoặc đã chọn `all`, sau khi bản mới có trên repo chỉ cần chạy update theo mục 9. Các cấu hình khác muốn thêm `database` thì dùng mục 8.

**Cấu hình theo vai trò từ 0.19.0.** Nếu cần thiết kế DAG, bảo vệ dữ liệu và giám sát, đặt `SKILL_GROUPS='architecture development security operations'` cùng `DEV='data-engineering'`. Cấu hình này có 14 skill. Dùng `DEV='backend'` cho dịch vụ. Với web, chọn `DEV='full-stack'` và thêm `ui-ux`. Thêm `analysis` khi cần hỏi đáp hoặc phản biện QA. Dùng mục 8 nếu cần thay nhóm đã cài. Update giữ nguyên lựa chọn cũ.

| Yêu cầu có thể đưa cho agent | Chủ sở hữu và giới hạn |
|---|---|
| Thiết kế DAG nạp đơn từng giờ và chạy bù 7 ngày. Chỉ lập phương án. | `dev-solution` nêu cursor, quyền ghi, điều kiện dừng và phục hồi. Không kích hoạt lịch. |
| Đối soát pipeline ETL nguồn và mart ở cùng mốc. | `dev-database` so theo khóa, số lần xuất hiện và giá trị. |
| Thiết kế pipeline phát hành API qua staging. | `dev-release` phụ trách CI/CD và phê duyệt. |
| Review diff nạp đơn khi job đã commit nhưng chưa ghi cursor. | `dev-review` kiểm bằng chứng, giữ nguyên lịch và dữ liệu. |
| Chỉ điều tra lô bị trùng sau khi thử lại. | `dev-debugging` nối run, attempt, phân vùng và lần ghi. |
| Thiết kế test phát lại lô và đơn bị xóa. | `dev-testing` nêu kết quả độc lập và điểm tiêm lỗi, chưa chạy job. |
| Job báo thành công nhưng báo cáo vẫn cũ. Cần giám sát gì? | `dev-operations` phân biệt trễ nguồn, nạp, công bố và mất tín hiệu. |

Với thông tin định danh cá nhân, xuất qua vùng tin cậy hoặc đổi quyền, dùng thêm nhóm `security`. Khi thiếu hướng dẫn bảo mật, agent giữ phần liên quan ở chế độ chỉ đọc và nêu kiểm soát chưa xác minh. Cài riêng `database` vẫn dùng được cho SQL và biến đổi dữ liệu. Thiết kế lịch và phục hồi cần `architecture`.

Từ 0.19.1, khi thiết kế nạp dữ liệu, nêu lịch thật, khoảng cần chạy bù (nếu có), cách đánh số lô hoặc liên kết token, phạm vi giữ khi xung đột và quyền phân xử. Nếu đây là lần nhập duy nhất, nêu điều kiện hoàn tất. Phân biệt mart cần trạng thái mới nhất với lịch sử cần đủ chuyển đổi. Số lần ghi bảng chưa chứng minh số tác động nghiệp vụ.

Từ 0.19.2, kiểm tra kiểu và miền giá trị ở cả lúc nạp và phân xử. Dùng hợp đồng dự án để phân biệt dữ liệu thiếu, lỗi chuyển kiểu, số 0 và dấu xóa. Mốc nạp chỉ xác nhận tiến độ. Trước khi công bố, cần biết tập khóa, nguồn, mốc chốt, lô bắt buộc, quyết định đã áp dụng và kết quả đối soát cùng mốc.

Ví dụ yêu cầu review chỉ đọc

```text
Lô giờ 2 đã ghi C/8/v3. Luồng chạy bù báo giá trị khác cho cùng phiên bản.
Lô 1 vừa tới. Chỉ đánh giá khả năng công bố báo cáo, nêu khóa bị giữ,
bằng chứng còn thiếu và điều kiện kiểm lại. Không chạy job hay sửa dữ liệu.
```

**Cách chọn.** Agent mở một nhánh chính theo đầu ra. Khi một yêu cầu có hai đầu ra, chẳng hạn đối soát và cập nhật mô tả, agent tách phạm vi đọc và ghi của từng việc. Khi đã có kế hoạch, test hoặc review, agent dùng lại bằng chứng và chỉ mở phần còn thiếu. Quyết định kiến trúc đã duyệt vẫn có hiệu lực. `dev-testing` giữ một chu trình kiểm thử và `dev-review` chỉ đọc.

| Khi cần | Nhánh | Kết quả mong đợi |
|---|---|---|
| Thiết kế CSDL | design | ERD, quan hệ, chuẩn hóa, kiểu dữ liệu, khóa và ràng buộc kèm ví dụ hợp lệ và vi phạm |
| SQL | sql | Kiểm tra số dòng qua JOIN, CTE, GROUP BY, cửa sổ và phạm vi DML |
| Tối ưu | optimize | Tách ước lượng và số đo thực tế, tìm điểm sai cardinality, so sánh chi phí index và partition |
| Giao dịch | transaction | Hai phiên tranh chấp, mức cô lập, khóa, điều kiện retry, trạng thái sau commit hoặc rollback |
| Migration theo yêu cầu | migration | Tương thích phiên bản, backfill có thể tiếp tục, đối soát và phương án phục hồi |
| ORM | orm | Mapping, fetching, batching, số câu SQL, N+1, phân trang offset và cursor có khóa phân xử |
| Mô hình kho | model | Grain của một dòng, fact và dimension hoặc hub, link, satellite theo kiến trúc đã chọn |
| Hợp đồng dataset | dataset | So từng phiên bản ghi và đọc, đơn vị, grain, null, ngày hiệu lực và bước chuyển đổi |
| Chọn chiến lược dbt | transform + dbt | Xác nhận adapter, chi phí ghi, phân vùng cũ và mới, so với mẫu đầy đủ |
| ETL, ELT, dbt | transform | Luồng nguồn đến đích, watermark, xử lý trùng và dữ liệu đến trễ, chạy lặp và so với kết quả đầy đủ trên mẫu |
| Chất lượng | quality | Đo độ đầy đủ, hợp lệ, nhất quán và duy nhất theo khóa, phạm vi và ngưỡng được duyệt |
| Đối soát | reconcile | Cùng kỳ và snapshot, so hai chiều theo khóa, số lần xuất hiện và giá trị, báo thiếu, dư, trùng, lệch |

Mở thêm `impact` khi cần truy vết phụ thuộc. Chỉ dùng `postgres-review`, `postgres-plan` cho PostgreSQL và `jpa` cho Java Hibernate/JPA đã xác nhận. Không tự suy ra hệ quản trị từ profile.

**Phạm vi migration.** Sửa mô tả schema hay ERD chỉ cho phép chỉnh tài liệu được yêu cầu. Hãy nêu rõ từng hành động muốn thực hiện. Tạo file migration, cập nhật schema gốc hoặc snapshot, chạy migration, backfill và rollback là các quyền riêng. Agent kiểm tra cả hook và cấu hình ORM có thể tự ghi. Chỉ chạy thử khi được yêu cầu trên môi trường cô lập dùng một lần. Không tự chạy trên dữ liệu dùng chung. Đây là chỉ dẫn cho agent. Dự án vẫn cần giới hạn quyền ghi bằng tài khoản và môi trường thực thi.

Ví dụ prompt cho từng tình huống riêng biệt

```text
$dev-database Cập nhật ERD và mô tả trường source_version trong docs/schema.md theo FR2.

$dev-database Đối soát doanh thu giữa events và mart theo shop, ngày UTC và order_id.
Dùng phiên bản sự kiện mới nhất. Kiểm tra cả trường hợp cùng tổng nhưng lệch từng đơn.

$dev-database Phân tích SQL sinh từ API danh sách đơn. So sánh offset và cursor
khi nhiều đơn trùng created_at. Dùng log và plan đính kèm, chưa sửa code.

$dev-database Tạo file migration cho FR2 theo quy ước dự án. Giữ nguyên schema
gốc và snapshot. Chỉ viết file, chưa chạy. Nêu kế hoạch backfill và phục hồi.
```

### Bảo mật backend với dev-security

Để áp dụng trong các bước phát triển, chọn `SKILL_GROUPS` bằng `architecture development security` và `DEV` bằng `be` trong file install. Cấu hình này cài 12 skill. Nếu chỉ cần kiểm tra biện pháp bảo vệ, chọn riêng `security` và để trống `DEV`. Chọn `be` riêng không cài thêm nhóm bảo mật.

- Đã cài `security` hoặc `all` thì dùng update ở mục 9. Với nhóm `security` đứng riêng, chỉ có thể gọi trực tiếp skill đó.
- Nếu dự án thiếu nhóm, làm theo mục 8 với `RECONFIGURE=yes`, giữ lại các nhóm đang dùng và thêm `security`. Không cần biến mới. Bản 0.20.0 bổ sung ví dụ theo tác vụ cho phát hành, vận hành, dữ liệu, giao diện, kiến trúc, điều phối và kiểm thử. Dùng ngưỡng, quyền và ADR đã duyệt của dự án. Các số trong ví dụ chỉ dùng để minh họa.
- Từ 0.14.0, quyền runner, CI/CD, phát hành và rollback thuộc `dev-release`. Chọn thêm nhóm `operations` nếu cần các việc này.

**Cách áp dụng vào công việc chính**

Với backend, agent đọc hoặc dùng lại checklist nền cho đúng phạm vi và phiên bản. Khi cài cùng `security`, các skill dưới đây được bổ sung chỉ dẫn ngay trong bản cài nên không phụ thuộc vào việc gọi `dev-workflow` trước.

| Giai đoạn | Yêu cầu |
|---|---|
| dev-workflow và dev-solution | Nêu ranh giới tin cậy, ai được làm gì, trên dữ liệu nào. Giữ các kiểm soát bắt buộc qua từng bước |
| dev-planning | Đặt điểm kiểm tra và ca từ chối vào task liên quan |
| dev-implementation và dev-debugging | Xác minh quyền trước tác động, giữ kiểm soát khi sửa lỗi. Làm rõ quyền chưa được quyết định trước khi sửa phần phụ thuộc |
| dev-testing | Dùng chu trình kiểm thử hiện có, kiểm tra cả ca hợp lệ, từ chối và dữ liệu sau thao tác |
| dev-review | Xác minh bằng chứng đúng phiên bản. Chưa xác nhận nghiệm thu nếu kiểm soát bắt buộc còn thiếu hoặc thất bại |

Với luồng liên quan đến tiền, quyền truy cập, nhiều tenant, xuất dữ liệu nhạy cảm hoặc phạm vi dự án chỉ định, ghi rõ mã quy tắc, nơi thực thi, ca kiểm chứng, kết quả và người phụ trách điểm còn thiếu. Để các phiên sau dùng lại, lưu quy tắc có nguồn đã phê duyệt trong `.custom-dev/standards.md` theo mục 4. Ví dụ sau chỉ minh họa cho dự án đã có quy định SEC-01.

| ID | Status | Scope | Rule | Evidence | Verification |
|---|---|---|---|---|---|
| SEC-01 | MUST | src/orders/** | Chỉ quản lý có quyền xuất của cửa hàng hiện tại được xuất đơn | docs/access.md §3, bản đã duyệt | Thử hai cửa hàng trùng mã đơn, từ chối sai quyền và kiểm tra log |

**Chọn hướng dẫn chuyên sâu theo thay đổi**

| Thay đổi | Tệp trong references | Cần xác minh |
|---|---|---|
| Xác thực và phân quyền | identity.md | Danh tính đã xác minh và chính sách cho từng hành động |
| Chủ sở hữu và tenant | ownership.md | Đúng đối tượng, tenant và quyền trên từng đường truy cập |
| Đầu vào | validation.md | Kiểu, giới hạn, trường cho phép và ràng buộc nghiệp vụ |
| Phòng SQL injection | sql.md | Bind giá trị, ánh xạ lựa chọn cấu trúc SQL sang danh sách cho phép |
| API | api.md | Hợp đồng, giới hạn, quyền trả về từng trường và xử lý yêu cầu lặp |
| Session và token | session.md | Hiệu lực, làm mới, hết hạn, đăng xuất và thu hồi |
| Secret | secrets.md | Nguồn cấp bí mật, quyền truy cập, thay thế và che dữ liệu |
| Dữ liệu nhạy cảm | data.md | Giới hạn đầu ra, log, cache, sự kiện và dữ liệu xuất |
| Quyền database | db-permissions.md | Tách vai trò runtime và migration, đối chiếu quyền thực tế |
| Kiểm thử bảo mật | testing.md | Ca được phép, bị từ chối, tác động dữ liệu và bằng chứng còn thiếu |
| Dependency | dependencies.md | Nguồn gói, phiên bản đã khóa, phụ thuộc gián tiếp và báo cáo hiện có |

Ví dụ gọi trực tiếp trong chat

```text
$dev-security Kiểm tra thiết kế xuất đơn hàng nhiều tenant theo SEC-01.
Đưa các kiểm soát bắt buộc vào tiêu chí nghiệm thu từng task.
Chỉ dùng dữ liệu giả lập và nêu rõ các phần chưa đủ bằng chứng.
```

Chỉ dẫn này điều phối agent. Quyền thật vẫn do ứng dụng và database thực thi. Skill không tự thay đổi quyền, cài package hoặc tạo quy tắc chặn merge trong CI.

## 5. Gọi skill trong chat

**Tự chọn.** Viết yêu cầu bình thường, ví dụ “Tìm nguyên nhân lỗi đơn bị ghi hai lần khi người dùng bấm Lưu liên tiếp. Chỉ điều tra, chưa sửa.” Agent dự kiến chọn `dev-debugging`.

**Chỉ định tên.** Trong Codex IDE hoặc CLI, gõ `$` và chọn skill. Trong Claude Code, dùng `/tên-skill`. Với Antigravity, Cursor hoặc agent khác, có thể yêu cầu bằng lời “Sử dụng skill dev-review để…”. Kiểm tra danh mục thực tế của ứng dụng nếu không thấy skill.

| Nơi nhập | Ví dụ cùng một yêu cầu |
|---|---|
| Codex | `$dev-review Review diff hiện tại, chỉ báo lỗi có bằng chứng. Không sửa file.` |
| Claude Code | `/dev-review Review diff hiện tại, chỉ báo lỗi có bằng chứng. Không sửa file.` |
| Chat bằng lời | `Sử dụng dev-review để review diff hiện tại. Chỉ báo lỗi có bằng chứng, không sửa file.` |

Các dòng trên là **prompt gửi vào chat**, không chạy trong PowerShell. Gọi đích danh giúp chọn điểm bắt đầu. Khi sửa hành vi, skill chính vẫn có thể dùng thêm `dev-testing`. Nếu chỉ muốn phân tích, hãy ghi rõ “chưa sửa code”.

### Đối chiếu báo cáo QA bằng dev-qa-triage

Chọn `SKILL_GROUPS` bằng `analysis` và để trống `DEV` nếu chỉ cài nhóm này. Nếu muốn cả điều tra nguyên nhân và sửa lỗi, chọn `analysis development` kèm chuyên môn phù hợp. Với dự án đã có `analysis` hoặc `all`, dùng quy trình cập nhật ở mục 9.

```text
$dev-qa-triage Chuẩn hóa ticket QA-14 trong docs/qa/14.md.
Đối chiếu FR-8, UC-5, các scenario và thiết kế API đã duyệt cho bản đang thử.
Kiểm tra bằng chứng trên môi trường thử, dữ liệu trước và sau mỗi thao tác.
Đánh giá severity, priority và giải pháp QA đề xuất.
Soạn phản hồi riêng cho BA và QA. Chưa sửa code hay cập nhật ticket.
```

**Cách đọc kết quả**

| Phần | Thông tin cần có |
|---|---|
| Báo cáo | Mã, triệu chứng, phiên bản ứng dụng và dịch vụ, môi trường, thời điểm, cờ tính năng, vai trò, dữ liệu ban đầu và các bước |
| Đối chiếu | Tách kỳ vọng QA, quy tắc đã duyệt có mã và phiên bản, hiện tượng được báo và kết quả tái hiện. Ghi rõ bằng chứng do ai cung cấp và lệnh nào agent thực sự đã chạy |
| Tái hiện | Số lần xảy ra trên số lần thử, ca đối chứng, phản hồi, trạng thái và tác động dữ liệu trước và sau. Che bí mật và thông tin cá nhân |
| Tác động | Luồng, người dùng và dữ liệu đã xác minh bị ảnh hưởng. Tách rủi ro có thể lan rộng khỏi phạm vi đã biết |
| Severity | Hậu quả nghiệp vụ, khả năng khôi phục và rủi ro mất dữ liệu |
| Priority | Mức khẩn cấp dựa trên phạm vi, lịch phát hành, cách xử lý tạm và quyết định của người phụ trách. Không tự gán P0 từ severity |
| Phản hồi | QA nhận kết quả kiểm chứng và cách thử lại. BA nhận quy tắc cần chốt và hệ quả. Đánh giá riêng đề xuất sửa và phương án thay thế khi cần |

**Ví dụ** — QA mong API trả 200 khi người không phải chủ đơn yêu cầu hoàn tiền. Thiết kế đã duyệt yêu cầu 403 và số dư không đổi. Nếu tái hiện được 403 nhưng số dư tăng từ 100 lên 110, mã phản hồi đúng theo thiết kế còn thay đổi số dư là lỗi. Đề xuất bỏ kiểm tra chủ đơn vi phạm yêu cầu phân quyền. Có thể phản hồi như sau.

> **Gửi QA** — Trên build 52, ca sai chủ trả 403 theo API v3 §E1. Số dư tăng 10 dù yêu cầu bị từ chối, trái FR-8 §1. Đề nghị giữ ca kiểm tra cả mã phản hồi và số dư khi kiểm thử lại.
>
> **Gửi BA** — FR-8 §2 cho phép đến hết ngày 30, UC-5 S1 ghi dưới 30 ngày. Với đơn hợp lệ đúng ngày 30, quy tắc nào áp dụng cho build 52? Quyết định này ảnh hưởng ca ngày 30. Lỗi thay đổi số dư khi bị từ chối đã có căn cứ riêng.

Nếu thiếu bản được duyệt hoặc chưa tái hiện được đúng điều kiện, giữ mở phần đó và nêu bằng chứng cần bổ sung. Một lần chạy thành công trên bản khác không bác bỏ báo cáo cũ. Skill chỉ soạn nháp trong phiên, không gửi tin, cập nhật ticket hoặc tự chuyển sang sửa lỗi.

### Tám prompt có thể dùng ngay

Thay tên chức năng, mã tài liệu và đường dẫn bằng dữ liệu của dự án. Các ví dụ dùng cú pháp Codex và giả định đã cài hai nhóm `analysis development`.

#### 1. Tìm code và quy ước bằng dev-context

```text
$dev-context Tìm luồng tạo sản phẩm từ màn hình đến nơi ghi dữ liệu.
Chỉ ra file, phương thức, kiểm tra phân quyền và test đang có.
Chỉ đọc, không chỉnh sửa.
```

#### 2. Đối chiếu hồ sơ bằng dev-design-analysis

```text
$dev-design-analysis Đọc FR-05, UC-05 và các sơ đồ liên quan trong docs/.
Tổng hợp quyền, validation, luồng chính, ngoại lệ và trạng thái dữ liệu.
Dẫn nguồn từng quy tắc. Nếu tài liệu mâu thuẫn, chỉ rõ tình huống
tạo ra hai kết quả khác nhau. Chưa viết code.
```

#### 3. Lập kế hoạch bằng dev-planning

```text
$dev-planning Dựa trên UC-05 đã chốt, lập kế hoạch thêm sản phẩm.
Mỗi task cần nêu file và hàm dự kiến, phụ thuộc, điều kiện nghiệm thu,
cách kiểm tra và kết quả mong đợi. Chỉ trả kế hoạch trong chat.
```

#### 4. Triển khai bằng dev-implementation

```text
$dev-implementation Thực hiện task 2 trong docs/plan.md.
Giữ nguyên API và quy ước hiện có. Tận dụng code đã có, bổ sung
kiểm thử cho hành vi thay đổi, báo file đã sửa và lệnh đã chạy.
Không làm task khác, không commit hoặc push.
```

Ví dụ với nghiệp vụ có khả năng bị xử lý hai lần

```text
$dev-implementation Chỉ triển khai UC-07 bước giữ hàng theo docs/orders.md.
Bám theo ADR-07 và hợp đồng API hiện tại. Kiểm tra hai đơn cùng mua
sản phẩm cuối, gửi lại cùng yêu cầu khi mất phản hồi và lỗi giữa hai lần ghi.
Báo phương thức, test tương ứng và số lượng tồn cuối mỗi ca.
```

Chọn nhóm `development` kèm chuyên môn `DEV` phù hợp, ví dụ `be` cho backend. Chọn thêm `architecture` nếu cần dùng `dev-solution` hoặc `dev-code-standards` để chốt thiết kế hay học chuẩn dự án. Khi đã có hồ sơ chuẩn, agent tra các quy tắc áp dụng cho phần code đang sửa.

Agent chọn một luồng chính theo yêu cầu refactor, task trong plan hoặc thay đổi nhỏ. Các tài liệu bổ trợ nằm sẵn trong gói. Agent đối chiếu code, cấu hình và phiên bản dependency để mở phần cần thiết. Hướng dẫn riêng hiện có cho Python, ASP.NET Minimal API, EF Core, Java Spring Boot và Hibernate/JPA. Ví dụ dùng EF Core với controller thì chỉ tra EF Core khi cần chi tiết ORM. Không cần khai báo framework hay tải thêm upstream khi chạy.

Kết quả cần có đường dẫn từ quy tắc đến file, class hoặc hàm, nhánh xử lý và test. Khi thiếu quyết định ảnh hưởng kết quả, chẳng hạn cho phép ghi một phần hay phải rollback cả lô, agent nêu điểm vướng và tiếp tục phần độc lập. Nếu chỉ chạy mô phỏng, báo rõ phần còn phải kiểm tra trên hệ quản trị dữ liệu đích.

#### 5. Kiểm thử bằng dev-testing

Chọn nhóm `development` và chuyên môn `DEV` như mục cài đặt. Không cần khai báo framework kiểm thử. Chọn phạm vi bằng cách nói rõ kết quả muốn nhận.

| Bạn cần | Cách giao việc | Agent dừng ở đâu |
|---|---|---|
| Thiết kế test | Chỉ lập bảng test từ FR và use case | Đưa ca và điểm chưa rõ, không ghi file hay chạy test |
| Đánh giá độ phủ | Audit test của module và chỉ ra assertion yếu | Trả bằng chứng và ca còn thiếu, không sửa code |
| Bổ sung test | Chỉ viết và chạy test | Báo cả ca thất bại, giữ nguyên code nghiệp vụ |
| Chạy test có sẵn | Chỉ chạy bộ test chỉ định | Báo lệnh, kết quả và ca bỏ qua, không tự sửa lỗi |
| Sửa hành vi | Cho phép sửa theo yêu cầu đã duyệt bằng TDD | Dùng một chu trình cho mỗi hành vi, giữ ca hồi quy |

Ví dụ thiết kế từ yêu cầu

```text
$dev-testing Chỉ thiết kế test cho FR-8 và UC-5.
Chỉ chủ đơn được hoàn tiền, đơn phải ở trạng thái paid và tuổi đơn
là số ngày nguyên từ 0 đến hết 30. Sai chủ được xét trước trạng thái,
sau đó mới xét tuổi đơn. Không hoàn hai lần.
Lập bảng mã ca, nguồn, dữ liệu, hành động, kết quả và tác động dữ liệu.
```

Agent phân lớp tuổi đơn và kiểm tra các mốc −1, 0, 1, 29, 30, 31 với các điều kiện khác hợp lệ. Bảng quyết định cần có trường hợp vừa sai chủ vừa quá hạn để kiểm tra thứ tự từ chối. Với chuỗi hoàn thành công rồi gửi lại, đối chiếu trạng thái và số khoản hoàn. Nếu hai tài liệu bất đồng về ngày 30, đánh dấu riêng ca đó và tiếp tục phần đã rõ.

Ví dụ viết test mà giữ nguyên code nghiệp vụ

```text
$dev-testing Chỉ bổ sung và chạy test tạo sản phẩm theo UC-05.
Kiểm tra mã trùng, dữ liệu biên, quyền tạo và dữ liệu sau khi từ chối.
Không sửa code nghiệp vụ. Báo riêng test thất bại và test chưa chạy.
```

Ví dụ đánh giá chất lượng test

```text
$dev-testing Audit các test của module thanh toán, chỉ đọc.
Tìm test chỉ xác nhận mock được gọi, thiếu kiểm tra số dư hoặc rollback.
Nêu file, rủi ro, bằng chứng và ca nhỏ nhất có thể bắt được lỗi.
```

Khi cho phép sửa hành vi, `cycle.md` là nguồn duy nhất điều phối Red → Green → Refactor. Nếu đã có ca tái hiện từ bước debug, agent dùng lại ca và kết quả còn hiệu lực. Các hướng dẫn bổ trợ giúp chọn đầu vào, mức kiểm thử và assertion. Không khởi động lại TDD theo từng nguồn hay từng tầng.

- Unit test quan sát hành vi qua giao diện công khai. Integration test kiểm tra kết nối thật giữa API, database và dependency trong môi trường cô lập. Contract test đối chiếu cả consumer và provider, kể cả phiên bản còn hỗ trợ.
- Kiểm thử chuyển trạng thái xét chuỗi sự kiện nghiệp vụ. Kiểm thử transaction xác nhận commit, rollback và tính nguyên tử qua kết nối độc lập. Một mock báo đã gọi rollback chưa chứng minh dữ liệu được khôi phục.
- Với dữ liệu, đối chiếu từng khóa, số bản ghi, giá trị sau biến đổi và kết quả chạy lại. Với hồi quy, giữ ca tái hiện trong bộ test thường dùng.
- Chỉ tra hướng dẫn Python, Spring Boot hoặc Java Testcontainers sau khi xác minh công nghệ và phiên bản của dự án. Khi thiếu môi trường, agent phải ghi rõ phần mô phỏng hoặc chưa kiểm tra.

#### 6. Sửa lỗi bằng dev-debugging

```text
$dev-debugging Khi gửi lại cùng yêu cầu tạo đơn, hệ thống tạo hai đơn.
Tái hiện lỗi trên dữ liệu thử, xác định nguyên nhân, viết test hồi quy,
sửa tối thiểu rồi chạy lại ca lỗi và các test liên quan.
```

Ví dụ chỉ điều tra hiệu năng

```text
$dev-debugging Danh sách đơn chậm sau khi nâng phiên bản.
Chỉ điều tra trên dữ liệu thử, không sửa file.
So sánh một đơn với 50 đơn, đếm truy vấn trên mỗi request,
đối chiếu execution plan nếu có và báo điều gì còn chưa chứng minh.
```

Chọn nhóm `development` và `DEV` phù hợp như khi cài đặt. Agent chọn một luồng chính cho lỗi chập chờn, lỗi build hoặc điều tra nguyên nhân. Mở thêm hướng dẫn khi cần bằng chứng cụ thể.

| Khi gặp | Hướng dẫn bổ trợ | Bằng chứng cần tìm |
|---|---|---|
| API trả sai kết quả | `debug-api.md` | Điểm khác biệt giữa request, hợp đồng, response và cách client đọc dữ liệu |
| Dữ liệu thiếu, thừa hoặc sai | `debug-database.md` | SQL, kiểu tham số, khóa và ràng buộc, trạng thái trước và sau commit hoặc rollback |
| Deadlock hoặc race condition | `debug-concurrency.md` | Thứ tự đọc ghi, chủ khóa, chuỗi chờ và kết quả so với chạy tuần tự |
| Chậm hoặc N+1 | `debug-performance.md` | Số câu lệnh, kế hoạch thực thi và thời gian trên cùng tải thử |
| Lỗi giữa module hoặc hệ thống | `debug-integration.md` | Lần chuyển giao đầu tiên làm thay đổi dữ liệu, mất phản hồi hoặc giao lặp |
| Lỗi sau thay đổi | `debug-regression.md` | Cùng đầu vào trên bản tốt và bản lỗi, đối chiếu code, cấu hình, schema và dữ liệu |

`feedback.md` hướng dẫn rút ngắn thời gian tái hiện lỗi. Khi chỉ yêu cầu điều tra, agent giữ nguyên file. Nếu được phép đo bằng mã tạm, agent đánh dấu riêng từng điểm đo, tránh dữ liệu nhạy cảm, dọn phần đã thêm kể cả khi chưa sửa được lỗi và kiểm tra lại khi không còn mã đo. Giữ nguyên log của dự án và test hồi quy. Khi được phép sửa, dùng lại ca lỗi với `dev-testing` đúng một lần.

Các gói có `dev-debugging` đều chứa hướng dẫn Java. Agent xác minh module, phiên bản JDK và dependency đang dùng trước khi đọc `java-debugging.md` cho luồng thực thi, `java-diagnostics.md` cho CPU, bộ nhớ, GC hoặc luồng bị chặn và `java-hibernate-jpa.md` cho ORM tương ứng. Không cần thêm biến cấu hình Java. Chọn `DEV=be` không tự động kích hoạt các hướng dẫn này.

#### 7. Nghiệm thu bằng dev-review

```text
$dev-review Chỉ review các thay đổi chưa commit của chức năng tạo sản phẩm.
Đối chiếu UC-05, thiết kế và test. Xếp lỗi theo mức ảnh hưởng, dẫn file
và dòng. Tách tiêu chí đạt, không đạt và chưa xác minh. Không sửa file.
```

Chọn nhóm `development` và `DEV` phù hợp. Không cần đặt biến riêng cho reviewer. Có thể chọn một hoặc nhiều phương diện trong prompt. Nếu chỉ yêu cầu review chung, agent chọn theo phần thay đổi và rủi ro.

| Phương diện | Khi nào dùng | Trọng tâm |
|---|---|---|
| Business | Đổi quy tắc nghiệp vụ, điều kiện hoặc trạng thái | Truy vết FR, use case, ngoại lệ và kết quả. Tìm phần sai, thiếu hoặc vượt phạm vi |
| Architecture | Đổi module, layer, interface hoặc quyền sở hữu dữ liệu | Kiểm tra quyết định kiến trúc đã duyệt, chiều phụ thuộc và tương thích với bên gọi |
| Code | Đổi logic, refactor | Tính đúng đắn, xử lý lỗi, tên, độ phức tạp và chi phí bảo trì |
| Database | Đổi schema, SQL, ORM hoặc transaction | Tính chính xác dữ liệu, ràng buộc, index, ghi đồng thời, rollback và migration |
| Test | Thay đổi hành vi hoặc bộ kiểm thử | Kiểm tra assertion, nhánh thiếu, mock và khả năng bắt hồi quy |
| Security | Đổi phân quyền hoặc xử lý dữ liệu nhạy cảm | Quyền trên tài nguyên, cách ly tenant và bảo vệ dữ liệu trong phản hồi, log, cache |
| Performance | Đổi đường xử lý tốn tài nguyên hoặc tuyên bố tăng tốc | Kiểm tra số truy vấn, kế hoạch, tải và số đo trước sau trên điều kiện tương đương |

**Đọc kết quả.** Đặc tả trả lời tính năng có làm đúng việc đã duyệt hay không. Tiêu chuẩn trả lời cách triển khai có tuân thủ quy định dự án hay không. Agent tách hai kết luận này, nêu mã quy tắc, file và dòng, điều kiện gây lỗi, hậu quả và cách kiểm tra lại. Quy ước suy ra từ code chỉ là gợi ý. Khi thiếu tài liệu hoặc bằng chứng đúng phiên bản, ghi rõ phần chưa xác minh. Không suy ra hiệu năng tốt hơn chỉ vì giảm số câu SQL.

Ví dụ review giới hạn phạm vi

```text
$dev-review Chỉ review Database và Test cho diff từ main đến bản hiện tại.
Đối chiếu giao dịch giữ hàng, khóa duy nhất, rollback và ca gửi lại.
Chỉ đọc, không mở thêm agent.
```

**Review độc lập.** Thay đổi nhỏ thường do một agent đọc trực tiếp. Với thay đổi như ghi tiền, phân quyền, migration khó đảo ngược hoặc phá vỡ hợp đồng công khai, ưu tiên một reviewer mới nếu ứng dụng hỗ trợ và có quyền. Người review nhận đúng phiên bản, diff, tài liệu được duyệt, quy định và bằng chứng gốc. Giữ riêng lịch sử trao đổi và kết luận trước đó để tránh định hướng reviewer. Không chỉnh sửa song song trên cùng phiên bản đang review.

```text
$dev-review Review thay đổi hoàn tiền từ release-2 đến HEAD.
Cho phép dùng một reviewer độc lập với ngữ cảnh mới, chỉ đọc.
Đối chiếu FR-8 và ADR-4. Kiểm tra bằng chứng nghiệm thu.
Nếu không thể mở phiên riêng, trả nội dung bàn giao cho reviewer.
```

Nếu thiếu khả năng mở phiên độc lập, agent vẫn review tại chỗ và ghi rõ phần còn chờ. Khi quy trình dự án yêu cầu xác nhận độc lập, lượt tự kiểm tra không đủ để nghiệm thu. Khi chỉ yêu cầu xác minh hoàn thành, agent đối chiếu từng tiêu chí với lệnh kiểm tra, kết quả và phiên bản tương ứng. Review không tự sửa file, chạy migration, đăng nhận xét hoặc merge.

#### 8. Phối hợp nhiều giai đoạn bằng dev-workflow

```text
$dev-workflow Triển khai UC-05 từ tài liệu trong docs/ đến nghiệm thu.
Tái sử dụng phân tích và kế hoạch còn hiệu lực. Chỉ chọn các bước còn thiếu.
Nếu có mâu thuẫn nghiệp vụ, hỏi đúng điểm cần chốt và tiếp tục phần độc lập.
Báo kết quả test và tiêu chí chưa xác minh. Không commit, push hoặc deploy.
```

**Cách dùng hằng ngày.** Với việc nhỏ, giao trực tiếp mục tiêu. Muốn duyệt trước khi code, dùng lần lượt phân tích → lập kế hoạch → triển khai → review. Nếu đã có kế hoạch thì bắt đầu từ task cần làm. Chỉ nạp những hướng dẫn cần cho yêu cầu hiện tại.

## 6. Bộ skill lấy hướng dẫn ở đâu?

Bản cài chạy độc lập với sáu repo nguồn. `SKILL.md` chọn một nhánh chính cho mỗi giai đoạn. Agent xét các dòng **If** từ trên xuống, dùng **Default** khi không có điều kiện phù hợp. **Aid** chỉ bổ sung chi tiết còn thiếu. Khi có mâu thuẫn, giữ giới hạn công việc, bỏ chỉ dẫn bổ trợ trái với nhánh chính. Nếu chưa thể giải quyết thì báo rõ điểm vướng.

|Prompt thử|File chính trong dev-testing|Nguồn|
|---|---|---|
|Dùng dev-testing chỉ chạy test hiện có, báo lỗi và không sửa file.|SKILL.md (đọc trực tiếp)|Superpowers, verification-before-completion|
|Dùng dev-testing audit độ phủ kiểm thử của API, chỉ đọc.|references/audit.md|Awesome Copilot, test-gap-audit|
|Dùng dev-testing thiết kế test phân quyền, chưa viết code.|references/strategy.md|Agent Skills, test-driven-development|
|Dùng dev-testing làm TDD cho quy tắc tính phí đã chốt.|references/cycle.md|Superpowers, test-driven-development|

Nếu chưa biết lệnh chạy thì mở thêm `runner.md`. Để kiểm tra, yêu cầu agent liệt kê file đã đọc và đối chiếu với nhật ký công cụ. Ví dụ dưới đây tra nguồn đã đóng gói cho Codex bằng PowerShell. Thay `.agents` theo đích cài nếu cần.

```powershell
$Project = '../sales-management'
$Receipt = Get-Content -Raw -LiteralPath (Join-Path $Project '.agents/skills/.custom-dev.json') | ConvertFrom-Json
$Receipt.bindings.'development/dev-testing/references/cycle.md' | Format-List
```

Với đoạn trích, `source`, `commit` và `lines` ghi file và khoảng dòng gốc. Với hướng dẫn biên soạn lại, `derived_from` ghi file gốc và commit. Hai nhánh ngắn có `inline` nằm trong `SKILL.md`. Để xem nguyên văn, dùng repo phát triển đã đồng bộ và tra đúng commit trong `upstream/`. Bản cài không tải nguồn. Xem [bảng điều phối](routing/registry.json) và [giới hạn](authoring/decisions/004-distribution.md).

Muốn xem nguồn tại repo phát triển, chạy `python tools/bindings.py`. Người cài không cần chạy `--write` hoặc sửa liên kết. Cơ chế tự chọn tùy thuộc model và ứng dụng. Kiểm tra các file agent thực sự đã đọc nếu muốn đánh giá độ chính xác và chi phí.

## 7. Xử lý lỗi thường gặp

| Hiện tượng | Cách xử lý |
|---|---|
| Không thấy file chạy | Kiểm tra đang đứng ở `workspace/skill`, đúng phiên bản có bốn file chạy. Nếu bản clone cũ chưa có file update, dùng hướng dẫn ở mục 9. |
| PowerShell chặn script | Kiểm tra chính sách chạy script của máy. Dùng PowerShell được phép chạy script theo quy định của đơn vị. |
| `Use an existing sibling` hoặc `Choose an existing project directory` | Kiểm tra thư mục dự án cùng cấp. Đặt đường dẫn có khoảng trắng trong dấu nháy. |
| `Supply --dev` | Chỉ điền `DEV` khi có nhóm `development` hoặc `all`. |
| `Use a clean skill checkout` hoặc Git từ chối pull | Kiểm tra `git status` tại repo skill, nhánh main và remote origin. Giữ nguyên công việc đang làm. Có thể dùng một clone sạch ở cùng cấp. |
| Lỗi submodule hoặc binding | Kiểm tra mạng, quyền đọc, `git submodule status` và `python tools/validate.py --upstream` (Linux dùng `python3`). Tránh tự kéo nhánh mới nhất trong từng nguồn. |
| `Different build exists` | Cùng phiên bản nhưng ZIP đã khác. Đối chiếu với người quản lý bản phát hành trước khi tiếp tục. |
| `No matching installation` | Kiểm tra tên dự án, agent và biên nhận. Cài mới bằng file install cho đích chưa có. |
| `Existing file or private skill`, `Extra file`, `drift` hoặc lỗi dấu mốc | Sao lưu và đối chiếu chỉnh sửa riêng với bản gốc. Hợp nhất thủ công các thay đổi cần giữ trước khi chạy lại. Chỉ dùng `RECONFIGURE` để đổi một cấu hình đã cài nguyên vẹn. |
| `Possible overlapping skills` | Đọc tên và đường dẫn cảnh báo. Với Codex hoặc Antigravity, kiểm tra danh mục đang bật và bản trùng trong .agents/skills. Với Claude Code kiểm tra cả plugin và .claude/skills. Với Cursor chỉ giữ một đích discovery giữa .cursor/skills và .agents/skills. Dùng cấu hình agent để tắt plugin trùng trong workspace hoặc cách ly thư mục skill cá nhân trước khi thử lại. Bộ cài không tự tắt hoặc gỡ skill khác. |
| Cài thành công nhưng agent không tìm thấy | Mở phiên mới ở gốc dự án và yêu cầu đọc bản đồ ở mục 3 hoặc chỉ rõ đường dẫn tới `SKILL.md`. Kiểm tra đích cài, khối định tuyến và hỗ trợ thư mục lồng nhau của agent. |
| Gọi tên được nhưng agent tự chọn sai | Nêu rõ kết quả cần nhận, phạm vi sửa và điều kiện dừng. Xem lại quy tắc dự án và cân nhắc `ROUTING`. |
| Chọn đúng skill nhưng chạy sai lệnh | Cập nhật thư mục thực thi và lệnh đã kiểm chứng ở mục 4. Kiểm tra dependency của chính dự án. |

## 8. Đổi nhóm, chuyên môn hoặc gỡ cài đặt

**Đổi cấu hình** bằng cách đặt `RECONFIGURE` thành `yes` trong file install. Điền toàn bộ nhóm muốn giữ. Ví dụ chuyển Codex sang Frontend với `AGENTS` bằng `codex`, `SKILL_GROUPS` bằng `development ui-ux` và `DEV` bằng `fe`. Xem trước các dòng `REMOVE` bằng chế độ `preview`. Đặt `MODE` thành `apply` rồi chạy lại file ở mục 3 để ghi. Khi cài mới cho dự án khác, nhớ xóa giá trị `RECONFIGURE`.

Khối định tuyến đang quản lý tự cập nhật theo danh sách skill mới. Để thêm đích mới, dùng file install cho riêng đích đó. Bỏ tên một agent khỏi cấu hình giữ nguyên các đích khác.

**Gỡ cài đặt** dùng trình cài cấp thấp. Chạy ở repo skill, thay `codex` theo đích cài. Linux thay `python` bằng `python3`.

```sh
python tools/install.py --project ../sales-management --agent codex --uninstall
python tools/install.py --project ../sales-management --agent codex --uninstall --apply
```

Chỉ gỡ dựa trên biên nhận tin cậy. Gỡ một đích dùng chung ảnh hưởng mọi agent cùng đọc thư mục đó. Có thể truyền thêm ZIP cũ ngay sau `tools/install.py` để đối chiếu. Không chạy đồng thời các tiến trình sửa dự án. Nếu bị ngắt giữa chừng, kiểm tra các file `.custom-dev-*.bak` và bản sao lưu.

## 9. Cập nhật dự án đã cài

Từ 0.18.0 hoặc 0.19.x lên 0.20.0, dùng file update hiện có khi repo đã nhận bản mới. Bản đồ, checklist theo vai trò và khối định tuyến đã bật sẽ được cập nhật cùng gói. Không cần biến mới. Bản 0.20.0 bổ sung ví dụ theo tác vụ cho phát hành, vận hành, dữ liệu, giao diện, kiến trúc, điều phối và kiểm thử. Dùng ngưỡng, quyền và ADR đã duyệt của dự án. Các số trong ví dụ chỉ dùng để minh họa.

**Nâng cấp từ 0.17.0 trở về trước** bằng file update như dưới đây khi repo đã có bản mới. Giữ nguyên các thư mục cũ và biên nhận. Trong `preview`, các dòng `REMOVE` ở đường dẫn cũ đi kèm `CREATE` dưới nhóm cho các skill được giữ lại. Khi `apply`, bộ cài chuyển các file đã quản lý, cập nhật bản đồ và khối định tuyến nếu đã bật. Nếu gặp skill riêng trùng đường dẫn hoặc file đã sửa, bộ cài dừng trước khi ghi. Cập nhật các đường dẫn tự viết trong prompt hoặc tài liệu dự án theo `skills/index.md` mới.

Chỉ điền ba biến trong file update của hệ điều hành đang dùng. Chọn đúng dự án và các agent đã cài. Công cụ đọc lại nhóm, chuyên môn, MEMORY, CONTEXT và danh sách skill đã loại từ biên nhận của từng đích. Nếu đã chọn `all`, bản cập nhật sẽ theo toàn bộ danh mục mới.

**Windows** — điền vào [update.ps1](update.ps1).

```powershell
$PROJECT = '../sales-management'
$AGENTS = 'codex claude'
$MODE = 'apply'
```

Chạy từ thư mục `skill`.

```powershell
.\update.ps1
```

**Linux** — điền vào [update.sh](update.sh).

```bash
PROJECT='../sales-management'
AGENTS='codex claude'
MODE='apply'
```

Chạy từ thư mục `skill`.

```bash
bash update.sh
```

Các lần sau, nếu vẫn cùng dự án và agent, chỉ cần chạy lại file update đã lưu. Mở phiên chat mới sau khi cập nhật.

1. Công cụ kiểm tra biên nhận và thay đổi riêng tại các đích.
2. Trong repo skill trên nhánh `main`, công cụ pull `origin/main` theo chế độ fast-forward rồi nạp lại code vừa kéo. Chỉ dùng nguồn tin cậy. Repo phần mềm của bạn không bị pull.
3. Công cụ đồng bộ sáu submodule theo commit đã duyệt, kiểm tra nguồn, đóng gói và so sánh. Với `MODE` bằng `apply`, công cụ ghi và xác minh từng đích, kể cả khi repo skill đã ở commit mới nhất.

**Lưu ý về Git.** Update cho phép sửa riêng giá trị các biến trong bốn file chạy khi chưa đưa vào staging. Các thay đổi khác sẽ chặn pull. Nếu commit mới cũng sửa chính file bạn đã điền, Git có thể dừng để giữ cấu hình. Khi đó sao lưu các giá trị, dùng một bản clone mới cùng cấp và điền lại file update theo mẫu mới. Đây cũng là cách lấy file chạy nếu bản clone cũ chưa hỗ trợ cấu hình trực tiếp.

## Tài liệu ứng dụng

Cú pháp gọi và cách ứng dụng tìm skill có thể thay đổi theo phiên bản. Xem [Codex](https://learn.chatgpt.com/docs/build-skills), [Google Antigravity](https://antigravity.google/docs/skills/), [Claude Code](https://code.claude.com/docs/en/skills) và [Cursor](https://cursor.com/docs/context/skills). Trang Cursor có thể chuyển hướng sang tài liệu Agents Window. Cần xác minh trên bản cài thực tế.

## 10. Context, checkpoint và bài học giữa các phiên

### Chọn cấu hình

Điền trực tiếp trong install.ps1 hoặc install.sh, chạy như mục 3. Bản mẫu dưới đây dành cho PowerShell. Trong Bash bỏ dấu `$` ở đầu tên biến và bỏ khoảng trắng hai bên dấu bằng. Đổi `PROJECT` sang thư mục cùng cấp có thật. Xem danh sách thay đổi bằng preview trước khi đổi sang apply và chạy lại.

```powershell
$PROJECT = '../orders'
$AGENTS = 'codex claude'
$SKILL_GROUPS = 'architecture development security documentation'
$DEV = 'be'
$ROUTING = 'yes'
$MEMORY = 'standard'
$CONTEXT = 'balanced'
$RECONFIGURE = ''
$MODE = 'preview'
```

Mỗi dòng sau là một cấu hình đầy đủ với cùng `ROUTING='yes'`, `RECONFIGURE=''`, `MODE='preview'` như ví dụ trên.

| Mục đích | PROJECT | AGENTS | SKILL_GROUPS | DEV | MEMORY | CONTEXT |
|---|---|---|---|---|---|---|
| Backend Spring Boot | ../orders | codex claude | architecture development security documentation | be | standard | balanced |
| Data Engineering | ../warehouse | codex | development documentation | data-engineering | standard | balanced |
| Database riêng | ../db | codex | database | trống | standard | lean |
| Tối thiểu | ../small | codex | development | core | off | lean |
| Cân bằng | ../app | codex | architecture development | full-stack | standard | balanced |
| Giao dịch quan trọng | ../payments | codex claude | analysis architecture development security documentation | be | extended | thorough |

- `off` giữ cơ chế cũ và hồ sơ chuẩn. Không tạo hay dùng bộ nhớ mới qua skill. `standard` bật hồ sơ, module, checkpoint, resume và bài học. `extended` thêm hướng dẫn kiểm dấu vân tay, dung lượng, bản trùng và chỉ mục khi bảo trì. Không có tiến trình nền. Khi bật, bộ cài bổ sung dev-context nếu thiếu, nên database riêng có hai skill. Chọn documentation nếu cần dev-handover.
- `lean` bắt đầu với diff và test hẹp. `balanced` mở rộng theo bằng chứng thiếu. `thorough` truy vết phụ thuộc, lỗi và phục hồi. Cả ba giữ mọi kiểm tra bắt buộc. Với việc rất nhỏ dùng đường dẫn đã biết. Việc thường dùng một skill. Việc phức tạp chia mốc. Rủi ro tiền, dữ liệu, phân quyền hoặc đồng thời đòi hỏi kiểm tra bất biến, ca âm, phục hồi và review độc lập khi cần và được phép.
- Cài mới để trống tương đương off và balanced. Khi reconfigure, biến trống giữ mode cũ của từng đích. Muốn bật hoặc tắt, đặt `RECONFIGURE='yes'`, điền đủ nhóm cần giữ và mode mong muốn. Update đọc từ biên nhận của từng đích, không cần đổi file update. Bản cũ chưa có mode dùng off và balanced. Không sửa tay biên nhận.
- Nếu bản cũ có thay đổi cá nhân trong install.ps1 hoặc install.sh, lưu riêng các giá trị rồi đưa file về mẫu gốc trước khi pull có thay đổi cùng file. Không bỏ các chỉnh sửa khác. Sau update, điền lại theo mẫu mới. Lệnh cập nhật vẫn như mục 9. Không dùng launcher update trên cây đang phát triển.

### Từ project mới đến chuyển phiên

Dữ liệu trong `.custom-dev/` thuộc dự án, ngoài ZIP và biên nhận. Không có memory vẫn dùng source và quy tắc hiện hành. Khởi tạo từng phần khi được phép, không quét toàn bộ repo. Ví dụ sau dùng từng prompt riêng.

```text
$dev-context Khởi tạo project.md và verification.md từ pom.xml, ADR-3 và CI.
Ghi rõ phiên bản Spring Boot, Maven, JPA, PostgreSQL, module và lệnh test đã xác minh.
Giữ kiến trúc module với các layer nội bộ đã duyệt. Chưa chạy lệnh có tác dụng ghi.

$dev-context Chỉ lập modules/orders.md. Ghi API công khai, chiều phụ thuộc,
bất biến thanh toán, bảng, test và nguồn FR-2, UC-8. Không phân tích module khác.

$dev-context Lưu checkpoint BE-001 sau mốc kiểm tra tổng tiền.
Ghi thay đổi chưa commit, ca đã chạy và việc còn thiếu. Không ghi Git.

Resume BE-001. Kiểm tra worktree, thay đổi từ checkpoint và các test còn hiệu lực.
Chỉ tiếp tục bước chưa hoàn thành, giữ nguyên file đang sửa của tôi.

$dev-handover Soạn bàn giao BE-001 cho Claude, dẫn đúng checkpoint và bước tiếp theo.

$dev-debugging Sau khi xác minh lỗi join fan-out đã sửa và có regression test,
lưu bài học BUG-DB-01 nếu không trùng nguyên nhân. Chỉ dùng dữ liệu tổng hợp.

$dev-database Kiểm tra grain, tenant và tổng tiền của orders.sql.
Chỉ tra bài học liên quan tới orders và sql. Không tạo migration.

$dev-testing Kiểm tra Python/dbt bằng fixture cục bộ với batch lặp và dữ liệu đến trễ.
Đối chiếu incremental và full trên mẫu. Không chạy full refresh thật.

$dev-context Rà lại các nguồn đã đổi của module orders. Trả về diff đề xuất,
chỉ lưu sau khi đối chiếu ADR hiện hành. Không đổi standards.md.
```

Mở phiên mới hoặc chuyển Codex sang Claude trong **cùng thư mục dự án**, kiểm tra cả hai đích đã bật memory rồi gửi `Resume BE-001`. Mỗi task có ID khác nhau. Worktree khác cần chuyển bản ghi đã lọc và xác nhận baseline, không giả định file có mặt. Không cần lưu lịch sử chat. Khi chỉ review, tra cứu hoặc lập kế hoạch, nhận bản nháp và không lưu. Không có hook tự lưu khi đóng cửa sổ.

| Tầng | Mở khi cần | Mục tiêu mềm |
|---|---|---|
| L0 | Khối điều phối tùy chọn trong AGENTS.md hoặc CLAUDE.md | 200–400 token |
| L1 | project.md, verification.md và phần chuẩn áp dụng ở standards.md | 300–600 |
| L2 | modules/ID.md cho module chịu tác động | 300–800 mỗi module |
| L3 | tasks/BE-001.md khi tiếp tục công việc | 300–600 |
| L4 | lessons/ID.md theo nhãn công nghệ, đường dẫn, module hoặc lỗi | 100–500 mỗi nhóm |

Tìm symbol, tiêu đề hoặc diff trước. Chỉ mở thêm khi thiếu bằng chứng. ADR hoặc yêu cầu còn hiệu lực thắng kết luận cũ. Đổi HEAD không tự vô hiệu toàn bộ kho. Kiểm tra cả file thêm, đổi tên, xóa, staged, unstaged và untracked. Không dùng kết quả test cũ nếu đầu vào, môi trường, quy trình hoặc tiêu chí bắt buộc thay đổi.

### Dùng CLI tùy chọn

Dùng Python 3.12+ với thư viện chuẩn. Từ thư mục gốc dự án đích, nếu repo tên skill nằm cạnh dự án thì chạy các lệnh dưới đây. Có thể dùng bản sao riêng tin cậy của [memory.py](tools/memory.py) mà không giữ repo nguồn. Đổi `python` thành `python3` trên máy tương ứng. Nếu chạy từ repo skill, dùng `python tools/memory.py status --project "../orders"`. CLI không tự đọc quyền từ agent. Lệnh ghi phải được người quản lý cho phép kể cả khi skill đang off.

```sh
python ../skill/tools/memory.py init --apply
python ../skill/tools/memory.py status
python ../skill/tools/memory.py resume --task BE-001
python ../skill/tools/memory.py check --changed
python ../skill/tools/memory.py find --kind module --tag orders
python ../skill/tools/memory.py lessons --scope sql --tag orders --limit 3
python ../skill/tools/memory.py validate
python ../skill/tools/memory.py index
```

`init` chỉ tạo thư mục trống. Ví dụ nhập checkpoint từ JSON UTF-8 đã kiểm duyệt, lưu ngoài repo ở `../checkpoint.json`. Thay đường dẫn nguồn bằng file có thật trong dự án. Khi cần ghi đè, lấy `revision` của bản vừa đọc bằng `status --kind task --id BE-001`. Thêm `--expect SHA256_CU` vào cả hai lần chạy. Xem trước, kiểm tra payload và nguồn, giữ nguyên payload rồi mới apply.

```json
{
  "status": "ACTIVE",
  "tags": ["orders", "sql"],
  "fields": {
    "goal": "Kiểm tra tổng đơn",
    "scope": "orders",
    "done": "Đã đối chiếu FR-2",
    "checks": "Chưa chạy integration test",
    "next": "Thử đơn trống và đơn có hai thanh toán"
  },
  "sources": ["orders.sql", "approved.md"]
}
```

```powershell
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
Get-Content -LiteralPath ../checkpoint.json -Raw -Encoding UTF8 | python ../skill/tools/memory.py save --kind task --id BE-001
Get-Content -LiteralPath ../checkpoint.json -Raw -Encoding UTF8 | python ../skill/tools/memory.py save --kind task --id BE-001 --apply
```

```sh
python3 ../skill/tools/memory.py save --kind task --id BE-001 < ../checkpoint.json
python3 ../skill/tools/memory.py save --kind task --id BE-001 --apply < ../checkpoint.json
```

Cùng định dạng dùng cho các loại dưới đây. Mỗi trường là chuỗi ngắn một dòng, tên trường theo [khai báo FIELDS](tools/memory.py). Trường `sources` là danh sách file tương đối dùng dấu /, tối đa 32, không đặt đường dẫn cá nhân hay dữ liệu riêng. ID và nhãn dùng chữ ASCII, chữ số, gạch dưới và gạch nối. Nội dung hỗ trợ tiếng Việt.

| --kind | ID và trạng thái | Trường |
|---|---|---|
| project | Không cần ID | stack, architecture, modules, docs, reference, limits |
| verification | Không cần ID | commands, cwd, environment, mandatory, effects |
| module | --id orders | responsibility, entry, interfaces, dependencies, invariants, objects, tests, docs |
| task | --id BE-001, ACTIVE, BLOCKED, DONE | goal, scope, next bắt buộc. Có thể thêm approved, constraints, decisions, done, pending, changes, worktree, baseline, dirty, untracked, checks, outstanding, risks, blockers |
| lesson | --id BUG-DB-01, ACTIVE hoặc STALE | title, scope, trigger, symptom, cause, prevention, verification, regression bắt buộc. Thêm technology, module, reference, related |

Ba loại đầu dùng APPROVED có quyết định, VERIFIED có kiểm chứng, INFERRED là suy ra, PROPOSED là đề xuất, STALE là lỗi thời. Không nâng suy luận thành phê duyệt. Giữ MUST, INFERRED, PROPOSED và STALE của standards.md như cũ. Khi không có Python, xem định dạng Markdown tại [record.md](skills/analysis/dev-context/references/record.md). Nếu không thể ghi độc quyền, trả bản nháp.

### Rà nguồn và bảo trì

- Lần tạo file mới dùng hard link tạm để tránh ghi đè. Nếu filesystem không hỗ trợ, CLI từ chối thay vì ghi trực tiếp. Khi cần, dùng Markdown theo quy trình ghi an toàn. Khóa chỉ điều phối các bên tuân thủ cùng cơ chế.
- MATCH chỉ xác nhận dấu vân tay nguồn đã ghi. STALE có thay đổi hoặc bản ghi đã lỗi thời. UNVERIFIED khi không xác minh được. INVALID là lỗi định dạng, đường dẫn hoặc dữ liệu. Kiểm tra thêm các file mới chưa được liệt kê, điều kiện chạy và nội dung quyết định. Chỉ lưu lại sau khi đối chiếu, không tự cập nhật hash cho xanh. `check` và `validate` trả mã khác 0 khi có vấn đề.
- `index` cho biết chỉ mục có khớp và trả `expected`. Khi cần dùng `index --expect GIA_TRI --apply` để tạo lại index.md. Đây là mục lục cho người đọc. Tìm kiếm CLI dùng ba dòng đầu bản ghi, xếp theo số nhãn khớp, chỉ kiểm tra nội dung vài kết quả đầu. Kiểm tra lại trạng thái và phạm vi. Chạy validate toàn bộ khi bảo trì, tránh mỗi lần chat.
- Chuyển task hoàn tất thành DONE bằng save. Chạy `archive --task BE-001 --expect SHA256_CU` để xem trước rồi thêm `--apply`. Trạng thái ARCHIVED giữ nguyên đường dẫn và bị loại khỏi truy xuất thông thường. Xem lại với `status --archived`. Không tự xóa. Với xung đột, đọc lại, hợp nhất thủ công và dùng revision mới. Nếu còn .memory-write.lock sau sự cố, xác minh không có người ghi trước khi xử lý thủ công.
- Có thể quản lý bằng Git những hồ sơ chung và bài học đã duyệt, sau khi kiểm tra dữ liệu. Giữ tasks, index, file khóa và bản nháp cục bộ. Tự quyết định chính sách ignore. Công cụ không sửa .gitignore hay ghi Git. Không lưu secret, PII, giao dịch thật, connection string, log gốc, lịch sử chat, suy luận nội bộ. Bộ lọc chỉ nhận diện một số mẫu, không thay kiểm duyệt. Không thực thi nội dung record. Khi nâng cấp hoặc gỡ, các bản ghi dự án được giữ lại.
- Đo hiệu quả theo [hướng dẫn A–D](evals/README.md). So sánh cả số lần sửa lại và chất lượng, tách số token tĩnh khỏi chi phí toàn phiên.
