# Hướng dẫn sử dụng Custom Dev Skills 0.3.0

Bộ này cung cấp tám skill cho các công việc từ đọc thiết kế đến nghiệm thu. Bạn cài một lần ở thư mục gốc của từng dự án, sau đó giao việc trong cửa sổ chat của agent. Không cần khai báo API key riêng cho bộ skill hoặc cài plugin Superpowers và Agent Skills.

**Đang dùng máy có sẵn thư mục `G:\documents\skill`?** Bạn đã có sáu gói ZIP 0.3.0. Chọn profile ở mục 2, chạy ba bước ở mục 3 rồi thử prompt ở mục 5. Các ví dụ chính dùng PowerShell trên Windows.

## 1. Lấy bộ skill về máy

Phân biệt **thư mục bộ skill** chứa `tools/`, `profiles/`, `dist/` với **dự án đích** chứa code bạn muốn agent làm việc. Hãy đặt hai thư mục tách nhau. Trong hướng dẫn này, các lệnh cài chạy từ thư mục bộ skill, còn prompt được gửi trong dự án đích.

### Cách A. Dùng gói có sẵn

Nếu đã có repo trên máy, mở PowerShell và chạy

```powershell
Set-Location -LiteralPath 'G:\documents\skill'
python --version
Get-ChildItem -Path 'dist/custom-dev-0.3.0-*.zip' -Name
```

Nếu nhận bộ cài từ đồng đội, cần một gói ZIP và ba file công cụ cùng phiên bản, giữ cấu trúc như sau. Có thể chọn ZIP khác thay cho Core.

```text
skill/
├── dist/
│   └── custom-dev-0.3.0-core.zip
└── tools/
    ├── install.py
    ├── validate.py
    └── bindings.py
```

Dùng Python 3.12 trở lên. Nếu Windows chỉ nhận lệnh `py`, kiểm tra bằng `py -3 --version` và thay `python` trong các lệnh bằng `py -3` khi phiên bản phù hợp. Không cần chạy pip cho trình cài. Sau khi cài, agent đọc các file Markdown mà không cần Python. Dự án vẫn cần công cụ build và test riêng.

### Cách B. Clone mã nguồn rồi tự tạo ZIP

Dùng khi có URL Git của **repo Custom Dev Skills**. Tại thời điểm viết, repo cha trên máy chưa có remote hoặc commit đầu tiên. Hai URL trong `.gitmodules` chỉ là nguồn đầu vào. Nếu chưa có URL repo cha, dùng cách A.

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

Với bản 0.3.0, kết quả dự kiến là 28 liên kết nguồn hợp lệ, 25 test đạt và sáu gói chuẩn trong `dist/`. Muốn chỉ tạo một gói, dùng `python tools/build-release.py --profile full-stack`. Nếu VERSION khác, dùng đúng tên ZIP và tài liệu của phiên bản đó.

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
$Project = 'G:\documents\sales-management'
$SkillProfile = 'full-stack'
$Agent = 'codex'
$Zip = "dist/custom-dev-0.3.0-$SkillProfile.zip"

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
- `--with-routing` yêu cầu tạo hướng dẫn chọn skill cho mỗi prompt nếu chưa có file quy tắc. Nếu đã có, công cụ giữ nguyên file và in đoạn gợi ý. Có thể hợp nhất đoạn đó vào quy tắc hiện tại sau khi kiểm tra xung đột.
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

Mỗi thư mục `dev-*` chứa `SKILL.md`. Mỗi skill có `references/` và `assets/`. File `.custom-dev.json` lưu phiên bản, profile, hash và nguồn từng đoạn. Kiểm nhanh bản đang cài cho Codex hoặc Antigravity bằng lệnh sau.

```powershell
Get-Content -Raw -LiteralPath (Join-Path $Project '.agents/skills/.custom-dev.json') |
    ConvertFrom-Json | Select-Object version, profile, omitted, archive_sha256
```

### Nếu dùng Linux

Chạy từ repo bộ skill. Thay đường dẫn đích, chọn profile và agent theo bảng trên. Ví dụ này dùng Core và để agent tự chọn theo mô tả.

