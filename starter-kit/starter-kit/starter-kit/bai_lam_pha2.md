# BÀI LÀM PHA 2 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:**
- **Lớp:**
- **Link repository:**
- **Công cụ AI đã dùng (ChatGPT/Claude/Gemini):**
- **Link trò chuyện (Share), mỗi cuộc trò chuyện một dòng:**

## 4.6. Đơn giặt rời hàng chờ

> Chấm trực tiếp trên file cleanpro/hang_doi.py (phương thức roi_hang).

- [ ] roi_hang

## 4.7. Kiểm thử roi_hang với pytest

> Hai hàm test chấm trực tiếp trên file cleanpro/test_roi_hang.py.

### Kết quả chạy python -m pytest -q test_roi_hang.py

```text
(Dán kết quả vào đây – xoá dòng này)

```

## 4.8. Kiểm chứng và phân tích

### a) Kết quả chạy python kiem_chung.py



```text
TH1. Hàng rỗng, gọi roi_hang("DG-111")
   roi_hang trả False; to_list() = []; size() = 0; head is None: True; tail is None: True
TH2. Hàng chỉ có DG-111, đơn giặt đó rời hàng
   roi_hang trả True; to_list() = []; size() = 0; head is None: True; tail is None: True
TH3. Hàng DG-111, DG-222, DG-333; đơn giặt cuối rời hàng, sau đó thêm DG-444
   roi_hang trả True; to_list() = ['DG-111', 'DG-222']; size() = 2; head is None: False; tail is None: False
   Sau khi thêm DG-444: to_list() = ['DG-111', 'DG-222', 'DG-444']; size() = 3; head is None: False; tail is None: False
TH4. Hàng DG-111, DG-222; gọi roi_hang("DG-999") (không có trong hàng)
   roi_hang trả False; to_list() = ['DG-111', 'DG-222']; size() = 2; head is None: False; tail is None: False

### b) Độ phức tạp của roi_hang


Bước	Độ phức tạp (xấu nhất)	Lý do
Tìm node có giá trị value	\(O(n)\)	Phải duyệt lần lượt các node từ head đến cuối hàng mới tìm thấy hoặc xác định không tồn tại.
Gỡ node khỏi hàng (đã biết node đó và node đứng trước)	\(O(1)\)	Chỉ cần thay đổi liên kết next và cập nhật tail, _size nếu cần.
Đổi sang danh sách liên kết đôi, độ phức tạp của cả roi_hang có giảm không? Vì sao?

Không, độ phức tạp tổng thể vẫn là \(O(n)\) vì vẫn phải duyệt để tìm node có giá trị cần xóa. Danh sách liên kết đôi chỉ giúp thao tác gỡ node thuận tiện hơn nhờ có con trỏ prev, nhưng không làm giảm thời gian tìm kiếm.
