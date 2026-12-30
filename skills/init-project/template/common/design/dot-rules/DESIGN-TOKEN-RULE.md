Kiến trúc và cách đặt tên token màu. Vai trò từng màu trong sản phẩm (khi nào dùng brand, đỏ, trung tính…) xem `DESIGN-GUIDELINE.md`, mục Màu.

## Ba tầng token

| Tầng | Trả lời câu hỏi | Ví dụ | Trỏ về | Ai dùng |
|---|---|---|---|---|
| 1 · Primitive | Có những màu gì? Mỗi họ màu chia bậc | Gray 1…12, Red 1…12 (dùng thang Radix 1–12 thay cho 50–900) | Mã hex | Chỉ tầng 2 và 3 |
| 2 · Theme brand | Màu brand là gì, để một DS áp được cho nhiều brand | brand-primary-1…12 | Mã hex riêng của brand, hoặc tầng 1 | Chỉ tầng 3 |
| 3 · Semantic | Màu này làm việc gì: nền, chữ, viền, báo lỗi? | bg-brand-primary, object-primary, border-default, bg-error | Tầng 1 (trung tính, trạng thái) hoặc tầng 2 (brand) | Page và component |

- Trỏ theo một chiều: 3 → 2 / 1. Không nhảy tầng: semantic không chứa mã hex, page và component không dùng thẳng primitive hay brand.
- **Page và component đều dùng thẳng token tầng 3.** Không có token riêng cho từng component (không có tầng 4), cả trong design lẫn trong code.
- Đổi brand chỉ đổi tầng 2 (hoặc tạo một theme khác trong file design), không động tới tầng 3.
- Folder token trong file design: tầng 1 `primitive` · tầng 2 `brand` · tầng 3 `bg`, `object`, `border`. Thêm folder tầng 3 mới (ví dụ cho một nhóm màu phân loại của domain) thì ghi vào đây trước.

## Đọc tên token: loại - vai trò _ mức độ _ trạng thái

`bg-brand-primary_subtle_hover` = nền · vai trò brand chính · mức nhạt · khi hover.

Dấu `-` nối loại với vai trò; dấu `_` nối mức độ và trạng thái.

| Phần | Bắt buộc | Giá trị |
|---|---|---|
| Loại | Có | `bg` (nền) · `object` (chữ và icon, cùng một màu) · `border` (viền, đường kẻ) |
| -vai trò | Có | `-layer-1` → `-layer-4`, `-brand-primary`, `-brand-secondary`, `-selected`, `-disabled`, `-inverse`, `-hover`, `-focus`, `-skeleton`, `-overlay`, `-onbrand`, `-placeholder`, `-error`, `-warning`, `-success`, `-information` |
| _mức độ | Không, bỏ trống là mặc định | `_subtle`, `_strong` |
| _trạng thái | Không, bỏ trống là mặc định | `_hover` (di chuột), `_press` (đang nhấn chuột), `_active` (đang bật / đang mở, ví dụ nút đang mở menu) |

Vai trò riêng của domain (ví dụ màu phân loại, mức ưu tiên) được thêm vào bảng trên sau khi PO chốt, kèm danh sách giá trị của nó.

## Chọn theo vai trò, không chọn mã màu

Chọn token theo việc phần tử đó làm, không theo màu nhìn thấy. Hai token cùng giá trị vẫn là hai token khác nhau nếu khác vai trò; khi một vai trò đổi màu, chỉ phần tử mang vai trò đó đổi theo.

Sai: lấy bg-inverse làm viền đang chọn, lấy token chữ làm viền hover, lấy bg-hover làm rãnh thanh kéo vì "cùng xám", lấy token viền tô chấm tròn vì "cùng Gray 7". Đúng: border-selected, border-default_strong_hover, bg-layer-3, bg-layer-4_strong.

Đường kẻ vẽ bằng nền (vạch thang đo, gạch chân tab, đường nối bước, divider) và vòng outline (vòng sáng quanh nút kéo) vẫn là vai trò viền: dùng token `border-*`. Chấm, thanh, mảng màu không phải đường kẻ: dùng `bg`.

## Danh sách token

Mọi token đang có, kèm alias và chỗ dùng, nằm ở `design/DESIGN-TOKEN.md`. File này chỉ giữ rule.

## Quy trình khi cần một màu

Làm đúng thứ tự dưới đây mỗi khi tô màu cho một phần tử, trong page hay trong component, kể cả chỉnh nhỏ. Không bỏ bước, không đoán.

### Bước 1 · Phần tử nằm ở đâu?

- **Trong page hoặc trong component:** đều dùng token tầng 3. Sang bước 2.
- Không tô lại component con từ component cha. Màu sai thì sửa class màu trong chính component con.

### Bước 2 · Ghép tên token tầng 3 bằng bốn câu hỏi

Trả lời theo thứ tự, mỗi câu chọn đúng một giá trị trong bảng "Đọc tên token":

