"""Đếm số cách chọn ô quà trong trò chơi "Mở hộp may mắn" của ví MoMo."""


from functools import lru_cache


def choose_count_v1(n, k):
    """Số cách chọn k ô khác nhau trong n ô (không kể thứ tự); k < 0 hoặc k > n thì 0.

    Ý tưởng: hệ thức Pascal C(n, k) = C(n-1, k-1) + C(n-1, k), đệ quy thuần.
    Độ phức tạp: O(C(n, k)) lời gọi (cấp số mũ theo n), bộ nhớ phụ O(n) cho call stack.
    """
    if k < 0 or k > n:
        return 0
    # Cơ sở: chọn 0 ô hoặc chọn hết n ô đều đúng 1 cách.
    if k == 0 or k == n:
        return 1
    # Phần ghép: tách theo việc có chọn ô đầu hay không.
    return choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)


def choose_count_v2(n, k):
    """Cùng kết quả với choose_count_v1, cài theo giải pháp thứ hai.

    Ý tưởng: C(n, k) = tích (n - k + i) / i với i = 1..k, chia nguyên ở từng bước
    nên luôn ra số nguyên chính xác (không đi qua số thực).
    Độ phức tạp: O(k) phép nhân/chia số lớn, bộ nhớ phụ O(1).
    """
    if k < 0 or k > n:
        return 0
    # Lấy k nhỏ hơn để vòng lặp ngắn nhất (C(n, k) = C(n, n-k)).
    k = min(k, n - k)
    ket_qua = 1
    for i in range(1, k + 1):
        ket_qua = ket_qua * (n - k + i) // i
    return ket_qua


@lru_cache(maxsize=None)
def prize_message(n, k):
    """Thông báo trên màn hình trò chơi, dùng giải pháp đã chọn."""
    # Bẫy 3: n hoặc k từ 0 trở xuống là dữ liệu trò chơi không hợp lệ.
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."
    # Bẫy 2: cần chọn nhiều ô hơn số ô đang có.
    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."
    # Dùng giải pháp 2 vì O(k) và chạy được với bản đồ lớn (300 ô).
    so_cach = choose_count_v2(n, k)
    return f"Có {so_cach} cách chọn {k} ô trong {n} ô."


if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))
