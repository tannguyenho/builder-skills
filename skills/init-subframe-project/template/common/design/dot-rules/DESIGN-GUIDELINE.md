Doc này nói **dùng gì, ở đâu**. Kiến trúc và cách tạo token màu: `DESIGN-TOKEN-RULE.md`. Cách dựng page và component (template, Snowflake, tầng component): `TEMPLATE-RULE.md`, `MAIN-COMPONENT-RULE.md`, `SNOWFLAKE-RULE.md`.

Mục ghi _chưa chốt_ thì điền sau khi PO chốt (định hướng hình ảnh ở `design/VISUAL-DIRECTION.md`). Khi một mục còn _chưa chốt_ mà cần dùng, hỏi PO thay vì tự chọn.

## Thương hiệu

- **Tên:** {{APP_NAME}}.
- **Màu brand:** _chưa chốt_ (brand-primary). Cách dùng: mục Màu.
- **Biểu tượng:** _chưa chốt_.

## Nguyên tắc

Khi lưỡng lự, theo các nguyên tắc dưới đây.

1. **Màu chỉ để báo trạng thái hoặc chỉ chỗ cần nhìn.** Mặc định là trung tính.
2. **Trung thực về trạng thái.** Đang tải, chờ đồng bộ, lỗi, có Hoàn tác đều hiện rõ; toast nói đúng việc vừa xảy ra.

Nguyên tắc riêng của sản phẩm: _chưa chốt_.

## Màu

### Mặc định trung tính

Mọi phần tử mới (control, thanh, vạch, nền, viền, icon) bắt đầu bằng token trung tính. Chỉ dùng màu khi phần tử có tên trong cột "Dùng cho" của bảng Vai trò màu. Không có tên → trung tính, kể cả khi trông nhạt. Lưỡng lự giữa brand và trung tính → trung tính.

Page và component dùng thẳng token ngữ nghĩa; không dùng bảng gốc hay mã hex. Thiếu vai trò thì dừng lại, báo PO, không lấy tạm bảng gốc.

### Vai trò màu

| Vai trò | Sắc | Token | Dùng cho | Không dùng cho |
|---|---|---|---|---|
| Nhấn | Brand (brand-primary) | bg-brand-primary (_hover, _press, _subtle, _subtle_hover), object-brand-primary, border-brand-primary | Nút brand; _chưa chốt_ | Đang chọn, focus, trang trí; mọi thứ mang nghĩa cảnh báo |
| Thành công | Xanh lá (Green) | bg-success, bg-success_subtle, object-success | Hoàn thành; _chưa chốt_ | |
| Cảnh báo | Hổ phách (Amber) | bg-warning, bg-warning_subtle, object-warning | _chưa chốt_ | |
| Nguy hiểm | Đỏ (Red) | bg-error (_hover, _press, _subtle, _subtle_hover), object-error, border-error | Lỗi, nút xoá; _chưa chốt_ | |
| Trung tính | Xám (Gray), 12 bậc | bg-layer-*, bg-hover*, bg-selected*, bg-inverse*, object-*, border-* trung tính | Nền, chữ, viền; đang chọn, focus; mọi thứ không có tên ở các dòng trên | |

- **Màu không bao giờ là dấu hiệu duy nhất.** Lỗi, cảnh báo, đang chọn luôn kèm icon, chữ hoặc hình dạng.
- Vai trò màu riêng của domain (màu phân loại, mức ưu tiên…) thêm một dòng vào bảng này, kèm token và rule đặt tên ở `DESIGN-TOKEN-RULE.md`.

### Đang chọn

Dùng trung tính, không dùng brand. Phân biệt bằng hình dạng (nền, viền, chữ đậm, ✓), không chỉ bằng sắc độ.

| Phần tử | Cách vẽ |
|---|---|
| Control nhỏ: Checkbox, Radio, Toggle, ToggleGroup, ngày trong DatePicker, bước hiện tại của Steps | Nền bg-selected_strong, nội dung object-inverse, viền border-selected |
| Card lựa chọn (CheckboxCard) | Viền border-selected 1 px, nhãn đậm, ✓ object-primary |
| Mục danh sách (NavItem, Chip) | Nền bg-selected (hover là bg-hover), chữ đậm object-primary |
| Item Select / Combobox / Menu | ✓ + chữ đậm |
| Tabs | Gạch chân border-selected |
| Thanh kéo / chọn khoảng | Rãnh bg-layer-3, đoạn đã chọn bg-selected_strong, nút kéo nền bg-layer-1 viền 2 px border-selected |

