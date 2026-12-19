# Cài đặt và sử dụng Custom Dev Skills 0.6.0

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
| `SKILL_GROUPS` | Install | Một hoặc nhiều nhóm trong bảng dưới, hoặc `all` đứng riêng để cài đủ 17 skill. |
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

Chuyên môn thêm checklist cho `dev-implementation`, `dev-testing` và `dev-review`. Ví dụ `DEV` bằng `fe` thêm checklist frontend. Chọn thêm nhóm `ui-ux` nếu cần skill thiết kế giao diện. Tương tự, `DEV devops` và nhóm `operations` phục vụ hai nhu cầu riêng.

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

Ví dụ cài 11 skill cho mỗi đích Codex và Claude Code. Chọn một trong hai hệ điều hành bên dưới. Điền vào phần biến có sẵn, giữ phần lệnh phía dưới. Chạy tại `workspace/skill`.

**Windows** — mở [install.ps1](install.ps1), điền và lưu.

```powershell
$PROJECT = '../sales-management'
$AGENTS = 'codex claude'
$SKILL_GROUPS = 'architecture development security'
$DEV = 'be'
$ROUTING = 'yes'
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
RECONFIGURE=''
MODE='apply'
```

Chạy trong Bash.

```bash
bash install.sh
```

### Gợi ý chọn cấu hình

| Công việc | SKILL_GROUPS | DEV | Số skill mỗi đích |
|---|---|---|---:|
| Phản biện BA và QA | `analysis` | Để trống | 4 |
| Backend và tổ chức code | `development architecture` | `backend` | 10 |
| Frontend và UI/UX | `development ui-ux` | `fe` | 9 |
| Triển khai, vận hành, bàn giao | `operations documentation` | Để trống | 3 |
| Đủ bộ | `all` | `full-stack` | 17 |

Nếu muốn xem trước, đặt `MODE` thành `preview`, chạy file và kiểm tra `Target`, `CREATE`, `UPDATE`, `REMOVE`. Đổi sang `apply` rồi chạy lại để ghi. Bộ chạy đồng bộ nguồn, kiểm tra binding, đóng gói, kiểm tra các đích trước khi ghi và xác minh lại từng đích. Khi thành công, mỗi đích báo `Verified existing package.`

Mỗi đích chứa các thư mục `dev-*/SKILL.md`, tài liệu bổ trợ, thông báo bản quyền và biên nhận `.custom-dev.json`. Giữ biên nhận để cập nhật. Agent đọc skill trực tiếp trong dự án.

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

Không đưa mật khẩu, token hay chuỗi kết nối vào hướng dẫn. Nếu dùng nhiều agent, nên lưu thông tin chung trong một tài liệu dự án rồi dẫn đến đó từ các file quy tắc tương ứng. Phiên bản này chưa tự tạo và duy trì bộ nhớ dự án qua nhiều phiên.

## 5. Gọi skill trong chat

**Tự chọn.** Viết yêu cầu bình thường, ví dụ “Tìm nguyên nhân lỗi đơn bị ghi hai lần khi người dùng bấm Lưu liên tiếp. Chỉ điều tra, chưa sửa.” Agent dự kiến chọn `dev-debugging`.

**Chỉ định tên.** Trong Codex IDE hoặc CLI, gõ `$` và chọn skill. Trong Claude Code, dùng `/tên-skill`. Với Antigravity, Cursor hoặc agent khác, có thể yêu cầu bằng lời “Sử dụng skill dev-review để…”. Kiểm tra danh mục thực tế của ứng dụng nếu không thấy skill.

| Nơi nhập | Ví dụ cùng một yêu cầu |
|---|---|
| Codex | `$dev-review Review diff hiện tại, chỉ báo lỗi có bằng chứng. Không sửa file.` |
| Claude Code | `/dev-review Review diff hiện tại, chỉ báo lỗi có bằng chứng. Không sửa file.` |
| Chat bằng lời | `Sử dụng dev-review để review diff hiện tại. Chỉ báo lỗi có bằng chứng, không sửa file.` |

Các dòng trên là **prompt gửi vào chat**, không chạy trong PowerShell. Gọi đích danh giúp chọn điểm bắt đầu. Khi sửa hành vi, skill chính vẫn có thể dùng thêm `dev-testing`. Nếu chỉ muốn phân tích, hãy ghi rõ “chưa sửa code”.

### Tám prompt có thể dùng ngay

