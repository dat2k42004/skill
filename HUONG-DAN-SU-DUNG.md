# Hướng dẫn sử dụng Custom Dev Skills 0.4.0

Bộ này cung cấp tám skill cho các công việc từ đọc thiết kế đến nghiệm thu. Bạn cài một lần ở thư mục gốc của từng dự án, sau đó giao việc trong cửa sổ chat của agent. Không cần khai báo API key riêng cho bộ skill hoặc cài plugin Superpowers và Agent Skills.

**Đã có gói ZIP?** Chọn profile ở mục 2, chạy ba bước ở mục 3 rồi thử prompt ở mục 5. Ví dụ chính dùng PowerShell trên Windows.

## 1. Lấy bộ skill về máy

Phân biệt **thư mục bộ skill** chứa `tools/`, `profiles/`, `dist/` với **dự án đích** chứa code bạn muốn agent làm việc. Hãy đặt hai thư mục tách nhau. Trong hướng dẫn này, các lệnh cài chạy từ thư mục bộ skill, còn prompt được gửi trong dự án đích.

### Cách A. Dùng gói có sẵn

Mở PowerShell ở thư mục cha của repo, thay `./skill` nếu thư mục có tên khác.

```powershell
Set-Location -LiteralPath ./skill
python --version
Get-ChildItem -Path 'dist/custom-dev-0.4.0-*.zip' -Name
```

Nếu nhận bộ cài từ đồng đội, cần một gói ZIP và ba file công cụ cùng phiên bản, giữ cấu trúc như sau. Có thể chọn ZIP khác thay cho Core.

```text
skill/
├── dist/
│   └── custom-dev-0.4.0-core.zip
└── tools/
    ├── install.py
    ├── validate.py
    └── bindings.py
```

Dùng Python 3.12 trở lên. Nếu Windows chỉ nhận lệnh `py`, kiểm tra bằng `py -3 --version` và thay `python` trong các lệnh bằng `py -3` khi phiên bản phù hợp. Không cần chạy pip cho trình cài. Sau khi cài, agent đọc các file Markdown mà không cần Python. Dự án vẫn cần công cụ build và test riêng.

### Cách B. Clone mã nguồn rồi tự tạo ZIP

Dùng khi có URL Git của **repo Custom Dev Skills**. Hai URL trong `.gitmodules` chỉ là nguồn đầu vào. Nếu chưa có URL repo cha, dùng cách A.

Trên máy mới có Git và Python 3.12+, mở PowerShell tại thư mục muốn chứa bộ skill. Thay chuỗi trong dấu nháy bằng URL thật. Chỉ clone khi chưa có thư mục `skill`.

```powershell
$RepoUrl = 'THAY_BANG_URL_GIT_CUA_REPO_CUSTOM'
git clone --recurse-submodules "$RepoUrl" skill
Set-Location -LiteralPath ./skill
Get-Content VERSION
```

Nếu đã clone nhưng thiếu hai submodule, chạy lệnh sau từ repo bộ skill sau khi kiểm tra không có chỉnh sửa riêng trong các submodule.

```powershell
git submodule update --init --recursive
```

Kiểm tra nguồn, chạy test và đóng gói. Chạy lần lượt và xử lý lỗi trước khi chuyển bước. Thư mục `dist/` bị Git bỏ qua nên bản clone mới thường chưa có ZIP.

```powershell
python tools/validate.py --upstream
python -m unittest discover -s evals -v
python tools/build-release.py
```

Với bản 0.4.0, kết quả dự kiến là 29 nhánh hợp lệ, 33 test (một ca nâng cấp cần có ZIP Core 0.3.0, nếu thiếu sẽ ghi skipped) và sáu gói chuẩn trong `dist/`. Muốn chỉ tạo một gói, dùng `python tools/build-release.py --profile full-stack`. Nếu VERSION khác, dùng đúng tên ZIP và tài liệu của phiên bản đó.

## 2. Chọn profile và agent

### Chọn một profile cho dự án

| Giá trị profile | Khi nên chọn | Hướng dẫn bổ sung |
|---|---|---|
| `core` | Dự án nhỏ, chưa rõ công nghệ hoặc mới dùng thử | Tám skill cơ bản |
| `backend` | API, dịch vụ, database | Contract, phân quyền, giao dịch, migration |
| `frontend` | React, Vue, Angular hoặc giao diện khác | Trạng thái giao diện, tích hợp API, kiểm tra trình duyệt |
| `full-stack` | Ví dụ Spring Boot + React + PostgreSQL | Cả backend và frontend |
| `data-engineering` | Python, SQL, dbt, pipeline | Khóa dữ liệu, dữ liệu đến trễ, kiểm tra chạy lặp |
| `devops` | Pipeline, CI/CD, vận hành | Quyền, tín hiệu lỗi, phục hồi |

