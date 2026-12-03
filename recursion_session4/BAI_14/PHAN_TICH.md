# Phân tích và thiết kế: mã xác thực theo bộ đếm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| otp_value_v1(seed, counter, mod) | seed: int, counter: int >= 0, mod: int >= 1 | seed^counter mod mod, kiểu int trong khoảng 0..mod-1 | counter âm hoặc mod nhỏ hơn 1 hiện được xử lý bằng cách trả về 0 counter = 0 trả về 1 với mod > 1, mod = 1 luôn trả về 0 |
| otp_value_v2 | seed: int, counter: int >= 0, mod: int >= 1 | Cùng kết quả như otp_value_v1, kiểu int trong khoảng 0..mod-1 |  giống otp_value_v1 |
| otp_message(seed, counter, mod) | seed: int, counter: int, mod: int | Chuỗi "Mã xác thực lần C: CCCCCC" với mã 6 chữ số |  "Bộ đếm không hợp lệ.", "Cấu hình thiết bị không hợp lệ." |

## 2. Giải pháp 1



Nhân kết quả liên tiếp counter lần với phần dư của seed theo mod. Mỗi vòng chỉ giữ phần dư của phép nhân nên số trung gian không lớn hơn mod  mod



Với seed = 7, counter = 3, mod = 1.000.000:
1 -> 7 -> 49 -> 343, cuối cùng là 343.

Mã giả:


base = seed mod mod
result = 1
lặp counter lần:
    result = (result  base) mod mod
trả result


Ba câu hỏi kiểm tra (nếu là đệ quy); độ sâu call stack lớn nhất: không áp dụng vì đây không phải đệ quy.

## 3. Giải pháp 2


Dùng lũy thừa bình phương nhị phân. Với từng bit của counter, nếu bit bằng 1 thì nhân bit tương ứng của lũy thừa vào result; sau đó bình phương seed để chuyển sang bit kế tiếp. Mỗi bước làm trên phần dư nên số trung gian


Với 7^3 mod 1.000.000, biểu diễn 3 = 11₂. Thực hiện 7^1, bình phương thành 49, rồi nhân 7^1  7^2 = 343. Kết quả là 343.

Mã giả:


base = seed mod mod
result = 1
trong khi counter > 0:
    nếu counter là lẻ:
        result = (result  base) mod mod
    base = (base  base) mod mod
    counter = counter chia 2 lấy phần nguyên
trả result


không áp dụng vì đây không phải đệ quy.

## 4. Đo thời gian và số lời gọi

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số lời gọi GP1 | Số lời gọi GP2 |
|---|---|---|---|---|
| 100 | 0.1322857 | 0.0293279 | 100 vòng | 7 vòng |
| 200 | 0.2605506 | 0.0246437 | 200 vòng | 8 vòng |
| 400 | 0.7077891 | 0.0304532 | 400 vòng | 9 vòng |
| 800 | 1.5097152 | 0.0306242 | 800 vòng | 10 vòng |
| 1.000.000 | Không đo ở giải pháp chậm theo yêu cầu | 0.0588504 | - | 20 vòng  |
| 1.000.000.000 | Không đo ở giải pháp chậm theo yêu cầu | 0.0881410 | - | 30 vòng  |



## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(counter) phép nhân | O(log counter) vòng, O(log counter) phép nhân theo thứ tự bit |
| Bộ nhớ phụ, kể cả call stack (Big-O) | O(1) | O(1) |
| Kết quả đo |  1.5097152 giây cho 10.000 lần gọi | 0.0881410 giây cho 10.000 lần gọi |
| Dễ đọc, dễ bảo trì |  dễ hiểu,ngắn | cần chú thích |
| Phù hợp với bối cảnh | phù hợp với counter nhỏ  có thể chậm tại 1 tỷ | Rất phù hợp; đáp ứng giới hạn dưới 2 giây ngay cả counter 1 tỷ |

    chọn giải pháp 2 (otp_value_v2) cho otp_message vì độ phức tạp O log countwr, bộ nhớ O(1), được kiểm tra đúng trên hai counter lớn và đo nhanh ở counter tới 1 tỷ.
     giải pháp 1 minh họa rõ cách nhân, nhưng không phù hợp vì thời gian tăng tuyến tính.

## 6. Chạy tay

| Lời gọi / vòng | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Ban đầu | result=1, counter=13 | result=1, base=3, counter=13 |
| Vòng 1 | Nhân 13 -> result=3, còn 12 lần; phép nhân 1 | 13 lẻ: result=13=3; bình phương base=33=9; counter=6; phép nhân 2 |
| Vòng 2 | result=9, còn 11 lần | 6 chẵn: base=99=81; counter=3; phép nhân 1 |
| Vòng 3 | result=27, còn 10 lần | 3 lẻ: result=381=243; base=8181=561 mod 1000; counter=1; phép nhân 2 |
| Vòng 4 | result=81, còn 9 lần | Tiếp 1 lẻ: result=243561=323 mod 1000; base=561561=721 mod 1000; counter=0; phép nhân 2 |
| Tiếp tục lặp cho đến vòng 13 | result=323 ở vòng cuối | Kết thúc vì counter bằng 0 |

 giải pháp 1 có 13 phép nhân 
Giải pháp 2 có 7 phép nhân: 2 ở vòng 13, 1 ở vòng 6, 2 ở vòng 3, 2 ở vòng 1.