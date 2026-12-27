# PHÂN TÍCH – TÂM ANH VISIT LOOKUP CLI

## 1. Dữ liệu và nguyên tắc sắp xếp

Mỗi lượt khám là một tuple:

`(mã_bác_sĩ, giờ_khám, mã_bệnh_nhân)`

Danh sách `visits` luôn được sắp xếp tăng dần theo `(mã bác sĩ, giờ khám)`. Mã bác sĩ đã chuẩn hóa thành chữ hoa. Giờ có cùng định dạng `HH:MM`, vì vậy có thể so sánh chuỗi để xác định giờ sớm/muộn.

Ví dụ dữ liệu mẫu có 8 lượt khám, chỉ số từ 0 đến 7. Mọi vị trí trong chương trình đều tính từ 0.

## 2. Input / Output của từng chức năng

### Chức năng 1 – Xem lịch khám

- **Input:** Không cần dữ liệu bổ sung, dùng danh sách lịch hiện tại.
- **Output:** In tất cả lượt khám theo thứ tự hiện tại, mỗi dòng có dạng `<vị trí>. <bác sĩ> | <giờ> | <bệnh nhân>`.
- **Trường hợp thường:** In đủ 8 lượt mẫu từ vị trí 0 đến 7.
- **Bẫy lịch rỗng:** Không có dòng lượt khám nào; chương trình vẫn quay lại menu.
- **Sau khi thêm:** In cả lượt mới ở vị trí đã được chèn, các vị trí phía sau được cập nhật.

### Chức năng 2 – Tra lượt khám của bác sĩ

- **Input:** Mã bác sĩ. Chương trình bỏ khoảng trắng hai đầu và chuyển thành chữ hoa.
- **Output khi có lịch:** In tất cả lượt khám của bác sĩ, giữ nguyên vị trí trong lịch; sau đó in `<bác sĩ>: <k> lượt khám, từ vị trí <i> đến <j>`.
- **Output khi chưa có lịch:** In `<bác sĩ>: chưa có lượt khám (vị trí chèn <i>)`.
- **Bẫy bác sĩ ở đầu/cuối:** `BS101` có vị trí 0–1; `BS112` có vị trí 6–7. Vị trí ngay sau nhóm `BS112` là 8.
- **Bẫy bác sĩ ở giữa:** `BS105` không có lịch, vị trí chèn là 5.
- **Bẫy nhỏ hơn/lớn hơn toàn bộ mã:** `BS100` có vị trí chèn 0; `BS120` có vị trí chèn 8.
- **Bẫy lịch rỗng:** Cả hai hàm tìm kiếm trả về 0, do đó vị trí chèn là 0.
- **Dữ liệu sai:** Mã không đúng dạng `BS` và 3 chữ số thì in `Lỗi: Mã bác sĩ phải có dạng BS và 3 chữ số`; không dừng chương trình.

### Chức năng 3 – Thêm lượt khám

- **Input:** Mã bác sĩ, giờ khám và mã bệnh nhân.
- **Kiểm tra:** Mã bác sĩ có dạng `BS` + 3 chữ số; giờ có dạng `HH:MM` trong khoảng 07:00–17:00; mã bệnh nhân có dạng `BN` + 4 chữ số. Mã được chuẩn hóa chữ hoa.
- **Output thành công:** `Đã thêm <bác sĩ> lúc <giờ> ở vị trí <i>`.
- **Thêm giờ sớm nhất / muộn nhất:** Chèn vào đầu hoặc cuối đoạn của bác sĩ, không làm sai thứ tự.
- **Thêm giờ ở giữa:** Tìm đúng vị trí theo giờ trong nhóm bác sĩ.
- **Trùng giờ:** Báo `Bác sĩ <mã> đã có lịch lúc <giờ>` và không thay đổi danh sách.
- **Dữ liệu sai:** Báo đúng thông báo lỗi tương ứng; không thêm lượt khám và vẫn tiếp tục menu.

### Chức năng 4 – Thoát

- **Input:** Người dùng chọn `4`.
- **Output:** In `Lịch có <n> lượt khám. Tạm biệt!`, trong đó `n` là số lượt hiện tại sau các lần thêm thành công; sau đó kết thúc vòng lặp.

