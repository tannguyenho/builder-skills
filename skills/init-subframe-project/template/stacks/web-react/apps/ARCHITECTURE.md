# Kiến trúc app

Web app viết bằng React + TypeScript, build bằng Vite.

Trạng thái: các thư mục dưới đây đã được tạo sẵn và còn trống. File nguồn và file cấu hình (`package.json`, `vite.config.ts`, `tsconfig.json`…) chưa có; chúng được tạo khi bắt đầu implement.

## Cây thư mục

```
apps/
├── src/
│   ├── main.tsx
│   ├── App.tsx
│   ├── features/               # Chia theo tính năng (settings/, editor/...)
│   ├── components/             # UI dùng chung; component đồng bộ từ Subframe
│   ├── api/                    # Nơi DUY NHẤT gọi ra server (fetch, client SDK)
│   ├── hooks/
│   ├── stores/                 # State (Zustand, Redux...)
│   └── types/
│
├── public/
├── docs/
│   ├── adr/                    # Architecture Decision Records của app
│   └── COMPONENT-MAP.md        # Bản đồ component theo bốn tầng
├── ARCHITECTURE.md
├── CLAUDE.md                   # Hướng dẫn khi code và tài liệu liên quan
├── README.md
├── package.json
├── vite.config.ts
└── tsconfig.json
```

Workflow CI / deploy đặt ở `.github/workflows/` tại gốc repo, vì GitHub chỉ đọc workflow ở đó.

## Ranh giới

- Gọi ra server chỉ qua `src/api/`. Feature, component, hook, store gọi hàm của `api/`, không gọi thẳng `fetch` hay client SDK.
- Component trong `components/` không chứa logic nghiệp vụ; logic nằm trong `features/` và `stores/`.
- Component sinh từ Subframe nằm trong `src/components/` theo `docs/COMPONENT-MAP.md`, mục Đồng bộ với code.
