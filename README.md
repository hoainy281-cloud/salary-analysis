# 📊 Dự báo Mức lương và Định chuẩn Thu nhập Toàn cầu (PRJ-24)

**Đồ án kết thúc học phần:** Lập trình Python cho Khoa học Dữ liệu — Trường Đại học Tài chính - Marketing (UFM)  
**Giảng viên hướng dẫn:** ThS. Trần Mạnh Tường  
**Thực hiện:** Hồ Thị Hoài Ny (2521001086) & Đỗ Ngọc Liến (2521001071)  
**Thời gian:** Tháng 11/2026

---

## 🎯 Tổng quan dự án
Dự án khai thác tập dữ liệu nhân sự quy mô lớn **`data pythonkhdl.csv` (100.000 bản ghi × 20 thuộc tính)** để phân tích cơ cấu tiền lương cơ bản hàng tháng (`Monthly_Salary`, đơn vị: USD), kiểm chứng các lý thuyết quản trị đãi ngộ (Mô hình 3P, Total Rewards, Equity Theory, Mincer) và xây dựng **Ma trận Định chuẩn Thu nhập $9 \times 7$** hỗ trợ công tác Quản trị Tiền lương & Đãi ngộ (C&B).

---

## 📂 Cấu trúc thư mục
```text
ny-AI/
├── Dữ liệu/                 # Dữ liệu gốc (100,000 dòng x 20 cột) & dữ liệu đã làm sạch
├── Mã nguồn/                # Các notebook xử lý (xulydulieu.ipynb, trucquanhoa.ipynb...) & dashboard.py
├── Nhom24_TieuLuan/         # Báo cáo tiểu luận chi tiết (Nhom24_TieuLuan.pdf)
├── Nhật ký làm việc/        # Ghi chép tiến độ thực hiện dự án
└── Sản phẩm thực hiện/      # Biểu đồ 300 DPI, heatmap & dashboard điều hành 4 ô
```

---

## 🛠️ Công cụ & Kỹ thuật sử dụng
* **Ngôn ngữ & Môi trường:** Python, Jupyter Notebook, Antigravity IDE
* **Thư viện:** `Pandas`, `NumPy`, `Matplotlib`, `Seaborn`, `SciPy`
* **Xử lý & Tối ưu dữ liệu:** Pipeline làm sạch 7 bước (bẫy chuỗi rác `NULL`/`None`/`?`, bóc tách đơn vị tạp chất, xử lý cắt cụt chuỗi, rào chắn logic mã lỗi `-1`/`9999`/`5000`, imputation bằng Median/Mode) và ép kiểu dữ liệu (`category`, `downcast="integer"`) giúp **giảm 61,15% dung lượng RAM** (từ 18,41 MB xuống 7,15 MB).
* **Phân tích & Kiểm định:** Thống kê mô tả, phép biến đổi Logarit (`np.log1p`), Ma trận tương quan kép **Pearson & Spearman**, **Pivot Table**, Kiểm định **Levene**, **One-Way ANOVA**, **Kruskal-Wallis** và Kích thước hiệu ứng **$\eta^2$ (Eta-squared)**.

---

## 🔍 Kết quả nổi bật (Key Insights)

| Chỉ số / Hạng mục | Kết quả thực nghiệm |
| :--- | :--- |
| **Quy mô dữ liệu sạch** | **100.000 dòng × 20 cột**, 0 bản ghi trùng, **0 ô khuyết** (từ >280.000 ô khuyết ban đầu) |
| **Phân phối `Monthly_Salary`** | Mean = **$6.407,81**, Median = **$6.500,00**, Mode = **$6.600,00**, IQR = **$1.800,00**, Skewness = **+0,0937** (gần đối xứng, không bắt buộc biến đổi logarit) |
| **Khác biệt theo Chức danh (`Job_Title`)** | Có ý nghĩa thống kê rất lớn: **ANOVA $F = 12.954,40$ ($p < 0,0001$)**, **Kruskal-Wallis $H = 45.779,26$ ($p < 0,0001$)**, **$\eta^2 \approx 0,437$** (giải thích ~43,7% biến thiên lương). Chênh lệch đỉnh–đáy **+71,4% ($3.250)** |
| **Khác biệt theo Phòng ban (`Department`)** | Không có sự khác biệt thống kê: **ANOVA $F = 0,5776$ ($p = 0,7972$)**, **Kruskal-Wallis $H = 3,7864$ ($p = 0,8759$)**, **$\eta^2 < 0,0001$**. Trung bình 9 phòng ban đồng đều quanh **$6.388–$6.419/tháng** |
| **Đòn bẩy Hiệu suất (`Performance_Score`)** | Biến định lượng duy nhất tương quan mạnh với lương (**$r = +0,4336$**, **$\rho = +0,4285$**, $p < 0,0001$). Mỗi bậc KPI tăng thêm tương ứng **+$500/tháng** (KPI 1: $5.500 → KPI 5: $7.500) |
| **Thâm niên & Bằng cấp** | Tương quan xấp xỉ 0 với lương cơ bản (Thâm niên $r = +0,0008$; Cử nhân vs. Tiến sĩ chỉ chênh **$51**) |

### Ma trận Định chuẩn Mức lương Trung vị theo Chức danh (USD/tháng)
* **Technician:** `$4.550`
* **Analyst:** `$5.200`
* **Specialist:** `$6.300`
* **Developer:** `$6.500`
* **Consultant:** `$7.150`
* **Engineer & Manager:** `$7.800`

*(Toàn bộ 63 ô trong ma trận 9 Phòng ban × 7 Chức danh đều đảm bảo cỡ mẫu lớn $N \ge 909$ nhân sự/ô).*

---

## ⚠️ Hạn chế & Hướng phát triển
* Tập dữ liệu chỉ phản ánh lương cơ bản hàng tháng (`Monthly_Salary`), chưa bao gồm thưởng, hoa hồng, ESOP hay phúc lợi.
* Chưa tích hợp yếu tố địa lý, chi phí sinh hoạt (Cost of Living) và biến động thị trường lao động vĩ mô.
* **Hướng mở rộng:** Bổ sung dữ liệu vĩ mô & thu nhập biến đổi, phát triển mô hình Machine Learning dự báo lương và cập nhật chuỗi thời gian định kỳ.

---

## 📜 Bản quyền & Liêm chính học thuật
Đồ án được thực hiện phục vụ mục đích học tập và nghiên cứu môn Lập trình Python cho Khoa học Dữ liệu (UFM). Dữ liệu gốc được khai thác từ nguồn mở phục vụ thực hành phân tích.
