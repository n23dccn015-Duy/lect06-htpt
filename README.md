# Chương 06 · Tính nhất quán và sao chép

**Khoa Công nghệ Thông tin 2**<br>
Học viện Công nghệ Bưu chính Viễn thông - Thành phố Hồ Chí Minh<br>
**Học phần** INT1405 Hệ thống Phân tán<br>
**Sinh viên** Nguyễn Ngọc Duy · **Mã SV** N23DCCN015<br>
**Email trường** n23dccn015@student.ptithcm.edu.vn

## Lab 06 · Kho khóa – giá trị dùng quorum Gifford

Xây dựng bộ kiểm tra cấu hình quorum với N bản sao, mỗi bản sao một phiếu. Kiểm tra đồng thời NR + NW > N và NW > N/2. Mô phỏng các cấu hình thiên đọc, cân bằng, thiên ghi và khi nút dừng. Ghi log và giải thích sự đánh đổi giữa số phiếu đọc, ghi và khả năng chịu lỗi.

[Mã nguồn](Lab06/code/) · [Nhật ký chạy](Lab06/console_trace.txt) · [Báo cáo thiết kế](B%C3%A1o%20C%C3%A1o.pdf)

## Cài đặt và chạy

1. Cài Python 3.9 trở lên và kiểm tra bằng `python --version`. Chương trình dùng thư viện chuẩn của Python.
2. Mở PowerShell tại thư mục `lect06-htpt` và chạy `.\Lab06\run.bat`. Bạn cũng có thể nhấp đúp vào [run.bat](Lab06/run.bat) trong File Explorer.
3. Khi kịch bản kết thúc, nhấn phím bất kỳ để đóng cửa sổ.

### Giải thích lệnh chạy

`run.bat` gọi `code\main.py`. Khi chạy không kèm tham số, chương trình thử bốn tình huống với 5 bản sao rồi kiểm tra ba cấu hình sai. Để chạy riêng một cấu hình, dùng các tham số sau.

| Tham số | Ý nghĩa |
| --- | --- |
| `--n` | Tổng số bản sao N, mặc định là 5. |
| `--nr` | Số phiếu cần để đọc (NR). |
| `--nw` | Số phiếu cần để ghi (NW). Phải nhập cùng `--nr`. |
| `--fail` | Số nút dừng sau lần ghi đầu tiên, mặc định là 0. |

### Chạy trực tiếp bằng Python

```powershell
python -X utf8 -u .\Lab06\code\main.py
```

Cờ `-X utf8` bật chế độ UTF-8 và `-u` hiển thị log ngay khi chương trình ghi ra.

## Tình huống demo

**Chạy mặc định.** Client ghi “An” ở v1, dừng số nút quy định rồi thử ghi “Bình” ở v2. Quan sát dòng `WRITE` và `READ` trước và sau khi các nút trở lại. Lần đọc chọn phiên bản cao nhất trong các phản hồi.

| N = 5 | NR / NW | Số nút dừng | Ghi v2 | Đọc khi nút dừng |
| --- | --- | ---: | --- | --- |
| Thiên đọc | 1 / 5 | 1 | Thiếu phiếu | An, v1 |
| Cân bằng | 3 / 3 | 2 | Thành công | Bình, v2 |
| Thiên ghi | 5 / 3 | 2 | Thành công | Thiếu phiếu |
| Mất đa số | 3 / 3 | 3 | Thiếu phiếu | Thiếu phiếu |

**Thử riêng cấu hình 7 nút.** Chạy lệnh dưới đây từ thư mục chương.

```powershell
.\Lab06\run.bat --n 7 --nr 3 --nw 5 --fail 3
```

Ba nút dừng khiến hệ thống còn 4 phiếu. Ghi cần 5 phiếu nên bị từ chối. Đọc cần 3 phiếu và trả về “An”.

## Kết quả chạy

Trong log mặc định, ba cấu hình sai đều bị từ chối. Cấu hình 2/2 vi phạm cả hai điều kiện Gifford. Cấu hình 2/3 vi phạm `NR + NW > N` và 4/2 vi phạm `2 × NW > N`. Dòng `Hoàn thành Lab 06` xuất hiện sau khi kiểm tra xong.

## Ảnh chụp màn hình

![Đọc, ghi và kiểm tra cấu hình quorum](screenshots/demo.png)
