---
name: init-subframe-project
description: >-
  Dựng khung repo cho một dự án mới design trên Subframe: cấu trúc folder
  context/ design/ apps/ docs/ planning/ scripts/ source/ kèm CLAUDE.md từng
  folder, rule design (bốn tầng component _EL_/_MC_/_SF_/_TP_, design token,
  Snowflake, Template, đồng bộ code từ Subframe), khung apps/ theo stack, rồi
  cấu hình agent bằng setup-agent.
disable-model-invocation: true
---

# Init Subframe project

Dựng khung repo cho một dự án mới mà design nằm trên Subframe: cấu trúc folder, `CLAUDE.md` của từng folder, bộ rule design, khung `apps/`, rồi cấu hình issue tracker và tài liệu domain bằng `setup-agent`.

Template là bộ rule đã chốt, nằm ở `template/` trong thư mục của skill này; `scripts/scaffold.py` chép nó vào repo. Nội dung rule đi nguyên văn từ template: muốn đổi rule cho mọi dự án sau thì sửa template trong repo builder-skills, không sửa tay sau khi dựng.

## Quy trình

### 1. Khảo sát thư mục đích

Thư mục đích là gốc repo đang mở, trừ khi user chỉ chỗ khác.

- `git status`: đây có phải repo git không, đang có thay đổi chưa commit không.
- Chạy thử script để biết file nào đã có sẵn và sẽ bị bỏ qua (giá trị tạm không ảnh hưởng danh sách này; số file tạo mới còn tăng thêm theo stack chọn ở bước 2):

  ```bash
  python <thư mục skill>/scripts/scaffold.py --target <đích> --app-name x --summary x --stack undecided --dry-run
  ```

Xong khi: có danh sách "Bỏ qua vì đã có" của dry-run.

### 2. Hỏi user

Hỏi trong một lượt, mỗi mục kèm phương án khuyến nghị:

- **Tên app**: dùng trong mọi `CLAUDE.md`, README, CONTEXT.
- **Mô tả một câu**: app làm gì, cho ai.
- **Stack của `apps/`**:
  - `tauri-react`: app desktop Tauri + React + TypeScript (frontend `src/`, Rust `src-tauri/`, gọi Rust chỉ qua `src/ipc/`)
  - `web-react`: web app React + TypeScript + Vite (gọi server chỉ qua `src/api/`)
  - `undecided`: chưa chốt; chỉ tạo `src/components/` cho Subframe, `ARCHITECTURE.md` hướng dẫn ghi ADR khi chốt. Khuyến nghị khi user chưa chắc.
- **Tên project Subframe**: được ghi vào `design/CLAUDE.md` (rule đồng bộ doc **Agent Rule**). Chưa có thì bỏ trống.

Dry-run có file "Bỏ qua vì đã có" thì nói luôn trong lượt hỏi này: file đó được giữ nguyên, script không ghi đè.

### 3. Dựng khung

```bash
python <thư mục skill>/scripts/scaffold.py --target <đích> --app-name "<tên>" --summary "<mô tả>" --stack <stack> [--subframe-project "<tên project>"]
```

Script in danh sách file đã tạo và file bỏ qua.

Khi `CLAUDE.md` gốc đã có sẵn (bị bỏ qua): đọc bản trong `template/common/CLAUDE.md.tmpl`, đề xuất với user gộp hai mục **Bản đồ folder** và **Giữ cấu trúc** vào file đang có, gộp sau khi user đồng ý. Các file khác bị bỏ qua thì chỉ báo lại cho user.

Xong khi: script thoát mã 0 và mọi file trong danh sách "Tạo mới" có trên đĩa.

### 4. Cấu hình agent bằng setup-agent

`setup-agent` là skill user-gọi, nên không gọi được qua Skill tool. Đọc `../setup-agent/SKILL.md` (skill anh em trong cùng plugin builder-skills) và làm trọn quy trình của nó: khảo sát, hỏi từng mục, cho user xem bản nháp, ghi file. Không tìm thấy file đó thì báo user tự chạy `/builder-skills:setup-agent` sau, rồi sang bước 5.

Repo vừa dựng có bố cục domain riêng: glossary ở `context/GLOSSARY.md`, ADR ở `docs/adr/` (cả dự án) và `apps/docs/adr/` (code app). Khi làm theo setup-agent:

- **Khảo sát:** `context/CONTEXT.md` là mô tả sản phẩm, không phải glossary kiểu cũ; giữ nguyên, không đề xuất đổi tên.
- **Mục C:** không hỏi. Ghi `docs/agents/domain.md` bằng cách chép nguyên `template/setup-agent/domain.md` của skill này, thay cho template `domain.md` của setup-agent.
- **Khối `## Agent skills`:** nối vào cuối `CLAUDE.md` gốc; dòng Domain docs ghi "Single-context: `context/GLOSSARY.md`, ADR ở `docs/adr/` và `apps/docs/adr/`".
- **Bước Hoàn tất của setup-agent:** gộp vào báo cáo ở bước 6, không báo riêng.

Xong khi: `docs/agents/` có `issue-tracker.md` và `domain.md` (thêm `triage-labels.md` nếu Mục B đã chạy), và `CLAUDE.md` gốc có khối `## Agent skills`.

### 5. Đối chiếu con trỏ

Các `CLAUDE.md` vừa tạo trỏ tới file của setup-agent theo giả định mặc định. Sửa cho khớp kết quả thật:

- Không có `docs/agents/triage-labels.md` thì bỏ dòng của nó trong bảng ở `docs/CLAUDE.md`.
- Mỗi đường dẫn trong bảng của mọi `CLAUDE.md` mới và trong mục Tài liệu của `README.md` đều trỏ tới file hoặc folder có thật. Đường dẫn trong bảng của một folder tính từ folder đó; đường dẫn trong câu văn tính từ gốc repo.

Xong khi: không còn con trỏ nào trỏ tới đường dẫn không tồn tại.

### 6. Báo cáo

Báo user gọn trong vài dòng:

- Số file đã tạo (của script cộng của setup-agent), file bị bỏ qua (nếu có), stack đã chọn, tracker và bộ label đã cấu hình.
- Việc tiếp theo:
  - Điền `context/CONTEXT.md` và `context/GLOSSARY.md` (gợi ý `/builder-skills:grill-with-docs`).
  - Chốt `design/VISUAL-DIRECTION.md`, rồi điền các mục _chưa chốt_ trong `design/.rules/DESIGN-GUIDELINE.md` (brand, chữ, icon, bo góc, giọng văn) và các ô `?` trong `design/DESIGN-TOKEN.md`.
  - Trên Subframe: tạo project (nếu chưa có), tạo và ghim doc **Agent Rule**, chép rule từ `design/.rules/` lên.
- Hỏi user có muốn commit khung vừa dựng không; chỉ commit khi user đồng ý.