### Quy ước bậc

1–2 nền trang · 3–5 nền nhạt / hover · 6–8 viền · 9–10 nền đặc · 11–12 chữ và icon.

Ngoại lệ: viền control (ô nhập, Checkbox, Radio, Toggle) dùng bậc 9 (border-default_strong), hover bậc 10, để đạt 3:1. Viền trang trí (card, divider, popover) giữ bậc 6 (border-default).

### Sáng, tối và tương phản

- Vẽ sáng trước. Tối tự đổi qua token, không vẽ tay từng màn. Mặc định theo cài đặt của hệ điều hành. Kiểm cả hai chế độ trước khi chốt màn.
- object-onbrand và object-inverse cùng trỏ Gray 1. Nền đặc bậc 9 giữ màu ở cả hai chế độ, nên ở chế độ tối nút đặc có chữ tối.
- bg-inverse và bg-selected_strong đảo theo chế độ (gần đen khi sáng, gần trắng khi tối), nên control đang chọn luôn tương phản với nền.
- Chỗ tương phản sát ngưỡng (chữ trên nút đặc, chữ trên nền cảnh báo, viền control trên nền layer đậm) thì đo ở cả hai chế độ và ghi kết quả vào mục này.

## Trạng thái tương tác

Mọi thứ bấm được có Hover, Press, và Disabled nếu tắt được. Active (đang bật / đang mở, ví dụ nút đang mở menu) dùng khi có.

| Loại control | Hover | Press |
|---|---|---|
| Nút brand | bg-brand-primary_hover | bg-brand-primary_press |
| Nút primary đảo màu | bg-inverse_hover | bg-inverse_press |
| Nút danger (đỏ đặc) | bg-error_hover | bg-error_press |
| Control đặc đang chọn (Checkbox / Radio đã chọn, Toggle bật, ToggleGroup, ngày đang chọn) | bg-selected_strong_hover | bg-selected_strong_press |
| Trung tính trong suốt hoặc trên bg-layer-1 (ghost, secondary, tab, dòng / card bấm được, menu item, Collapse, Link) | bg-hover | bg-hover_press |
| Mục danh sách đang chọn (NavItem, Chip) | bg-selected_hover | — |
| Nguy hiểm dạng ghost (danger-ghost, menu item xoá) | bg-error_subtle | bg-error_subtle_hover |
| Checkbox / Radio / Toggle chưa chọn | Viền border-default_strong_hover | Nền bg-hover_press |
| Nút kéo của thanh kéo | Vòng 4 px border-default_subtle | Vòng border-default_subtle_press |
| Ô nhập (TextField, TextArea, Select, NumberInput, SearchInput…) | Viền border-default_strong → border-default_strong_hover | — |
| Nút trên nền tối (inverse-ghost) | bg-inverse_hover | bg-inverse_press |

### Focus

- **Click chuột không hiện vòng focus.** Trong Subframe, Button, IconButton, Checkbox, Radio, Toggle, Tabs không vẽ trạng thái Focused.
- **Bàn phím (trong code):** mọi control tới được bằng Tab. Vòng focus dùng focus-visible (không dùng focus): viền 2 px border-focus, cách control 2 px.
- **Ô nhập luôn có focus**, cả khi click lẫn Tab: viền border-focus 1 px (trung tính, không brand).
- **Ô nhập báo lỗi:** viền border-error.

### Disabled

- **Control** (nút, ô nhập, Checkbox, Radio, Toggle, menu item…): nền bg-disabled, chữ / icon object-disabled, không đổi khi hover, nhấn.
- **Phần tử mang màu nhận diện** (Badge, tag, mọi component có biến thể theo màu phân loại hoặc màu trạng thái): giữ màu, làm mờ cả phần tử 40% (opacity-40 trên root). Không đổi sang bg-disabled vì mọi màu sẽ thành một xám; không tạo token _disabled riêng. Trong component: prop boolean `disabled` (mặc định tắt), chỉ gắn opacity-40 lên root.

## Chữ

Font: _chưa chốt_. Tối đa hai họ font, tối đa hai độ đậm (token đậm có hậu tố "- B").