Sáu gói chuẩn đều có tám skill. Profile quyết định tài liệu bổ sung mà agent có thể mở khi cần. Chọn Full-stack nếu cần cả backend và frontend. Trình cài không ghép hai ZIP vào cùng một thư mục. Người sử dụng thông thường không cần sửa `catalog.json`, `routing/registry.json` hoặc `SKILL.md`.

### Chọn đích cài

| Agent | Giá trị `--agent` | Đường dẫn trong dự án | File quy tắc tùy chọn |
|---|---|---|---|
| Codex | `codex` | `.agents/skills/` | `AGENTS.md` |
| Google Antigravity | `antigravity` | `.agents/skills/` | `AGENTS.md` |
| Claude Code | `claude` | `.claude/skills/` | `CLAUDE.md` |
| Cursor | `cursor` hoặc `cursor-native` | `.agents/skills/` hoặc `.cursor/skills/` | `AGENTS.md` |
| Agent khác | `standard` | `.agents/skills/` | `AGENTS.md` |

Codex và Antigravity dùng chung một lần cài. Nếu dùng cả Claude Code, chạy lại mục 3 với cùng ZIP và `$Agent = 'claude'`. Với Cursor, kiểm tra đường dẫn được phiên bản đang dùng nhận diện và chỉ chọn một đích. Agent khác cần hỗ trợ việc tìm skill tại đường dẫn đã chọn.

## 3. Cài vào dự án

### Bước 1. Khai báo và xem trước

Ví dụ cài Full-stack cho Codex. Đổi `$Project` thành thư mục gốc dự án **đã tồn tại** trên máy. Chạy các khối lệnh trong cùng cửa sổ PowerShell.

```powershell
$Project = (Resolve-Path -LiteralPath '../sales-management').Path
$SkillProfile = 'full-stack'
$Agent = 'codex'
$Zip = "dist/custom-dev-0.4.0-$SkillProfile.zip"

Test-Path -LiteralPath $Project -PathType Container
Test-Path -LiteralPath $Zip -PathType Leaf
python tools/install.py "$Zip" --project "$Project" --agent "$Agent" --with-routing
```

Cả hai lệnh Test-Path phải trả về `True`. Kiểm tra dòng `Target`, danh sách `CREATE` và nội dung quy tắc dự kiến. Chưa có file nào được ghi. Nếu nhận gói từ bên ngoài, đối chiếu `Get-FileHash -Algorithm SHA256 -LiteralPath $Zip` với hash từ nguồn tin cậy. Có thể truyền thêm `--sha256` kèm chuỗi hash tin cậy vào lệnh cài để trình cài tự từ chối khi sai.

### Bước 2. Ghi file

```powershell
python tools/install.py "$Zip" --project "$Project" --agent "$Agent" --with-routing --apply
```

- `--apply` mới thực sự ghi file. Không dùng cờ này nếu chỉ muốn xem trước.
- `--with-routing` thêm khối nằm giữa `<!-- custom-dev:routing:start -->` và `<!-- custom-dev:routing:end -->` vào AGENTS.md hoặc CLAUDE.md. Viết quy tắc riêng bên ngoài khối. Nếu đã có hướng dẫn cũ được chỉnh tay, kiểm tra và hợp nhất trước khi bật tùy chọn này.
- Bỏ `--with-routing` ở cả hai bước nếu chỉ muốn agent tự chọn theo mô tả skill. Cách này giảm phần hướng dẫn luôn được nạp. Có thể bổ sung quy tắc sau bằng cách chạy lại đúng gói với `--with-routing --apply`.
- Trình cài không tự nâng cấp, ghi đè skill riêng hoặc cài global. Không giải nén thẳng ZIP vào dự án.

### Bước 3. Xác minh

```powershell
python tools/install.py "$Zip" --project "$Project" --agent "$Agent" --check
```

Kết quả mong đợi là `Verified existing package.`. Để kiểm luôn đoạn quy tắc sinh tự động, thêm `--with-routing` vào lệnh trên. Nếu đã chỉnh quy tắc bằng tay, phép kiểm bổ sung có thể báo khác dù gói skill còn nguyên vẹn.

Ví dụ cây thư mục sau khi cài cho Codex

