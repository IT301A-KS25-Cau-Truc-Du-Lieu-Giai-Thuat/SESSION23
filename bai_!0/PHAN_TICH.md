# Phân tích và thiết kế: Ghép hai phòng vừa đúng ngân sách iVIVU

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Kết quả trả về | Trường hợp đặc biệt |
|---|---|---|---|
| `by_price` | Một phòng `(code, price)` – tuple | Khóa sắp xếp `(price, code)` | Giá bằng nhau thì xếp theo mã phòng |
| `sort_rooms` | Danh sách phòng – list | Danh sách mới được sắp xếp tăng dần theo giá, sau đó mã phòng | Không làm thay đổi danh sách ban đầu |
| `find_pair` | Danh sách phòng đã sắp xếp, ngân sách – int | `((lo, hi), step)` nếu tìm thấy; `(None, step)` nếu không tìm thấy | Không ghép một phòng với chính nó |
| `pair_rooms` | Danh sách phòng, một ngân sách – int | Chuỗi thông báo kết quả ghép phòng | Nếu không tìm được thì thông báo không ghép được |
| `pair_many` | Danh sách phòng, danh sách ngân sách – list | Danh sách các chuỗi kết quả tương ứng từng ngân sách | Chỉ sắp xếp danh sách phòng một lần |

## 2. Luồng chương trình

1. Nhận danh sách phòng và ngân sách cần tìm.
2. Gọi `sort_rooms()` để sắp xếp phòng theo giá tăng dần, nếu giá bằng nhau thì theo mã phòng.
3. Gọi `find_pair()` để tìm hai phòng có tổng giá đúng bằng ngân sách.
4. Khởi tạo hai con trỏ:
   - `lo = 0`: đứng ở phòng có giá thấp nhất.
   - `hi = len(sorted_rooms) - 1`: đứng ở phòng có giá cao nhất.
5. Khi `lo < hi`, tính tổng giá hai phòng và tăng biến `step` lên 1.
6. So sánh tổng giá với ngân sách:
   - Nếu bằng ngân sách: trả về vị trí hai phòng và số bước.
   - Nếu lớn hơn ngân sách: giảm `hi` để chọn phòng giá thấp hơn.
   - Nếu nhỏ hơn ngân sách: tăng `lo` để chọn phòng giá cao hơn.
7. Nếu hai con trỏ gặp nhau mà chưa tìm được cặp thì trả về `None` và số bước.
8. `pair_rooms()` định dạng kết quả thành chuỗi.
9. `pair_many()` sắp xếp danh sách phòng một lần, sau đó lặp qua từng ngân sách, gọi `find_pair()` và thêm kết quả vào danh sách bằng `append()`.

## 3. Chạy tay thuật toán hai con trỏ với ngân sách 1310

Danh sách phòng sau khi sắp xếp:

| Vị trí | Mã phòng | Giá |
|---:|---|---:|
| 0 | P102 | 450 |
| 1 | P204 | 610 |
| 2 | P101 | 700 |
| 3 | P203 | 950 |

Ngân sách cần tìm: **1310**

| Bước | `lo` | `hi` | Phép tính | Kết quả | Hành động |
|---:|---:|---:|---|---|---|
| 1 | 0 | 3 | 450 + 950 = 1400 | Lớn hơn 1310 | Giảm `hi` |
| 2 | 0 | 2 | 450 + 700 = 1150 | Nhỏ hơn 1310 | Tăng `lo` |
| 3 | 1 | 2 | 610 + 700 = 1310 | Bằng 1310 | Tìm thấy |

Kết quả: `P204 (610) + P101 (700), 3 bước`.

**Lưu ý:** Nếu dữ liệu đầu vào hoặc ví dụ đề bài có thứ tự phòng khác, số bước sẽ phụ thuộc vào danh sách sau khi sắp xếp. Bảng trên minh họa theo đúng danh sách phòng đã nêu.

## 4. Vì sao di chuyển con trỏ như vậy?

