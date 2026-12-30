Bản đồ toàn bộ component của {{APP_NAME}} theo bốn tầng. Doc này cho biết mỗi component nằm ở đâu, dựng từ gì và đang được ai dùng, để biết sửa một component sẽ ảnh hưởng tới đâu. Quy tắc tầng (ai được dùng ai, folder, đặt tên) nằm ở `design/.rules/MAIN-COMPONENT-RULE.md`, mục Tầng main component. Prop, variant và quy tắc chi tiết của từng component nằm ở design doc của chính component đó.

```
_EL_ (0)  →  _MC_ (0)        →  _SF_ (0)  →  _TP_ (0)  →  Page
Element      Main Component     Snowflake    Template     1 _TP_ làm root + các _SF_ trong slot
```

Mũi tên chỉ chiều được dùng: tầng bên phải dựng từ tầng bên trái, không bao giờ ngược lại. Số trong ngoặc là số component của tầng; sửa khi thêm hoặc xoá component.

## Cách đọc bảng

- **Component:** tên, bấm để mở component trong file design.
- **ID:** id của component, dùng cho tool và code.
- **Mô tả, Dùng khi:** tóm tắt từ design doc; chữ sau "→" là component nên dùng thay trong trường hợp đó.
- **Dựng từ:** các component khác nằm trực tiếp trong code, kể cả nội dung mặc định của slot.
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

- Cột "Dùng trong" không tính page. Muốn biết page nào dùng một component, tra trong file design hoặc tìm import trong `apps/src`.

## Đồng bộ với code

Component trong design được đồng bộ về repo, vào `apps/src/components/<Tên>/`. Mỗi component có ba file: `<Tên>.tsx` là phần giao diện, bám đúng design; `index.tsx` là file bọc để thêm logic; `<Tên>.md` là design doc.

Tên thư mục trong code là tên component theo kiểu PascalCase của tiền tố: `_EL_` → `_El_`, `_MC_` → `_Mc_`, `_SF_` → `_Sf_`, `_TP_` → `_Tp_` (ví dụ `_TP_Home` → `_Tp_Home/`). Kiểm lại ở lần đồng bộ đầu tiên rồi sửa quy ước này nếu lệch.

**Tình trạng ngày {{DATE_VN}}:** repo mới, `apps/` chỉ có khung thư mục. Chưa có component nào trong code. Chưa chốt cách đồng bộ (tay hay bằng công cụ); ghi cách làm, tên script và file cấu hình (nếu có) vào mục này khi chốt. Chưa có bản đồ page ↔ file code.

Trạng thái: **Đã đồng bộ** = có thư mục trong code, cùng phiên bản với design · **Cần đồng bộ lại** = đã có thư mục, nhưng component đã được sửa trong design sau lần đồng bộ cuối · **Chưa có** = chưa có trong code.

| Component | Thư mục hiện tại | Thư mục sau khi đồng bộ | Trạng thái |
|---|---|---|---|
