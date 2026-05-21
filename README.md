# 🏎️ ĐỒ ÁN: SIÊU XE CHIẾN THUẬT AI (ULTIMATE RACING)

## 1. Giới thiệu Đề tài
Đây là một trò chơi đua xe trên lưới 2D cao cấp được phát triển bằng **Python** và thư viện **Pygame**. Trò chơi không chỉ thử thách kỹ năng điều khiển của bạn mà còn là một sàn đấu trí tuệ nhân tạo (AI), nơi các thuật toán tìm đường hiện đại nhất tranh tài để về đích.

## 2. Các Tính năng Nổi bật
### ✨ Giao diện & Trải nghiệm (UI/UX)
*   **Menu Cá nhân hóa:** Chọn màu sắc cho xe với hiệu ứng **lấp lánh (Sparkle)** động và mô hình xe phóng to cực đẹp ở trung tâm.
*   **Hệ thống Căn giữa Thông minh:** Bản đồ trò chơi luôn được tự động căn giữa màn hình bất kể kích thước lớn hay nhỏ, tạo cảm giác chuyên nghiệp.
*   **Hiệu ứng Động:** Các hạt sparkle lấp lánh xung quanh xe trong menu và các vệt đường AI hiển thị mượt mà.

### 🤖 Trí tuệ Nhân tạo Đỉnh cao
Trò chơi tích hợp 3 thuật toán tìm đường kinh điển với logic xử lý vật phẩm thông minh:
*   **A* (A-Star):** Thuật toán tìm đường tối ưu nhất hiện nay. Không chỉ tìm đường ngắn nhất, A* còn biết **né bẫy tuyệt đối** và chủ động **nhặt vật phẩm có ích** (Tăng tốc, Dịch chuyển) trên đường đi.
*   **BFS (Breadth-First Search):** Tìm đường ngắn nhất theo số bước di chuyển.
*   **DFS (Depth-First Search):** Tìm đường theo chiều sâu, khám phá mê cung.
*   **Bot Thông minh:** Các đối thủ máy có độ khó tăng dần. Ở Màn 4 và 5, Bot di chuyển với tốc độ nhanh hơn và sử dụng thuật toán tối ưu để truy đuổi người chơi.

### 🗺️ Hệ thống Màn chơi Đa dạng
5 cấp độ được thiết kế tỉ mỉ với độ khó tăng dần:
*   **Màn 1 (Hướng dẫn):** Đường thẳng dài 30 ô đơn giản để làm quen.
*   **Màn 2 (Lựa chọn):** Có thêm lối đi xuống và chướng ngại vật để thử nghiệm chiến thuật.
*   **Màn 5 (Thử thách cuối):** Mê cung xoắn ốc phức tạp với hệ thống vách ngăn chống chạy thẳng, đòi hỏi thuật toán AI phải hoạt động hết công suất.
*   **Cơ chế Golden Path:** Đảm bảo luôn có ít nhất một con đường "sạch" không có bẫy để thuật toán có thể về đích an toàn ở các màn khó.

## 3. Hệ thống Vật phẩm (Items)
*   **Bẫy gây hại (Né tuyệt đối):** Bom (B), Vũng nước (W), Vỏ chuối (P), Làm chậm (-). Gây choáng 3 giây hoặc giảm tốc độ.
*   **Vật phẩm có ích (Ưu tiên nhặt):** Tăng tốc (+), Dịch chuyển (T). Giúp xe bứt phá và bỏ xa đối thủ.

## 4. Hướng dẫn Điều khiển
*   **Phím Mũi tên:** Tự lái xe thủ công.
*   **Phím A:** Kích hoạt thuật toán **A*** (Thông minh nhất).
*   **Phím B:** Kích hoạt thuật toán **BFS**.
*   **Phím D:** Kích hoạt thuật toán **DFS**.
*   **Phím R:** Tắt thuật toán, quay lại chế độ Tự lái.
*   **Phím Esc:** Mở Menu Tạm dừng (Tiếp tục, Chơi lại, Thoát).

## 5. Công nghệ Sử dụng
*   **Ngôn ngữ:** Python 3.x
*   **Thư viện chính:** Pygame (Đồ họa & Âm thanh)
*   **Giải thuật:** A*, BFS, DFS, Manhattan Distance Heuristic.

---
**Dự án được phát triển với sự chú trọng vào cả tính học thuật của thuật toán và trải nghiệm thẩm mỹ của người chơi.**
