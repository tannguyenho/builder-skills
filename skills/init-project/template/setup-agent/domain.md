# Tài liệu domain

Cách các skill engineering đọc và dùng tài liệu domain của repo này khi khảo sát codebase.

## Trước khi khảo sát, hãy đọc

- **`context/GLOSSARY.md`**: thuật ngữ chuẩn của domain và những từ nên tránh.
- **`docs/adr/`**: ADR của cả dự án (sản phẩm, phạm vi, hướng kỹ thuật chung). Đọc các ADR đụng tới khu vực bạn sắp làm.
- **`apps/docs/adr/`**: ADR kiến trúc của riêng code app. Đọc khi việc đụng tới code trong `apps/`.

Nếu file nào trong số này không tồn tại, **cứ lặng lẽ làm tiếp**. Đừng báo là thiếu; đừng đề nghị tạo chúng từ trước. Skill `/grill-with-docs` (và `/improve-codebase-architecture`) sẽ tạo chúng dần dần, khi thuật ngữ hoặc quyết định thực sự được chốt.

`context/CONTEXT.md` là mô tả sản phẩm, không phải glossary kiểu cũ: giữ nguyên tên và chỗ của nó.

## Cấu trúc file

Repo này là single-context:

```
/
├── context/
│   ├── CONTEXT.md                     ← mô tả sản phẩm
│   └── GLOSSARY.md                    ← thuật ngữ
├── docs/adr/                          ← quyết định của cả dự án
│   └── 0001-ten-ngan.md
└── apps/
    ├── docs/adr/                      ← quyết định kiến trúc của app
    │   └── 0001-ten-ngan.md
    └── src/
```

## Dùng đúng từ vựng của glossary

Khi output của bạn gọi tên một khái niệm domain (trong tiêu đề issue, đề xuất refactor, giả thuyết, tên test), hãy dùng đúng thuật ngữ như định nghĩa trong `context/GLOSSARY.md`. Đừng trôi sang những từ đồng nghĩa mà glossary đã ghi rõ là tránh dùng.

Nếu khái niệm bạn cần chưa có trong glossary, đó là một tín hiệu: hoặc bạn đang tự chế ra ngôn ngữ mà dự án không dùng (cân nhắc lại), hoặc đó là một lỗ hổng thật (ghi lại để xử lý bằng `/grill-with-docs`).

## Nêu rõ khi mâu thuẫn với ADR

Nếu output của bạn đi ngược một ADR đang có (ở `docs/adr/` hoặc `apps/docs/adr/`), hãy nêu ra rõ ràng thay vì lặng lẽ làm khác:

> _Mâu thuẫn với ADR-0007 (event-sourced orders), nhưng đáng mở lại vì…_
