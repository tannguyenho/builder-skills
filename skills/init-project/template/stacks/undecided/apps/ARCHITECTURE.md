# Kiến trúc app

Stack chưa chốt. Khi chốt, ghi ADR ở `docs/adr/` rồi cập nhật file này.

Khi chốt stack: ghi một ADR ở `docs/adr/`, viết lại file này với cây thư mục đầy đủ và mục Ranh giới, rồi sửa dòng nền tảng trong `CLAUDE.md` gốc.

## Cây thư mục

```
apps/
├── src/
│   └── components/             # Component đồng bộ từ design
├── public/
├── docs/
│   ├── adr/                    # Architecture Decision Records của app
│   └── COMPONENT-MAP.md        # Bản đồ component theo bốn tầng
├── ARCHITECTURE.md
├── CLAUDE.md                   # Hướng dẫn khi code và tài liệu liên quan
└── README.md
```

## Ranh giới

- Component đồng bộ từ design nằm trong `src/components/` theo `docs/COMPONENT-MAP.md`, mục Đồng bộ với code.
