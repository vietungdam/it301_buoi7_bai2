# PHÂN TÍCH VÀ THIẾT KẾ - HỆ THỐNG SẮP XẾP LỘ TRÌNH GIAO HÀNG AHAMOVE

## 1. Phân tích Input / Output và Xử lý Bẫy dữ liệu (Edge Cases)

### Chức năng 1: Xem lộ trình
* **Input:** Danh sách `route` (`list[str]`) lưu tên các điểm dừng theo thứ tự hiện tại.
* **Output:** Chuỗi định dạng `1. Điểm 1 -> 2. Điểm 2 -> ... -> n. Điểm n`.
* **Xử lý bẫy:**
  * *Lộ trình rỗng (`len(route) == 0`):* In thông báo lộ trình trống, không gây lỗi chỉ số.

### Chức năng 2: Chèn điểm dừng (`insert_stop(route, pos, name)`)
* **Input:**
  * `pos` (`int`, 1-indexed): Vị trí muốn chèn, hợp lệ trong đoạn `[1, n + 1]` (với `n = len(route)`).
  * `name` (`str`): Tên điểm dừng (được kiểm tra qua `check_name(name)`).
* **Output:** Chèn `name` vào vị trí `pos - 1` bằng cách dịch chuyển các phần tử từ `n - 1` về `pos - 1` sang phải 1 ô, trả về số điểm đã dịch `k = n - (pos - 1)`. In ra màn hình: `Đã chèn vào vị trí <pos> (dịch <k> điểm).`.
* **Xử lý bẫy:**
  * *Chèn ở đầu (`pos == 1`):* Dịch toàn bộ `n` điểm hiện có (`k = n`).
  * *Chèn ở cuối (`pos == n + 1`):* Vòng lặp dịch không chạy, đặt trực tiếp vào cuối danh sách (`k = 0`).
  * *Vị trí không phải số nguyên hoặc nằm ngoài `[1, n + 1]`:* Báo lỗi `Lỗi: Vị trí phải từ 1 đến {n + 1}` và quay lại menu chính.
  * *Tên điểm dừng rỗng / toàn khoảng trắng:* Báo lỗi tên không hợp lệ và không thay đổi danh sách.

### Chức năng 3: Xóa điểm dừng (`remove_stop(route, pos)`)
* **Input:**
  * `pos` (`int`, 1-indexed): Vị trí điểm muốn xóa, hợp lệ trong đoạn `[1, n]` (khi `n >= 1`).
* **Output:** Lưu lại tên điểm bị xóa `removed_name = route[pos - 1]`, dịch các phần tử từ `pos` đến `n - 1` sang trái 1 ô, bỏ phần tử thừa ở cuối (`route.pop()`), trả về `(removed_name, k)` với `k = n - pos`. In: `Đã xóa <tên> (dịch <k> điểm).`.
* **Xử lý bẫy:**
  * *Lộ trình rỗng (`n == 0`):* Báo lỗi lộ trình trống ngay khi chọn chức năng xóa.
  * *Xóa điểm cuối (`pos == n`):* Dịch `k = 0` điểm.
  * *Xóa điểm đầu (`pos == 1`):* Dịch `k = n - 1` điểm.
  * *Vị trí không phải số nguyên hoặc ngoài `[1, n]`:* Báo lỗi `Lỗi: Vị trí phải từ 1 đến {n}` và không làm dừng chương trình.

### Chức năng 4: Sắp lại lộ trình (Menu phụ)
* **4.1. Đảo ngược lộ trình (`reverse_route(route)`):**
  * *Input:* `route`.
  * *Output:* Gọi `reverse_range(route, 0, len(route) - 1)` để đảo tại chỗ bằng hai con trỏ, trả về số lần đổi chỗ `swaps = n // 2`.
  * *Bẫy:* `n <= 1` -> `swaps = 0`, giữ nguyên lộ trình.
* **4.2. Bắt đầu từ điểm thứ k (`rotate_route(route, k)`):**
  * *Input:* `route`, số nguyên `k` (`1 <= k <= n`).
  * *Output:* Đưa điểm thứ `k` (chỉ số `k - 1`) lên đầu bằng thuật toán **đảo đoạn 3 lần** (`Reversal Algorithm`), trả về tổng số lần đổi chỗ của cả 3 bước.
  * *Bẫy:*
    * `k == 1`: Điểm đầu đã ở vị trí 1 -> không cần xoay (`swaps = 0`), giữ nguyên lộ trình.
    * `k == n`: Điểm cuối được đưa lên đầu, `n - 1` điểm trước đó dời xuống sau.
    * `k` ngoài `[1, n]` hoặc không phải số nguyên: Báo lỗi và quay lại menu.

### Chức năng 5 & Điều hướng Menu
* Nhập lựa chọn menu chính ngoài `1..5` hoặc menu phụ ngoài `1..2` (kể cả chữ cái, rỗng): Báo lỗi lựa chọn không hợp lệ và lặp lại menu, không văng ngoại lệ.

---

## 2. Luồng chương trình (Mã giả)