```text
sales-management/
├── AGENTS.md
└── .agents/skills/
    ├── .custom-dev.json
    ├── .custom-dev-notice.txt
    ├── dev-context/
    ├── dev-design-analysis/
    ├── dev-planning/
    ├── dev-implementation/
    ├── dev-testing/
    ├── dev-debugging/
    ├── dev-review/
    └── dev-workflow/
```

Mỗi thư mục `dev-*` chứa `SKILL.md`. Hướng dẫn bổ sung nằm trong `references/`. Bản 0.4.0 không chép toàn văn nguồn vào dự án. File `.custom-dev.json` lưu phiên bản, profile, hash và nguồn từng đoạn. Kiểm nhanh bản đang cài cho Codex hoặc Antigravity bằng lệnh sau.

```powershell
Get-Content -Raw -LiteralPath (Join-Path $Project '.agents/skills/.custom-dev.json') |
    ConvertFrom-Json | Select-Object version, profile, omitted, archive_sha256
```

### Nếu dùng Linux

Chạy từ repo bộ skill. Thay đường dẫn đích, chọn profile và agent theo bảng trên. Ví dụ này dùng Core và để agent tự chọn theo mô tả.

```bash
project="$HOME/projects/sales-management"
package="dist/custom-dev-0.4.0-core.zip"
python3 --version
python3 tools/install.py "$package" --project "$project" --agent codex
python3 tools/install.py "$package" --project "$project" --agent codex --apply
python3 tools/install.py "$package" --project "$project" --agent codex --check
```

Các lệnh Linux là hướng dẫn tương đương. Bản này đã được kiểm tra cục bộ trên Windows.

## 4. Cấu hình theo dự án và thử lần đầu

Mở **dự án đích** trong IDE, bắt đầu phiên chat mới. Với Codex, dùng `/skills` hoặc gõ `$` và tìm `dev-context`. Nếu chưa thấy, xem mục 7.

Gửi prompt khảo sát chỉ đọc sau để kiểm tra agent có hiểu dự án không.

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

Thay tên chức năng, mã tài liệu và đường dẫn bằng dữ liệu của dự án. Các ví dụ dùng cú pháp Codex.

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

Bản cài chạy độc lập với hai repo nguồn. `SKILL.md` chọn một nhánh chính cho mỗi giai đoạn. Agent xét các dòng **If** từ trên xuống, dùng **Default** khi không có điều kiện phù hợp. **Aid** chỉ bổ sung chi tiết còn thiếu. Khi có mâu thuẫn, giữ giới hạn công việc, bỏ chỉ dẫn bổ trợ trái với nhánh chính. Nếu chưa thể giải quyết thì báo rõ điểm vướng.

|Prompt thử|File chính trong dev-testing|Nguồn|
|---|---|---|
|Dùng dev-testing chỉ chạy test hiện có, báo lỗi và không sửa file.|SKILL.md (đọc trực tiếp)|Superpowers, verification-before-completion|
|Dùng dev-testing thiết kế test phân quyền, chưa viết code.|references/strategy.md|Agent Skills, test-driven-development|
|Dùng dev-testing làm TDD cho quy tắc tính phí đã chốt.|references/cycle.md|Superpowers, test-driven-development|

Nếu chưa biết lệnh chạy thì mở thêm `runner.md`. Để kiểm tra, yêu cầu agent liệt kê file đã đọc và đối chiếu với nhật ký công cụ. Ví dụ dưới đây tra nguồn đã đóng gói cho Codex bằng PowerShell. Thay `.agents` theo đích cài nếu cần.

```powershell
$Receipt = Get-Content -Raw -LiteralPath (Join-Path $Project '.agents/skills/.custom-dev.json') | ConvertFrom-Json
$Receipt.bindings.'dev-testing/references/cycle.md' | Format-List
```

Với đoạn trích, `source`, `commit` và `lines` ghi file và khoảng dòng gốc. Với hướng dẫn biên soạn lại, `derived_from` ghi file gốc và commit. Hai nhánh ngắn có `inline` nằm trong `SKILL.md`. Để xem nguyên văn, dùng repo phát triển đã đồng bộ và tra đúng commit trong `upstream/`. Bản cài không tải nguồn. Xem [bảng điều phối](routing/registry.json) và [giới hạn](authoring/decisions/004-distribution.md).