### Luồng chương trình

1. Gọi `make_visits()` để tạo lịch mẫu.
2. Hiển thị menu và đọc lựa chọn.
3. Nếu chọn 1, in toàn bộ lịch.
4. Nếu chọn 2, kiểm tra mã bác sĩ, tìm hai biên và in nhóm lượt khám hoặc vị trí chèn.
5. Nếu chọn 3, kiểm tra ba trường dữ liệu, tìm vị trí trong nhóm bác sĩ, từ chối giờ trùng hoặc chèn lượt mới.
6. Nếu chọn 4, in tổng số lượt và kết thúc.
7. Nếu lựa chọn không thuộc 1–4, in thông báo lựa chọn không hợp lệ rồi quay lại menu.
8. Mọi `ValueError` do dữ liệu sai được bắt tại menu, in sau tiền tố `Lỗi:` và không làm chương trình dừng.

## 3. Hai lần tìm kiếm nhị phân

Hai hàm đều dùng khoảng tìm kiếm nửa mở `[low, high)`, ban đầu `low = 0`, `high = len(visits)`. Mỗi vòng lặp tính `middle = (low + high) // 2`.

### `first_position(visits, doctor)`

Mục tiêu: tìm vị trí đầu tiên có mã bác sĩ `>= doctor`.

- Nếu `visits[middle][0] >= doctor`, đáp án nằm ở giữa hoặc bên trái, nên gán `high = middle`.
- Nếu nhỏ hơn, bỏ nửa trái và vị trí giữa, gán `low = middle + 1`.
- Khi `low == high`, trả về `low`.

### `after_last(visits, doctor)`

Mục tiêu: tìm vị trí đầu tiên có mã bác sĩ `> doctor`, tức vị trí ngay sau lượt cuối của bác sĩ.

Cách cập nhật `low`, `high` hoàn toàn giống hàm trên. **Chỉ khác đúng một toán tử so sánh:**

- `first_position`: `>=`
- `after_last`: `>`

Sự khác biệt này giúp lượt có mã đúng bằng bác sĩ được giữ lại ở phía trái khi tìm biên đầu, nhưng bị bỏ qua khi tìm vị trí sau cuối.

### Chạy tay với BS104

Dãy mã bác sĩ theo vị trí:

| Vị trí | Mã bác sĩ |
|---:|---|
| 0 | BS101 |
| 1 | BS101 |
| 2 | BS104 |
| 3 | BS104 |
| 4 | BS104 |
| 5 | BS108 |
| 6 | BS112 |
| 7 | BS112 |

**Tìm biên đầu `first_position(BS104)`**

| Bước | low | high | middle | Giá trị giữa | Quyết định |
|---:|---:|---:|---:|---|---|
| 1 | 0 | 8 | 4 | BS104 | `>=` nên `high = 4` |
| 2 | 0 | 4 | 2 | BS104 | `>=` nên `high = 2` |
| 3 | 0 | 2 | 1 | BS101 | `<` nên `low = 2` |

Kết quả: `low = 2`.

**Tìm vị trí sau cuối `after_last(BS104)`**

| Bước | low | high | middle | Giá trị giữa | Quyết định |
|---:|---:|---:|---:|---|---|
| 1 | 0 | 8 | 4 | BS104 | Không `>` nên `low = 5` |
| 2 | 5 | 8 | 6 | BS112 | `>` nên `high = 6` |
| 3 | 5 | 6 | 5 | BS108 | `>` nên `high = 5` |

Kết quả: `low = 5`.

Vậy `BS104` có `5 - 2 = 3` lượt khám, ở vị trí 2 đến 4.

### Chạy tay với BS105 (chưa có lịch)

**Tìm biên đầu `first_position(BS105)`**

| Bước | low | high | middle | Giá trị giữa | Quyết định |
|---:|---:|---:|---:|---|---|
| 1 | 0 | 8 | 4 | BS104 | `< BS105`, `low = 5` |
| 2 | 5 | 8 | 6 | BS112 | `>= BS105`, `high = 6` |
| 3 | 5 | 6 | 5 | BS108 | `>= BS105`, `high = 5` |

