# Phân tích và thiết kế: đối soát hóa đơn gộp với hai sổ

## 1. Input / Output

| Hàm | Đầu vào | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `match_brute` | `rooms: list[int]`, `extras: list[int]`, `invoice: int` | Cặp `(i, j)` đầu tiên thỏa `rooms[i] + extras[j] == invoice` | Một sổ rỗng / không khớp: `None`. Nhiều cặp: trả cặp đầu tiên theo thứ tự duyệt (`i` tăng, `j` tăng). |
| `match_two_pointers` | `rooms: list[int]` (đã xếp tăng), `extras: list[int]` (đã xếp tăng), `invoice: int` | `((i, j), steps)` với `rooms[i] + extras[j] == invoice` | Một sổ rỗng: `(None, 0)`. Không khớp: `(None, steps)` với `steps <= len(rooms) + len(extras)`. Cùng giá trị ở 2 sổ: hợp lệ `((0, 0), 1)`. |
| `match_hash` | `rooms: list[int]`, `extras: list[int]`, `invoice: int` (không cần xếp) | `(i, j)` với `rooms[i] + extras[j] == invoice` (`j` là vị trí đầu tiên của giá trị trong `extras`) | Một sổ rỗng / không khớp: `None`. Cùng giá trị ở 2 sổ: hợp lệ `(0, 0)`. |
| `match_line` | `rooms: list[int]` (đã xếp tăng), `extras: list[int]` (đã xếp tăng), `invoice: int` | `"Hóa đơn {invoice}: tiền phòng {rooms[i]} + phụ thu {extras[j]}, {steps} bước"` | `"Hóa đơn {invoice}: không khớp, {steps} bước"` (một sổ rỗng trả `0 bước`). |

## 2. Ba giải pháp (ý tưởng, các bước)

### a) Vét cạn (`match_brute`)
- **Ý tưởng:** Kiểm tra lần lượt mọi cặp `(i, j)` với `i` thuộc `[0, n-1]` và `j` thuộc `[0, m-1]` để làm bản chuẩn đối chiếu.
- **Các bước:**
  - **B1:** Duyệt `i` từ `0` đến `len(rooms) - 1`.
  - **B2:** Với mỗi `i`, duyệt `j` từ `0` đến `len(extras) - 1`.
  - **B3:** Nếu `rooms[i] + extras[j] == invoice`, trả về `(i, j)`.
  - **B4:** Duyệt hết không tìm thấy cặp phù hợp thì trả về `None`.

### b) Hai con trỏ trên hai list (`match_two_pointers`)
- **Ý tưởng:** Tận dụng tính tăng dần của cả hai sổ. Đặt `i` ở đầu `rooms` (khoản nhỏ nhất) và `j` ở cuối `extras` (khoản lớn nhất) để sau mỗi phép so sánh loại bỏ được an toàn ít nhất một khoản.
- **Các bước:**
  - **B1:** Khởi tạo `i = 0`, `j = len(extras) - 1`, `steps = 0`.
  - **B2:** Lặp `while i < len(rooms) and j >= 0`:
    - Tăng `steps += 1`, tính `total = rooms[i] + extras[j]`.
    - Nếu `total == invoice`: trả về `((i, j), steps)`.
    - Nếu `total < invoice`: tăng `i += 1`.
    - Ngược lại (`total > invoice`): giảm `j -= 1`.
  - **B3:** Khi một trong hai con trỏ ra khỏi biên, trả về `(None, steps)`.

### c) Bảng băm (`match_hash`)
- **Ý tưởng:** Ghi mọi khoản phụ thu vào từ điển (`số tiền -> vị trí đầu tiên`) để khi duyệt sổ tiền phòng có thể tra cứu phần bù trong thời gian $O(1)$, không cần hai sổ phải được sắp xếp trước.
- **Các bước:**
  - **B1:** Khởi tạo `seen = {}`. Duyệt `(j, extra)` trong `enumerate(extras)`: nếu `extra` chưa có trong `seen` thì gán `seen[extra] = j`.
  - **B2:** Duyệt `(i, room)` trong `enumerate(rooms)`: tính `need = invoice - room`. Nếu `need in seen`, trả về `(i, seen[need])`.
  - **B3:** Duyệt hết không tìm thấy thì trả về `None`.

