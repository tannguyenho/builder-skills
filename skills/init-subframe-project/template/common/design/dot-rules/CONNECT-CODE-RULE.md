Áp dụng khi đồng bộ component từ Subframe về repo, sửa import component trong `apps/src`, hoặc khi tạo / sửa / đổi tên / xoá một component (để giữ bảng trạng thái đúng). Cách đồng bộ, tên thư mục trong code và tình trạng từng component: `apps/docs/COMPONENT-MAP.md`, mục Đồng bộ với code.

## Giữ bảng Đồng bộ với code đúng

Sửa bảng trong cùng lượt (và cùng PR, nếu có):

- Sau mỗi lần chạy đồng bộ: sửa cột Thư mục hiện tại và Trạng thái.
- Tạo component mới: thêm một dòng với trạng thái **Chưa có**.
- Đổi tên: sửa cột Thư mục sau khi đồng bộ.
- Xoá: bỏ dòng.
- Sửa trên Subframe một component đang **Đã đồng bộ**: đổi trạng thái thành **Cần đồng bộ lại**, cho tới lần đồng bộ kế tiếp.

## Code do Subframe sinh

- File `<Tên>.tsx` do Subframe sinh chỉ được thay bằng đồng bộ. Logic thêm vào `index.tsx`. Muốn đổi giao diện thì sửa trên Subframe rồi đồng bộ.
- Đồng bộ xong mà có component đổi tên thư mục thì sửa import trong `apps/src` cùng lượt, chạy lại build, và chỉ xoá thư mục tên cũ khi không còn import nào trỏ tới.