Muốn xem nguồn tại repo phát triển, chạy `python tools/bindings.py`. Người cài không cần chạy `--write` hoặc sửa liên kết. Cơ chế tự chọn tùy thuộc model và ứng dụng. Kiểm tra các file agent thực sự đã đọc nếu muốn đánh giá độ chính xác và chi phí.

## 7. Xử lý lỗi thường gặp

| Hiện tượng | Cách kiểm tra và xử lý |
|---|---|
| Không tìm thấy `tools/install.py` | Kiểm tra `Get-Location`. Chuyển về thư mục bộ skill. Nếu chỉ có ZIP, lấy thêm ba file công cụ ở mục 1. |
| Không thấy ZIP hoặc `dist/` | Kiểm tra phiên bản và tên profile. Nếu clone từ Git, tự build theo mục 1B. |
| Build lỗi Git, thiếu blob hoặc `Stale source bindings` | Kiểm tra hai submodule đúng phiên bản bằng `python tools/validate.py --upstream`. Dùng bản đồng bộ từ người quản lý. Không tự ghi đè binding. |
| `Choose an existing project directory` | Kiểm tra đường dẫn đích. Tránh chọn thư mục người dùng, gốc ổ đĩa hoặc chính repo bộ skill. |
| `Preview only` | Bạn mới xem trước. Kiểm tra đích rồi chạy lại với `--apply`. |
| `Wrong ZIP SHA-256` | Dừng cài, kiểm tra đúng profile, phiên bản và nguồn gói. |
| `Existing file or private skill` | Có thư mục trùng tên chưa được bộ cài quản lý. Xác định chủ sở hữu trước khi đổi tên hay di chuyển. |
| `Version or local drift` hoặc `Extra file` | Đối chiếu biên nhận, gói cũ và thay đổi riêng. Xem mục 8. |
| `Optional routing rule absent or customized` | Chạy `--check` không kèm `--with-routing` để kiểm riêng gói. Đọc quy tắc hiện có trước khi hợp nhất. |
| `Possible overlapping skills` | Đọc tên và đường dẫn cảnh báo. Với Codex hoặc Antigravity, kiểm tra danh mục đang bật và bản trùng trong .agents/skills. Với Claude Code kiểm tra cả plugin và .claude/skills. Với Cursor chỉ giữ một đích discovery giữa .cursor/skills và .agents/skills. Dùng cấu hình agent để tắt plugin trùng trong workspace hoặc cách ly thư mục skill cá nhân trước khi thử lại. Bộ cài không tự tắt hoặc gỡ skill khác. |
| Cài thành công nhưng agent không tìm thấy | Kiểm tra đúng thư mục đích, mở phiên mới ở gốc dự án và thử gọi đích danh. Với Cursor, kiểm tra hỗ trợ đường dẫn của phiên bản đang dùng. |
| Gọi tên được nhưng agent tự chọn sai | Nêu rõ kết quả cần nhận, phạm vi sửa và điều kiện dừng. Xem lại quy tắc dự án và cân nhắc `--with-routing`. |
| Chọn đúng skill nhưng chạy sai lệnh | Cập nhật thư mục thực thi và lệnh đã kiểm chứng ở mục 4. Kiểm tra dependency của chính dự án. |

## 8. Đổi profile, nâng cấp và gỡ cài đặt

Dùng bộ công cụ 0.4.0 cho cả hai thao tác. Trước tiên sao lưu phần đã tùy chỉnh. Khi có ZIP cũ, kiểm tra bằng `--check` với chính gói đó. Công cụ đối chiếu từng file trong biên nhận cũ và dừng nếu có chỉnh sửa, thiếu file hoặc có file lạ trong skill đang quản lý. Giải quyết khác biệt trước khi chạy lại. Không có chế độ ép ghi.

### Đổi profile hoặc nâng phiên bản

Dùng lại `$Project` và `$Agent` ở mục 3. Ví dụ đổi sang Data Engineering.

```powershell
$NewZip = 'dist/custom-dev-0.4.0-data-engineering.zip'
python tools/install.py "$NewZip" --project "$Project" --agent "$Agent" --upgrade
python tools/install.py "$NewZip" --project "$Project" --agent "$Agent" --upgrade --apply
python tools/install.py "$NewZip" --project "$Project" --agent "$Agent" --check
```

Đọc danh sách thay đổi trước khi chạy dòng có `--apply`. Khối định tuyến được quản lý sẽ tự cập nhật. Thêm `--with-routing` khi cần tạo khối mới. Hướng dẫn trơn 0.3.0 chỉ tự chuyển đổi khi toàn bộ file khớp mẫu cũ. Khi nâng từ 0.3.0, bản lưu nguồn thuộc gói cũ cũng được dọn. Checklist theo profile có mặt ở phần triển khai, kiểm thử và review.

