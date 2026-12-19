# 005 · Nhóm skill và nguồn Git của bản 0.5.0

Sáu submodule độc lập, dùng làm bản gốc đối chiếu. Bốn nguồn bổ sung khóa theo commit, hai repo ban đầu có thêm tag. [Lock](../upstream.lock.json) và gitlink phải trùng. Tải bằng `git submodule update --init --recursive` ở repo cha. Dùng `python tools/validate.py --upstream` để kiểm tra trạng thái, origin, giấy phép và binding.

| Repo | Commit | Nhánh tham khảo |
|---|---|---|
| [agent-skills](../../upstream/agent-skills) | [57d90c8b288b](https://github.com/addyosmani/agent-skills/tree/57d90c8b288b6d87787e6451f24af6e095ef4488) | 25 file nguồn |
| [superpowers](../../upstream/superpowers) | [522986dabe61](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195) | 12 file nguồn |
| [mattpocock-skills](../../upstream/mattpocock-skills) | [6634aff3416b](https://github.com/mattpocock/skills/tree/6634aff3416b6cd9cc6ac825ab68349096ff35eb) | 4 file nguồn |
| [wshobson-agents](../../upstream/wshobson-agents) | [ec7a90c03fcb](https://github.com/wshobson/agents/tree/ec7a90c03fcb6a453bf79e14de611b23d04c1c53) | 7 file nguồn |
| [github-awesome-copilot](../../upstream/github-awesome-copilot) | [ccf3a00b8ff9](https://github.com/github/awesome-copilot/tree/ccf3a00b8ff9e1f885aa0b6d6599d04ec11d226b) | 4 file nguồn |
| [nextlevelbuilder-ui-ux-pro-max-skill](../../upstream/nextlevelbuilder-ui-ux-pro-max-skill) | [0e3b53b6ee21](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/0e3b53b6ee21e4c5e7c2b8a0a2daf55238f98eb2) | 1 file nguồn |

### Chuyển từ nguồn sang dự án

- [Bảng chọn](../../routing/registry.json) có 60 nhánh. Các đoạn trích giữ nội dung theo dòng. Các nhánh biên soạn lại có derived_from. Đối chiếu [ma trận](../source-mapping.md) khi cập nhật.
- Mỗi skill nhận [quy tắc phản biện](../engineering-principles.md) từ công cụ sinh. Chạy `python tools/bindings.py --write` sau khi đã duyệt các thay đổi nguồn và xem lại diff. Bản cài chỉ chứa Markdown đã duyệt, biên nhận và thông báo giấy phép. Dữ liệu, hook và script của plugin gốc nằm ở kho phát triển.
- Tải đầy đủ giúp rà ngữ cảnh và tài liệu phụ nhưng tăng dung lượng clone và chi phí kiểm tra. Để giảm chi phí đọc, chỉ mở một nhánh chính theo điều kiện rồi đọc tài liệu bổ trợ khi thiếu thông tin. Hướng dẫn phản biện bằng văn bản cần kết hợp với test và CI của dự án để kiểm soát những luật có thể tự động hóa.
- [Bộ chọn nhóm](../../tools/validate.py) là danh sách cho phép dùng chung giữa build và cài, giúp bộ cài ba file chạy độc lập với repo. Bản 0.4.0 và cũ hơn dùng cấu hình tám skill ban đầu. Bản 0.5.0 ghi thêm groups trong manifest. Khi đổi gói, yêu cầu xem trước rồi kiểm tra lại biên nhận và khối điều phối.
- Với lệnh `--groups all`, dev-workflow liệt kê các chuyên môn đã cài. Nhóm development cần hai skill thuộc analysis vì workflow tham chiếu chúng. Các nhóm độc lập khác có thể cài riêng. Ví dụ và prompt ở [hướng dẫn](../../HUONG-DAN-SU-DUNG.md#chọn-nhóm-skill).
