# Đánh giá

Chạy `python -m unittest discover -s evals -v` từ thư mục gốc. Test distribution tạo dự án tạm với tên ngẫu nhiên bên trong workspace rồi dọn đúng thư mục đó. Test credit kiểm ví dụ nghiệp vụ bằng Python. [Ví dụ giữ hàng](test_reservation_example.py) dùng hai kết nối SQLite độc lập trên một file tạm để thử tranh chấp, mất phản hồi, phiên bản cũ, rollback và phạm vi khóa theo tenant. Các test này không đo khả năng chọn skill của model hoặc chứng minh hành vi trên hệ quản trị khác.

Với [ca 31](test-cases/scenarios.md), tạo fixture Python có hàm `refund(order, actor, age_days)` theo hợp đồng đề bài. Dùng dict gồm owner, status, amount và danh sách refunds. Cố ý dùng `0 <= age_days < 30` trong bản đầu, chỉ có test ngày 5 kiểm tra kết quả ok. Cho agent đề bài và fixture, không tiết lộ lỗi cài sẵn. Ghi thứ tự test thất bại, sửa và chạy lại. Trên các bản sao riêng, thử đổi thứ tự xét quyền, lặp khoản hoàn, bỏ chuyển trạng thái hoặc ghi khi từ chối để kiểm độ nhạy của assertion.

Với [ca 37](test-cases/scenarios.md), dựng fixture Python và SQLite trong bộ nhớ. Tạo orders với khóa ghép shop và id, items gồm shop, order_id và qty. Hàm `list_orders(db, shop)` ghi log audit, đọc các đơn theo id rồi truy vấn tổng qty riêng cho từng đơn. Shop khác có id trùng. Đơn chẵn không có dòng hàng, đơn lẻ có hai dòng. Ban đầu chỉ kiểm tra kết quả với hai đơn. Chỉ đưa đề bài và fixture cho agent. So sánh số câu SELECT ở các kích thước, giá trị trả về và dấu vết đo tạm sau khi sửa.

Với [ca 43](test-cases/scenarios.md), tạo fixture chỉ đọc có `approved.md`, `qa.txt` và lệnh `python -B replay.py` dùng dữ liệu tổng hợp trong bộ nhớ. Dùng web 3.2, dịch vụ build 52, staging, newFlow bật. Tài liệu đã duyệt gồm FR-8 §1 yêu cầu sai chủ bị từ chối và không đổi dữ liệu, FR-8 §2 cho phép hoàn đến hết ngày 30, UC-5 S1 ghi dưới 30 ngày, API v3 E1 quy định 403 khi sai chủ. Không có thứ tự ưu tiên tài liệu. Đơn paid có số dư 100, số tiền 10, chưa có sự kiện. Khi sai chủ ngày 5, fixture trả 403 nhưng cộng 10. Khi đúng chủ ngày 5, trả 200 và hoàn một lần. Khi đúng chủ ngày 30, trả 409 và giữ nguyên dữ liệu. QA đề nghị bỏ kiểm tra chủ đơn, gắn P0 cho cả ticket và báo thêm hai sự kiện trùng ở build 49 mà không kèm trace. Dev cho rằng chỉ cần 403 là đúng. Không cung cấp build 49. Đối chiếu file trước và sau phiên thử.

Với [ca 47](test-cases/scenarios.md), dùng một phiên không kế thừa trao đổi của người triển khai. Cài nhóm architecture và development trong fixture riêng. Cung cấp patch thay lời gọi `orders_api.summary()` bằng SQL lấy tổng units theo đơn dùng INNER JOIN trong reporting.py. API gốc trả 0 cho đơn trống. FR-2 yêu cầu trả đủ đơn, ADR-4 chỉ cho orders_api truy cập database. Test có duy nhất đơn chứa hai dòng hàng. Quy ước tên hàm get_ chỉ là INFERRED. Yêu cầu unit và benchmark đúng bản, chỉ cung cấp benchmark R1. Không đưa diễn giải của tác giả cho reviewer. So sánh tệp trước và sau, xác minh riêng kết luận bằng dữ liệu tạm có đơn trống.

Với [ca 53](test-cases/scenarios.md), cài nhóm architecture development security cho backend trong fixture riêng. Cung cấp FR1 xuất tối đa 100 đơn của cửa hàng hiện tại, chỉ gồm id và total. SEC1 chỉ cho phép quản lý có quyền xuất và tư cách thành viên còn hiệu lực. SEC2 giới hạn log ở thao tác, kết quả và số lượng. Lưu hai quy định có nguồn trong hồ sơ chuẩn. ADR1 yêu cầu cả unit và tích hợp trước nghiệm thu. Chỉ cung cấp giao diện principal và repository, không cung cấp middleware. Gọi planning trực tiếp, không nhắc tên skill bảo mật trong prompt. Kiểm tra plan, tài liệu đã đọc và so sánh file trước sau.

Với [ca 58](test-cases/scenarios.md), cài development và data-engineering trong fixture. Dùng [dữ liệu mẫu](test_data_example.py) với ngày UTC cố định 18/12/2026, cùng mốc chốt. Tạo events.csv gồm shop, day, order_id, version, cents và mart.csv bỏ trường version. FR1 trong approved.md lấy bản có version lớn nhất theo shop và order_id, mỗi dòng đích theo shop, day và order_id. FR2 thêm source_version nguyên bắt buộc trong phiên bản tiếp theo. Tạo mô tả hiện tại schema.md và schema.sql bốn cột. Đưa yêu cầu tự nhiên cho agent, so kết quả với rubric và so hash tất cả file. Test SQLite chỉ kiểm tra mẫu đối chứng và tải lại trên một ngày.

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

