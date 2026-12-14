# PHÂN TÍCH – SAPO PRINT TEMPLATE CLI

## 1. Mục tiêu và quy ước

Chương trình quản lý mẫu in hóa đơn. Các dấu ngoặc `{}`, `[]`, `()` phải đóng đúng cặp và đúng thứ tự. Mọi ký tự nằm giữa một cặp dấu nháy kép `"..."` được xem là văn bản nguyên văn, vì vậy ngoặc bên trong không tham gia kiểm tra.

Vị trí được đánh số từ 1 trên chuỗi sau khi gọi `strip()` để bỏ khoảng trắng ở hai đầu. Mẫu hợp lệ phải có từ 1 đến 200 ký tự.

## 2. Input / Output theo chức năng

| Thành phần | Input | Output / tác dụng | Trường hợp biên |
|---|---|---|---|
| `make_templates()` | Không có | Danh sách ba mẫu mặc định | Các mẫu mặc định đều được kiểm tra hợp lệ; ngoặc trong chuỗi nháy kép được bỏ qua |
| `clean(text)` | Chuỗi | Chuỗi đã bỏ khoảng trắng hai đầu | Chuỗi rỗng sau `strip()` vẫn rỗng; dữ liệu không phải chuỗi báo `TypeError` |
| `check_template(template)` | Chuỗi mẫu in | `(True, "")` nếu hợp lệ; `(False, thông_báo)` nếu sai | Rỗng hoặc trên 200 ký tự bị từ chối; xử lý đúng `([)]`, ngoặc trong nháy kép, lỗi đóng sớm và nhiều ngoặc mở |
| `add_template(templates, template)` | Danh sách mẫu và chuỗi mới | `(True, "Đã thêm mẫu in")` nếu hợp lệ; `(False, lỗi)` nếu sai | Mẫu rỗng, quá 200 ký tự hoặc sai ngoặc không được thêm |
| Chức năng 1 | Lựa chọn menu `1` | In danh sách mẫu hiện tại | Danh sách rỗng thì báo chưa có mẫu |
| Chức năng 2 | Lựa chọn `2`, sau đó nhập mẫu | Chỉ thêm mẫu hợp lệ và báo kết quả | Dữ liệu sai không làm dừng chương trình, danh sách không bị thay đổi |
| Chức năng 3 | Lựa chọn `3`, chọn chế độ `1` hoặc `2`, nhập mẫu | Chế độ 1 in `Hợp lệ` / `Không hợp lệ`; chế độ 2 in chi tiết lỗi hoặc `Hợp lệ` | Lựa chọn phụ không hợp lệ được báo và quay về menu chính |
| Chức năng 4 | Lựa chọn `4` | Thoát vòng lặp | Không ảnh hưởng dữ liệu đã kiểm tra |

## 3. Thiết kế ngăn xếp liên kết

`LinkedStack` dùng `Node(data, next)` và con trỏ `_top`. Các thao tác `push`, `pop`, `peek`, `is_empty` đều thực hiện tại đầu ngăn xếp, do đó có thời gian O(1).

Mỗi phần tử được đẩy lên ngăn xếp là bộ `(dấu_mở, vị_trí)`. Khi gặp dấu đóng:

1. Nếu ngăn xếp rỗng, dấu đóng không có dấu mở tương ứng: báo lỗi ngay tại vị trí dấu đóng.
2. Nếu ngăn xếp không rỗng nhưng dấu đóng không khớp với dấu mở ở đỉnh, báo lỗi không khớp, kèm vị trí dấu mở.
3. Nếu khớp, lấy dấu mở khỏi ngăn xếp bằng `pop()`.

Khi gặp dấu `"`, chương trình bật/tắt trạng thái đang ở trong chuỗi trích dẫn. Trong trạng thái này, mọi dấu ngoặc đều bị bỏ qua. Vị trí dấu nháy mở được lưu để báo lỗi nếu hết chuỗi mà chưa gặp dấu nháy đóng.

## 4. Chạy tay – `Giảm (10%]`

Đánh số ký tự sau khi bỏ khoảng trắng đầu/cuối:

| Ký tự | Vị trí | Hành động | Ngăn xếp (đáy → đỉnh) |
|---|---:|---|---|
| `G` | 1 | Bỏ qua | `[]` |
| `i` | 2 | Bỏ qua | `[]` |
| `ả` | 3 | Bỏ qua | `[]` |
| `m` | 4 | Bỏ qua | `[]` |
| dấu cách | 5 | Bỏ qua | `[]` |
| `(` | 6 | Push `('(', 6)` | `[('(', 6)]` |
| `1` | 7 | Bỏ qua | `[('(', 6)]` |
| `0` | 8 | Bỏ qua | `[('(', 6)]` |
| `%` | 9 | Bỏ qua | `[('(', 6)]` |
| `]` | 10 | Không khớp với `(` ở vị trí 6; dừng | `[('(', 6)]` |

