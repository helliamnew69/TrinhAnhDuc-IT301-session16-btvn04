# Phân tích và thiết kế: Hệ thống quét vé Lotte Cinema

## 1. Input / Output

### Input
- Mã vé (chuỗi, có thể chứa khoảng trắng, không phân biệt hoa thường)
- Lựa chọn chức năng (1-4)

### Output
- Thông báo thành công/lỗi theo đúng từng chữ như đề
- Thông tin ghế sau khi quét thành công
- Thống kê suất chiếu (số khách đã vào, danh sách vé chưa vào)

## 2. Luồng chương trình

```
Menu chính:
  1. Quét vé → Nhập mã vé → Chuẩn hóa (in hoa, bỏ khoảng trắng) → Kiểm tra trong dict suất chiếu → Kiểm tra trong set đã quét → In kết quả
  2. Hoàn vé → Nhập mã vé → Chuẩn hóa → Kiểm tra đã quét → Kiểm tra trong suất chiếu → Xóa khỏi suất chiếu
  3. Thống kê → In số khách đã vào / tổng số vé → In danh sách vé chưa vào theo thứ tự bán
  4. Thoát → In số khách đã vào → Kết thúc
```

## 3. Vì sao vé đã quét là set mà vé của suất chiếu là dict

### Vé của suất chiếu (dict)
- Khóa: mã vé, Giá trị: ghế (thứ tự bán)
- Cần tra cứu ghế khi quét vé → O(1) bằng dict
- Cần duyệt theo thứ tự bán khi thống kê → dict giữ thứ tự chèn (Python 3.7+)
- Cần xóa khi hoàn vé → O(1) bằng dict

### Vé đã quét (set)
- Chỉ cần kiểm tra xem vé đã quét chưa → O(1) bằng set
- Không cần lưu thông tin thêm (ghế đã lưu trong dict suất chiếu)
- Không cần thứ tự

### Big-O của các thao tác

| Thao tác | Độ phức tạp | Giải thích |
|----------|-------------|------------|
| Quét vé (scan) | O(1) | Tra cứu dict + tra cứu set + thêm vào set |
| Hoàn vé (refund) | O(1) | Xóa khỏi dict |
| Thống kê (stats) | O(n) | Duyệt dict để tìm vé chưa vào |

Với 100.000 vé, quét 50.000 vé trong 2 giây:
- Mỗi lần quét O(1) → 50.000 × O(1) = O(50.000) → chạy trong 2 giây ✓
- Nếu dùng list để kiểm tra đã quét → O(n) mỗi lần → 50.000 × O(50.000) = O(2.5 tỷ) → quá chậm

## 4. Bảng trạng thái sau từng thao tác (màn hình mẫu)

Ban đầu: show_tickets = {LT1001: F07, LT1002: F08, LT1003: G01, LT1004: G02, LT1005: H03, LT1006: H04, LT1007: I05, LT1008: I06}, scanned = {}

| Thao tác | show_tickets | scanned | entered | Kết quả in |
|----------|--------------|---------|---------|------------|
| Ban đầu | 8 vé | {} | 0 | - |
| Quét LT1001 | 8 vé | {LT1001} | 1 | "Mời vào, ghế F07." |
| Quét lt1001 | 8 vé | {LT1001} | 1 | "Lỗi: Vé LT1001 đã quét, ghế F07" |
| Quét LT2001 | 8 vé | {LT1001} | 1 | "Lỗi: Vé không thuộc suất chiếu này: LT2001" |
| Quét lt1003 | 8 vé | {LT1001, LT1003} | 2 | "Mời vào, ghế G01." |

## 5. Bẫy dữ liệu

| Bẫy | Mô tả | Cách xử lý |
|-----|-------|------------|
| Bẫy 1 | Quét hai lần | Kiểm tra `code in scanned` trước khi quét, báo lỗi kèm ghế |
| Bẫy 2 | Vé lạ, vé đã hoàn | Kiểm tra `code in show_tickets` trước khi quét; vé đã hoàn bị xóa khỏi show_tickets |
| Bẫy 3 | Hoàn vé đã quét | Kiểm tra `code in scanned` trước khi hoàn, báo lỗi |
| Bẫy 4 | Thống kê sau hoàn | Danh sách chưa vào chỉ gồm vé còn trong show_tickets và chưa quét |
| Bẫy 5 | Sự kiện lớn | Dict và set cung cấp O(1) cho tra cứu, đủ nhanh cho 100.000 vé |