Thay tên chức năng, mã tài liệu và đường dẫn bằng dữ liệu của dự án. Các ví dụ dùng cú pháp Codex và giả định đã cài nhóm `development`.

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

#### 5. Viết test bằng dev-testing

```text
$dev-testing Chỉ bổ sung và chạy test tạo sản phẩm theo UC-05.
Kiểm tra mã trùng, dữ liệu biên, quyền tạo và dữ liệu sau khi từ chối.
Không sửa code nghiệp vụ. Báo riêng test thất bại và test chưa chạy.
```

#### 6. Sửa lỗi bằng dev-debugging

```text
$dev-debugging Khi gửi lại cùng yêu cầu tạo đơn, hệ thống tạo hai đơn.
Tái hiện lỗi trên dữ liệu thử, xác định nguyên nhân, viết test hồi quy,
sửa tối thiểu rồi chạy lại ca lỗi và các test liên quan.
```

#### 7. Nghiệm thu bằng dev-review

```text
$dev-review Chỉ review các thay đổi chưa commit của chức năng tạo sản phẩm.
Đối chiếu UC-05, thiết kế và test. Xếp lỗi theo mức ảnh hưởng, dẫn file
và dòng. Tách tiêu chí đạt, không đạt và chưa xác minh. Không sửa file.
```

#### 8. Phối hợp nhiều giai đoạn bằng dev-workflow

```text
$dev-workflow Triển khai UC-05 từ tài liệu trong docs/ đến nghiệm thu.
Tái sử dụng phân tích và kế hoạch còn hiệu lực. Chỉ chọn các bước còn thiếu.
Nếu có mâu thuẫn nghiệp vụ, hỏi đúng điểm cần chốt và tiếp tục phần độc lập.
Báo kết quả test và tiêu chí chưa xác minh. Không commit, push hoặc deploy.
```

**Cách dùng hằng ngày.** Với việc nhỏ, giao trực tiếp mục tiêu. Muốn duyệt trước khi code, dùng lần lượt phân tích → lập kế hoạch → triển khai → review. Nếu đã có kế hoạch thì bắt đầu từ task cần làm. Không cần lần nào cũng nạp cả tám skill.

## 6. Bộ skill lấy hướng dẫn ở đâu?

Bản cài chạy độc lập với sáu repo nguồn. `SKILL.md` chọn một nhánh chính cho mỗi giai đoạn. Agent xét các dòng **If** từ trên xuống, dùng **Default** khi không có điều kiện phù hợp. **Aid** chỉ bổ sung chi tiết còn thiếu. Khi có mâu thuẫn, giữ giới hạn công việc, bỏ chỉ dẫn bổ trợ trái với nhánh chính. Nếu chưa thể giải quyết thì báo rõ điểm vướng.

|Prompt thử|File chính trong dev-testing|Nguồn|
|---|---|---|
|Dùng dev-testing chỉ chạy test hiện có, báo lỗi và không sửa file.|SKILL.md (đọc trực tiếp)|Superpowers, verification-before-completion|
|Dùng dev-testing thiết kế test phân quyền, chưa viết code.|references/strategy.md|Agent Skills, test-driven-development|
|Dùng dev-testing làm TDD cho quy tắc tính phí đã chốt.|references/cycle.md|Superpowers, test-driven-development|

Nếu chưa biết lệnh chạy thì mở thêm `runner.md`. Để kiểm tra, yêu cầu agent liệt kê file đã đọc và đối chiếu với nhật ký công cụ. Ví dụ dưới đây tra nguồn đã đóng gói cho Codex bằng PowerShell. Thay `.agents` theo đích cài nếu cần.

```powershell
$Project = '../sales-management'
$Receipt = Get-Content -Raw -LiteralPath (Join-Path $Project '.agents/skills/.custom-dev.json') | ConvertFrom-Json
$Receipt.bindings.'dev-testing/references/cycle.md' | Format-List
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
| Cài thành công nhưng agent không tìm thấy | Kiểm tra đúng thư mục đích, mở phiên mới ở gốc dự án và thử gọi đích danh. Với Cursor, kiểm tra hỗ trợ đường dẫn của phiên bản đang dùng. |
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

Chỉ điền ba biến trong file update của hệ điều hành đang dùng. Chọn đúng dự án và các agent đã cài. Công cụ đọc lại nhóm, chuyên môn và danh sách skill đã loại từ biên nhận của từng đích. Nếu đã chọn `all`, bản cập nhật sẽ theo toàn bộ danh mục mới.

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