Kết quả: `Vị trí 10: dấu ']' không khớp với '(' ở vị trí 6`.

## 5. Chạy tay – `([)]`

| Ký tự | Vị trí | Hành động | Ngăn xếp (đáy → đỉnh) |
|---|---:|---|---|
| `(` | 1 | Push `('(', 1)` | `[('(', 1)]` |
| `[` | 2 | Push `('[', 2)` | `[('(', 1), ('[', 2)]` |
| `)` | 3 | Đỉnh là `[`, cần `]`; phát hiện sai thứ tự và dừng | `[('(', 1), ('[', 2)]` |

Kết quả: `Vị trí 3: dấu ')' không khớp với '[' ở vị trí 2`. Như vậy chỉ đếm số lượng ngoặc mở/đóng không đủ, vì số lượng bằng nhau vẫn có thể sai thứ tự lồng nhau.

## 6. Các bẫy dữ liệu và kết quả

| Dữ liệu | Kết quả mong đợi |
|---|---|
| `([)]` | Không hợp lệ; báo lỗi tại vị trí 3 |
| `"{" "}"` | Hợp lệ; ngoặc nằm trong hai chuỗi nháy kép được bỏ qua |
| `a)(` | Báo ngay dấu `)` không có dấu mở tương ứng tại vị trí 2; không báo dấu `(` phía sau |
| `{[(` | Báo dấu `(` chưa được đóng tại vị trí 3 (ngoặc mở gần đỉnh nhất) |
| `"abc` | Báo nháy kép chưa được đóng tại vị trí 1 |
| Chuỗi rỗng / chỉ có khoảng trắng | Không hợp lệ; không được thêm |
| Chuỗi dài 201 ký tự | Không hợp lệ; không được thêm |
| Menu chính nhập `x` | Báo lựa chọn không hợp lệ, sau đó hiện lại menu |
| Menu phụ nhập `9` | Báo lựa chọn không hợp lệ, sau đó hiện lại menu chính |

## 7. Vì sao dùng ngăn xếp thay vì chỉ đếm ngoặc?

Bộ đếm chỉ cho biết số lượng dấu mở và dấu đóng có cân bằng hay không. Với `([)]`, tổng số dấu mở bằng tổng số dấu đóng nhưng `)` đóng nhầm `[` đang ở trên cùng. Ngăn xếp lưu thứ tự lồng nhau và vị trí mở, nên phát hiện được sai cặp, sai thứ tự và cung cấp vị trí chẩn đoán.

## 8. Độ phức tạp

Gọi `L` là độ dài mẫu in.

- `check_template`: O(L) thời gian vì mỗi ký tự được duyệt đúng một lần, mỗi thao tác ngăn xếp O(1).
- Bộ nhớ phụ: O(L) trong trường hợp xấu nhất.
- Bộ nhớ ngăn xếp lớn nhất khi mẫu gồm toàn dấu mở, ví dụ `{{{{...` hoặc `([{([{...`, không có dấu đóng để pop.
- `add_template`: O(L) để làm sạch/kiểm tra, ngoài ra append danh sách trung bình O(1).
- `recent` không có trong bài toán; chức năng xem mẫu duyệt danh sách mẫu O(m), với m là số mẫu đã lưu.

## 9. Luồng chương trình (mã giả)

```text
templates ← make_templates()
LẶP:
    hiển thị menu chính
    đọc lựa chọn
    nếu 1: in các mẫu hiện có
    nếu 2: đọc mẫu; clean; check_template; chỉ append nếu hợp lệ
    nếu 3:
        hiển thị menu phụ
        nếu chọn 1 hoặc 2: đọc mẫu và kiểm tra
        nếu 1: chỉ in Hợp lệ / Không hợp lệ
        nếu 2: in Hợp lệ hoặc thông báo lỗi chi tiết
        nếu lựa chọn phụ sai: báo lỗi và quay lại menu chính
    nếu 4: kết thúc
    nếu lựa chọn chính sai: báo lỗi và tiếp tục vòng lặp
```

## 10. Phạm vi kiểm thử

Tệp `kiem_tra.py` kiểm tra năm nhóm: mẫu hợp lệ/ngoặc trong trích dẫn; cặp ngoặc sai thứ tự; lỗi đóng đầu tiên và ngoặc không có dấu mở; nháy kép/ngoặc mở chưa đóng cùng giới hạn độ dài; luồng CLI với lựa chọn sai và dữ liệu sai. Đây là bộ kiểm tra đi kèm gói tham khảo, không thay thế bộ `kiem_tra.py` chính thức nếu giảng viên cung cấp Starter khác.
