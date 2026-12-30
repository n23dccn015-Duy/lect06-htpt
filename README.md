# Chương 06 · Tính nhất quán và sao chép

**Khoa Công nghệ Thông tin 2**<br>
Học viện Công nghệ Bưu chính Viễn thông - Phân viện Thành phố Hồ Chí Minh<br>
**Học phần** INT1405 Hệ thống Phân tán<br>
**Sinh viên** Nguyễn Ngọc Duy · **Mã SV** N23DCCN015<br>
**Email trường** n23dccn015@student.ptithcm.edu.vn

## Lab 06 · Kho khóa – giá trị dùng quorum Gifford

Xây dựng bộ kiểm tra cấu hình quorum với N bản sao, mỗi bản sao một phiếu. Kiểm tra đồng thời NR + NW > N và NW > N/2. Mô phỏng các cấu hình thiên đọc, cân bằng, thiên ghi và khi nút dừng. Ghi log và giải thích sự đánh đổi giữa số phiếu đọc, ghi và khả năng chịu lỗi.

[Mã nguồn](Lab06/code/) · [Nhật ký chạy](Lab06/console_trace.txt) · [Báo cáo thiết kế](B%C3%A1o%20C%C3%A1o.docx)

<details>
<summary>Đề bài gốc và tiêu chí chấm · Nhóm 1, dòng 8 trong bảng giao bài</summary>

**Quorum-Based Key-Value Store (Voting Rules)**<br>
Python, Java, or Go

Implement and validate Gifford's quorum inequalities (NR + NW > N and NW > N/2) across simulated read/write configs.

Quorum validator script, read-heavy vs. balanced test cases, console trace.

- Gifford Quorum Inequality Validation (45%): Correct enforcement of NR + NW > N and NW > N/2 overlap rules.
- Read/Write Configuration Tests (35%): Demonstrates read-heavy, write-heavy, and crash-tolerance scenarios.
- Documentation & Trace Output (20%): Clear console output and concise explanation of quorum trade-offs.

</details>

Nội dung thực hành theo tài liệu Lecture 06, trang 41–42 của tệp PDF.

## Cài đặt và chạy

1. Cài Python 3.9 trở lên và kiểm tra bằng `python --version`. Chương trình dùng thư viện chuẩn của Python.
2. Mở PowerShell tại thư mục `lect06-htpt` và chạy `.\Lab06\run.bat`. Bạn cũng có thể nhấp đúp vào [run.bat](Lab06/run.bat) trong File Explorer.
3. Đọc kết quả trong cửa sổ lệnh. Khi kịch bản hoàn tất, nhấn phím bất kỳ để đóng cửa sổ.

Để chạy trực tiếp từ `lect06-htpt`, dùng lệnh sau.

```powershell
python -X utf8 -u .\Lab06\code\main.py
```

## Kết quả chạy

Một client ghi tuần tự khóa `profile` với giá trị “An” ở v1 và thử ghi “Bình” ở v2. Đọc chọn phiên bản cao nhất trong các phản hồi. Ghi cần đủ NW phiếu trước khi cập nhật.

| N = 5 | NR / NW | Số nút dừng | Ghi v2 | Đọc khi nút dừng |
| --- | --- | ---: | --- | --- |
| Thiên đọc | 1 / 5 | 1 | Thiếu phiếu | An, v1 |
| Cân bằng | 3 / 3 | 2 | Thành công | Bình, v2 |
| Thiên ghi | 5 / 3 | 2 | Thành công | Thiếu phiếu |
| Mất đa số | 3 / 3 | 3 | Thiếu phiếu | Thiếu phiếu |

Cấu hình 2/2 vi phạm cả hai điều kiện. Cấu hình 2/3 vi phạm điều kiện giao đọc–ghi và 4/2 vi phạm điều kiện giao ghi–ghi. Thử thêm bằng PowerShell tại `lect06-htpt`.

```powershell
.\Lab06\run.bat --n 7 --nr 3 --nw 5 --fail 3
```

Khi còn 4 nút, ghi cần 5 phiếu nên bị từ chối. Đọc cần 3 phiếu và trả về “An”.

## Ảnh chụp màn hình

![Đọc, ghi và kiểm tra cấu hình quorum](screenshots/demo.png)
