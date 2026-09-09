<![CDATA[<div align="center">

# 🏎️ SIÊU XE CHIẾN THUẬT AI
### Ultimate Racing Championship

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://python.org)
[![Pygame](https://img.shields.io/badge/Pygame-2.x-00CC00?logo=python&logoColor=white)](https://pygame.org)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![AI](https://img.shields.io/badge/AI-A*%20|%20BFS%20|%20DFS-FF6B6B)](/)

**Trò chơi đua xe 2D trên lưới với trí tuệ nhân tạo — nơi các thuật toán tìm đường kinh điển tranh tài trên đường đua!**

<img src="tai nguyen/screenshots/menu_chinh.png" alt="Main Menu" width="700"/>

</div>

---

## 📖 Mục Lục

- [🎯 Giới Thiệu](#-giới-thiệu)
- [✨ Tính Năng Nổi Bật](#-tính-năng-nổi-bật)
- [📸 Hình Ảnh Các Màn Chơi](#-hình-ảnh-các-màn-chơi)
- [🎮 Hướng Dẫn Cài Đặt](#-hướng-dẫn-cài-đặt)
- [🕹️ Cách Chơi Chi Tiết](#️-cách-chơi-chi-tiết)
- [🧩 Hệ Thống Vật Phẩm](#-hệ-thống-vật-phẩm)
- [🤖 Thuật Toán AI](#-thuật-toán-ai)
- [🛠️ Công Nghệ Sử Dụng](#️-công-nghệ-sử-dụng)
- [📁 Cấu Trúc Dự Án](#-cấu-trúc-dự-án)

---

## 🎯 Giới Thiệu

**Siêu Xe Chiến Thuật AI** là một trò chơi đua xe trên lưới 2D cao cấp được phát triển bằng **Python** và thư viện **Pygame**. Trò chơi không chỉ thử thách kỹ năng điều khiển mà còn là một **sàn đấu trí tuệ nhân tạo (AI)**, nơi các thuật toán tìm đường hiện đại nhất — **A\***, **BFS**, **DFS** — tranh tài để về đích nhanh nhất.

### Điểm đặc biệt:
- 🧠 **3 thuật toán AI** tìm đường tích hợp sẵn, có thể kích hoạt bất cứ lúc nào
- 🏁 **5 màn chơi** được thiết kế tỉ mỉ với độ khó tăng dần + chế độ Random
- 🎨 **Tùy chỉnh xe** với 6 màu sắc và hiệu ứng sparkle lấp lánh
- 💣 **Hệ thống vật phẩm** phong phú: bẫy, tăng tốc, dịch chuyển
- 🤖 **Bot AI thông minh** với độ khó tăng dần qua từng màn

---

## ✨ Tính Năng Nổi Bật

### 🎨 Giao Diện & Trải Nghiệm

| Tính năng | Mô tả |
|-----------|-------|
| **Menu Cá nhân hóa** | Chọn màu sắc xe với hiệu ứng lấp lánh (Sparkle) và mô hình xe phóng to |
| **Căn giữa Thông minh** | Bản đồ tự động căn giữa màn hình bất kể kích thước |
| **Đếm ngược 3-2-1** | Hiệu ứng đếm ngược trước khi bắt đầu mỗi màn |
| **Di chuyển Mượt mà** | Interpolation cho xe di chuyển trơn tru giữa các ô |
| **Hiệu ứng Choáng** | Xe nhấp nháy khi bị dính bẫy |

<div align="center">

| Chọn Màu Xe | Chọn Màn Chơi |
|:-----------:|:-------------:|
| <img src="tai nguyen/screenshots/chon_xe.png" alt="Skin Selection" width="400"/> | <img src="tai nguyen/screenshots/chon_man.png" alt="Level Selection" width="400"/> |

</div>

### 🤖 Trí Tuệ Nhân Tạo

- **A\* (A-Star):** Thuật toán tối ưu nhất — tìm đường ngắn nhất, **né bẫy tuyệt đối**, chủ động **nhặt vật phẩm có ích**
- **BFS (Breadth-First Search):** Tìm đường ngắn nhất theo số bước di chuyển, ưu tiên né bẫy
- **DFS (Depth-First Search):** Tìm đường theo chiều sâu, khám phá mê cung một cách sáng tạo
- **Bot Thông minh:** Đối thủ máy sử dụng A\* với tốc độ và độ thông minh tăng dần

---

## 📸 Hình Ảnh Các Màn Chơi

### Màn 1 — Hướng Dẫn 🟢
> **Độ khó:** ⭐ | **Bot:** 0 | **Mô tả:** Đường thẳng đơn giản để làm quen với điều khiển

<div align="center">
<img src="tai nguyen/screenshots/man1_huong_dan.png" alt="Màn 1 - Hướng Dẫn" width="700"/>
</div>

- Đường đua thẳng 30 ô, không có bot đối thủ
- Mục đích: Làm quen phím điều khiển và cách bật AI

---

### Màn 2 — Lựa Chọn 🟡
> **Độ khó:** ⭐⭐ | **Bot:** 2 | **Mô tả:** Mê cung xoắn ốc với nhiều ngã rẽ và lối đi

<div align="center">
<img src="tai nguyen/screenshots/man2_lua_chon.png" alt="Màn 2 - Lựa Chọn" width="700"/>
</div>

- Xuất hiện **2 bot đối thủ** chạy đua cùng bạn
- Nhiều ngã rẽ buộc phải lựa chọn chiến thuật
- Bắt đầu có vật phẩm rải trên đường

---

### Màn 3 — Mê Cung 🟠
> **Độ khó:** ⭐⭐⭐ | **Bot:** 3 | **Mô tả:** Hệ thống mê cung lồng nhau phức tạp

<div align="center">
<img src="tai nguyen/screenshots/man3_me_cung.png" alt="Màn 3 - Mê Cung" width="700"/>
</div>

- **3 bot** với AI thông minh hơn (75% dùng A\*)
- Mê cung lồng nhau, nhiều dead-end
- Vật phẩm dày đặc: cả bẫy lẫn hỗ trợ

---

### Màn 4 — Chuyên Gia 🔴
> **Độ khó:** ⭐⭐⭐⭐ | **Bot:** 4 | **Mô tả:** Mê cung cực rộng, bot tốc độ cao

<div align="center">
<img src="tai nguyen/screenshots/man4_chuyen_gia.png" alt="Màn 4 - Chuyên Gia" width="700"/>
</div>

- **4 bot** với 90% sử dụng A\* và **tốc độ nhanh hơn** (delay x1.5 thay vì x2)
- Bản đồ rất rộng với hệ thống vách ngăn phức tạp
- Cần chiến thuật: biết khi nào dùng AI, khi nào tự lái né bẫy

---

### Màn 5 — Thử Thách Cuối 💀
> **Độ khó:** ⭐⭐⭐⭐⭐ | **Bot:** 5 | **Mô tả:** Mê cung xoắn ốc khổng lồ — thử thách tối thượng

<div align="center">
<img src="tai nguyen/screenshots/man5_thu_thach.png" alt="Màn 5 - Thử Thách Cuối" width="700"/>
</div>

- **5 bot** tốc độ cao, **100% sử dụng A\***
- Mê cung xoắn ốc khổng lồ với vách ngăn chống chạy thẳng
- Cơ chế **Golden Path**: đảm bảo luôn có đường "sạch" không bẫy để AI có thể về đích

---

## 🎮 Hướng Dẫn Cài Đặt

### Yêu cầu hệ thống
- **Python** 3.7 trở lên
- **Pygame** 2.x

### Cài đặt

```bash
# 1. Clone repository
git clone https://github.com/<your-username>/Game_duaxe.git
cd Game_duaxe

# 2. Cài đặt thư viện
pip install pygame

# 3. Chạy game
python main.py
```

---

## 🕹️ Cách Chơi Chi Tiết

### Bảng Phím Điều Khiển

| Phím | Chức năng | Ghi chú |
|:----:|-----------|---------|
| `↑` `↓` `←` `→` | Di chuyển xe thủ công | Tự động chuyển về chế độ **TỰ LÁI** |
| `B` | Bật/Tắt thuật toán **BFS** | Tìm đường ngắn nhất theo bước |
| `D` | Bật/Tắt thuật toán **DFS** | Tìm đường theo chiều sâu |
| `Esc` | Mở **Menu Tạm Dừng** | Tiếp tục / Chơi lại / Về trang chủ |
| `P` | Tạm dừng / Tiếp tục | Tương tự Esc |

### Luật Chơi

1. **Mục tiêu:** Điều khiển xe từ vạch xuất phát (ô caro) đến cờ đích 🏁 trước tất cả bot
2. **Chế độ Tự Lái:** Dùng phím mũi tên để tự điều khiển xe qua mê cung
3. **Chế độ AI:** Nhấn `B` hoặc `D` để AI tự động tìm đường và lái xe
4. **Về đích trước bot** → **THẮNG** ✅ | Bot về đích trước → **THUA** ❌
5. **Chiến thuật:** Kết hợp tự lái và AI — tự né bẫy, bật AI ở đoạn khó

### Các Chế Độ

| Chế độ | Mô tả | Khi nào dùng |
|--------|--------|--------------|
| **Tự Lái** | Điều khiển hoàn toàn bằng phím mũi tên | Khi muốn né bẫy chủ động |
| **BFS AI** | AI tìm đường ngắn nhất và tự lái | Khi đường đi rõ ràng, ít ngã rẽ |
| **DFS AI** | AI khám phá theo chiều sâu | Khi muốn thử đường đi khác biệt |

---

## 🧩 Hệ Thống Vật Phẩm

<div align="center">
<img src="tai nguyen/screenshots/vat_pham.png" alt="Bảng Vật Phẩm" width="600"/>
</div>

### ⛔ Bẫy Gây Hại — AI sẽ **NÉ TUYỆT ĐỐI**

| Vật phẩm | Biểu tượng | Hiệu ứng | Thời gian |
|----------|:----------:|-----------|:---------:|
| **Đinh nhọn** (Bomb) | 🔺🔺🔺 | Gây choáng, xe không thể di chuyển | 3 giây |
| **Vũng nước** (Water) | 💧 | Gây choáng khi đi qua | 3 giây |
| **Vỏ chuối** (Banana) | 🍌 | Gây trượt và choáng | 3 giây |
| **Làm chậm** (Slow Down) | 🔻 | Giảm tốc độ xe đáng kể | Vĩnh viễn |

### ✅ Vật Phẩm Có Ích — AI sẽ **ƯU TIÊN NHẶT**

| Vật phẩm | Biểu tượng | Hiệu ứng | Ghi chú |
|----------|:----------:|-----------|---------|
| **Tăng tốc** (Speed Up) | 🔼 | Tăng tốc độ xe | Cộng dồn được |
| **Dịch chuyển** (Teleport) | 🔵 | Bay tới trước 6 ô theo hướng đi | Bỏ qua tường nếu đích hợp lệ |

---

## 🤖 Thuật Toán AI

### Tổng Quan

Cả 3 thuật toán đều được tích hợp logic **né bẫy 2 lớp**:
1. **Lớp 1:** Tìm đường né hoàn toàn tất cả bẫy
2. **Lớp 2:** Nếu không tìm được đường sạch → chấp nhận đi qua bẫy với chi phí cao

### So Sánh Thuật Toán

| Tiêu chí | A* | BFS | DFS |
|----------|:--:|:---:|:---:|
| **Tối ưu đường đi** | ✅ Tốt nhất | ✅ Ngắn nhất (theo bước) | ❌ Không đảm bảo |
| **Né bẫy** | ✅ Tuyệt đối | ✅ Có | ✅ Có |
| **Nhặt vật phẩm** | ✅ Chủ động | ⚠️ Thụ động | ⚠️ Thụ động |
| **Tốc độ xử lý** | ⚡ Nhanh | ⚡ Nhanh | ⚡ Rất nhanh |
| **Heuristic** | Manhattan Distance | Không | Không |
| **Cấu trúc dữ liệu** | Priority Queue (Heap) | Queue (FIFO) | Stack (LIFO) |

### Chi Tiết Kỹ Thuật

#### A* — Thuật toán thông minh nhất
```
f(n) = g(n) + h(n)
```
- `g(n)`: Chi phí thực tế từ Start → node hiện tại
- `h(n)`: Ước lượng Manhattan Distance đến Goal
- **Chi phí ô bẫy:** 1000 (né tuyệt đối) hoặc 50 (bắt buộc đi qua)
- **Chi phí vật phẩm có ích:** 0.1 (khuyến khích nhặt)
- **Chi phí đường trống:** 1.0

#### BFS — Tìm đường ngắn nhất theo bước
- Duyệt theo chiều rộng, đảm bảo tìm đường có **ít bước nhất**
- Ưu tiên các ô có vật phẩm có ích khi thêm vào queue

#### DFS — Khám phá chiều sâu
- Duyệt sâu vào một nhánh trước khi quay lại
- Đường đi có thể dài hơn nhưng **khám phá nhanh**

---

## 🛠️ Công Nghệ Sử Dụng

| Thành phần | Công nghệ |
|------------|-----------|
| **Ngôn ngữ** | Python 3.x |
| **Thư viện đồ họa** | Pygame 2.x |
| **Thuật toán AI** | A*, BFS, DFS |
| **Heuristic** | Manhattan Distance |
| **Cấu trúc dữ liệu** | Priority Queue, Queue, Stack |
| **Kỹ thuật đồ họa** | Racing Curbs, Checkered Flag, Sparkle Effects |

---

## 📁 Cấu Trúc Dự Án

```
Game_duaxe/
├── main.py              # File chính — vòng lặp game, xử lý input, render
├── config.py            # Cấu hình — định nghĩa bản đồ 5 màn, hằng số
├── algorithms.py        # Thuật toán AI — A*, BFS, DFS
├── check_config.py      # Kiểm tra cấu hình hợp lệ
├── gen_v3.py            # Bộ sinh bản đồ ngẫu nhiên
├── inject_v3.py         # Công cụ inject bản đồ
├── mazes.txt            # Dữ liệu mê cung text
├── screenshot_tool.py   # Công cụ chụp ảnh tự động
├── tai nguyen/          # Tài nguyên
│   ├── image.png        # Hình xe mẫu
│   └── screenshots/     # Ảnh chụp màn hình
│       ├── menu_chinh.png
│       ├── chon_man.png
│       ├── chon_xe.png
│       ├── man1_huong_dan.png
│       ├── man2_lua_chon.png
│       ├── man3_me_cung.png
│       ├── man4_chuyen_gia.png
│       ├── man5_thu_thach.png
│       └── vat_pham.png
└── README.md            # File này
```

---

<div align="center">

### ⭐ Nếu bạn thấy hay, hãy cho dự án một ngôi sao nhé!

**Dự án được phát triển với sự chú trọng vào cả tính học thuật của thuật toán và trải nghiệm thẩm mỹ của người chơi.**

---

Made with ❤️ using Python & Pygame

</div>
]]>
