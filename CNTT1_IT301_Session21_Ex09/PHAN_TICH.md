# Phân tích và thiết kế: gợi ý combo dùng hết voucher

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
| --- | --- | --- | --- |
| `find_combo_brute` | `prices: list[int]`, `voucher: int` | Bộ `(i, j)` đầu tiên theo thứ tự hai vòng lặp với `i < j`, `prices[i] > 0`, `prices[j] > 0` và `prices[i] + prices[j] == voucher` | Bẫy 1 (1 dịch vụ 480, voucher 960): `None`. Bẫy 2 (giá `<= 0`): bỏ qua, không ghép. Bẫy 3 (`[]`): `None`. |
| `find_combo_hash` | `prices: list[int]`, `voucher: int` | Một bộ `(i, j)` với `i < j`, `prices[i] > 0`, `prices[j] > 0` và `prices[i] + prices[j] == voucher` (từ điển luôn giữ vị trí đầu tiên khi trùng giá) | Bẫy 1 (1 dịch vụ 480, voucher 960): `None`; hai dịch vụ khác nhau cùng giá 250, voucher 500: `(i, j)`. Bẫy 2 (giá `<= 0`): bỏ qua. Bẫy 3 (`[]`): `None`. |
| `suggest` | `services: list[tuple[str, int]]`, `voucher: int` | Chuỗi `"Voucher <voucher>: <tên i> + <tên j> (<giá i> + <giá j>)"` (vị trí `i < j`) | Bẫy 1, 2, 3 (không tìm thấy hoặc `services` rỗng): `"Voucher <voucher>: chưa có combo phù hợp"`. |
| `suggest_all` | `services: list[tuple[str, int]]`, `vouchers: list[int]` | List các dòng gợi ý theo đúng thứ tự `vouchers`, thêm dòng cuối `"Có combo: <a>/<b> voucher"` | Bẫy 3 (`services` rỗng): mọi voucher là `"chưa có combo phù hợp"`, dòng cuối `"Có combo: 0/<b> voucher"`. `vouchers` rỗng: `["Có combo: 0/0 voucher"]`. |

## 2. Quy trình bốn bước

1. **Lời giải vét cạn (`find_combo_brute`):** Dùng hai vòng lặp lồng nhau duyệt mọi cặp chỉ số `(i, j)` với `0 <= i < j < n`. Nếu cả hai giá đều lớn hơn `0` và tổng bằng `voucher` thì trả về `(i, j)`.
2. **Phần việc lặp thừa:** Với mỗi phần tử `prices[j]`, vét cạn phải quét lại toàn bộ các phần tử đứng trước từ `0` đến `j - 1` chỉ để tìm xem có phần tử nào bằng `voucher - prices[j]` hay không. Việc quét lặp này làm độ phức tạp tăng lên `O(n²)`.
3. **Kỹ thuật được chọn và lý do không chọn hai con trỏ:**
   * **Chọn bảng băm (`dict` — biến `seen`):** Duyệt một lượt từ trái sang phải và lưu ánh xạ `{giá: chỉ_số_đầu_tiên}`. Khi xét phần tử hiện tại, việc kiểm tra phần bù `need = voucher - prices[i]` trong từ điển chỉ mất trung bình `O(1)`, giúp giảm tổng thời gian xuống `O(n)`.
   * **Không chọn hai con trỏ (Two Pointers):** Hai con trỏ bắt buộc danh sách phải được sắp xếp. Trong bài toán này, danh sách dịch vụ được khách sạn sắp theo thứ tự hiển thị quảng bá, không được xếp lại. Nếu tạo bản sao để sắp xếp kèm chỉ số gốc thì tốn `O(n log n)` và phức tạp hơn bảng băm `O(n)`.
4. **Cách đối chiếu:** Giữ nguyên `find_combo_brute` làm bản chuẩn để kiểm tra chéo với `find_combo_hash` trên 400 bộ dữ liệu ngẫu nhiên nhỏ (`test_hai_ham_cung_hop_le_tren_400_bo_nho`). Cả hai phải cùng trả `None` hoặc cùng trả về cặp `(i, j)` hợp lệ.

## 3. Giải thuật find_combo_hash và lưu đồ

### Các bước giải thuật

* **B1:** Khởi tạo từ điển rỗng `seen = {}`.
* **B2:** Duyệt chỉ số `i` từ `0` đến `len(prices) - 1`.
* **B3:** Nếu `prices[i] <= 0` thì bỏ qua, chuyển sang `i` tiếp theo (xử lý Bẫy 2).
* **B4:** Tính phần bù `need = voucher - prices[i]`.
* **B5 (Tra trước):** Nếu `need in seen` và `need > 0`, trả về `(seen[need], i)`.
* **B6 (Ghi sau):** Nếu `prices[i] not in seen`, ghi `seen[prices[i]] = i` (giữ vị trí đầu tiên nếu trùng giá).
* **B7:** Kết thúc vòng lặp mà không tìm được cặp phù hợp thì trả về `None`.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["seen = {}, i = 0"]
    B --> C{"i < len(prices)?"}
    C -- Không --> Z([Trả về None])
    C -- Có --> D{"prices[i] <= 0?"}
    D -- Có --> I["i = i + 1"]
    D -- Không --> E["need = voucher - prices[i]"]
    E --> F{"need in seen và need > 0?"}
    F -- Có --> Y(["Trả về (seen[need], i)"])
    F -- Không --> G{"prices[i] not in seen?"}
    G -- Có --> H["seen[prices[i]] = i"]
    G -- Không --> I
    H --> I
    I --> C