Kết quả: `5`.

**Tìm vị trí sau cuối `after_last(BS105)`**

| Bước | low | high | middle | Giá trị giữa | Quyết định |
|---:|---:|---:|---:|---|---|
| 1 | 0 | 8 | 4 | BS104 | Không `> BS105`, `low = 5` |
| 2 | 5 | 8 | 6 | BS112 | `> BS105`, `high = 6` |
| 3 | 5 | 6 | 5 | BS108 | `> BS105`, `high = 5` |

Kết quả: `5`.

Hai biên bằng nhau nên `BS105` có 0 lượt khám; vị trí chèn đúng là 5.

## 4. Vì sao không tìm một lượt rồi đi ngược / đi xuôi?

Nếu tìm thấy một lượt bất kỳ của bác sĩ rồi đi ngược và xuôi để gom nhóm, chương trình vẫn phải kiểm tra từng lượt thuộc nhóm. Với bác sĩ có `k` lượt, phần mở rộng tốn `O(k)`; khi một bác sĩ có rất nhiều bệnh nhân, thao tác này trở nên chậm. Việc xử lý điểm dừng và chỉ số biên cũng dễ bị lệch một đơn vị, khiến bỏ sót lượt đầu hoặc cuối.

Nếu tìm một vị trí bất kỳ bằng tìm kiếm nhị phân rồi mở rộng hai phía, độ phức tạp là `O(log n + k)`, trường hợp xấu nhất `O(n)`. Nếu tìm ban đầu bằng duyệt tuyến tính thì riêng bước tìm đã là `O(n)`.

Cách mới dùng hai lần tìm kiếm nhị phân để xác định trực tiếp hai biên. Không cần duyệt các phần tử trong nhóm khi chỉ cần biết vị trí và số lượng. Độ phức tạp luôn là `O(log n)` cho hai biên, kể cả khi bác sĩ có nhiều lượt khám.

## 5. Cách `add_visit` tìm vị trí chèn

1. Chuẩn hóa và kiểm tra mã bác sĩ, giờ khám, mã bệnh nhân. Nếu sai thì ném `ValueError` trước khi sửa lịch.
2. Gọi `first_position` và `after_last` để lấy đoạn `[start, end)` của bác sĩ.
3. Tìm kiếm nhị phân theo giờ trong đoạn `[start, end)`:
   - Nếu giờ ở giữa nhỏ hơn giờ mới, tìm bên phải.
   - Ngược lại, tìm bên trái để xác định vị trí đầu tiên có giờ không nhỏ hơn giờ mới.
4. Nếu giờ tại vị trí tìm được bằng giờ mới, báo lỗi trùng lịch và không thêm.
5. Nếu không trùng, dùng `visits.insert(position, (...))` để chèn đúng vị trí và trả về chỉ số đó.

Tìm hai biên tốn `O(log n)`, tìm giờ trong nhóm có `k` lượt tốn `O(log k)`. Tuy nhiên, chèn vào list Python có thể phải dịch các phần tử phía sau, tốn `O(n)`. Vì vậy tổng độ phức tạp của thêm lượt là `O(log n + log k + n) = O(n)`.

## 6. Tổng kết độ phức tạp

| Thao tác | Độ phức tạp |
|---|---:|
| `check_doctor`, `check_patient`, `check_time` | `O(1)` với mã/giờ có độ dài cố định |
| `first_position` | `O(log n)` |
| `after_last` | `O(log n)` |
| `visits_of` | `O(log n + k)` do tạo list kết quả gồm `k` lượt |
| `add_visit` | `O(n)` do chi phí dịch phần tử khi chèn list |
| Xem toàn bộ lịch | `O(n)` |

Với 200.000 lượt, mỗi lần tìm kiếm nhị phân cần khoảng 18 bước. 20.000 lần tra cứu dùng hai lần tìm kiếm chỉ cần xấp xỉ 720.000 lần so sánh mã bác sĩ, không duyệt toàn bộ 200.000 lượt cho từng truy vấn. Không sử dụng `bisect`, `sort()` hoặc `sorted()` trong module nghiệp vụ.
