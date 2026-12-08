"""Nghiệp vụ theo dõi giá đóng cửa một mã cổ phiếu trên SSI iBoard."""

import sys
import timeit


SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]


def make_prices():
    """Có sẵn. Trả về bản sao giá 10 phiên mẫu của mã FPT."""
    return SAMPLE[:]


def make_big_prices(n):
    """Có sẵn. Giá giả lập n phiên."""
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    """Có sẵn. 103500 -> "103.500đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    """Thêm một giá hợp lệ vào cuối danh sách và trả về số phiên mới."""
    try:
        value = int(text.strip())
    except (AttributeError, ValueError):
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")

    if not 1000 <= value <= 10_000_000:
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")
    prices.append(value)
    return len(prices)


def recent_average(prices, k):
    """Trả về k giá gần nhất và trung bình làm tròn xuống."""
    if k <= 0:
        raise ValueError("Số phiên phải là số nguyên dương")
    recent = prices[-k:]
    if not recent:
        return [], None
    return recent, sum(recent) // len(recent)


def best_trade(prices):
    """Tìm giao dịch có lãi lớn nhất bằng một lượt duyệt, bộ nhớ phụ O(1)."""
    if len(prices) < 2:
        return None

    min_price = prices[0]
    min_index = 1
    best = None

    # Mỗi giá hiện tại là giá bán; min_price chỉ đến từ phiên trước đó.
    for sell_index in range(1, len(prices)):
        profit = prices[sell_index] - min_price
        if profit > 0 and (best is None or profit > best[2]):
            best = (min_index, sell_index + 1, profit)
        if prices[sell_index] < min_price:
            min_price = prices[sell_index]
            min_index = sell_index + 1
    return best


def benchmark(sizes, number=5):
    """Đo thời gian best_trade (ms) và kích thước riêng của list giá."""
    rows = []
    for size in sizes:
        prices = make_big_prices(size)
        elapsed = timeit.timeit(lambda: best_trade(prices), number=number)
        rows.append((size, elapsed * 1000 / number, sys.getsizeof(prices)))
    return rows
