# Phân tích và thiết kế: xếp chuỗi đơn chờ đóng gói

## 1. Input / Output của sort_by_time

- **Đầu vào:** Không nhận tham số ngoài `self` (`OrderChain` với `head`, `tail`, `size`).
- **Đầu ra:** Trả về `int` là **số phép so sánh thời gian (`minutes`) giữa hai nút**, đồng thời sắp xếp lại các nút trong `self` theo `minutes` tăng dần (cập nhật đúng `head`, `tail`, `tail.next = None`, `size` không đổi).
- **Trong các bẫy:**
  - **Bẫy 1 (cùng phút):** `LZ102 (10)` và `LZ104 (10)` giữ nguyên thứ tự nhận (`LZ102` đứng trước `LZ104`).
  - **Bẫy 2 (`tail` đúng):** `tail.next` là `None`; `add` sau khi xếp nối đúng vào cuối chuỗi mới.
  - **Bẫy 3 (không tạo nút mới):** Tập `id(node)` trước và sau khi xếp giống hệt nhau.
  - **Bẫy 4 (rỗng, 1 nút, đã xếp):** rỗng / 1 nút trả về `0`; đã xếp `n` nút trả về `n - 1` (`4` nút → `3` phép so sánh).
  - **Bẫy 5 (`3.001` nút gần xếp):** xong dưới `0,5` giây và dưới `10.000` phép so sánh.

## 2. Insertion sort trên danh sách liên kết: giải thuật từng bước và lưu đồ

Trên danh sách liên kết đơn không đi lùi được, thao tác "dịch sang phải rồi đặt vào ô trống" của Insertion sort trở thành: **tách nút `cur` ra khỏi phần chưa xếp, tìm nút `prev` đứng ngay trước vị trí chèn trong phần đã xếp (`sorted_head .. sorted_tail`), rồi nối lại con trỏ `cur.next = prev.next` và `prev.next = cur`**.

**Giải thuật từng bước:**
- **B1:** Nếu `head` là `None` hoặc `head.next` là `None` → trả về `0`.
- **B2:** Đặt `sorted_head = sorted_tail = head`, `cur = head.next`, `sorted_tail.next = None`, `comparisons = 0`.
- **B3:** Lặp khi `cur` khác `None`:
  - Lưu `nxt = cur.next`, ngắt `cur.next = None`.
  - Tăng `comparisons += 1`. Nếu `cur.minutes >= sorted_tail.minutes`: nối `cur` vào sau `sorted_tail`, cập nhật `sorted_tail = cur`.
  - Ngược lại, tăng `comparisons += 1`. Nếu `cur.minutes < sorted_head.minutes`: nối `cur.next = sorted_head`, cập nhật `sorted_head = cur`.
  - Ngược lại: duyệt `prev` từ `sorted_head` cho tới khi `prev.next.minutes > cur.minutes` (mỗi lần kiểm tra tăng `comparisons += 1`), rồi chèn `cur` sau `prev`.
  - Chuyển `cur = nxt`.
- **B4:** Gán `self.head = sorted_head`, `self.tail = sorted_tail`, `self.tail.next = None`, trả về `comparisons`.

**Lưu đồ:**

```text
[Bắt đầu] -> [size <= 1?] --Đúng--> [Trả 0]
                 | Sai
                 v
     [Tách cur khỏi chuỗi] -> [cur >= sorted_tail?] --Đúng--> [Nối sau sorted_tail]
                                      | Sai
                                      v
                           [cur < sorted_head?] --Đúng--> [Chèn trước sorted_head]
                                      | Sai
                                      v
                     [Duyệt từ sorted_head tìm prev] -> [Chèn sau prev] -> [Lặp tới khi cur=None]
```

## 3. Đạt n − 1 phép so sánh với chuỗi đã xếp

- Nếu chèn bằng cách luôn đi từ đầu chuỗi (`sorted_head`), mỗi nút thứ `k` (`1..n-1`) dù lớn hơn mọi nút trước vẫn phải duyệt qua toàn bộ `k` nút đã xếp → tổng cộng $1 + 2 + \dots + (n - 1) = \frac{n(n - 1)}{2}$ phép so sánh ($O(n^2)$).
- **Cách khắc phục để đạt `n - 1`:** Giữ thêm con trỏ **`sorted_tail`** và kiểm tra **`cur.minutes >= sorted_tail.minutes` đầu tiên**. Với chuỗi đã xếp sẵn, điều kiện này luôn đúng ngay ở phép so sánh đầu tiên cho mỗi nút → chỉ tốn đúng **`n - 1`** phép so sánh ($O(n)$).

## 4. Chạy tay ví dụ

Ví dụ: `LZ101 (30)`, `LZ102 (10)`, `LZ103 (45)`, `LZ104 (10)`, `LZ105 (20)`.
Khởi tạo: `sorted = [LZ101(30)]`, `comparisons = 0`.