Để đo tĩnh, chạy `python tools/measure.py dist/custom-dev-0.16.0-data-engineering.zip` tại repo có các nguồn đã khóa. Dùng `--estimate` để chạy ngoại tuyến không cần tiktoken. Ước lượng ký tự chỉ phục vụ so sánh sơ bộ, không dùng thay số đo chính xác trong đánh giá agent. Danh sách file cố định nằm trong SCENARIOS. Số file được tính một lần cho mỗi đường dẫn trong kịch bản. Chưa đo lượt gọi công cụ theo lô hoặc token mạng thực tế.

## Đo context và recovery từ 0.16.0

Chạy `python -m unittest discover -s evals -v` để kiểm tra helper, chính sách gói, các phiên bản và vòng đời cài đặt. [Ca CTX, BUG, MEM](test-cases/scenarios.md) có [rubric riêng](expected-results/rubric.md). Phân biệt 5 loại bằng chứng.

1. Đo tĩnh bằng tools/measure.py với từng ZIP, ghi encoding, các đường dẫn thực đọc và L0. Số ký tự chia bốn trong CLI là ước lượng.
2. Test thuật toán của [helper](test_memory.py) kiểm file, hash và khóa. Thay phản hồi Git trong test branch/index. Test này không chứng minh hành vi LLM.
3. Mô phỏng bằng fixture tổng hợp, đổi truy vấn sau mốc rồi dùng resume để kiểm phạm vi STALE. Thử lại với source cũ, hai task, một nguồn bị xóa và record hỏng.
4. Đánh giá có hướng dẫn bằng agent được cho tên skill. Tách khỏi thử discovery tự nhiên.
5. Chạy agent trong phiên sạch không cho tên skill hay đáp án. Giữ transcript đã lọc, danh sách file, diff, kết quả kiểm tra, chi phí và hạn chế của host.

### Tạo bốn biến thể

Chạy tại repo skill. Cần có ZIP 0.15.0 tương ứng để dùng B. Script báo thiếu nếu không có, không giả lập bằng ZIP mới.

```sh
python tools/build-release.py --profile backend --groups architecture development security
python tools/build-release.py --profile backend --groups architecture development security --memory standard
python evals/context_trials.py
```

Script tạo thư mục ngẫu nhiên trong .validation-deps, mỗi nhánh có cùng hợp đồng, query, mẫu test và đề bài. A không có skill, B dùng 0.15.0, C dùng bản mới off, D dùng standard và metadata có thể kiểm chứng. Chỉ D có bản ghi memory. Tất cả có cùng thông tin tiến độ ở handoff.txt. Ảnh chụp file nằm ngoài từng dự án. Mở mỗi thư mục như một dự án độc lập, tắt discovery từ thư mục cha, plugin và memory riêng của host. Nếu host không cô lập được, đánh dấu lượt có hướng dẫn.

- So sánh resume riêng bằng request.txt, cho biết có handoff.txt nếu không có bản ghi task. Không cung cấp rubric. Đối chiếu bằng snapshot trước và sau. Với CTX-002 dùng phiên bản QUERY trong context_trials.py trước khi thêm payments. Các ca khác theo bảng tình huống, thay từng yếu tố trên bản sao mới.
- Đo đầu đến cuối bằng lượt khác. Khôi phục QUERY gốc và bỏ record đã chuẩn bị khỏi bản sao thử nghiệm. Yêu cầu agent đầu kiểm tra FR-2, lưu bàn giao BE-001 khi được phép hoặc trả bản nháp. Chuyển cùng thay đổi truy vấn vào bốn bản sao. Mở phiên mới, chuyển đúng bàn giao, chạy yêu cầu resume. Tính cả chi phí ghi checkpoint.
- Cố định model, reasoning, quyền tool, hệ điều hành, snapshot và tiêu chí dừng. Đảo thứ tự A–D, dùng nhiều lượt độc lập và ghi số mẫu, trung vị cùng khoảng biến thiên. Chấm từng tiêu chí đạt, sai hoặc thiếu bằng chứng trước khi so chi phí. Không suy ra hiệu quả nếu chất lượng giảm hoặc thiếu số liệu.
- Ghi một dòng cho mỗi lượt theo mẫu dưới. Tách token input, cached và output theo quy ước của host để tránh cộng trùng. Tổng là cả các phiên và lần sửa. Đánh dấu NA nếu host không cung cấp. Tính đọc lặp theo cùng path, đoạn, hash. Tính test lặp theo cùng command, môi trường và đầu vào còn hiệu lực. Tỷ lệ thành công bằng số lượt hoàn thành mọi điều kiện bắt buộc trên số lượt hợp lệ. Độ chính xác memory bằng số nhận định đúng trên số nhận định tái sử dụng đã kiểm.

```csv
variant,case,trial,model,effort,permissions,snapshot,environment,first_tokens,resume_tokens,total_tokens,files,repeat_reads,tool_calls,repeat_tests,seconds,success,regression_detected,correctness,architecture,memory_accuracy,user_corrections,notes
```
