"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI."""

from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark


SIZES = (50000, 100000, 200000)


def show_menu():
    """In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def main():
    """Vòng lặp menu; lỗi một thao tác không làm dừng chương trình."""
    prices = make_prices()

    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ")
        except EOFError:
            return

        if choice == "1":
            try:
                value = input("Giá đóng cửa (đồng): ")
                session = add_price(prices, value)
                print(f"Đã thêm phiên {session}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "2":
            try:
                raw_k = input("Số phiên: ")
                k = int(raw_k.strip())
                if k <= 0:
                    raise ValueError("Số phiên phải là số nguyên dương")
                recent, average = recent_average(prices, k)
                if recent:
                    print(", ".join(money(price) for price in recent))
                    print(f"Trung bình {len(recent)} phiên: {money(average)}")
                else:
                    print("Không có dữ liệu giá.")
            except (AttributeError, ValueError):
                print("Lỗi: Số phiên phải là số nguyên dương")
        elif choice == "3":
            trade = best_trade(prices)
            if trade is None:
                print("Không có cách mua bán nào có lãi.")
            else:
                buy, sell, profit = trade
                print(f"Mua phiên {buy}, bán phiên {sell}: lãi {money(profit)} mỗi cổ phiếu.")
        elif choice == "4":
            rows = benchmark(SIZES)
            print("n | best_trade (ms) | getsizeof list giá (byte)")
            previous_ms = None
            for size, milliseconds, list_size in rows:
                ratio = ""
                if previous_ms is not None:
                    ratio = f" (x{milliseconds / previous_ms:.1f})"
                print(f"{size} | {milliseconds:.2f}{ratio} | {list_size}")
                previous_ms = milliseconds
        elif choice == "5":
            print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
