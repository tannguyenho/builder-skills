# Kiến trúc app

App desktop viết bằng Tauri: frontend React + TypeScript chạy trong webview, backend Rust.

Trạng thái: các thư mục dưới đây đã được tạo sẵn và còn trống. File nguồn và file cấu hình (`package.json`, `Cargo.toml`, `tauri.conf.json`…) chưa có; chúng được tạo khi bắt đầu implement.

## Cây thư mục

```
apps/
├── src/                        # FRONTEND: React, chạy trong webview
│   ├── main.tsx
│   ├── App.tsx
│   ├── features/               # Chia theo tính năng (settings/, editor/...)
│   ├── components/             # UI dùng chung; component đồng bộ từ Subframe
│   ├── ipc/                    # Nơi DUY NHẤT gọi invoke()/listen() sang Rust
│   ├── hooks/
│   ├── stores/                 # State (Zustand, Redux...)
│   └── types/                  # Gồm cả type sinh tự động từ Rust
│
├── src-tauri/                  # BACKEND: Rust core
│   ├── src/
│   │   ├── main.rs             # Entry desktop, chỉ gọi lib::run()
│   │   ├── lib.rs              # tauri::Builder: đăng ký plugin, command, state
│   │   ├── commands/           # Các hàm #[tauri::command], giữ mỏng
│   │   ├── services/           # Logic thuần Rust, không phụ thuộc Tauri, dễ test
│   │   ├── state.rs            # App state (Mutex, DB pool...)
│   │   └── error.rs            # Kiểu lỗi chung, serialize được sang frontend
│   ├── capabilities/           # Quyền: frontend được gọi command/plugin nào
│   │   └── default.json
│   ├── icons/
│   ├── build.rs
│   ├── Cargo.toml
│   └── tauri.conf.json         # Cấu hình app: window, bundle, CSP, updater...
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

Workflow build đa nền tảng (thường dùng `tauri-action`) đặt ở `.github/workflows/` tại gốc repo, vì GitHub chỉ đọc workflow ở đó.

## Ranh giới

- Frontend gọi sang Rust chỉ qua `src/ipc/`. Feature, component, hook, store gọi hàm của `ipc/`, không gọi thẳng `invoke()` hay `listen()`.
- `commands/` chỉ nhận tham số, gọi `services/` và trả kết quả. Logic nghiệp vụ nằm trong `services/`, viết bằng Rust thuần để test được mà không cần Tauri.
- Lỗi đi từ Rust sang frontend dùng kiểu lỗi chung trong `error.rs`.
- Frontend chỉ gọi được command và plugin đã khai trong `capabilities/`.
- Component sinh từ Subframe nằm trong `src/components/` theo `docs/COMPONENT-MAP.md`, mục Đồng bộ với code.
