# Phân tích và thiết kế: Quay lại, Tiến tới VnExpress

1\. Input / Output

| Chức năng          | Input                    | Output                                                                                     |
| -------------------- | ------------------------ | ------------------------------------------------------------------------------------------ |
| Xem bài đang đọc | Không cần nhập        | In mã bài hiện tại                                                                     |
| Mở bài             | Nhập mã bài           | Mở bài mới, mã sai báo lỗi, mở lại bài hiện tại báo Bạn đang đọc bài A202 |
| Quay lại            | Không cần nhập        | Mở bài trước đó, nếu back rỗng báo Không có bài để quay lại                 |
| Tiến tới           | Không cần nhập        | Mở lại bài vừa rời đi, nếu forward rỗng báo Không có bài để tiến tới       |
| Xem lịch sử        | Chọn back hoặc forward | In danh sách bài, nếu rỗng in (trống)                                                 |
| Thoát               | Không cần nhập        | Kết thúc chương trình                                                                 |

2\. Luồng chương trình

- Khởi tạo Reader với bài hiện tại là A100.
- back dùng deque(maxlen=5), forward dùng list.
- Hiển thị menu và nhập lựa chọn.
- Mở bài mới thì kiểm tra mã, đưa bài hiện tại vào back, chuyển sang bài mới và xóa forward.
- Quay lại thì đưa current vào forward, lấy bài cuối back làm current.
- Tiến tới thì đưa current vào back, lấy bài cuối forward làm current.
- Xem lịch sử thì in danh sách, không thay đổi dữ liệu.
- Thoát thì kết thúc chương trình. Nếu nhập sai thì báo lỗi và hiện lại menu.

3\. Trạng thái sau từng thao tác

| Thao tác  | current | back       | forward    |
| ---------- | ------- | ---------- | ---------- |
| Ban đầu  | A100    | (trống)   | (trống)   |
| Mở A201   | A201    | A100       | (trống)   |
| Mở A202   | A202    | A100, A201 | (trống)   |
| Quay lại  | A201    | A100       | A202       |
| Quay lại  | A100    | (trống)   | A202, A201 |
| Tiến tới | A201    | A100       | A202       |
| Mở A203   | A203    | A100, A201 | (trống)   |

4\. deque(maxlen) và Big-O

Nếu dùng list và xóa bằng pop(0), các phần tử phía sau phải dịch chuyển nên mất thời gian. deque(maxlen=5) tự động xóa bài cũ nhất khi thêm bài mới lúc danh sách đã đủ 5 bài.

- append() và pop() của deque: O(1).
- append() và pop() cuối list: O(1).
- clear(): O(n).
- Xem bài hiện tại: O(1).
- Xem lịch sử: O(n).
- check_code: O(1).

back chỉ lưu tối đa 5 bài, còn forward có thể tăng tùy số lần quay lại.