```text
HÀM insert_stop(route, pos, name):
    n <- len(route)
    idx <- pos - 1
    route.append("")              // Mở rộng sức chứa thêm 1 ô ở cuối
    shifts <- 0
    FOR i FROM n - 1 DOWNTO idx:  // Dịch từ cuối về để tránh ghi đè
        route[i + 1] <- route[i]
        shifts <- shifts + 1
    route[idx] <- name
    RETURN shifts

HÀM remove_stop(route, pos):
    n <- len(route)
    idx <- pos - 1
    removed_name <- route[idx]
    shifts <- 0
    FOR i FROM idx TO n - 2:      // Dịch từ trước ra sau để tránh ghi đè
        route[i] <- route[i + 1]
        shifts <- shifts + 1
    route.pop()                   // Xóa ô thừa cuối cùng O(1)
    RETURN removed_name, shifts

HÀM reverse_range(route, left, right):
    swaps <- 0
    WHILE left < right:
        temp <- route[left]
        route[left] <- route[right]
        route[right] <- temp
        swaps <- swaps + 1
        left <- left + 1
        right <- right - 1
    RETURN swaps

HÀM rotate_route(route, k):
    n <- len(route)
    IF n <= 1 OR k == 1:
        RETURN 0
    d <- k - 1                    // Số phần tử đầu cần chuyển xuống cuối
    s1 <- reverse_range(route, 0, d - 1)
    s2 <- reverse_range(route, d, n - 1)
    s3 <- reverse_range(route, 0, n - 1)
    RETURN s1 + s2 + s3
```

---

## 3. Bảng số điểm phải dịch & Độ phức tạp Big-O (với $n$ điểm)

| Thao tác | Vị trí đầu (`pos = 1`) | Vị trí giữa (`pos = ⌊n/2⌋`) | Vị trí cuối (`pos = n + 1` khi chèn / `pos = n` khi xóa) | Độ phức tạp thời gian (Worst / Average) | Độ phức tạp không gian phụ |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Chèn (`insert_stop`)** | $n$ điểm | $n - \lfloor n/2 floor + 1 pprox rac{n}{2}$ điểm | $0$ điểm | $O(n)$ (Tốt nhất: $O(1)$ ở cuối) | $O(1)$ |
| **Xóa (`remove_stop`)** | $n - 1$ điểm | $n - \lfloor n/2 floor pprox rac{n}{2}$ điểm | $0$ điểm | $O(n)$ (Tốt nhất: $O(1)$ ở cuối) | $O(1)$ |

---

## 4. Chạy tay `rotate_route` trên 5 điểm mẫu với $k = 3$

Lộ trình ban đầu (`n = 5`):
`["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]`
(Chỉ số `0..4`).

Bắt đầu từ điểm thứ $k = 3$ (`"Nhà thờ Đức Bà"`, chỉ số $d = k - 1 = 2$):

1. **Bước 1 — Đảo đoạn đầu `reverse_range(route, 0, 1)`** (2 điểm đầu tiên):
   * Đổi chỗ index `0` và `1` (1 lần đổi chỗ).
   * List sau bước 1: `["Chợ Bến Thành", "Kho Quận 1", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]`.
2. **Bước 2 — Đảo đoạn sau `reverse_range(route, 2, 4)`** (3 điểm còn lại):
   * Đổi chỗ index `2` và `4` (1 lần đổi chỗ); index `3` đứng yên.
   * List sau bước 2: `["Chợ Bến Thành", "Kho Quận 1", "Thảo Điền", "Landmark 81", "Nhà thờ Đức Bà"]`.
3. **Bước 3 — Đảo toàn bộ danh sách `reverse_range(route, 0, 4)`**:
   * Đổi chỗ index `0` và `4`, đổi chỗ index `1` và `3` (2 lần đổi chỗ); index `2` đứng yên.
   * List sau bước 3: `["Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền", "Kho Quận 1", "Chợ Bến Thành"]`.
   * **Tổng số lần đổi chỗ:** $1 + 1 + 2 = 4$ lần.

### Giải thích cơ sở toán học & Hiệu năng
* **Vì sao 3 lần đảo cho đúng kết quả?**
  Gọi mảng ban đầu là $A \cdot B$, trong đó $A$ gồm $d = k - 1$ phần tử đầu và $B$ gồm $n - d$ phần tử cuối.
  * Đảo $A$ thu được $A^R \cdot B$.
  * Đảo $B$ thu được $A^R \cdot B^R$.
  * Đảo toàn bộ chuỗi $(A^R \cdot B^R)^R = (B^R)^R \cdot (A^R)^R = B \cdot A$. Hai lần đảo liên tiếp triệt tiêu sự đảo ngược nội bộ của từng khối, đồng thời hoán đổi vị trí khối $B$ lên trước khối $A$.
* **Số lần đổi chỗ theo $n$:**
  * Bước 1 thực hiện $\lfloor rac{d}{2} floor$ lần đổi chỗ.
  * Bước 2 thực hiện $\lfloor rac{n - d}{2} floor$ lần đổi chỗ.
  * Bước 3 thực hiện $\lfloor rac{n}{2} floor$ lần đổi chỗ.
  * Tổng số lần đổi chỗ luôn nằm trong khoảng từ $n - 2$ đến $n - 1$ (với $1 < k \le n$), tức độ phức tạp thời gian $O(n)$ (với $n = 200.000$ điểm chỉ mất ~200.000 phép hoán đổi, chạy dưới 0.05 giây).
* **So sánh bộ nhớ phụ với cách cắt lát (`route[d:] + route[:d]`):**
  * **Thuật toán 3 lần đảo (tại chỗ):** Chỉ dùng một biến tạm duy nhất khi hoán đổi hai phần tử $ightarrow$ **Bộ nhớ phụ $O(1)$**.
  * **Cách cắt lát (`route[d:] + route[:d]`):** Tạo ra hai bản sao lát cắt (`route[d:]` và `route[:d]`) rồi ghép thành một danh sách mới dài $n$ phần tử $ightarrow$ **Bộ nhớ phụ $O(n)$**, tốn gấp đôi RAM khi lộ trình có hàng trăm nghìn điểm dừng.
