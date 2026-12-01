Áp dụng khi tạo, sửa, đổi tên, chuyển folder, xoá hoặc review một component ở mọi tầng. Quy tắc riêng của `_SF_`: `SNOWFLAKE-RULE.md`. Đặt component vào page: `TEMPLATE-RULE.md`.

## Tầng main component

Bốn tầng, chỉ dùng xuôi một chiều (tầng dưới không dùng tầng trên):

| Tầng | Tiền tố tên | Folder | Dựng từ | Ai được dùng |
|---|---|---|---|---|
| Element | `_EL_` | Element | Phần tử cơ bản (stack, text, icon) và element khác | Main component |
| Main Component | `_MC_` | Main Component | Element (và `_MC_` khác) | Snowflake, Template |
| Snowflake | `_SF_` | `SF · <tên flow>` — mỗi flow (canvas) một folder; dùng ở từ hai flow trở lên thì để `SF · Dùng chung` | MC + Element + context của flow | Page (đặt vào slot của template) |
| Template | `_TP_` | Template | MC + Element: khung màn (sidebar, toolbar, vùng nội dung, panel, rail) | Page (làm root) |

## Bên trong component

Chỉ `_EL_` được dựng từ phần tử cơ bản. Từ `_MC_` trở lên, mọi thứ nhìn thấy đều là instance của component tầng dưới.

- Chữ: `_EL_Text` (hoặc `_EL_Heading`, hoặc prop chữ của element con: label, title, description…). Không đặt span / p rời trong `_MC_`, `_SF_`, `_TP_`, kể cả nhãn nhỏ và con số ("2/4", "1:30").
- Control và icon mang hành động: element tương ứng (`_EL_Button`, `_EL_IconButton`, `_EL_Checkbox`, `_EL_Chip`…). Không vẽ icon rời có hover / click.
- Được vẽ tại chỗ: stack bố cục (khung, hàng, cột, khoảng cách, căn lề), khung bọc để bật / tắt hoặc chặn bấm (hidden, pointer-events-none), và viền / nền của chính khung component.
- Element thiếu một trạng thái (gạch ngang, placeholder, tnum, đậm…) thì thêm prop vào element đó, rồi dùng lại. Không quay về vẽ chữ hay icon rời để có trạng thái.
- Phần lặp lại và có nghĩa khi đứng riêng (một dòng trong danh sách, một ô số liệu…) là một `_EL_` riêng trong folder Element, không làm subcomponent bên trong `_MC_`. Subcomponent chỉ dành cho phần không có nghĩa khi tách khỏi component cha.
- Hai chỗ cần cùng một thứ (ví dụ nút ✓ hoàn thành ở card và ở màn chi tiết) thì dùng chung một element, không vẽ hai bản.
- Khi review một component: thấy span / p, icon rời có tương tác, hoặc div tô màu (chấm, vạch) nằm ngoài `_EL_` thì coi là lỗi: thay bằng element có sẵn, hoặc báo PO là thiếu element.

## Đặt tên

- `<tiền tố><TênPascalCase>`, ví dụ `_EL_Button`, `_MC_Dialog`, `_SF_ItemCard`, `_TP_Home`. Tạo component mới thì đặt tiền tố và folder ngay.
- Giữ đúng tiền tố tầng trong tên. Không đổi tên component sẵn có khi chưa hỏi PO.
- Đổi tên, đổi variant một `_SF_` hoặc `_TP_` thì kiểm các page dùng nó trong cùng lượt (page trỏ component theo id nên tên tự đổi; prop / variant thì phải kiểm).

## Việc đi kèm, làm trong cùng lượt

Không đợi được nhắc.

- **Tạo component mới:**
  - Viết design doc cho nó. Khuôn doc: mô tả một dòng, USE WHEN, DON'T, KEYWORDS, PROPS, PLATFORM-HANDLED, RULES, và SUB-ELEMENTS nếu có subcomponent.
  - Thêm một dòng cho nó vào `apps/docs/COMPONENT-MAP.md`, đúng bảng của tầng, xếp theo ABC: tên kèm link, id, mô tả, dùng khi, dựng từ. Thêm tên nó vào cột "Dùng trong" của mọi component nó dựng từ.
  - Thêm dòng trạng thái đồng bộ cho nó theo `CONNECT-CODE-RULE.md`.
- **Sửa component:** review design doc của nó, đối chiếu với component mới: USE WHEN / DON'T, PROPS, RULES, SUB-ELEMENTS, KEYWORDS. Chỗ nào lệch thì cập nhật doc.
- **Đổi component con bên trong, đổi tên, chuyển folder hoặc xoá:** sửa `apps/docs/COMPONENT-MAP.md`: dòng của chính nó, cột "Dùng trong" của các component con liên quan, và mục Lệch cấu trúc nếu chỗ lệch vừa được sửa hoặc vừa sinh ra.

Xong khi (cả tạo lẫn sửa): component có đúng một design doc và đúng một dòng trong `apps/docs/COMPONENT-MAP.md`; mọi prop, variant, subcomponent trong code đều có trong doc; mọi quy tắc trong doc còn đúng với component; cột "Dựng từ" khớp với code.

## Giới hạn của Subframe khi vẽ trạng thái

Subframe tự bỏ một số class trạng thái khi lưu mà không báo lỗi. Sau mỗi `edit_component`, đọc lại code trả về để chắc class vừa thêm còn đó. Class nào bị bỏ thì ghi màu đúng vào RULES của design doc component đó, kèm ghi chú "trong code", để lúc làm app vẫn có.

Các trường hợp đã gặp:

- **Trạng thái chọn bằng phím (**`data-[highlighted]`**) không ghép được với variant.** Ví dụ: item danger của một Menu khi chọn bằng phím vẫn ra nền xám trên canvas. Trong code dùng màu giống hover.
- **Class trạng thái đặt trong nội dung mặc định của slot chỉ có ở bản xem trước.** Nội dung mặc định của slot bị bỏ khi export, nên page tự đặt nội dung riêng vào slot sẽ mất hover và nhấn. Ví dụ: trigger của một Collapse. Trạng thái cần có ở mọi page thì đặt lên element nằm ngoài slot.
- **Class bật outline lúc nhấn bị bỏ.** Ví dụ: vòng quanh nút kéo của một RangeSlider không giữ được khi kéo chuột ra khỏi nút. Phải làm trong code.
