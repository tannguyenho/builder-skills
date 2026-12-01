Áp dụng khi tạo, sửa một `_SF_`, hoặc thêm / đổi / bỏ một trường hợp của nó. Quy tắc chung cho mọi component (tầng, bên trong component, đặt tên, việc đi kèm): `MAIN-COMPONENT-RULE.md`.

## Snowflake là gì

- Snowflake = MC + context. Cùng một việc nhưng mỗi màn một bố cục thì dùng **một** `_SF_` với variant theo context (ví dụ `_SF_AddItemPopup` có variant cho Home và cho màn khác), không tạo component mới cho từng màn.
- `_SF_` chỉ dùng trong một flow thì nằm ở folder `SF · <tên flow>`. Khi flow thứ hai cần dùng, chuyển nó sang `SF · Dùng chung`.

## Một enum chốt cấu hình

- `_MC_` chứa mọi state và prop; `_SF_` chỉ chứa các trường hợp đã chốt. Cấu hình (mọi prop enum / boolean của `_MC_` / `_EL_` bên trong: state, màu, loại badge, bật / tắt…) chốt theo **một** enum của `_SF_`; page chỉ chọn giá trị enum đó.
- Thiếu trường hợp thì thêm giá trị enum, không mở thêm prop enum / boolean. Nếu `_MC_` chưa vẽ được trường hợp đó thì thêm prop / giá trị vào `_MC_` trước.
- Lý do chỉ một enum: trong Subframe, một instance con chỉ nghe được một prop enum của component cha. Hai enum cùng điều khiển một instance con thì enum đứng trước trong interface xoá cấu hình của enum kia.
- Giá trị enum viết kebab-case, mô tả trường hợp (`empty`, `completed-overdue`), không mô tả nội dung mẫu.
- Nội dung chữ (tiêu đề, số liệu, giờ, nhãn…) được mở thành prop chữ của `_SF_` và nối thẳng xuống prop chữ của `_MC_`, để page sửa nội dung.

## Thêm, đổi, bỏ một trường hợp

1. Rà các page đang vẽ thứ đó (kể cả page còn đặt `_MC_` trực tiếp) để gom đủ trường hợp thật, không đoán.
2. Thêm / đổi / bỏ giá trị enum theo mục trên.
3. Sửa bảng **Các trường hợp** trong design doc của `_SF_`: mỗi giá trị enum một dòng, ghi khi nào dùng, phần chốt sẵn, phần page điền, và page đang cần.

Xong khi: mỗi giá trị enum có đúng một dòng trong bảng Các trường hợp, và không còn dòng của giá trị đã bỏ.