1. **Loại:** tô cái gì? Mảng nền, chấm, thanh → `bg`. Chữ hoặc icon → `object`. Viền, đường kẻ, vòng outline → `border`. Đường kẻ vẽ bằng nền (vạch thang đo, gạch chân tab, đường nối bước) vẫn là `border`.
2. **Vai trò:** phần tử làm việc gì? Đây là lớp nền, đang chọn, bị tắt, báo lỗi, hay brand…? Chọn theo việc nó làm, không theo màu muốn có.
3. **Mức độ:** mặc định, nhạt hơn (`_subtle`) hay đậm hơn (`_strong`)?
4. **Trạng thái:** lúc nghỉ, di chuột (`_hover`), đang nhấn (`_press`) hay đang bật / đang mở (`_active`)?

Ghép lại thành `loại-vai trò_mức độ_trạng thái` (bỏ phần nào là mặc định), rồi tìm trong `design/DESIGN-TOKEN.md`, mục Tầng 3 · Semantic.

- **Có rồi:** dùng token đó.
- **Chưa có, vai trò có trong danh sách:** sang bước 3. Màu gốc đã có (ví dụ Gray 7) không thay được bước này: phần tử vẫn phải dùng một token tầng 3.
- **Vai trò không có trong danh sách:** dừng lại, báo PO. Không tự thêm vai trò, không mượn vai trò gần giống.

### Bước 3 · Tạo token tầng 3

- Trỏ về tầng 2 nếu là màu brand. Trỏ về tầng 1 nếu là trung tính hoặc trạng thái (error, success, warning). Không nhập mã hex.
- Chọn bậc theo quy ước bậc ở `DESIGN-GUIDELINE.md`.
- Bậc của trạng thái tính từ bậc lúc nghỉ:

| Nền lúc nghỉ | _hover | _press |
|---|---|---|
| Trong suốt hoặc bậc 1 (layer-1) | 3 | 4 |
| Nhạt bậc 3 (_subtle, layer-3) | 4 | 5 |
| Đặc bậc 9 (brand, error) | 10 | 11 |
| Đảo bậc 12 (inverse, selected_strong) | 11 | 10 |

- Đặt vào folder theo loại: `bg`, `object`, `border`.
- Chế độ tối đi theo bảng gốc. Không đặt giá trị tối riêng ở tầng 3.
- Thêm token vào `design/DESIGN-TOKEN.md`, đúng cụm của nó, kèm alias và chỗ dùng.

### Bước 4 · Kiểm trước khi lưu

- Tên đúng mẫu: `-` sau loại và giữa các chữ của vai trò, `_` trước mức độ và trạng thái.
- Loại token khớp thuộc tính: class `bg-` dùng token `bg`, `text-` dùng `object`, `border-` / `outline-` dùng `border`. Ngoại lệ duy nhất: đường kẻ vẽ bằng nền.
- Chỉ trỏ xuống một tầng. Không có mã hex ở tầng 3.
- Không trùng vai trò: đã có token cùng vai trò thì dùng lại. Hai token cùng giá trị nhưng khác vai trò thì vẫn giữ riêng.
- Không mượn token trạng thái làm màu cho trạng thái khác (ví dụ `bg-hover` làm rãnh, nền tĩnh). Ngoại lệ phải được PO chốt và ghi vào `DESIGN-GUIDELINE.md`.
- Đủ trạng thái:
  - Phần tử bấm được có màu cho hover và press, và disabled nếu tắt được.
  - Phần tử chọn được có màu cho selected và selected + hover.
  - Ô nhập có màu cho focus (`border-focus`) và lỗi (`border-error`).
- Tương phản đạt ở cả sáng và tối: chữ ≥ 4,5:1, icon và viền control ≥ 3:1.

### Không được

- Đổi tên hoặc xoá token có sẵn khi chưa hỏi PO.
- Dùng token khác loại.
- Tạo token riêng cho một component (tầng 4).
- Tạo token "để dành" khi chưa có phần tử nào dùng.

### Ví dụ

Viền của Chip khi hover:

- Bước 1: phần tử thuộc component Chip, dùng tầng 3.
- Bước 2: loại `border`, vai trò `default`, mức mặc định, trạng thái `_hover` → `border-default_hover`. Nếu token đã có thì dùng thẳng trong Chip.

Nền nút brand khi nhấn:

- Bước 2: loại `bg`, vai trò `brand-primary`, mức mặc định, trạng thái `_press` → `bg-brand-primary_press`.

Chấm xám đặc (Gray 7) cho một chú thích:

- Bước 2: tô một chấm, nên loại là `bg`, không phải `border` dù có token viền từng là Gray 7. Vai trò `layer-4`, mức `_strong` → `bg-layer-4_strong`.
- Bước 3: nếu chưa có thì tạo `bg-layer-4_strong` → Gray 7. Không dùng thẳng Gray 7.

Nền của một khối mang vai trò chưa có (ví dụ khối "đề xuất tự động"):

- Bước 2: loại `bg`. Vai trò "đề xuất tự động" không có trong danh sách.
- Dừng lại, báo PO: cần thêm vai trò mới, hay khối này dùng vai trò có sẵn (ví dụ `layer-2`) kèm một chip nhận diện.

## Bóng

Chưa có bộ token bóng. Thêm bóng thì ghi tên, giá trị và chỗ dùng vào `design/DESIGN-TOKEN.md`, mục Cụm khác, sau khi PO chốt.
