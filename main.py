"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")

def input_money(deposite, rate_bp):
    deposite_normalization = parse_money(deposite)
    rate_bp_normalization = parse_rate(rate_bp)

    print(f"Đã lưu: gửi {money(deposite_normalization)}, lãi {rate_bp_normalization // 100}.{rate_bp_normalization % 100:02d}%/năm.")
    return deposite_normalization, rate_bp_normalization

def read_count(prompt, low, high, message):
    try:
        new_prompt = input(prompt)
    except ValueError:
        raise ValueError(message)
    if new_prompt.isdigit() and low <= int(new_prompt) <= high:
        return int(new_prompt)
    raise ValueError(message)


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    deposite = None
    rate = None

    while True:

        show_menu()

        menu = input("Chọn chức năng (1-5): ")
        match(menu):
            case "1":
                try:
                    raw_deposite = input("Tiền gửi (đồng): ")
                    raw_rate = input("Lãi suất (%/năm): ")
                    deposite, rate = input_money(raw_deposite, raw_rate)
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "2":
                if deposite is None or rate is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                    continue

                try:
                    months = read_count("Số tháng: ", 1, 600, "Số tháng phải là số nguyên từ 1 đến 600")
                    print(f"Sau {months} tháng: {money(balance_after(deposite, rate, months))}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "3":
                if deposite is None or rate is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                    continue

                try:
                    raw_target = input("Mục tiêu: ")
                    target = parse_money(raw_target)
                    print(f"Cần {months_to_reach(deposite, rate, target)} tháng để đạt {money(target)}.")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "4":
                if deposite is None or rate is None:
                    print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                    continue

                try:
                    years = read_count("Số năm: ", 1, 50, "Số năm phải là số nguyên từ 1 đến 50")
                    result = yearly_table(deposite, rate, years)
                    for index, amount in enumerate(result, start=1):
                        print(f"Năm {index}: {money(amount)}")
                except ValueError as error:
                    print(f"Lỗi: {error}")
            case "5":
                print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