### Gỡ cài đặt

```powershell
python tools/install.py --project "$Project" --agent "$Agent" --uninstall
python tools/install.py --project "$Project" --agent "$Agent" --uninstall --apply
```

Có thể thêm đường dẫn ZIP đang cài để đối chiếu biên nhận với gói tin cậy. Không gỡ dựa riêng vào biên nhận ở dự án không đáng tin cậy. Giữ nguyên các file ngoài phạm vi quản lý, bao gồm nội dung riêng sau khối định tuyến. Không chạy song song với tiến trình sửa dự án. Nếu bị ngắt giữa chừng, kiểm tra các file `.custom-dev-*.bak` và bản sao lưu trước khi tiếp tục.

## 9. Cập nhật dự án đã cài khi repo Custom Dev Skills có commit mới

**Kéo code trong repo bộ skill chỉ cập nhật công cụ và nguồn để build.** Dự án đã cài vẫn dùng bản cũ đến khi bạn chạy `--upgrade --apply` cho đúng thư mục đích. Nếu đã nhận ZIP mới và bộ công cụ tương ứng, dùng trực tiếp mục 8.

Chạy các khối PowerShell theo thứ tự trong **cùng cửa sổ tại thư mục gốc repo bộ skill**. Mỗi khi gặp lỗi, dừng và xử lý trước khi chạy khối tiếp. Ví dụ dùng nhánh `main`, remote `origin` và công cụ từ bản 0.4.0 trở lên. Thay tên nhánh nếu nhóm phát hành trên nhánh khác.

### Bước 1. Xác định bản đang cài

Chỉ cần đổi hai dòng đầu. Dùng đúng agent ở mục 2. Với Codex và Antigravity dùng chung `.agents/skills`, chỉ nâng cấp một lần. Nếu dự án còn dùng Claude Code thì lặp lại cho `claude`.

```powershell
$Project = (Resolve-Path -LiteralPath '../sales-management' -ErrorAction Stop).Path
$Agent = 'codex'
$Target = @{
    codex = '.agents'; antigravity = '.agents'; cursor = '.agents'
    standard = '.agents'; claude = '.claude'; 'cursor-native' = '.cursor'
}[$Agent]
if (-not $Target) { throw 'Kiểm tra lại tên agent ở mục 2.' }
$ReceiptPath = Join-Path $Project "$Target/skills/.custom-dev.json"
if (-not (Test-Path -LiteralPath $ReceiptPath -PathType Leaf)) {
    throw 'Thiếu biên nhận. Kiểm tra dự án và đích cài. Nếu chưa cài, dùng mục 3.'
}
$Installed = Get-Content -LiteralPath $ReceiptPath -Raw -Encoding UTF8 | ConvertFrom-Json
$Installed | Select-Object version, profile, omitted, archive_sha256
```

Xác nhận đúng dự án và profile. Giữ ZIP cũ, sao lưu nội dung riêng và kiểm tra bằng `--check` với ZIP cũ nếu có. Các bước sau sử dụng lại `profile` và danh sách `omitted` để tránh vô tình cài lại skill đã loại.

### Bước 2. Kéo commit mới và đồng bộ hai nguồn đã khóa

```powershell
$Branch = git branch --show-current
if ($LASTEXITCODE -ne 0 -or $Branch -ne 'main') { throw 'Kiểm tra repo và nhánh main.' }
$Changes = git status --porcelain
if ($LASTEXITCODE -ne 0 -or $Changes) { throw 'Kiểm tra git status trước khi kéo bản mới.' }
git log -1 --oneline
git pull --ff-only origin main
if ($LASTEXITCODE -ne 0) { throw 'Pull thất bại. Kiểm tra remote, quyền truy cập và lịch sử nhánh.' }
git submodule update --init --recursive
if ($LASTEXITCODE -ne 0) { throw 'Không đồng bộ được submodule.' }
git log -1 --oneline
Get-Content -LiteralPath VERSION
```