## 3. Lưu đồ và chạy tay hai con trỏ (hóa đơn 1080, 900)

### Lưu đồ thuật toán hai con trỏ
```text
[Bắt đầu]
   |
   v
(i = 0, j = len(extras) - 1, steps = 0)
   |
   v
<i < len(rooms) và j >= 0?>
   |-- Sai  --> [Trả về (None, steps)]
   |-- Đúng --> steps += 1; total = rooms[i] + extras[j]
                  |
                  v
            <total == invoice?>
               |-- Đúng --> [Trả về ((i, j), steps)]
               |-- Sai  --> <total < invoice?>
                               |-- Đúng --> i += 1 --+
                               |-- Sai  --> j -= 1 --+
                                                     |
                  (quay lại kiểm tra điều kiện lặp) <+
```

### Bảng chạy tay trên kịch bản
Dữ liệu: `rooms = [300, 450, 450, 700, 900, 1200]`, `extras = [50, 120, 200, 380, 500]`.

**Hóa đơn 1080:**

| Bước | i | j | rooms[i] + extras[j] | So với hóa đơn | Dịch |
|---|---|---|---|---|---|
| 1 | 0 | 4 | 300 + 500 = 800 | < 1080 | `i -> 1` |
| 2 | 1 | 4 | 450 + 500 = 950 | < 1080 | `i -> 2` |
| 3 | 2 | 4 | 450 + 500 = 950 | < 1080 | `i -> 3` |
| 4 | 3 | 4 | 700 + 500 = 1200 | > 1080 | `j -> 3` |
| 5 | 3 | 3 | 700 + 380 = 1080 | == 1080 | Dừng, trả `((3, 3), 5)` |

**Hóa đơn 900:**

| Bước | i | j | rooms[i] + extras[j] | So với hóa đơn | Dịch |
|---|---|---|---|---|---|
| 1 | 0 | 4 | 300 + 500 = 800 | < 900 | `i -> 1` |
| 2 | 1 | 4 | 450 + 500 = 950 | > 900 | `j -> 3` |
| 3 | 1 | 3 | 450 + 380 = 830 | < 900 | `i -> 2` |
| 4 | 2 | 3 | 450 + 380 = 830 | < 900 | `i -> 3` |
| 5 | 3 | 3 | 700 + 380 = 1080 | > 900 | `j -> 2` |
| 6 | 3 | 2 | 700 + 200 = 900 | == 900 | Dừng, trả `((3, 2), 6)` |

## 4. Vì sao bỏ được một khoản; vì sao j đi từ cuối

- **Vì sao khi tổng nhỏ hơn hóa đơn thì bỏ được `rooms[i]`:** Vì sổ `extras` đã xếp tăng dần nên `extras[j]` là khoản phụ thu lớn nhất còn lại chưa bị loại. Do đó `rooms[i]` cộng với bất kỳ `extras[k]` nào còn lại (`k <= j`) đều nhỏ hơn hoặc bằng `rooms[i] + extras[j] < invoice`. Vì vậy không thể tồn tại cặp hợp lệ nào chứa `rooms[i]`, có thể bỏ `rooms[i]` an toàn bằng cách tăng `i`.
- **Vì sao khi tổng lớn hơn hóa đơn thì bỏ được `extras[j]`:** Vì sổ `rooms` đã xếp tăng dần nên `rooms[i]` là khoản tiền phòng nhỏ nhất còn lại chưa bị loại. Do đó `extras[j]` cộng với bất kỳ `rooms[k]` nào còn lại (`k >= i`) đều lớn hơn hoặc bằng `rooms[i] + extras[j] > invoice`. Vì vậy có thể bỏ `extras[j]` an toàn bằng cách giảm `j`.
- **Vì sao `j` phải bắt đầu từ cuối sổ phụ thu:** Nếu cả `i` và `j` cùng đi từ đầu (`i = 0, j = 0`) với hóa đơn `1080`: ở bước 1 ta có `300 + 50 = 350 < 1080`. Lúc này cả việc tăng `i` lẫn tăng `j` đều làm tổng tăng lên, ta không có căn cứ để loại bên nào. Nếu loại sai một bên (ví dụ tăng `j`) sẽ bỏ sót trường hợp khoản `50` có thể ghép với một khoản tiền phòng lớn hơn ở phía sau.