| Token | Cỡ / dòng | Dùng cho |
|---|---|---|
| _chưa chốt_ | | |

- **Số cần thẳng cột dùng tnum:** đồng hồ, thời lượng, số liệu xếp hàng dọc.
- **Dấu tiếng Việt hai tầng** ("Ế", "ỗ") dễ bị cắt: kiểm mọi component bằng chuỗi "Ếch ỗng Ữ Ặ" ở cỡ nhỏ nhất nó dùng. Line-height dưới 1,5 dễ cắt; nếu cắt thì tăng line-height của token, không sửa riêng từng chỗ.

## Icon

Bộ icon: _chưa chốt_. Chỉ dùng một bộ đã upload vào project Subframe; không dùng icon mặc định của Subframe song song, không trộn hai bộ.

- **Màu:** monotone, cùng token object-* với chữ. Icon mang nghĩa (cảnh báo, lỗi) dùng object-primary hoặc màu ngữ nghĩa, không object-secondary.
- **Icon không chữ** luôn có nhãn cho trình đọc màn hình và tooltip.
- **Icon bộ đã chọn không có:** vẽ đúng lưới, độ dày nét và kiểu đầu nét của bộ đó.

### Icon cho khái niệm của app

Một khái niệm một icon, ở mọi màn. Đổi thì đổi ở đây trước.

| Khái niệm | Icon |
|---|---|
| _chưa chốt_ | |

## Bo góc, bóng, viền

| Token | Giá trị | Dùng cho |
|---|---|---|
| _chưa chốt_ | | |

- **Bóng:** hover dùng nền, không dùng bóng. Popover, dialog, toast phân tầng bằng viền border-default + nền khác lớp dưới, tới khi có bộ token bóng.

## Bố cục

Kích thước màn hình và breakpoint cần vẽ: _chưa chốt_ (theo nền tảng ở `CLAUDE.md` gốc).

## Chuyển động

Thời lượng và easing: _chưa chốt_. Chỉ dùng chuyển động khi nó giải thích việc vừa xảy ra (phần tử di chuyển tới chỗ mới, panel trượt vào, dòng xoá thu lại, Hoàn tác hiện lại tại chỗ).

Khi hệ điều hành tắt hoạt ảnh: chỉ fade ngắn.

## Khả năng truy cập (WCAG 2.1 AA)

- Tương phản ở cả sáng và tối: chữ ≥ 4,5:1; chữ lớn, icon, viền control ≥ 3:1.
- Mọi thao tác làm được bằng phím, kể cả kéo thả.
- Bố cục không vỡ ở text scaling 150% của hệ điều hành.
- Tôn trọng cài đặt tắt hoạt ảnh của hệ điều hành (xem Chuyển động).

## Giọng văn

Ngôn ngữ giao diện: _chưa chốt_.

- Sentence case.
- Câu ngắn, mở đầu bằng động từ.
- Không dấu chấm than, không đùa trong lỗi. Lỗi nói đủ hai ý: việc gì không làm được + làm gì tiếp.
- Toast nói đúng việc đã xảy ra, kèm Hoàn tác nếu có.
- Help text chỉ thêm khi chức năng không phổ thông, cần giải thích, hoặc khi báo lỗi.
- Thuật ngữ trên giao diện dùng đúng `context/GLOSSARY.md`.
- Giao diện tiếng Việt: không pha tiếng Anh ngoài thuật ngữ đã chốt; ngày giờ kiểu Việt ("Thứ Năm 06/11", "09:40").

## Tham chiếu

### Đối chiếu với component.gallery

Tên trong thư viện component của {{APP_NAME}} khác tên chuẩn ở component.gallery thì ghi vào bảng. Đọc tài liệu ngoài thì tìm theo cột phải; dựng trong Subframe thì dùng tên cột trái.

| {{APP_NAME}} | component.gallery |
|---|---|

### Ngữ nghĩa khi chuyển sang code

Subframe không giữ role, aria hay thẻ button cho component tự dựng. Design doc của từng component ghi phần cần làm trong code (mục RULES, "trong code"). Tối thiểu:

- Phần tử bấm được là `<button>`, liên kết là `<a>`.
- Banner có role alert / status; Collapse có aria-expanded; Steps có aria-current.
- Header và Toolbar là `<header>`; Separator có role separator.
- SearchInput là input type search có nhãn.
