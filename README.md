<![CDATA[<div align="center">

# 🏎️ SIÊU XE CHIẾN THUẬT AI

**`✦ ULTIMATE RACING CHAMPIONSHIP ✦`**

[![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Pygame](https://img.shields.io/badge/Pygame-2.x-00CC00?style=for-the-badge&logo=python&logoColor=white)](https://pygame.org)
[![AI](https://img.shields.io/badge/AI-A*%20·%20BFS%20·%20DFS-FF6B6B?style=for-the-badge)](/)
[![License](https://img.shields.io/badge/License-MIT-F7DF1E?style=for-the-badge)](LICENSE)

> 🧠 *Trò chơi đua xe 2D trên lưới kết hợp trí tuệ nhân tạo — nơi các thuật toán tìm đường kinh điển tranh tài trên đường đua!*

<img src="tai nguyen/screenshots/menu_chinh.png" alt="Main Menu" width="600"/>

**[📥 Cài Đặt](#-cài-đặt-nhanh)** · **[🎮 Cách Chơi](#️-cách-chơi)** · **[🤖 Thuật Toán](#-thuật-toán-ai)** · **[📸 Screenshots](#-các-màn-chơi)**

</div>

---

## 🎯 Giới Thiệu

**Siêu Xe Chiến Thuật AI** là game đua xe 2D trên lưới được phát triển bằng **Python + Pygame**. Không chỉ thử thách kỹ năng điều khiển, đây còn là **sàn đấu AI** nơi 3 thuật toán tìm đường — **A\***, **BFS**, **DFS** — tranh tài để về đích.

<table>
<tr>
<td>🧠 <b>3 thuật toán AI</b> tích hợp sẵn</td>
<td>🏁 <b>5 màn + Random</b> độ khó tăng dần</td>
</tr>
<tr>
<td>🎨 <b>6 mẫu xe</b> với hiệu ứng sparkle</td>
<td>💣 <b>6 loại vật phẩm</b>: bẫy & hỗ trợ</td>
</tr>
<tr>
<td>🤖 <b>Bot AI thông minh</b> dùng A* truy đuổi</td>
<td>🎯 <b>Golden Path</b> đảm bảo luôn có lối thoát</td>
</tr>
</table>

---

## ✨ Giao Diện

<div align="center">

| 🎨 Tùy Chỉnh Xe | 🗺️ Chọn Màn Chơi |
|:-:|:-:|
| <img src="tai nguyen/screenshots/chon_xe.png" width="420"/> | <img src="tai nguyen/screenshots/chon_man.png" width="420"/> |
| *Chọn 1 trong 6 mẫu xe với hiệu ứng sparkle lấp lánh* | *6 lựa chọn: 5 màn cố định + 1 chế độ Random* |

</div>

---

## 📸 Các Màn Chơi

<div align="center">

| Màn 1 — Hướng Dẫn 🟢 `⭐` | Màn 2 — Lựa Chọn 🟡 `⭐⭐` |
|:-:|:-:|
| <img src="tai nguyen/screenshots/man1_huong_dan.png" width="420"/> | <img src="tai nguyen/screenshots/man2_lua_chon.png" width="420"/> |
| Đường thẳng đơn giản · **0 bot** · Làm quen điều khiển | Mê cung ngã rẽ · **2 bot** · Bắt đầu có vật phẩm |

| Màn 3 — Mê Cung 🟠 `⭐⭐⭐` | Màn 4 — Chuyên Gia 🔴 `⭐⭐⭐⭐` |
|:-:|:-:|
| <img src="tai nguyen/screenshots/man3_me_cung.png" width="420"/> | <img src="tai nguyen/screenshots/man4_chuyen_gia.png" width="420"/> |
| Mê cung lồng nhau · **3 bot** (75% A\*) · Nhiều dead-end | Bản đồ cực rộng · **4 bot** (90% A\*) · Tốc độ cao |

| Màn 5 — Thử Thách Cuối 💀 `⭐⭐⭐⭐⭐` | 🧩 Bảng Vật Phẩm |
|:-:|:-:|
| <img src="tai nguyen/screenshots/man5_thu_thach.png" width="420"/> | <img src="tai nguyen/screenshots/vat_pham.png" width="420"/> |
| Mê cung xoắn ốc khổng lồ · **5 bot** (100% A\*) | Hệ thống 6 vật phẩm: bẫy & hỗ trợ |

</div>

---

## 📥 Cài Đặt Nhanh

```bash
# Clone & chạy
git clone https://github.com/vietanh134/CAR_RACING.git
cd CAR_RACING
pip install pygame
python main.py
```

> **Yêu cầu:** Python 3.7+ · Pygame 2.x

---

## 🕹️ Cách Chơi

### ⌨️ Bảng Phím

<div align="center">

| Phím | Chức năng | |  Phím | Chức năng |
|:----:|-----------|---|:----:|-----------|
| `↑` `↓` `←` `→` | Di chuyển xe (Tự lái) | | `B` | Bật/Tắt **BFS** AI |
| `D` | Bật/Tắt **DFS** AI | | `Esc` / `P` | Tạm dừng |

</div>

### 📋 Luật Chơi

| # | Nội dung |
|:-:|----------|
| 1️⃣ | Điều khiển xe từ **vạch xuất phát** ➜ **cờ đích** 🏁 trước tất cả bot |
| 2️⃣ | Dùng **phím mũi tên** để tự lái, hoặc nhấn **B/D** để AI tự động tìm đường |
| 3️⃣ | **Né bẫy** (đinh, nước, chuối) — dính bẫy sẽ bị choáng 3 giây! |
| 4️⃣ | **Nhặt vật phẩm tốt** (tăng tốc, dịch chuyển) để bứt phá |
| 5️⃣ | Về đích trước bot → **THẮNG** ✅ · Bot về trước → **THUA** ❌ |

---

## 🧩 Hệ Thống Vật Phẩm

<div align="center">

### ⛔ Bẫy Gây Hại — AI sẽ NÉ

| Vật phẩm | Biểu tượng | Hiệu ứng | Thời gian |
|:--------:|:----------:|-----------|:---------:|
| **Đinh nhọn** | 🔺🔺🔺 | Gây choáng, không thể di chuyển | `3 giây` |
| **Vũng nước** | 💧 | Gây choáng khi đi qua | `3 giây` |
| **Vỏ chuối** | 🍌 | Gây trượt và choáng | `3 giây` |
| **Làm chậm** | 🔻 | Giảm tốc độ xe | `Vĩnh viễn` |

### ✅ Vật Phẩm Có Ích — AI sẽ NHẶT

| Vật phẩm | Biểu tượng | Hiệu ứng | Ghi chú |
|:--------:|:----------:|-----------|:-------:|
| **Tăng tốc** | 🔼 | Tăng tốc độ xe | Cộng dồn |
| **Dịch chuyển** | 🔵 | Bay tới trước 6 ô | Theo hướng đi |

</div>

---

## 🤖 Thuật Toán AI

> Cả 3 thuật toán đều có **logic né bẫy 2 lớp**: ưu tiên đường sạch → nếu bí mới đi qua bẫy.

<div align="center">

| | **A\*** | **BFS** | **DFS** |
|:-|:------:|:------:|:------:|
| 🏆 **Tối ưu đường đi** | ✅ Tốt nhất | ✅ Ngắn nhất | ❌ Không đảm bảo |
| 🛡️ **Né bẫy** | ✅ Tuyệt đối | ✅ Có | ✅ Có |
| 🎁 **Nhặt vật phẩm** | ✅ Chủ động | ⚠️ Thụ động | ⚠️ Thụ động |
| ⚡ **Tốc độ** | Nhanh | Nhanh | Rất nhanh |
| 📐 **Heuristic** | Manhattan | Không | Không |
| 📦 **Cấu trúc** | Heap | Queue | Stack |

</div>

### 🔬 Chi Tiết A* — Thuật toán thông minh nhất

```
f(n) = g(n) + h(n)

g(n) = Chi phí thực tế từ Start → node hiện tại
h(n) = Manhattan Distance đến Goal

Chi phí:  Bẫy = 1000 (né tuyệt đối)  ·  Vật phẩm tốt = 0.1 (ưu tiên nhặt)  ·  Đường trống = 1.0
```

---

## 📁 Cấu Trúc Dự Án

```
Game_duaxe/
├── 🎮 main.py           # Vòng lặp game, render, xử lý input
├── ⚙️ config.py          # Bản đồ 5 màn, hằng số game
├── 🧠 algorithms.py      # Thuật toán A*, BFS, DFS
├── 🔍 check_config.py    # Kiểm tra cấu hình
├── 🗺️ gen_v3.py          # Bộ sinh bản đồ ngẫu nhiên
├── 💉 inject_v3.py       # Công cụ inject bản đồ
├── 📝 mazes.txt          # Dữ liệu mê cung
├── 📷 screenshot_tool.py # Chụp ảnh tự động
└── 📂 tai nguyen/
    ├── 🖼️ image.png
    └── 📂 screenshots/   # 9 ảnh chụp thật từ game
```

---

## 🛠️ Công Nghệ

<div align="center">

| Thành phần | Công nghệ |
|:----------:|:---------:|
| Ngôn ngữ | **Python 3.x** |
| Đồ họa | **Pygame 2.x** |
| Thuật toán | **A\* · BFS · DFS** |
| Heuristic | **Manhattan Distance** |
| Đồ họa nâng cao | Racing Curbs · Checkered Flag · Sparkle FX |

</div>

---

<div align="center">

⭐ **Nếu bạn thấy hay, hãy cho dự án một Star nhé!** ⭐

*Dự án chú trọng cả tính học thuật của thuật toán lẫn trải nghiệm thẩm mỹ.*

---

Made with ❤️ using **Python** & **Pygame**

</div>
]]>
