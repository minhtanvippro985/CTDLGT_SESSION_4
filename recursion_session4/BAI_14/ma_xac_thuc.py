

def otp_value_v1(seed, counter, mod):
    """Nhân tuyến tính từng lần: O(counter) thời gian, O(1) bộ nhớ phụ."""
    if counter < 0:
        return 0
    if mod < 1:
        return 0
    if mod == 1:
        return 0

    seed = seed % mod
    result = 1
    for _ in range(counter):
        result = (result * seed) % mod
    return result


def otp_value_v2(seed, counter, mod):
    """Lũy thừa bình phương nhị phân: O(log counter) thời gian, O(1) bộ nhớ phụ."""
    if counter < 0:
        return 0
    if mod < 1:
        return 0
    if mod == 1:
        return 0

    seed = seed % mod
    result = 1
    while counter > 0:
        if counter % 2 == 1:
            result = (result * seed) % mod
        seed = (seed * seed) % mod
        counter = counter // 2
    return result


def otp_message(seed, counter, mod):
    """Hiển thị mã 6 chữ số; chọn lũy thừa bình phương."""
    if counter < 0:
        return "Bộ đếm không hợp lệ."
    if mod < 1 or mod > 1000000:
        return "Cấu hình thiết bị không hợp lệ."

    value = otp_value_v2(seed, counter, mod)
    return f"Mã xác thực lần {counter}: {value:06d}"


if __name__ == "__main__":
    print(otp_message(7, 3, 1000000))
    print(otp_message(123457, 10, 999983))
    print(otp_message(123457, 0, 999983))
    print(otp_message(5, 4, 1))
    print(otp_message(123457, -1, 999983))
    print(otp_message(123457, 5000, 999983))
    print(otp_message(123457, 1000000000, 999983))