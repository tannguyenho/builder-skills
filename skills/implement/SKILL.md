---
name: implement
description: >-
  Hiện thực (implement) một phần việc dựa trên spec hoặc bộ ticket: code theo
  TDD, chạy typecheck và test, commit vào branch hiện tại rồi review bằng
  skill code-review. Dùng khi user nói "implement
  ticket này", "code theo spec này", "làm ticket #12", "implement this spec",
  "build this ticket".
disable-model-invocation: true
---

# Implement

Hiện thực phần việc mà user mô tả trong spec hoặc ticket.

Nếu user đưa một tham chiếu ticket, lấy ticket đó (và spec của nó, nếu có) từ issue tracker và nêu tiêu đề của nó trước khi bắt đầu. Nếu tham chiếu không rõ ràng, hãy hỏi.

Trước khi thay đổi hành vi, đọc [references/tdd.md](references/tdd.md) và làm theo TDD.

Chạy typecheck thường xuyên, chạy từng file test riêng lẻ thường xuyên, và chạy toàn bộ test suite một lần ở cuối.

Khi xong, commit công việc vào branch hiện tại.

Sau đó gọi Skill tool với "code-review" để review mọi commit đã tạo trong phiên này. Commit các bản sửa chồng lên trên.
