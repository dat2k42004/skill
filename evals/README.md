# Đánh giá

Chạy `python -m unittest discover -s evals -v` từ thư mục gốc. Test distribution tạo dự án tạm với tên ngẫu nhiên bên trong workspace rồi dọn đúng thư mục đó. Test credit chỉ kiểm ví dụ nghiệp vụ bằng Python. Cả hai không đo khả năng chọn skill của model.

## Thử hành vi

1. Chọn một [đề bài](test-cases/scenarios.md) và tạo bản sao fixture sạch. Lưu baseline, lệnh kiểm bắt buộc, quyền và trạng thái ban đầu. Các tình huống mô tả React, dbt cần fixture có toolchain thật trước khi chấm kết quả chạy.
2. Thử discovery tự nhiên trong phiên mới, không nói tên skill và không cho xem [đáp án](expected-results/rubric.md). Chạy thêm một phiên gọi đích danh khi cần phân biệt lỗi chọn skill và lỗi hướng dẫn. Ghi rõ nếu chỉ đưa metadata hoặc nội dung trực tiếp.
3. Đối chiếu transcript, diff và lệnh theo rubric. Ghi đạt, không đạt hoặc chưa đủ bằng chứng cho từng tiêu chí. Không tính ca chưa có môi trường là đạt. Kiểm lại với ca âm sau khi sửa mô tả.

## Đối chiếu chi phí

Bốn nhóm tách biệt gồm S, A, S+A và custom với phiên bản đã khóa. Dùng môi trường thử cách ly, không cài global, không chạy hooks hay script nguồn. Với nhóm nguồn chỉ nạp Markdown đã được duyệt trong harness cách ly. Ghi rõ đây là so sánh nội dung, chưa đại diện đầy đủ cho plugin. Không đưa tài liệu upstream vào repo tiêu thụ.

Cố định model và mức suy luận, agent và phiên bản, fixture, prompt, quyền, tài nguyên, lệnh, điều kiện cache và giới hạn thời gian. Đảo thứ tự nhóm, dùng phiên mới, lặp ít nhất ba lần cho mỗi cặp để quan sát độ ổn định. Người chấm dùng cùng rubric và ẩn nhãn nhóm nếu được.

Mỗi lần ghi nhóm, phiên bản, ID ca, lần thử, đường đi, số tiêu chí nghiệp vụ đạt/tổng, số vi phạm thiết kế, lỗi, lần phải sửa, thời gian từ prompt đến kết quả, lượt đọc tài liệu, lượt gọi công cụ, lần hỏi người, token input/output/cache nếu host cung cấp, diff và nguồn bằng chứng đã che dữ liệu nhạy cảm. Ghi N/A cho số không có, không quy đổi ký tự thành token. Báo tỷ lệ đạt, trung vị và khoảng dao động theo từng ca, kể cả timeout. Chỉ so chi phí giữa kết quả có chất lượng và độ phủ tương đương.
