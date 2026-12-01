Áp dụng khi dựng, sửa, review một page hoặc đặt template lên canvas. Component được dùng trong template: `SNOWFLAKE-RULE.md`.

## 1 page = 1 template + các Snowflake

- Root của page là **đúng một** template `_TP_` trong folder Template (ví dụ `_TP_Home`, `_TP_SettingsLayout`, `_TP_Onboarding`).
- Mọi thứ page đặt vào slot của template là instance `_SF_` của flow đó (hoặc `SF · Dùng chung`). Không đặt `_EL_`, `_MC_`, stack hay text rời trong page, kể cả trong slot của template hay của một `_SF_` khác. Thiếu thì bọc thành một `_SF_` mới, không đặt tạm.
- Phần giống nhau giữa các màn (sidebar điều hướng, rail…) thuộc về template `_TP_` hoặc một `_SF_` dùng chung, không lặp lại trong từng page.
- Mỗi instance `_SF_` điền nội dung riêng, không để nhiều instance cạnh nhau cùng nội dung mặc định.

## Sắp xếp page trên canvas

- Mỗi canvas là một flow, đặt tên theo flow đó (Onboarding, Home, Cài đặt…). Một view riêng trên sidebar thì có canvas riêng.
- Trái → phải là luồng chính (happy case), theo đúng thứ tự người dùng thao tác.
- Trên → dưới là từ happy case tới edge case: hàng 1 là luồng chính, hàng dưới là nhánh phụ / cách làm thay thế, dưới cùng là trạng thái trống, lỗi.
- Nhánh rẽ đặt ngay dưới bước nó rẽ ra; một nhánh có nhiều bước thì đi tiếp sang phải trên cùng hàng.
- Tạo page mới thì đặt luôn vào đúng chỗ theo quy tắc này.