## 5. Bảng so sánh

| Tiêu chí | Vét cạn | Hai con trỏ | Bảng băm |
|---|---|---|---|
| Thời gian | $O(n \cdot m)$ | $O(n + m)$ | $O(n + m)$ |
| Bộ nhớ phụ | $O(1)$ | $O(1)$ | $O(m)$ |
| Điều kiện dữ liệu | Không cần xếp | Hai sổ phải xếp tăng dần | Không cần xếp |
| Số bước trên kịch bản | 22 bước (1080) / 21 bước (900) | 5 bước (1080) / 6 bước (900) | 9 lượt truy cập (5 ghi + 4 dò) |
| Phù hợp 200.000 khoản | Không ($4 \times 10^{10}$ phép tính) | Rất phù hợp (xong trong < 0.1 giây) | Phù hợp (xong trong < 0.2 giây, tốn bộ nhớ `dict`) |

**Lựa chọn và lý do:**
- **Khi hai sổ đã xếp sẵn:** Chọn **Hai con trỏ** vì đạt thời gian tuyến tính $O(n + m)$ và chỉ tốn bộ nhớ phụ $O(1)$.
- **Khi sổ chưa xếp:** Chọn **Bảng băm** vì vẫn đạt $O(n + m)$ mà không tốn thêm $O(n \log n + m \log m)$ để sắp xếp lại dữ liệu.
- **Vì sao vẫn giữ Vét cạn:** Dùng làm bản đối chiếu chuẩn (oracle) để kiểm tra chéo tính đúng đắn của hai thuật toán tối ưu trên các bộ dữ liệu nhỏ.

## 6. Bộ dữ liệu thử

| Đầu vào `(rooms, extras, invoice)` | Mong đợi | Vét cạn | Hai con trỏ | Bảng băm |
|---|---|---|---|---|
| `(ROOMS, EXTRAS, 1080)` (cơ bản) | Khớp `700 + 380` | `(3, 3)` | `((3, 3), 5)` | `(3, 3)` |
| `([], EXTRAS, 500)` (Bẫy 1: sổ rỗng) | Không khớp, 0 bước | `None` | `(None, 0)` | `None` |
| `([400], [400], 800)` (Bẫy 2: trùng ở 2 sổ) | Khớp `(0, 0)` | `(0, 0)` | `((0, 0), 1)` | `(0, 0)` |
| `([400, 400], [100], 800)` (Bẫy 2: trùng cùng sổ) | Không khớp | `None` | `(None, 2)` | `None` |
| `(ROOMS, EXTRAS, 2000)` (Bẫy 3: lớn hơn mọi tổng) | Không khớp, 6 bước | `None` | `(None, 6)` | `None` |
| `(ROOMS, EXTRAS, 100)` (Bẫy 3: nhỏ hơn mọi tổng) | Không khớp, 5 bước | `None` | `(None, 5)` | `None` |
| `(ROOMS, EXTRAS, 500)` (Bẫy 4: hợp lệ) | Khớp `300 + 200` | `(0, 2)` | `((0, 2), 3)` | `(0, 2)` |
| `(range(0, 400000, 2), range(1, 400001, 2), 10)` (Bẫy 5: 200.000 khoản) | Không khớp `< 2s` | Quá giờ | `(None, 200005)` | `None` |