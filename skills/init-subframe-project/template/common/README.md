# {{APP_NAME}}

{{APP_SUMMARY}}.

> **Trạng thái:** repo mới khởi tạo, chưa có code. Hiện có khung tài liệu, rule design, khung thư mục của app và tài liệu hướng dẫn cho agent. Nền tảng: {{STACK}}.

## Cấu trúc thư mục

```
.
├── README.md          # giới thiệu dự án, viết cho người đọc
├── CLAUDE.md          # rule chung cho agent và bản đồ các folder
├── CHANGELOG.md       # milestone chính, ghi khi có commit lớn
├── context/           # mô tả dự án (CONTEXT.md) và bảng thuật ngữ (GLOSSARY.md)
├── design/            # định hướng hình ảnh, design token, rule dựng component (.rules/)
├── apps/              # source code của app và tài liệu kỹ thuật
├── docs/              # tài liệu và quyết định của cả dự án: adr/, agents/
├── planning/          # kế hoạch và milestone
├── scripts/           # script chạy chung cho cả dự án
└── source/            # tài liệu tham khảo sưu tầm từ bên ngoài
```

Mỗi folder có một `CLAUDE.md` riêng, giới thiệu folder đó và hướng dẫn agent đọc, sửa file bên trong. `CLAUDE.md` ở gốc giữ rule chung và trỏ tới từng folder.

## Cách làm việc

- Bàn về sản phẩm thì bắt đầu từ [`context/`](context/); thuật ngữ dùng đúng theo [`context/GLOSSARY.md`](context/GLOSSARY.md).
- Định hướng hình ảnh chỉ được ghi vào [`design/VISUAL-DIRECTION.md`](design/VISUAL-DIRECTION.md) sau khi đã chốt; token ghi vào [`design/DESIGN-TOKEN.md`](design/DESIGN-TOKEN.md).
- Component dựng trên Subframe, chia bốn tầng: `_EL_` Element → `_MC_` Main Component → `_SF_` Snowflake → `_TP_` Template. Rule ở [`design/.rules/`](design/.rules/).
- Quyết định khó đảo ngược ghi thành ADR: của cả dự án ở [`docs/adr/`](docs/adr/), của riêng code app ở [`apps/docs/adr/`](apps/docs/adr/).
- Việc cần làm nằm trên issue tracker, cách thao tác ở [`docs/agents/issue-tracker.md`](docs/agents/issue-tracker.md).

## Tài liệu

- [`context/CONTEXT.md`](context/CONTEXT.md): mô tả dự án, định vị, concept, nguyên tắc thiết kế.
- [`context/GLOSSARY.md`](context/GLOSSARY.md): thuật ngữ chuẩn và những từ nên tránh.
- [`apps/ARCHITECTURE.md`](apps/ARCHITECTURE.md): cây thư mục của app và ranh giới giữa các phần.
- [`apps/docs/COMPONENT-MAP.md`](apps/docs/COMPONENT-MAP.md): bản đồ component theo bốn tầng.
- [`docs/agents/`](docs/agents/): issue tracker, label triage, cách agent đọc glossary và ADR.
