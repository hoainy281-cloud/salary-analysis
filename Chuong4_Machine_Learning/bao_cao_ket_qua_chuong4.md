# BÁO CÁO KẾT QUẢ THỰC NGHIỆM MACHINE LEARNING (CHƯƠNG 4)
**Đề tài (PRJ-24):** Dự báo Mức lương và Định chuẩn Thu nhập Toàn cầu (*Global Tech & Business Salary Big Dataset*)  
**Nhóm sinh viên thực hiện:** Hồ Thị Hoài Ny (2521001086) & Đỗ Ngọc Liến (2521001071)  
**Lớp học phần:** 25DDS01 - Mã lớp HP: 2631101190501 - **Khoa:** Khoa học Dữ liệu - UFM  
**Giảng viên hướng dẫn:** ThS. Trần Mạnh Tường  

---

## 1. TỔNG HỢP KẾT QUẢ THỰC NGHIỆM

Quy trình thực nghiệm được triển khai đồng bộ trên toàn bộ tập dữ liệu đã làm sạch `data_pythonkhdl_cleaned_phase.csv` (100,000 bản ghi, 20 thuộc tính). Dữ liệu được phân chia thành **80,000 dòng huấn luyện (Train Set - 80%)** và **20,000 dòng kiểm tra độc lập (Test Set - 20%)** với `random_state=42`.

Bộ tiền xử lý `ColumnTransformer` chỉ được học tham số (`fit`) trên tập Train:
- **10 biến số:** Chuẩn hóa Z-score bằng `StandardScaler()`.
- **1 biến thứ bậc (`Education_Level`):** Mã hóa trật tự tăng dần bằng `OrdinalEncoder()` (`High School` < `Bachelor` < `Master` < `PhD`).
- **3 biến danh nghĩa (`Job_Title`, `Department`, `Gender`):** Mã hóa biến giả nhị phân bằng `OneHotEncoder(handle_unknown='ignore')`.
- **Biến mục tiêu (`Monthly_Salary`):** Giữ nguyên thang đo gốc USD (không biến đổi logarit vì độ lệch $Skew = +0.0937$ đối xứng hoàn hảo).

### Bảng 4.1: So sánh hiệu năng 3 mô hình hồi quy trên tập Kiểm tra (N = 20,000)

| STT | Mô hình Thuật toán | Hệ số $R^2$ | RMSE (USD) | MAE (USD) | MAPE (%) | Đánh giá Tổng thể |
| :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **1** | **Linear Regression (OLS)** | **0.6348** | **$809.16** | **$564.16** | **9.22%** | **Mô hình tốt nhất (Best Model)** |
| **2** | **Ridge Regression ($\alpha=1.0$)** | **0.6348** | **$809.16** | **$564.18** | **9.22%** | Tương đương OLS (L2 nhẹ, không overfit) |
| **3** | **Random Forest Regressor** | **0.6192** | **$826.32** | **$605.14** | **9.95%** | Tốt, nắm bắt phi tuyến ngạch bậc |

*(Ghi chú: Toàn bộ chỉ số được đo lường độc lập trên 20,000 dòng dữ liệu chưa từng thấy của tập Test).*

---

## 2. NHẬN XÉT VÀ ĐÁNH GIÁ MÔ HÌNH TỐT NHẤT

1. **Hiệu năng vượt trội của Hồi quy Tuyến tính (Linear Regression & Ridge):**
   - Cả hai mô hình tuyến tính đều đạt $R^2 = 0.6348$, giải thích được **63.48%** sự biến thiên của mức lương thực tế.
   - Sai số tuyệt đối trung bình $MAE = \$564.16$ USD trên nền mức lương bình quân $\approx \$6,407.81$ USD.
   - Sai số phần trăm tuyệt đối trung bình $MAPE = 9.22\%$ (đạt tiêu chuẩn dự báo tốt của bài toán kinh tế học với sai số tương đối dưới 10%).
   - Sự tương đồng gần như tuyệt đối giữa OLS và Ridge Regression ($\alpha=1.0$) chứng minh tập dữ liệu sau bước tiền xử lý chuẩn mực không bị nhiễu loạn bởi đa cộng tuyến nghiêm trọng.

2. **Đặc điểm của mô hình Random Forest Regressor:**
   - Đạt $R^2 = 0.6192$ (61.92%), $RMSE = \$826.32$ USD, $MAE = \$605.14$ USD và $MAPE = 9.95\%$.
   - Dù chỉ số $R^2$ thấp hơn OLS khoảng 1.56%, Random Forest có ưu thế đặc biệt trong việc bóc tách cấu trúc phi tuyến dạng ngạch bậc phân tầng giữa các chức danh và điểm đánh giá hiệu suất.

---

## 3. PHÂN TÍCH ĐỘ QUAN TRỌNG ĐẶC TRƯNG (FEATURE IMPORTANCE)

Sử dụng thuộc tính `feature_importances_` từ mô hình Random Forest theo cơ chế Giảm Thiểu Tạp Chất Trung Bình (*Mean Decrease in Impurity - MDI*), toàn bộ 30 chiều đặc trưng sau mã hóa đã được lượng hóa tỷ trọng đóng góp.

### Bảng 4.2: Top 10 đặc trưng quan trọng nhất giải thích mức lương

