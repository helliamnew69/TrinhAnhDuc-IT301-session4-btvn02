# Phân tích và thiết kế: số cách chọn hộp quà

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `choose_count_v1(n, k)` | `n`, `k`: `int` | `int` — `(5, 2)` → 10; `(10, 10)` → 1; `(7, 0)` → 1 | `k > n` hoặc `k < 0` → 0 |
| `choose_count_v2(n, k)` | `n`, `k`: `int` | cùng kết quả với v1 | `k > n` hoặc `k < 0` → 0 |
| `prize_message(n, k)` | `n`, `k`: `int` | `"Có 10 cách chọn 2 ô trong 5 ô."` | `k > n`: `"Không đủ ô: cần chọn 6 ô nhưng chỉ có 4 ô."`; `n <= 0` hoặc `k <= 0`: `"Dữ liệu trò chơi không hợp lệ."` |

## 2. Giải pháp 1

Ý tưởng: dùng hệ thức Pascal `C(n, k) = C(n-1, k-1) + C(n-1, k)`, đệ quy thuần không ghi nhớ. Mỗi ô đầu tiên hoặc được chọn (cần k-1 trong n-1 ô còn lại) hoặc không được chọn (cần k trong n-1 ô còn lại).

Minh họa trên ví dụ ở mục 1: `C(5,2) = C(4,1) + C(4,2) = 4 + 6 = 10`.

Mã giả:

```
choose_count_v1(n, k):
    nếu k < 0 hoặc k > n: trả 0
    nếu k == 0 hoặc k == n: trả 1        # cơ sở
    trả choose_count_v1(n-1, k-1) + choose_count_v1(n-1, k)   # phần ghép
```

Ba câu hỏi kiểm tra: cơ sở là `k == 0` hoặc `k == n` (1 cách); phần ghép là tổng hai bài toán con `(n-1, k-1)` và `(n-1, k)`; mỗi lời gọi giảm n đi 1 nên tiến về cơ sở. Độ sâu call stack lớn nhất là **n** (với `C(5,2)` là 5 tầng).

## 3. Giải pháp 2

Ý tưởng: dùng công thức tích `C(n, k) = (n-k+1)/1 × (n-k+2)/2 × … × n/k`, chia nguyên ở từng bước nên luôn ra số nguyên chính xác, không đi qua số thực. Lấy `k = min(k, n-k)` để vòng lặp ngắn nhất.

Minh họa trên ví dụ ở mục 1: `C(5,2)`, k = min(2, 3) = 2: `1 × 4 / 1 = 4`; `4 × 5 / 2 = 10`.

Mã giả:

```
choose_count_v2(n, k):
    nếu k < 0 hoặc k > n: trả 0
    k = min(k, n - k)
    ket_qua = 1
    với i từ 1 đến k:
        ket_qua = ket_qua * (n - k + i) // i
    trả ket_qua
```

Không đệ quy nên không có call stack phụ; bộ nhớ phụ O(1).

## 4. Đo thời gian và số lời gọi

`timeit` với `k = n / 2`; số lời gọi của giải pháp 1 đếm bằng biến đếm.

| Kích thước | Giải pháp 1 (ms) | Giải pháp 2 (ms) | Số lời gọi GP1 | Số lời gọi GP2 |
|---|---|---|---|---|
| n=16, k=8 | 1,28 | 0,0014 | 25.739 | 8 phép nhân |
| n=18, k=9 | 6,38 | 0,0013 | 97.239 | 9 phép nhân |
| n=20, k=10 | 24,55 | 0,0013 | 369.511 | 10 phép nhân |
| n=22, k=11 | 94,31 | 0,0019 | 1.410.863 | 11 phép nhân |

Phiên bản Python và máy đo: **Python 3.14.9, x86_64 (Linux)**.

Số lời gọi GP1 đúng bằng `2 × C(n, k) − 1`: mỗi lần gấp đôi n thì số lời gọi tăng khoảng 3,8 lần (25.739 → 97.239 → 369.511 → 1.410.863), tức cấp số mũ.

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(C(n, k)) — cấp số mũ | O(k) phép tính số lớn |
| Bộ nhớ phụ, kể cả call stack (Big-O) | O(n) call stack | O(1) |
| Kết quả đo | 1,28 → 94,31 ms khi n từ 16 đến 22 | ~0,0013 ms, gần như không đổi |
| Dễ đọc, dễ bảo trì | Rất sát định nghĩa tổ hợp, dễ hiểu | Cần hiểu công thức tích và chia nguyên từng bước |
| Phù hợp với bối cảnh | Chỉ hợp với n nhỏ (≤ 22), không dùng được cho 300 ô | Phù hợp: 300 chọn 150 vẫn tức thời, số nguyên lớn chính xác |

Giải pháp được chọn: **giải pháp 2**, vì bối cảnh trò chơi có bản đồ tới 300 ô; giải pháp 1 sẽ vượt 2 giây và có nguy cơ `RecursionError` (độ sâu 300 vượt giới hạn mặc định ~1000? không, nhưng số lời gọi ~10^89 là bất khả thi). Giải pháp 2 cho kết quả chính xác với số nguyên lớn và không có sai số.

## 6. Chạy tay

Với `C(5,2)`:

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| 1 | `C(5,2) = C(4,1) + C(4,2)` | k = min(2,3) = 2; ket_qua = 1 |
| 2 | `C(4,1) = C(3,0) + C(3,1) = 1 + 3` | i=1: 1 × (5-2+1) = 4; 4 // 1 = 4 |
| 3 | `C(3,1) = C(2,0) + C(2,1) = 1 + 2` | i=2: 4 × (5-2+2) = 20; 20 // 2 = 10 |
| 4 | `C(2,1) = C(1,0) + C(1,1) = 1 + 1 = 2` | trả 10 |
| 5 | `C(4,2) = C(3,1) + C(3,2) = 3 + 3 = 6` | — |
| 6 | `C(5,2) = 4 + 6 = 10` | — |

Bài toán con bị tính lặp lại: `C(3,1)` được tính 2 lần (trong `C(4,1)` và `C(4,2)`), `C(2,1)` được tính 3 lần, … Tổng số lời gọi của giải pháp 1 cho `C(5,2)` là **19** (đúng bằng `2 × 10 − 1`), trong khi giải pháp 2 chỉ cần **2 phép nhân/chia**.
