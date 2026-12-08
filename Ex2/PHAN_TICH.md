# Phân tích và thiết kế SSI Price Lab CLI

## 1. Dữ liệu và quy ước

`prices` là một `list` số nguyên, giá cũ đứng trước giá mới, phiên được đánh số từ 1. Các hàm nghiệp vụ chỉ nhận dữ liệu qua tham số và trả kết quả hoặc ném `ValueError`; chúng không gọi `input()` hay `print()`.

## 2. Input/Output và các trường hợp biên

| Chức năng | Input | Output bình thường | Trường hợp biên / dữ liệu sai |
|---|---|---|---|
| Thêm giá | `prices`, chuỗi giá | Thêm vào cuối list, trả số phiên mới | Ngoài `[1.000, 10.000.000]`, rỗng, số thực hoặc chữ: `ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")`; list không bị đổi |
| Xem k phiên | `prices`, `k > 0` | `(k giá cuối hoặc toàn bộ, tổng // số phần tử)` | Rỗng trả `([], None)`; k lớn hơn số phiên lấy toàn bộ; k không dương báo `ValueError("Số phiên phải là số nguyên dương")` |
| Mua bán tốt nhất | `prices` | `(phiên mua, phiên bán, lãi)` với bán sau mua | Rỗng, một phiên, giảm dần hoặc không có lãi: `None`; hòa lãi chọn bán sớm hơn rồi mua sớm hơn |
| Đo hiệu năng | `sizes`, `number` | Danh sách `(n, ms, sys.getsizeof(list))` | Kích thước lớn vẫn dùng `best_trade` một lượt; thời gian phụ thuộc máy |
| Menu | lựa chọn người dùng | In kết quả chức năng và lặp lại menu | Lựa chọn sai hoặc dữ liệu sai chỉ in lỗi, không dừng chương trình; 5 in lời chào và kết thúc |

## 3. Luồng chương trình

1. Tạo dữ liệu mẫu bằng `make_prices()`.
2. In menu và đọc lựa chọn.
3. Gọi đúng hàm nghiệp vụ trong `gia_co_phieu.py`.
4. Định dạng tiền bằng `money()` và in kết quả; bắt lỗi nhập liệu tại menu.
5. Lặp lại từ bước 2 cho tới lựa chọn 5.

Mã giả cho `best_trade`:

```text
min_price = giá phiên 1
min_index = 1
best = None
với từng phiên bán từ phiên 2 đến hết:
    profit = giá bán - min_price
    nếu profit > 0 và profit lớn hơn lãi tốt nhất:
        lưu (min_index, phiên bán, profit)
    nếu giá bán nhỏ hơn min_price:
        cập nhật giá thấp nhất và phiên của nó
trả best
```

Điểm quan trọng là cập nhật lợi nhuận trước khi cập nhật giá thấp nhất. Vì vậy giá mua luôn thuộc một phiên trước phiên bán. Chỉ dùng `>` khi cập nhật `best`, còn giá thấp nhất chỉ cập nhật khi `<`; hai quy tắc này giữ được tie-break bán sớm nhất, rồi mua sớm nhất.

## 4. Hai cách tìm giao dịch

| Cách | Số cặp / phép so sánh | Big-O thời gian | Big-O bộ nhớ phụ |
|---|---:|---:|---:|
| Thử mọi cặp mua-bán hợp lệ | `n(n-1)/2`, xấp xỉ `n²/2` | `O(n²)` | `O(1)` nếu chỉ giữ đáp án |
| Một lượt duyệt | khoảng `n` lần tính chênh lệch và so sánh | `O(n)` | `O(1)` |

Với 500.000 phiên, cách mọi cặp có khoảng 124.999.750.000 cặp; nếu một phép xử lý mất khoảng 100 ns thì riêng các phép đó đã khoảng 12.500 giây (hơn 3 giờ), chưa tính vòng lặp Python. Cách một lượt chỉ khoảng 500.000 bước và thường hoàn thành dưới 1 giây trên máy kiểm tra.

## 5. Chạy tay trên 10 phiên mẫu

Giá mẫu: `97.500, 98.200, 96.800, 95.400, 99.100, 101.300, 100.200, 102.800, 101.900, 103.500`.

| Sau phiên | Giá thấp nhất đến hiện tại (phiên) | Lãi tốt nhất đến hiện tại |
|---:|---:|---:|
| 1 | 97.500 (1) | chưa có |
| 2 | 97.500 (1) | mua 1, bán 2: 700 |
| 3 | 96.800 (3) | 700 |
| 4 | 95.400 (4) | 700 |
| 5 | 95.400 (4) | mua 4, bán 5: 3.700 |
| 6 | 95.400 (4) | mua 4, bán 6: 5.900 |
| 7 | 95.400 (4) | 5.900 |
| 8 | 95.400 (4) | mua 4, bán 8: 7.400 |
| 9 | 95.400 (4) | 7.400 |
| 10 | 95.400 (4) | mua 4, bán 10: 8.100 |

## 6. Đo hiệu năng và `getsizeof`

Đo bằng `benchmark((50000, 100000, 200000), number=5)` trên máy chạy bài. Thời gian có dao động theo tải hệ thống, nên bảng dưới là một lần đo minh họa; khi chấm, điều quan trọng là thời gian tăng xấp xỉ 2 lần còn bộ nhớ list tăng tuyến tính.

| n | best_trade (ms) | getsizeof list giá (byte) | Tỉ lệ thời gian | Tỉ lệ kích thước |
|---:|---:|---:|---:|---:|
| 50.000 | 3,47 | 444.376 | — | — |
| 100.000 | 7,66 | 800.984 | 2,21x | 1,80x |
| 200.000 | 15,52 | 1.624.056 | 2,03x | 2,03x |

`sys.getsizeof(prices)` chỉ đo phần thân của đối tượng `list`: kích thước mảng các tham chiếu tới phần tử. Nó **không** cộng bộ nhớ của các số nguyên nằm bên trong list. Vì vậy con số này tăng gần tuyến tính theo số phần tử nhưng không phải tổng bộ nhớ đầy đủ của toàn bộ cấu trúc dữ liệu.
