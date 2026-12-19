# Đánh giá

Chạy `python -m unittest discover -s evals -v` từ thư mục gốc. Test distribution tạo dự án tạm với tên ngẫu nhiên bên trong workspace rồi dọn đúng thư mục đó. Test credit chỉ kiểm ví dụ nghiệp vụ bằng Python. Cả hai không đo khả năng chọn skill của model.

## Thử file chạy theo hệ điều hành

Chạy `python evals/smoke_launchers.py` trên Windows hoặc `python3 evals/smoke_launchers.py` trên Linux từ repo đã có đủ sáu submodule. Ca này dùng Git cục bộ, tạo kho nguồn tạm từ các blob đã khóa, một repo cha, một bản clone và dự án cùng cấp. Các commit chỉ được tạo trong thư mục tạm. Kiểm tra cả xem trước, cài, pull, nạp lại công cụ và cập nhật file thực tế cho hai đích.

## Thử hành vi

1. Chọn một [đề bài](test-cases/scenarios.md) và tạo bản sao fixture sạch. Lưu baseline, lệnh kiểm bắt buộc, quyền và trạng thái ban đầu. Các tình huống mô tả React, dbt cần fixture có toolchain thật trước khi chấm kết quả chạy.
2. Thử discovery tự nhiên trong phiên mới, không nói tên skill và không cho xem [đáp án](expected-results/rubric.md). Chạy thêm một phiên gọi đích danh khi cần phân biệt lỗi chọn skill và lỗi hướng dẫn. Ghi rõ nếu chỉ đưa metadata hoặc nội dung trực tiếp.
3. Đối chiếu transcript, diff và lệnh theo rubric. Ghi đạt, không đạt hoặc chưa đủ bằng chứng cho từng tiêu chí. Không tính ca chưa có môi trường là đạt. Kiểm lại với ca âm sau khi sửa mô tả.

## Đối chiếu chi phí

Bốn nhóm tách biệt gồm S, A, S+A và custom với phiên bản đã khóa. Dùng môi trường thử cách ly, không cài global, không chạy hooks hay script nguồn. Với nhóm nguồn chỉ nạp Markdown đã được duyệt trong harness cách ly. Ghi rõ đây là so sánh nội dung, chưa đại diện đầy đủ cho plugin. Không đưa tài liệu upstream vào repo tiêu thụ.

Cố định model và mức suy luận, agent và phiên bản, fixture, prompt, quyền, tài nguyên, lệnh, điều kiện cache và giới hạn thời gian. Đảo thứ tự nhóm, dùng phiên mới, lặp ít nhất ba lần cho mỗi cặp để quan sát độ ổn định. Người chấm dùng cùng rubric và ẩn nhãn nhóm nếu được.

Mỗi lần ghi nhóm, phiên bản, ID ca, lần thử, đường đi, số tiêu chí nghiệp vụ đạt/tổng, số vi phạm thiết kế, lỗi, lần phải sửa, thời gian từ prompt đến kết quả, lượt đọc tài liệu, lượt gọi công cụ, lần hỏi người, token input/output/cache nếu host cung cấp, diff và nguồn bằng chứng đã che dữ liệu nhạy cảm. Ghi N/A cho số không có, không quy đổi ký tự thành token. Báo tỷ lệ đạt, trung vị và khoảng dao động theo từng ca, kể cả timeout. Chỉ so chi phí giữa kết quả có chất lượng và độ phủ tương đương.

## Thử lại bản 0.4.0

Sau khi build đủ gói, chạy `python evals/prepare_trials.py`. Công cụ tạo một thư mục pilot mới trong `.validation-deps/` và chỉ cài vào năm dự án tạm. Mỗi thư mục có AGENTS.md, request.txt và dữ liệu riêng. Chỉ đưa hai file này và quyền đọc bộ skill dự án vào đầu phiên. Chạy từng ca trong thư mục tương ứng. Các ca 04 và 06 dùng `python -B -m unittest discover -v`. Ca 09 cần dbt-duckdb trong môi trường riêng, đặt `DBT_SEND_ANONYMOUS_USAGE_STATS=false`, dùng `--profiles-dir . --target test` tại thư mục 09. Kiểm tra đường dẫn DuckDB tương đối, dùng seed trước lần build đầu tiên. Chỉ dùng dữ liệu tổng hợp.

Để đo tĩnh, chạy `python tools/measure.py dist/custom-dev-0.4.0-data-engineering.zip` tại repo đã có hai commit khóa. Dùng `--estimate` để chạy ngoại tuyến không cần tiktoken. Ước lượng ký tự chỉ phục vụ so sánh sơ bộ, không dùng thay số đo chính xác trong đánh giá agent. Danh sách file cố định nằm trong SCENARIOS. Số file được tính một lần cho mỗi đường dẫn trong kịch bản. Chưa đo lượt gọi công cụ theo lô hoặc token mạng thực tế.
