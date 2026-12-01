Bản đồ toàn bộ component của {{APP_NAME}} theo bốn tầng. Doc này cho biết mỗi component nằm ở đâu, dựng từ gì và đang được ai dùng, để biết sửa một component sẽ ảnh hưởng tới đâu. Quy tắc tầng (ai được dùng ai, folder, đặt tên) nằm ở `design/.rules/MAIN-COMPONENT-RULE.md`, mục Tầng main component. Prop, variant và quy tắc chi tiết của từng component nằm ở design doc của chính component đó.

```
_EL_ (0)  →  _MC_ (0)        →  _SF_ (0)  →  _TP_ (0)  →  Page
Element      Main Component     Snowflake    Template     1 _TP_ làm root + các _SF_ trong slot
```

Mũi tên chỉ chiều được dùng: tầng bên phải dựng từ tầng bên trái, không bao giờ ngược lại. Số trong ngoặc là số component của tầng; sửa khi thêm hoặc xoá component.

## Cách đọc bảng

- **Component:** tên, bấm để mở component trong Subframe.
- **ID:** id của component, dùng cho tool và code.
- **Mô tả, Dùng khi:** tóm tắt từ design doc; chữ sau "→" là component nên dùng thay trong trường hợp đó.
- **Dựng từ:** các component khác nằm trực tiếp trong code, kể cả nội dung mặc định của slot (phần này chỉ để xem trước, bị bỏ khi export).
- **Dùng trong:** chiều ngược lại của "Dựng từ", chỉ tính component, không tính page.

## Cập nhật

Khi nào và sửa gì trong file này: xem `design/.rules/MAIN-COMPONENT-RULE.md` (mục Việc đi kèm) và `design/.rules/CONNECT-CODE-RULE.md`. Lần cập nhật cuối: {{DATE_VN}} (khởi tạo, chưa có component).

## Element · `_EL_` (0)

| Component | ID | Mô tả | Dùng khi | Dựng từ | Dùng trong |
|---|---|---|---|---|---|

## Main Component · `_MC_` (0)

| Component | ID | Mô tả | Dùng khi | Dựng từ | Dùng trong |
|---|---|---|---|---|---|

## Snowflake · `_SF_` (0)

| Component | ID | Mô tả | Dùng khi | Dựng từ | Dùng trong |
|---|---|---|---|---|---|

## Template · `_TP_` (0)

Cột "Dựng từ" của `_TP_` phần lớn là nội dung mặc định của slot, chỉ để xem trước; page tự đặt các `_SF_` vào slot.

| Component | ID | Mô tả | Dùng khi | Dựng từ | Dùng trong |
|---|---|---|---|---|---|

## Lệch cấu trúc hiện tại

Chỗ đang sai rule tầng, rút ra từ cột "Dựng từ" và folder. Ghi ngày phát hiện; sửa xong chỗ nào thì xoá dòng đó. Nhóm theo loại lệch:

- **Tầng dưới dùng tầng trên** (sai chiều EL → MC → SF → TP)
- **`_SF_` dùng `_SF_` khác** (`_SF_` chỉ dựng từ MC + Element)
- **Page đặt `_EL_` / `_MC_` thẳng vào slot** (`design/.rules/TEMPLATE-RULE.md`: page chỉ đặt `_SF_`)

Hiện chưa có chỗ lệch nào.

## Giới hạn của bản đồ

- Cột "Dựng từ" đọc từ code có metadata của editor, nên gồm cả nội dung mặc định của slot. Component nào được đọc từ code export thay vì code editor thì ghi tên vào đây, vì slot mặc định của nó có thể thiếu component con.
- Cột "Dùng trong" không tính page. Muốn biết page nào dùng một component, hỏi agent: `get_component_info` trả về danh sách page đang dùng component đó.

## Đồng bộ với code

Component trên Subframe được Subframe CLI đồng bộ về repo, vào `apps/src/components/<Tên>/`. Mỗi component có ba file: `<Tên>.tsx` do Subframe sinh, không sửa tay; `index.tsx` là file bọc để thêm logic; `<Tên>.md` là design doc. Page không đồng bộ bằng CLI.

Tên thư mục trong code là tên export của component: `_EL_` → `_El_`, `_MC_` → `_Mc_`, `_SF_` → `_Sf_`, `_TP_` → `_Tp_` (ví dụ `_TP_Home` → `_Tp_Home/`). Kiểm lại ở lần đồng bộ đầu tiên rồi sửa quy ước này nếu lệch.

**Tình trạng ngày {{DATE_VN}}:** repo mới, `apps/` chỉ có khung thư mục. Chưa có component nào trong code. Chưa cài Subframe CLI, chưa có script đồng bộ và file cấu hình sync; thêm tên script và đường dẫn file cấu hình vào mục này khi tạo. Chưa có bản đồ page ↔ file code.

Trạng thái: **Đã đồng bộ** = có thư mục trong code, cùng phiên bản với Subframe · **Cần đồng bộ lại** = đã có thư mục, nhưng component đã được sửa trên Subframe sau lần đồng bộ cuối · **Chưa có** = chưa có trong code.

| Component | Thư mục hiện tại | Thư mục sau khi đồng bộ | Trạng thái |
|---|---|---|---|
