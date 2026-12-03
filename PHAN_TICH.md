Phân tích và thiết kế định dạng số tiền trên biên lai MoMo

Đầu vào và đầu ra

format_money nhận amount kiểu int và trả về chuỗi kiểu str. Hàm đặt dấu chấm giữa các nhóm ba chữ số tính từ phải sang. Nhóm đầu có từ một đến ba chữ số, còn mỗi nhóm sau có đủ ba chữ số. Với 1234567, kết quả là 1.234.567. Với 0, 7 hoặc 950, kết quả giữ nguyên các chữ số. Với 1005 và 1000005, các nhóm có số 0 ở đầu được giữ đủ thành 1.005 và 1.000.005. Số âm có đúng một dấu trừ ở đầu, chẳng hạn -999 và -1.500.000. Số lớn như 2500000000 được tách thành 2.500.000.000.

receipt_line nhận name kiểu str và amount kiểu int, trả về một dòng biên lai kiểu str. Hàm tách tên theo khoảng trắng rồi nối các từ bằng một dấu cách, sau đó gọi format_money và thêm ký hiệu đ. Tên có khoảng trắng thừa ở đầu, cuối hoặc giữa các từ được chuẩn hóa. Tên rỗng hoặc chỉ có khoảng trắng được thay bằng Không rõ người nhận. Các trường hợp số dưới 1.000, nhóm có số 0 ở đầu, số âm và số rất lớn dùng chung kết quả từ format_money.

Ba câu hỏi về đệ quy

Trường hợp cơ sở của format_money là 0 ≤ amount < 1000. Hàm trả về str(amount) vì số tiền lúc này chỉ có một nhóm chữ số.

Để ghép kết quả, lấy phần đầu bằng amount // 1000 rồi gọi đệ quy để định dạng phần đó. Tính ba chữ số cuối bằng amount % 1000. Thêm ba số 0 ở trước chuỗi phần dư rồi lấy đúng ba ký tự cuối. Cuối cùng, nối phần đầu đã định dạng, một dấu chấm và nhóm ba chữ số cuối.

Mỗi lần gọi với amount ≥ 1000, phép chia nguyên cho 1000 bỏ đi ba chữ số cuối. Đối số nhỏ hơn đối số trước và cuối cùng nằm trong khoảng từ 0 đến 999. receipt_line gọi format_money một lần và không tự gọi lại chính nó.

Chạy tay format_money(1005000)

amount = 1005000. Phần đầu là 1005, phần dư là 0 nên nhóm cuối là 000. Gọi format_money(1005).

amount = 1005. Phần đầu là 1, phần dư là 5 nên nhóm cuối là 005. Gọi format_money(1).

amount = 1. Đây là trường hợp cơ sở nên hàm trả về 1. Lời gọi này không tách thêm phần đầu hoặc nhóm cuối.

Khi quay lên lời gọi với amount = 1005, ghép 1 với dấu chấm và 005, trả về 1.005.

Khi quay lên lời gọi với amount = 1005000, ghép 1.005 với dấu chấm và 000, trả về 1.005.000.

Cách viết nhanh nối trực tiếp str(amount % 1000). Ở bước 1005, phần dư 5 trở thành 5 thay vì 005 nên chuỗi trung gian là 1.5. Ở bước 1005000, phần dư 0 trở thành 0 thay vì 000 nên kết quả cuối là 1.5.0.

Xử lý số âm

Kiểm tra dấu trước khi tách nhóm. Khi amount âm, gọi format_money với -amount rồi ghép dấu trừ vào đầu chuỗi nhận được. Các bước chia và lấy dư chỉ xử lý trị tuyệt đối. Nếu chia trực tiếp một số âm theo quy tắc chia nguyên của Python, chẳng hạn -1005 // 1000 = -2 và -1005 % 1000 = 995, các phần thu được không còn là các nhóm chữ số của 1005.

Số lời gọi và giới hạn đệ quy

Gọi d là số chữ số của trị tuyệt đối, với 0 có một chữ số. Số không âm cần ceil(d/3) lời gọi format_money tính cả lời gọi ban đầu, tương ứng với ceil(d/3) − 1 lần tự gọi. Số âm cần thêm một lời gọi để chuyển sang trị tuyệt đối. Số tiền hàng tỷ có 10 chữ số nên chỉ cần bốn lời gọi với số dương và năm lời gọi với số âm cùng độ lớn.

Phiên bản Python dùng để kiểm tra có giới hạn đệ quy là 1.000. Số tiền thông thường chỉ cần vài lời gọi. Với số nguyên có cỡ vài nghìn chữ số, số lời gọi có thể chạm giới hạn và gây RecursionError. Số khung gọi đã dùng trước khi vào hàm cũng ảnh hưởng đến ngưỡng thực tế.

So sánh với cách chuyển sang str trước

Có thể tách dấu, chuyển toàn bộ trị tuyệt đối thành chuỗi rồi dùng vòng lặp lấy các nhóm ba ký tự từ phải sang, sau đó nối các nhóm bằng dấu chấm. Cách này chỉ cần vòng lặp. Ưu điểm là không phụ thuộc vào giới hạn đệ quy. Nhược điểm là phải tạo trước chuỗi thập phân của toàn bộ số tiền. Cách chia cho 1000 chỉ chuyển từng nhóm tối đa ba chữ số thành chuỗi.

Bảng kiểm thử

Đầu vào | Mong đợi tính tay | Kết quả chạy thật

format_money(0) | 0 | 0

format_money(7) | 7 | 7

format_money(950) | 950 | 950

format_money(1005) | 1.005 | 1.005

format_money(1000005) | 1.000.005 | 1.000.005

format_money(1005000) | 1.005.000 | 1.005.000

format_money(-999) | -999 | -999

format_money(-1500000) | -1.500.000 | -1.500.000

format_money(2500000000) | 2.500.000.000 | 2.500.000.000

receipt_line với tên Nguyễn Văn An có khoảng trắng thừa và số tiền 1005000 | Chuyển tiền cho Nguyễn Văn An: 1.005.000đ | Chuyển tiền cho Nguyễn Văn An: 1.005.000đ

receipt_line với tên gồm ba dấu cách và số tiền 20000 | Chuyển tiền cho Không rõ người nhận: 20.000đ | Chuyển tiền cho Không rõ người nhận: 20.000đ

receipt_line với tên rỗng và số tiền -1500000 | Chuyển tiền cho Không rõ người nhận: -1.500.000đ | Chuyển tiền cho Không rõ người nhận: -1.500.000đ

Độ phức tạp thời gian

Số mức đệ quy là O(d). Tại mỗi mức, việc nối chuỗi sao chép phần đầu đã định dạng sang chuỗi mới. Độ dài các phần đầu tăng dần khi quay lên, nên tổng số ký tự được sao chép là O(d²). Với số nguyên nhiều chữ số, chia và lấy dư cho 1000 cũng có chi phí tăng theo độ dài số đang xử lý. Do đó thời gian của cách cài đặt này là O(d²).

Nếu n là trị tuyệt đối của số tiền và n ≥ 1, d = floor(log10(n)) + 1. Vì vậy cùng độ phức tạp có thể ghi là O((1 + log n)²), thường viết O((log n)²) khi n lớn. Cách thứ nhất tính theo độ dài đầu vào, còn cách thứ hai tính theo giá trị số tiền. Trường hợp n = 0 chỉ mất thời gian hằng số.
