"""Tra cứu giao dịch theo mã cho tổng đài chăm sóc khách hàng ví MoMo."""


def normalize(code):
    """Có sẵn. Chuẩn hóa mã giao dịch: bỏ khoảng trắng hai đầu, đổi sang chữ in hoa."""
    return code.strip().upper()


def find_transaction(codes, target, index=0):
    """Vị trí (bắt đầu từ 0) của giao dịch đầu tiên, tính từ vị trí index, có mã bằng target sau khi chuẩn hóa; không có thì -1."""
    # Trường hợp cơ sở: đã duyệt hết danh sách.
    if index >= len(codes):
        return -1

    normalized_target = normalize(target)

    # Ghép kết quả: kiểm tra phần tử hiện tại trước phần còn lại.
    if normalize(codes[index]) == normalized_target:
        return index
    return find_transaction(codes, target, index + 1)


def count_matches(codes, target, index=0):
    """Số giao dịch, tính từ vị trí index, có mã bằng target sau khi chuẩn hóa."""
    # Trường hợp cơ sở: đã duyệt hết danh sách.
    if index >= len(codes):
        return 0

    normalized_target = normalize(target)

    # Ghép kết quả: cộng 1 nếu phần tử hiện tại khớp rồi cộng phần còn lại.
    matches_here = 1 if normalize(codes[index]) == normalized_target else 0
    return matches_here + count_matches(codes, target, index + 1)


def search_message(codes, target):
    """Thông báo cho nhân viên tổng đài."""
    normalized_target = normalize(target)
    if normalized_target == "":
        return "Mã giao dịch trống, vui lòng nhập lại."

    position = find_transaction(codes, normalized_target)
    if position == -1:
        return f"Không tìm thấy giao dịch {normalized_target}."

    duplicate_count = count_matches(codes, normalized_target)
    if duplicate_count > 1:
        return (
            f"Tìm thấy {normalized_target} ở dòng {position + 1} "
            f"(mã xuất hiện {duplicate_count} lần, cần kiểm tra trùng)."
        )
    return f"Tìm thấy {normalized_target} ở dòng {position + 1}."


if __name__ == "__main__":
    codes = ["MM2401", " mm2402", "MM2403 ", "MM2402", "MM2405"]
    print(search_message(codes, "MM2403"))
    print(search_message(codes, "mm2405 "))
    print(search_message(codes, "MM2402"))
    print(search_message(codes, "MM9999"))
    print(search_message([], "MM2401"))
    print(search_message(codes, "   "))