- Khi tổng giá lớn hơn ngân sách: cần giảm tổng, vì vậy giảm `hi` để chọn phòng có giá thấp hơn.
- Khi tổng giá nhỏ hơn ngân sách: cần tăng tổng, vì vậy tăng `lo` để chọn phòng có giá cao hơn.
- Khi tổng bằng ngân sách: tìm được cặp phòng phù hợp nên kết thúc.

Thuật toán hoạt động đúng vì danh sách đã được sắp xếp tăng dần theo giá.

## 5. Vì sao phải sắp xếp trước khi dùng hai con trỏ?

Hai con trỏ dựa vào thứ tự giá để quyết định tăng hoặc giảm vị trí.

Nếu danh sách chưa sắp xếp, việc di chuyển con trỏ có thể bỏ qua cặp phòng hợp lệ.

Ví dụ:

| Vị trí | Mã phòng | Giá |
|---:|---|---:|
| 0 | A | 900 |
| 1 | B | 300 |
| 2 | C | 700 |

Ngân sách là 1000.

Nếu bắt đầu ở hai đầu:
- A + C = 1600, lớn hơn ngân sách nên giảm `hi`.
- A + B = 1200, vẫn lớn hơn ngân sách nên giảm `hi`.
- Hai con trỏ gặp nhau và kết luận không tìm thấy.

Nhưng B + C = 1000 là một cặp hợp lệ. Vì vậy phải sắp xếp danh sách trước khi tìm kiếm.

## 6. Các trường hợp kiểm thử

| STT | Trường hợp | Dữ liệu kiểm thử | Kết quả mong đợi |
|---:|---|---|---|
| 1 | Có cặp phòng đúng ngân sách | 450 + 610 = 1060 | Tìm thấy cặp phòng |
| 2 | Không có cặp phòng phù hợp | Ngân sách 1040 | Trả về `None` và số bước |
| 3 | Ngân sách nhỏ hơn tổng giá thấp nhất của hai phòng | Ngân sách 500 | Không tìm thấy |
| 4 | Ngân sách lớn hơn tổng giá cao nhất của hai phòng | Ngân sách 3000 | Không tìm thấy |
| 5 | Hai phòng có giá bằng nhau | 700 + 700 = 1400 | Tìm thấy hai phòng khác nhau |
| 6 | Danh sách chỉ có một phòng | Một phòng giá 700 | Không tìm thấy vì cần hai phòng |
| 7 | Danh sách rỗng | `[]` | Không tìm thấy, 0 bước |
| 8 | Nhiều ngân sách | `[1310, 1400, 1040, 2000]` | Trả về danh sách kết quả tương ứng |

## 7. Độ phức tạp thuật toán

Gọi:
- `n` là số lượng phòng.
- `m` là số lượng ngân sách.

| Công việc | Độ phức tạp |
|---|---|
| `sort_rooms()` | O(n log n) |
| `find_pair()` | O(n) |
| `pair_rooms()` | O(n log n) do cần sắp xếp trước khi tìm |
| `pair_many()` | O(n log n + m × n) |

### So sánh các cách thực hiện

**Cách 1: Sắp xếp lại cho từng ngân sách**

Mỗi ngân sách đều phải sắp xếp danh sách phòng, sau đó tìm kiếm.

Độ phức tạp: O(m × n log n).

**Cách 2: Sắp xếp một lần rồi tìm nhiều lần**

`pair_many()` chỉ gọi `sort_rooms()` một lần, sau đó dùng lại danh sách đã sắp xếp cho tất cả ngân sách.

Độ phức tạp: O(n log n + m × n).

**Cách 3: Duyệt hai vòng lặp vét cạn**

Thử tất cả các cặp phòng để tìm tổng bằng ngân sách.

Độ phức tạp: O(n²) cho mỗi ngân sách, hoặc O(m × n²) cho nhiều ngân sách.

### Kết luận

Sử dụng thuật toán hai con trỏ sau khi sắp xếp giúp giảm thời gian tìm kiếm từ O(n²) xuống O(n). Đặc biệt, `pair_many()` tối ưu hơn vì chỉ sắp xếp danh sách phòng một lần và tái sử dụng cho nhiều ngân sách.