- Nếu repo có thay đổi chưa lưu vào Git, giữ nguyên công việc và dùng một bản clone sạch theo mục 1B khi cần. Không dùng `reset --hard` để vượt lỗi.
- `Already up to date.` chỉ nói về repo nguồn. Nếu dự án đích vẫn đang dùng gói cũ, tiếp tục bước 3.
- Không dùng `git submodule update --remote` hoặc tự pull trong `upstream/`. Hai nguồn phải theo commit mà repo custom đã duyệt. Khi chỉ repo upstream có commit mới, xem [quy trình bảo trì](authoring/maintenance.md).
- Commit chỉ sửa tài liệu có thể giữ nguyên phiên bản ZIP. Nếu bản vừa kéo chưa hỗ trợ `--upgrade`, chờ bản công cụ từ 0.4.0 hoặc lấy bộ cài tương ứng từ người quản lý.

### Bước 3. Kiểm tra, build đúng gói và xem trước

```powershell
python tools/validate.py --upstream
if ($LASTEXITCODE -ne 0) { throw 'Nguồn hoặc binding chưa hợp lệ.' }
python -m unittest discover -s evals
if ($LASTEXITCODE -ne 0) { throw 'Kiểm thử thất bại.' }

$Version = (Get-Content -Raw -LiteralPath VERSION -ErrorAction Stop).Trim()
$SkillProfile = $Installed.profile
$BuildArgs = @('--profile', $SkillProfile)
$Suffix = ''
foreach ($Skill in ($Installed.omitted | Sort-Object -Unique)) {
    $BuildArgs += @('--omit', $Skill)
    $Suffix += "-no-$Skill"
}
python tools/build-release.py @BuildArgs
if ($LASTEXITCODE -ne 0) { throw 'Build thất bại. Không dùng lại ZIP cũ.' }
$NewZip = "dist/custom-dev-$Version-$SkillProfile$Suffix.zip"
$Digest = (Get-FileHash -LiteralPath $NewZip -Algorithm SHA256 -ErrorAction Stop).Hash
$InstallArgs = @($NewZip, '--project', $Project, '--agent', $Agent, '--sha256', $Digest)
python tools/install.py @InstallArgs --upgrade
if ($LASTEXITCODE -ne 0) { throw 'Không thể nâng cấp. Xem lỗi ở mục 7.' }
```

Đối chiếu `Target` và các dòng `CREATE`, `UPDATE`, `REMOVE`. Nếu thấy `Verified existing package.` thì bản cài đã khớp, có thể bỏ qua bước ghi. Hash tính ở đây giữ nguyên gói giữa lúc xem trước và lúc ghi. Với ZIP nhận từ bên ngoài, dùng hash từ kênh tin cậy theo mục 3.

Nếu báo `Different build exists, bump VERSION`, hãy kiểm tra bản phát hành với người quản lý. Không sửa VERSION hay xóa ZIP để ép build. Nếu báo `local drift`, xử lý theo mục 8 trước khi nâng cấp.

### Bước 4. Ghi và xác minh tại dự án cũ

```powershell
python tools/install.py @InstallArgs --upgrade --apply
if ($LASTEXITCODE -ne 0) { throw 'Nâng cấp thất bại.' }
python tools/install.py @InstallArgs --check
if ($LASTEXITCODE -ne 0) { throw 'Bản cài chưa khớp ZIP.' }
Get-Content -Raw -Encoding UTF8 -LiteralPath $ReceiptPath |
    ConvertFrom-Json | Select-Object version, profile, omitted, archive_sha256
```

Kết quả mong đợi là `Verified existing package.`, phiên bản khớp `VERSION` và profile cùng danh sách loại trừ không đổi. Nếu dùng khối định tuyến được quản lý, chạy thêm `python tools/install.py @InstallArgs --check --with-routing`. Khối cũ sẽ được cập nhật trong lượt nâng cấp. Để tạo mới khối khi chưa có, thêm `--with-routing` vào cả lệnh xem trước và lệnh ghi.

Mở phiên agent mới trong dự án đích. Thử prompt chỉ đọc như “Dùng dev-context tìm nơi xử lý đơn hàng, liệt kê file hướng dẫn đã đọc và không sửa code”. Với dự án khác, đọc lại biên nhận của chính dự án đó ở bước 1. Có thể bỏ qua bước 2 nếu vẫn dùng cùng commit nguồn.

## Tài liệu ứng dụng

Cú pháp gọi và cách ứng dụng tìm skill có thể thay đổi theo phiên bản. Xem [Codex](https://learn.chatgpt.com/docs/build-skills), [Google Antigravity](https://antigravity.google/docs/skills/), [Claude Code](https://code.claude.com/docs/en/skills) và [Cursor](https://cursor.com/docs/context/skills). Trang Cursor có thể chuyển hướng sang tài liệu Agents Window. Cần xác minh trên bản cài thực tế.