```

## 4. Chạy tay voucher 730 và 500

Danh sách giá: `prices = [150, 320, 480, 0, 250, 600, 410, 250]`

### Voucher 730

| j | Giá | need | seen trước khi tra | Kết quả |
| --- | --- | --- | --- | --- |
| 0 | 150 | 580 | `{}` | Chưa thấy → ghi `seen[150] = 0` |
| 1 | 320 | 410 | `{150: 0}` | Chưa thấy → ghi `seen[320] = 1` |
| 2 | 480 | 250 | `{150: 0, 320: 1}` | Chưa thấy → ghi `seen[480] = 2` |
| 3 | 0 | — | `{150: 0, 320: 1, 480: 2}` | Giá `<= 0` → bỏ qua |
| 4 | 250 | 480 | `{150: 0, 320: 1, 480: 2}` | Thấy `480` ở `2` → **Trả về `(2, 4)`** |

### Voucher 500

| j | Giá | need | seen trước khi tra | Kết quả |
| --- | --- | --- | --- | --- |
| 0 | 150 | 350 | `{}` | Chưa thấy → ghi `seen[150] = 0` |
| 1 | 320 | 180 | `{150: 0}` | Chưa thấy → ghi `seen[320] = 1` |
| 2 | 480 | 20 | `{150: 0, 320: 1}` | Chưa thấy → ghi `seen[480] = 2` |
| 3 | 0 | — | `{150: 0, 320: 1, 480: 2}` | Giá `<= 0` → bỏ qua |
| 4 | 250 | 250 | `{150: 0, 320: 1, 480: 2}` | Chưa thấy → ghi `seen[250] = 4` |
| 5 | 600 | -100 | `{150: 0, 320: 1, 480: 2, 250: 4}` | `need <= 0` → ghi `seen[600] = 5` |
| 6 | 410 | 90 | `{150: 0, 320: 1, 480: 2, 250: 4, 600: 5}` | Chưa thấy → ghi `seen[410] = 6` |
| 7 | 250 | 250 | `{150: 0, 320: 1, 480: 2, 250: 4, 600: 5, 410: 6}` | Thấy `250` ở `4` → **Trả về `(4, 7)`** |

## 5. Bộ dữ liệu thử

| Đầu vào | Mong đợi | find_combo_brute | find_combo_hash |
| --- | --- | --- | --- |
| `([150, 320, 480, 0, 250, 600, 410, 250], 730)` *(Trường hợp thường, Bẫy 4)* | Có combo hợp lệ | `(1, 6)` | `(2, 4)` |
| `([480], 960)` *(Bẫy 1: ghép với chính nó)* | `None` | `None` | `None` |
| `([250, 100, 250, 250], 500)` *(Bẫy 1: hai dịch vụ cùng giá)* | `(0, 2)` | `(0, 2)` | `(0, 2)` |
| `([150, 320, 480, 0, 250], 150)` *(Bẫy 2: giá 0)* | `None` | `None` | `None` |
| `([-50, 300, 250], 250)` *(Bẫy 2: giá âm)* | `None` | `None` | `None` |
| `([], 500)` *(Bẫy 3: danh sách rỗng)* | `None` | `None` | `None` |
| `([1..100000], 199999)` *(Bẫy 5: dữ liệu lớn)* | `(99998, 99999)` | Quá chậm (timeout) | `(99998, 99999)` (< 2s cho 30 voucher) |

## 6. Độ phức tạp

* **`find_combo_brute`:**
  * Thời gian: `O(n²)`
  * Bộ nhớ phụ: `O(1)`
* **`find_combo_hash`:**
  * Thời gian trung bình: `O(n)` (mỗi phần tử tra và ghi vào từ điển tối đa 1 lần với chi phí `O(1)`).
  * Bộ nhớ phụ: `O(n)` (từ điển `seen` lưu tối đa `n` mức giá khác nhau).
* **Ước lượng với `n = 100.000` dịch vụ:**
  * Số cặp mà vét cạn phải xét (trường hợp xấu nhất): `n × (n - 1) / 2 = 100.000 × 99.999 / 2 ≈ 5 × 10⁹` cặp (~5 tỷ phép kiểm tra cho 1 voucher, tương đương ~150 tỷ phép kiểm tra cho 30 voucher).
  * Với `find_combo_hash`, 1 voucher chỉ duyệt tối đa `100.000` phần tử; 30 voucher là `3 × 10⁶` bước, chạy xong dễ dàng trong giới hạn 2 giây.