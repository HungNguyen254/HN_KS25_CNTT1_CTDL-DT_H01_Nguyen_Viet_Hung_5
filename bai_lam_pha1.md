# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:**Nguyễn Việt Hưng 5
- **Lớp:**CNTT1
- **Link repository:**https://github.com/HungNguyen254/HN_KS25_CNTT1_CTDL-DT_H01_Nguyen_Viet_Hung_5.git
- **Hệ điều hành (Windows/macOS):**Window
- **Phiên bản Python (gõ `python --version`):**3.14.11py

## 4.1. Phân tích độ phức tạp

| Hàm | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu) |
|--- |---|---|
| tim_don_giat |O(n) |Phải duyệt qua cả mảng để tìm đơn giặt |
| loc_trung |O(n^2) |phải tìm một giá trị muốn tìm trước rồi sau đó lấy giá trị đó đi so với từng giá trị khác trong danh sách xem có trùng không |
| goi_het |O(n) |Duyệt qua cả danh sách để gọi hết tất cả các phần tử |

## 4.2. Hàng đơn giặt chờ giặt

> Chấm trực tiếp trên file cleanpro/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch nhận đồ có nút Hoàn tác

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [x] huy_nhan
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [x] hoan_tac đẩy thao tác vào _lam_lai
- [x] lam_lai
- [x] dat_nhan, huy_nhan xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file cleanpro/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```
dòng return cuối cùng

```

### b) Tên lỗi Python báo

```
RecursionError
```

### b) Nguyên nhân
Hàm không có trường hợp dừng đúng Khi chuỗi còn 0 ký tự