| Thứ Hạng | Tên Đặc Trưng Sau Tiền Xử Lý | Tên Thuộc Tính Gốc | Độ Quan Trọng MDI (%) | Tích Lũy (%) | Ý Nghĩa Thực Tiễn C&B |
| :---: | :--- | :--- | :---: | :---: | :--- |
| **1** | `num__Performance_Score` | Điểm hiệu suất (KPI) | **24.93%** | 24.93% | Trụ cột P3 (Pay for Performance) |
| **2** | `nom__Job_Title_Technician` | Chức danh: Technician | **23.57%** | 48.50% | Điểm đáy ngạch bậc chuyên môn |
| **3** | `nom__Job_Title_Manager` | Chức danh: Manager | **12.82%** | 61.33% | Khối quản lý điều hành cấp cao |
| **4** | `nom__Job_Title_Engineer` | Chức danh: Engineer | **12.57%** | 73.90% | Khối kỹ thuật công nghệ cốt lõi |
| **5** | `nom__Job_Title_Analyst` | Chức danh: Analyst | **11.08%** | 84.98% | Khối phân tích nghiệp vụ |
| **6** | `nom__Job_Title_Specialist` | Chức danh: Specialist | **5.87%** | 90.85% | Khối chuyên viên chức năng |
| **7** | `nom__Job_Title_Consultant` | Chức danh: Consultant | **4.01%** | 94.86% | Khối chuyên gia tư vấn |
| **8** | `nom__Job_Title_Developer` | Chức danh: Developer | **1.36%** | 96.22% | Khối lập trình phần mềm |
| **9** | `num__Training_Hours` | Số giờ đào tạo | **0.37%** | 96.59% | Năng lực phát triển cá nhân |
| **10** | `num__Work_Hours_Per_Week` | Số giờ làm việc/tuần | **0.36%** | 96.96% | Cường độ lao động định kỳ |

### Đúc kết chuyên môn:
- **Nhóm 7 chức danh công việc (`Job_Title`) cộng gộp đóng góp tới 71.28%** độ quan trọng của toàn bộ mô hình.
- **Điểm đánh giá hiệu suất (`Performance_Score`) đóng góp 24.93%**.
- **Hai thuộc tính cốt lõi này tổng hợp chiếm tới 96.21%** độ quan trọng giải thích phương sai mức lương hàng tháng.
- Ngược lại, các yếu tố như Phòng ban (`Department`), Giới tính (`Gender`), Trình độ học vấn (`Education_Level`) và Thâm niên (`Years_At_Company`) chỉ đóng góp tỷ trọng nhỏ dưới 1%, hoàn toàn khớp với phát hiện EDA ở Chương 3 (tính công bằng nội bộ giữa các phòng ban $F=0.58, p=0.797$ và mức độ co giãn thấp của thâm niên $r=+0.0008$).
- *Lưu ý phương pháp luận:* MDI phản ánh mức độ hữu dụng của đặc trưng trong việc phân nhánh giảm phương sai sai số của thuật toán cây, **không khẳng định quan hệ nhân quả trực tiếp**.

---

## 4. HỆ THỐNG BIỂU ĐỒ TRỰC QUAN HÓA (300 DPI)

Toàn bộ biểu đồ đã được kết xuất chuẩn in ấn khoa học tại thư mục `Chuong4_Machine_Learning/bieudo/`:
1. `so_sanh_R2.png`: So sánh trực quan $R^2$ giữa 3 mô hình (Linear Regression: 63.5%, Ridge: 63.5%, Random Forest: 61.9%).
2. `so_sanh_RMSE_MAE.png`: Đối chiếu mức độ sai số USD (RMSE $\approx \$809$ USD, MAE $\approx \$564$ USD).
3. `actual_vs_predicted.png`: Biểu đồ đám mây 2,500 điểm ngẫu nhiên bám sát đường chuẩn lý tưởng 45 độ, thể hiện rõ các ngạch bậc phân tầng tuyến tính.
4. `feature_importance_top10.png`: Biểu đồ thanh ngang thể hiện rõ sự thống trị của `Performance_Score` và các cấp bậc `Job_Title`.

---

## 5. GIỚI HẠN NGHIÊN CỨU & ĐẠO ĐỨC DỮ LIỆU

1. **Phạm vi biến mục tiêu:** Mô hình dự báo **mức lương cơ bản hàng tháng (`Monthly_Salary`)**, không thể đồng nhất với Thu nhập tổng thể (*Total Compensation*) vì dữ liệu thiếu hai cấu phần biến đổi lớn là Tiền thưởng (*Bonus*) và Cổ phiếu thưởng (*Stock Options*).
2. **Thiếu biến kiểm soát không gian:** Tập dữ liệu không có thông tin về Quốc gia hoặc Thành phố (Cost of Living), do đó mô hình chỉ phản ánh mặt bằng chung trong phạm vi tập mẫu 100,000 bản ghi, doanh nghiệp cần nhân hệ số địa phương khi áp dụng.
3. **Trách nhiệm AI:** Mô hình là công cụ tham chiếu hỗ trợ ra quyết định (Decision Support Tool), không thay thế quy trình đánh giá công việc và thương lượng đãi ngộ trực tiếp giữa người lao động và tổ chức.
