# Quy tắc xử lý xung đột

Ký hiệu và tên file theo [ma trận có liên kết dòng nguồn](source-mapping.md). Những khác biệt trong cùng một kho cũng cần giải quyết.

|Điểm tranh chấp|Bằng chứng từ nguồn|Quyết định và cách nhận ra lỗi|
|---|---|---|
|Hai bộ chọn skill|S using-superpowers §The Rule, A using-agent-skills §Skill Discovery|Chỉ dev-workflow cho việc phối hợp. Sửa lỗi chính tả không mở quy trình.|
|Lập kế hoạch|S writing-plans §Execution Handoff, A planning-and-task-breakdown §Output Files|dev-planning cập nhật một nguồn task. Đã có kế hoạch phù hợp thì không tạo mới.|
|Điều phối code|S executing-plans §Task Loop, A incremental-implementation §Increment Cycle|dev-implementation xử lý một lát cắt mỗi lần. Workflow chỉ chuyển giao.|
|Hai vòng TDD|S và A test-driven-development §Cycle|dev-testing sở hữu một lần Red–Green–Refactor cho mỗi hành vi. Không xóa công việc sẵn có để diễn lại Red.|
|Code trước hay test trước|A incremental-implementation §Increment Cycle, debugging-and-error-recovery bước 4–5 đối chiếu A test-driven-development §Prove-It|Ưu tiên test tái hiện trước sửa khi đo được hành vi. Tài liệu, cấu hình tĩnh dùng kiểm tra phù hợp.|
|Debug lặp|S systematic-debugging §Four Phases, A debugging-and-error-recovery §Triage|dev-debugging giữ một giả thuyết mỗi lần. Tận dụng test tái hiện. Không làm lại thiết kế.|
|Review và xác nhận|S requesting-code-review, receiving-code-review, verification-before-completion và A code-review-and-quality §Review Process|dev-review kiểm bằng chứng đúng phiên bản. Review độc lập chỉ đọc, không mutation.|
|Nơi lưu|S brainstorming §Written Design, writing-plans §Overview, executing-plans §Setup và A planning-and-task-breakdown §Output Files|Ưu tiên artifact hiện có. Nếu thiếu, trả kết quả trong phiên trừ khi yêu cầu lưu. Không tự tạo tracker.|
|Git|S executing-plans §Setup đổi branch, S finishing-a-development-branch §Execute Choice, A incremental-implementation §Increment Cycle yêu cầu commit|Yêu cầu coding không cấp quyền ghi Git. Không suy quyền push, merge hay dọn worktree từ quyền commit.|
|Subagent|S subagent-driven-development §Task Loop, S dispatching-parallel-agents §When NOT to Use và A doubt-driven-development §Process|Tuần tự nếu thiếu công cụ, quyền hoặc lợi ích. Kiểm lại diff khi có ủy quyền.|
|Quyền sửa thiết kế|S executing-plans §Rulings, A using-agent-skills §Manage Confusion|Quyết định kỹ thuật nhỏ có thể đảo ngược được ghi rõ. Xung đột nghiệp vụ hay quyền truy cập chặn đúng phần phụ thuộc.|
|Quá nhiều điểm duyệt|S brainstorming §Hard-Gate, S writing-plans §Execution Handoff, A spec-driven-development §Gated Workflow|Không hỏi lại việc đã chốt. Hỏi một quyết định còn thiếu làm thay đổi kết quả, tôn trọng cổng thật của dự án.|
|Chạy test lặp|S verification-before-completion §Gate Function, A test-driven-development §Verification|Gắn lệnh, phạm vi và kết quả với trạng thái code, môi trường. Kiểm lại khi thay đổi hoặc bằng chứng không đủ.|