| Nút lấy ra | Chuỗi đã xếp sau bước | Số phép so sánh |
|---|---|---|
| `LZ102 (10)` | `LZ102(10) -> LZ101(30)` | `2` (`10 < 30` tại tail, `10 < 30` tại head) |
| `LZ103 (45)` | `LZ102(10) -> LZ101(30) -> LZ103(45)` | `1` (`45 >= 30` tại tail) |
| `LZ104 (10)` | `LZ102(10) -> LZ104(10) -> LZ101(30) -> LZ103(45)` | `3` (`10 < 45` tail, `10 >= 10` head, `30 > 10` tại `prev.next`) |
| `LZ105 (20)` | `LZ102(10) -> LZ104(10) -> LZ105(20) -> LZ101(30) -> LZ103(45)` | `4` (`20 < 45` tail, `20 >= 10` head, `10 <= 20`, `30 > 20`) |

Tổng cộng: `2 + 1 + 3 + 4 = 10` phép so sánh; `LZ102` vẫn đứng trước `LZ104`.

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `[]` *(Bẫy 4: rỗng)* | `0` phép ss, `head=None`, `tail=None` | `0`, `[]`, `None` |
| `[("A", 1)]` *(Bẫy 4: 1 nút)* | `0` phép ss, `tail is head` | `0`, `tail is head` |
| `[("A",1), ("B",2), ("C",3), ("D",4)]` *(Bẫy 4: đã xếp)* | `3` phép ss | `3` |
| `[("A",30), ("B",10), ("C",45), ("D",10), ("E",20)]` *(Bẫy 1)* | `B(10) -> D(10) -> E(20) -> A(30) -> C(45)` | Khớp hoàn toàn |
| `[("A",30), ("B",50), ("C",10)]` + `add("D", 5)` *(Bẫy 2)* | `tail` là `B`, `D` nối sau `B` | Khớp hoàn toàn |
| `3.000` nút đã xếp + `("LZ9999", 1500)` *(Bẫy 5)* | `< 0,5s` và `< 10.000` phép ss | `0.13 ms`, `4.502` phép ss |

## 6. Độ phức tạp

- **Thời gian tốt nhất:** **$O(n)$** (chuỗi đã xếp sẵn: đúng `n - 1` phép so sánh; chuỗi gần xếp xong: gần $O(n)$).
- **Thời gian xấu nhất:** **$O(n^2)$** (khi chuỗi giảm dần gần hết hoặc nhiều phần tử nhỏ nằm ở cuối).
- **Bộ nhớ phụ:** **$O(1)$** (chỉ dùng vài biến con trỏ `sorted_head`, `sorted_tail`, `cur`, `nxt`, `prev`).

## 7. Nghiên cứu mở rộng

- **Cách sắp xếp danh sách liên kết trong thực tế:** Thường dùng **Merge Sort (Sắp xếp trộn)** (sẽ học ở Session 17). Merge Sort chia đôi danh sách bằng hai con trỏ nhanh–chậm rồi trộn lại bằng cách nối con trỏ, đạt $O(n \log n)$ ở mọi trường hợp mà không cần truy cập theo chỉ số `arr[i]` (vì truy cập theo chỉ số trên DSLK tốn $O(n)$ mỗi lần).
- **Kết quả đo `python3 nghien_cuu.py`** (`Python 3.14.6`, `Apple M3 Pro`, `macOS 26.7.3`):
  - `3.001` nút gần xếp xong: nối lại nút **`0.13 ms`** | chép ra list + `sorted` **`0.16 ms`**.
  - `3.000` nút xáo trộn: nối lại nút **`53.77 ms`** | chép ra list + `sorted` **`0.33 ms`**.
  - **Bộ nhớ phụ:** nối lại nút tốn **$O(1)$**; chép ra list + `sorted` tốn **$O(n)$** (tạo list `n` con trỏ + vùng nhớ tạm của Timsort).
- **Kết luận gửi nhóm:** Giữ cách **nối lại nút** khi chuỗi gần xếp xong và hệ thống hạn chế bộ nhớ hoặc dùng chung tham chiếu nút nghiêm ngặt; nếu chuỗi thường xuyên xáo trộn lớn (hàng chục nghìn nút) thì chuyển sang **Merge Sort trên DSLK** hoặc chấp nhận chép ra `list` + `sorted` ($O(n \log n)$) để tránh $O(n^2)$.

Nguồn đã đọc:

1. GeeksforGeeks — *Insertion Sort for Singly Linked List & Merge Sort for Linked Lists*: https://www.geeksforgeeks.org/insertion-sort-for-singly-linked-list/
2. Tài liệu chính thức Python — *Sorting HOW TO (`sorted`)*: https://docs.python.org/3/howto/sorting.html (tham khảo trợ lý AI và tự kiểm chứng qua `nghien_cuu.py`).