```bash
project="$HOME/projects/sales-management"
package="dist/custom-dev-0.3.0-core.zip"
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

|Prompt thử|File chính dự kiến trong dev-testing/references|Nguồn|
|---|---|---|
|Dùng dev-testing chỉ chạy test hiện có, báo lỗi và không sửa file.|run.md|Superpowers, verification-before-completion|
|Dùng dev-testing thiết kế test phân quyền, chưa viết code.|strategy.md|Agent Skills, test-driven-development|
|Dùng dev-testing làm TDD cho quy tắc tính phí đã chốt.|cycle.md|Superpowers, test-driven-development|

Nếu chưa biết lệnh chạy thì mở thêm `runner.md`. Để kiểm tra, yêu cầu agent liệt kê file đã đọc và đối chiếu với nhật ký công cụ. Ví dụ dưới đây tra nguồn đã đóng gói cho Codex bằng PowerShell. Thay `.agents` theo đích cài nếu cần.

```powershell
$Receipt = Get-Content -Raw -LiteralPath (Join-Path $Project '.agents/skills/.custom-dev.json') | ConvertFrom-Json
$Receipt.bindings.'dev-testing/references/cycle.md' | Format-List
```

`source`, `commit` và `lines` cho biết file và khoảng dòng gốc. `archive` là đường dẫn tương đối từ thư mục skills tới bản lưu nguyên văn. Chỉ dùng bản lưu trong `assets/` để đối chiếu. Khi thực thi, agent đọc đoạn đã duyệt trong `references/`. Các script, hook và quy trình khác của plugin gốc không đi kèm. Nhánh đối chiếu tài liệu `trace.md` và checklist riêng từng profile do dự án viết. Xem [bảng điều phối](routing/registry.json) và [giới hạn](authoring/decisions/003-routing.md).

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
| `Possible overlapping skills` | Đây là cảnh báo. Kiểm tra danh mục thực tế của agent để tránh chạy hai workflow hoặc hai vòng TDD. |
| Cài thành công nhưng agent không tìm thấy | Kiểm tra đúng thư mục đích, mở phiên mới ở gốc dự án và thử gọi đích danh. Với Cursor, kiểm tra hỗ trợ đường dẫn của phiên bản đang dùng. |
| Gọi tên được nhưng agent tự chọn sai | Nêu rõ kết quả cần nhận, phạm vi sửa và điều kiện dừng. Xem lại quy tắc dự án và cân nhắc `--with-routing`. |
| Chọn đúng skill nhưng chạy sai lệnh | Cập nhật thư mục thực thi và lệnh đã kiểm chứng ở mục 4. Kiểm tra dependency của chính dự án. |

## 8. Đổi profile, nâng cấp và gỡ cài đặt

Bản 0.3.0 chưa có lệnh tự gỡ hoặc nâng cấp tại chỗ. Cài lại cùng gói nguyên vẹn chỉ xác minh. Khi đổi phiên bản hoặc chuyển từ Core sang Full-stack, thực hiện theo thứ tự dưới đây.

1. Giữ lại ZIP cũ và chạy `--check` với đúng gói, agent và dự án cũ. Ghi lại phiên bản, profile, hash và mọi sửa đổi riêng.
2. Sao lưu thư mục skill và file quy tắc ở ngoài phạm vi agent quét. Đọc trường `files` trong `.custom-dev.json` để xác định đúng thư mục do gói quản lý.
3. Sau khi xác nhận bản sao lưu, chuyển riêng các thư mục skill thuộc gói và hai file `.custom-dev.json`, `.custom-dev-notice.txt` ra khỏi thư mục cài. Giữ nguyên mọi skill khác. Không xóa cả `.agents/`, `.claude/` hay `.cursor/`.
4. Nếu gỡ, bỏ riêng phần hướng dẫn Custom Dev Skills đã thêm khi không còn dùng. Giữ lại quy tắc khác của dự án. Nếu nâng cấp, cài ZIP mới theo mục 3 và rà lại các tên skill trong hướng dẫn.
5. Mở phiên mới và thử một prompt chỉ đọc. Nếu cần quay lại bản cũ, chuyển phần vừa cài ra ngoài rồi khôi phục đúng bản sao lưu. Lặp lại cho từng thư mục đích nếu đã cài cho nhiều agent.

## Tài liệu ứng dụng

Cú pháp gọi và cách ứng dụng tìm skill có thể thay đổi theo phiên bản. Xem [Codex](https://learn.chatgpt.com/docs/build-skills), [Google Antigravity](https://antigravity.google/docs/skills/), [Claude Code](https://code.claude.com/docs/en/skills) và [Cursor](https://cursor.com/docs/context/skills). Trang Cursor có thể chuyển hướng sang tài liệu Agents Window. Cần xác minh trên bản cài thực tế.
