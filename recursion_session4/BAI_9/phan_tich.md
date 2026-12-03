# Phân tích và thiết kế: tra cứu giao dịch theo mã

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| find_transaction | list  mặc định 0 |bắt đầu từ 0 của mã khớp đầu tiên;  | index >= len(codes) hoặc không có mã khớp: -1; danh sách rỗng: -1 |
| count_matches | list chuỗi số nguyên, mặc định 0 | Số lần mã chuẩn hóa khớp từ index trở đi; ví dụ MM2402 trong CODES có 2 lần | Không có mã khớp hoặc danh sách rỗng 0 |
| search_message |  list , chuỗi | Tìm thấy duy nhất gồm mã chuẩn hóa và dòng đánh số từ 1 | Mã chỉ có khoảng trắng: thông báo mã trống, không tìm |

## 2. Ba câu hỏi kiểm tra

| Câu hỏi | find_transaction | count_matches |
|---|---|---|
| Cơ sở | Nếu index >= len(codes), trả về -1 vì đã duyệt hết danh sách | Nếu index >= len(codes), trả về 0 vì không còn giao dịch để cộng |
| Phần ghép | Nếu phần tử hiện tại khớp thì trả về index; nếu không khớp thì dùng kết quả của lời gọi index + 1 |  matches_here là 0 hoặc 1, rồi cộng kết quả đếm của lời gọi index + 1 |
| Tiến về cơ sở | tăng index thêm 1, nên số phần tử còn lại giảm dần đến hết | tăng index thêm 1, nên số phần tử còn lại giảm dần đến hết |

## 3. Cắt list và truyền vị trí

| Cách | Số phần tử bị sao chép với n giao dịch |
|---|---|
| codes[1:] | Tổng (n-1) + (n-2) + ... + 1 + 0 = n(n-1)/2 phần tử |
| index | 0 phần tử; không tạo bản sao list |

## 4. Chạy tay find_transaction(["A", "B", "C"], "C")

| Lời gọi | index | Kiểm tra tại vị trí | Kết quả |
|---|---:|---|---|
| 1 | 0 | A không khớp C | Gọi tiếp |
| 2 | 1 | B không khớp C | Gọi tiếp |
| 3 | 2 | C khớp C | Trả về 2 |
| Quay về lời gọi 2 | 1 | Nhận kết quả nhỏ hơn | Trả về 2 |
| Quay về lời gọi 1 | 0 | Nhận kết quả nhỏ hơn | Trả về 2 |

## 5. Call stack khi tìm ở dòng 600; trường hợp 5.000 giao dịch

Khi tìm mã ở dòng 600, lời gọi theo index là find_transaction(codes, target, 0), ..., 599, rồi lần gọi cơ sở index = 600. Có khoảng 601 khung call stack tính cả cơ sở. Hàm tìm được tại khung index = 599 và giá trị 599 được trả lên lần lượt qua các khung trước

 Với 5000 giao dịch, đệ quy theo chỉ số có thể gặp recursionerror khi còn rất sâu, ngay cả nếu không cắt list. 
 dùng cơ chế lặp cho dữ liệu cực dài, tăng setrecursionlimit chỉ trong trường hợp cần kiểm soát rõ ràng  hoặc chia bài toán thành ngưỡng nhỏ hơn

## 6. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| find_transaction | O(n): duyệt tối đa n giao dịch; chuẩn hóa hai chuỗi ở phần kiểm tra | O(n): n call frame trên call stack |
| count_matches | O(n): duyệt toàn bộ các phần tử cần xét | O(n): n call frame trên call stack |
| search_message | O(n): gọi find_transaction O(n) rồi count_matches O(n) | O(n): call stack của mỗi hàm đệ quy lần lượt, không cộng dồn hai ngăn xếp |

search_message thực hiện tối đa n + 1 lời gọi cho tìm vị trí và tối đa n + 1 lời gọi cho đếm, nên tổng tối đa khoảng 2n + 2 lời gọi 

## 7. Bộ dữ liệu thử

Số dòng trong kết quả dùng đánh số bắt đầu từ 1.

| STT | Mục đích / đầu vào | Kết quả tính tay | Kết quả chạy thật |
|---|---|---|---|
| 1 | Viết thường, thừa khoảng trắng: CODES, "mm2405 " | Tìm thấy MM2405 ở dòng 5. | Tìm thấy MM2405 ở dòng 5. |
| 2 | Mã trùng: CODES, "MM2402" | Tìm thấy MM2402 ở dòng 2  | Tìm thấy MM2402 ở dòng 2  |
| 3 | Không tìm thấy: CODES, "MM9999" | Không tìm thấy giao dịch MM9999. | Không tìm thấy giao dịch MM9999. |
| 4 | Danh sách rỗng: [], "MM2401" | Không tìm thấy giao dịch MM2401.; find=-1, count=0 | Không tìm thấy giao dịch MM2401.; find=-1, count=0 |
| 5 | Mã trống: CODES, "   " | Mã giao dịch trống, vui lòng nhập lại. | Mã giao dịch trống, vui lòng nhập lại. |
| 6 | Dòng cuối: 600 mã, tìm "MM00599" | find_transaction=599; dòng 600 | find_transaction=599; dòng 600 |
| 7 | Tìm từ index: CODES, "MM2402", index=3 | Vị trí thứ 3  là 3 | find_transaction=3 |
| 8 | Mã không trùng: CODES, "MM2403" | Tìm thấy MM2403 ở dòng 3.; count=1 | Tìm thấy MM2403 ở dòng 3.; count=1 |
