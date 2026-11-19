# BẢN ĐÁNH GIÁ TIẾN ĐỘ ĐỒ ÁN VÀ HƯỚNG DẪN HOÀN THIỆN CÁC MỤC CẦN BỔ SUNG

**Môn học:** Lập trình Python cho Khoa học Dữ liệu  
**Đề tài PRJ-24:** Dự báo Mức lương và Định chuẩn Thu nhập Nhân sự Toàn cầu (Global Tech & Business Salary Big Dataset)  
**Nhóm sinh viên thực hiện:**  
1. **Hồ Thị Hoài Ny** (MSSV: `2521001086` - Lớp: `25DDS01` - Nhóm trưởng)  
2. **Đỗ Ngọc Liến** (MSSV: `2521001071` - Lớp: `25DDS01`)  
**Giảng viên hướng dẫn:** ThS. Trần Mạnh Tường – Đại học Tài chính - Marketing (UFM)  
**Ngày lập báo cáo:** 19/11/2026  

---

## 1. TỔNG QUAN TIẾN ĐỘ THỰC HIỆN DỰ ÁN

| Hạng Mục Dự Án | Tiến Độ | Tệp Minh Chứng Thực Tế | Đánh Giá Mức Độ Hoàn Thiện |
|:---|:---:|:---|:---|
| **Dữ liệu lớn (≥ 100k dòng)** | **100%** | `data pythonkhdl.csv` | 100,000 dòng quan sát × 20 thuộc tính (2,000,000 ô dữ liệu). Đạt chuẩn Gatekeeper Check. |
| **Tiền xử lý & Làm sạch** | **100%** | `xulydulieu.ipynb`, `data_pythonkhdl_cleaned_phase.csv` | Pipeline 7 bước chuẩn hóa, đưa tỷ lệ khuyết từ 14.0% (>280k ô) về **0.00% tuyệt đối**. |
| **Phân tích Khám phá (EDA)** | **100%** | `trucquanhoa.ipynb`, thư mục `figures/` | Thống kê mô tả toàn diện, phân tích tương quan kép Pearson/Spearman, xuất 9 hình ảnh chuẩn 300 DPI. |
| **Ma trận Định chuẩn 9x7** | **100%** | `trucquanhoa.ipynb` (Cell 19-20) | Pivot Table 63 phân khúc mức lương trung vị, kiểm soát quy mô mẫu N ≥ 909 nhân sự/ô. |
| **Kiểm định Thống kê (Hypothesis)** | **100%** | `trucquanhoa.ipynb` (Cell 23-25) | One-Way ANOVA, Kruskal-Wallis, Levene Test cho Chức danh và Phòng ban; bóc tách Effect Size. |
| **Web Dashboard Tương tác (BI)** | **100%** | `dashboard.py` | Dashboard hơn 1,000 dòng code Python, giao diện Navy BI, 4 nhóm nội dung, bộ lọc 3 cấp, Auto-Runner. |
| **Báo cáo Tiểu luận Word (.docx)** | **100%** | `BAO_CAO_TIEU_LUAN_HOAN_CHINH.docx` | Hoàn thành trọn vẹn 5 chương, chuẩn APA 7th, Times New Roman 13pt, lề A4 chuẩn, chèn 9 ảnh thực. |
| **Mô hình Học máy (Machine Learning)** | **Khung chuẩn** | Chương 4 trong báo cáo Word | Đã thiết kế hoàn chỉnh không gian đặc trưng, Pipeline ColumnTransformer; **Cần chạy thực nghiệm Scikit-learn**. |

---

## 2. NHỮNG NỘI DUNG ĐÃ HOÀN THÀNH XUẤT SẮC

1. **Tuân thủ tuyệt đối quy định về Dữ liệu lớn và Gatekeeper Check:**
   - Tập dữ liệu gồm đúng 100,000 dòng quan sát độc lập, 20 thuộc tính nghiệp vụ, không bị cắt xén hay giảm dung lượng mẫu.
   - Duy trì tệp nhật ký làm việc khoa học (`nhật ký làm việc.md` và `Nhatkylamviectieuluan.md`) với 5 phiên ghi vết độc lập theo đúng quy chuẩn Session Worklog Manager (P-D-M-V) phục vụ AI-Auditing.
   - Toàn bộ đường dẫn tệp trong mã nguồn đều dùng đường dẫn tương đối hoặc hàm `os.path.abspath`, không dính lỗi đường dẫn cứng máy cá nhân (`C:/Users/...`).

2. **Quy trình Tiền xử lý dữ liệu chuẩn mực khoa học:**
   - Phân loại rõ 5 nhóm dị tật dữ liệu lớn thực tế: tạp chất đơn vị tiền tệ (`USD`, `vnd`, `đ`, `%`, `,`), cắt cụt chuỗi ký tự (`Customer Suppo`, `Fema`, `Speciali`...), mã lỗi hệ thống HRIS (`-1`, `9999`, `5000`), vi phạm luật lao động (tuổi < 18 hoặc > 65, giờ làm < 30 hoặc > 60), và ô khuyết ngụy trang (`NULL`, `None`, `?`).
   - Xây dựng ma trận kiểm toán 20 thuộc tính trước khi tiền xử lý.
   - Áp dụng chiến lược điền thế có lập luận kinh tế vững chắc: điền Mode cho biến phân loại và nhị phân; điền Median cho biến định lượng số có phân phối lệch và ngoại lai; bảo toàn 100% cỡ mẫu 100,000 dòng mà không xóa dòng cơ học.
   - Tối ưu hóa bộ nhớ RAM: Ép kiểu `category`, `int32`, `float32`, giảm dung lượng từ 15.3 MB xuống < 4.2 MB (tiết kiệm > 72.5% RAM).

3. **Phân tích Khám phá Dữ liệu (EDA) và Định chuẩn Thu nhập sâu sắc:**
   - Đo lường chi tiết phân phối mức lương: Mean = 6,407.81 USD, Median = 6,500.00 USD, Mode = 6,600.00 USD (8,099 lần), Std = 1,337.41 USD, Min = 3,850 USD, Max = 9,000 USD, Q1 = 5,400 USD, Q3 = 7,200 USD, IQR = 1,800 USD.
   - Chứng minh khoa học việc KHÔNG CẦN biến đổi Logarit: Do Skewness gốc đạt +0.0937 (gần như đối xứng hoàn hảo), hàm logarit làm lệch trái sang -0.2230.
   - Ma trận tương quan kép chứng minh duy nhất `Performance_Score` có tương quan dương mạnh mẽ với lương ($r = +0.4336$), trong khi thâm niên ($r = +0.0008$) và học vấn có độ co giãn tiệm cận 0.
   - Thiết lập Ma trận định chuẩn lương 9x7 chứng minh mức lương trung vị cho mỗi chức danh đồng nhất tuyệt đối trên cả 9 khối phòng ban (Technician 4,550 USD; Analyst 5,200 USD; Specialist 6,300 USD; Developer 6,500 USD; Consultant 7,150 USD; Engineer 7,800 USD; Manager 7,800 USD). Kiểm soát quy mô mẫu N ≥ 909 (không có ô nhỏ N < 30).
   - Kiểm định giả thuyết thống kê: One-Way ANOVA cho Chức danh đạt $F = 12,954.40$ ($p < 0.001$), Kruskal-Wallis $H = 45,779.26$ ($p < 0.001$), bác bỏ $H_0$; One-Way ANOVA cho Phòng ban đạt $F = 0.5776$ ($p = 0.7972 > 0.05$), chấp nhận $H_0$, chứng minh tính công bằng nội bộ (Internal Equity).

4. **Sản phẩm Web Dashboard hoàn thiện:**
   - `dashboard.py` vận hành mượt mà, hỗ trợ cả 2 cách chạy (`python dashboard.py` hoặc `streamlit run dashboard.py`), tự tích hợp OLS trendline bằng NumPy thuần túy, loại bỏ 100% phụ thuộc thư viện `statsmodels`.

5. **Báo cáo Tiểu luận Word (`BAO_CAO_TIEU_LUAN_HOAN_CHINH.docx`):**
   - Đạt độ dài hơn 23,400 từ, 418 đoạn văn học thuật, 21 bảng biểu Word có thể chỉnh sửa trực tiếp, nhúng toàn bộ 9 biểu đồ độ phân giải cao 300 DPI vào đúng ngữ cảnh từng mục.
   - Tuân thủ nghiêm ngặt quy chuẩn: Khổ giấy A4 dọc, lề Trên 2cm, Dưới 2cm, Trái 3cm, Phải 2cm; Phông chữ Times New Roman, cỡ 13pt, giãn dòng 1.5 lines, Spacing Before 0pt, After 6pt; Tiêu đề phân cấp Heading 1, 2, 3, 4; Đánh số trang tự động ở Footer góc phải.

---

## 3. NHỮNG NỘI DUNG CẦN BỔ SUNG & THỰC HIỆN TRƯỚC KHI NỘP

### 3.1. Chạy thực nghiệm Mô hình Machine Learning (Chương 4)
- **Hiện trạng:** Trong báo cáo Word, Chương 4 đã được biên soạn hoàn chỉnh về mặt phương pháp luận, công thức toán học, thiết kế Pipeline Scikit-learn, chống rò rỉ dữ liệu và thiết lập các bảng khung đối chiếu (Bảng 4.2 và Bảng 4.3). Toàn bộ các vị trí số liệu thực nghiệm đều được đánh dấu rõ ràng `[CẦN BỔ SUNG]` để đảm bảo tính liêm chính học thuật (không bịa đặt số liệu mô hình khi chưa chạy thực tế).
- **Hành động cần làm của nhóm sinh viên:**
  Nhóm hãy tạo một sổ tay mới `Tiểu luận/mohinh_hoiquy.ipynb` (hoặc chạy file Python) với đoạn mã nguồn mẫu dưới đây để lấy các chỉ số $R^2$, $RMSE$, $MAE$, $MAPE$ và Feature Importance điền vào Bảng 4.2 và Bảng 4.3 trong file Word:

```python
# ==============================================================================
# ĐOẠN CODE GỢI Ý ĐỂ NHÓM CHẠY LẤY SỐ LIỆU CHƯƠNG 4 (mohinh_hoiquy.py)
# ==============================================================================
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error, mean_absolute_percentage_error

# 1. Đọc dữ liệu sạch
df = pd.read_csv('Tiểu luận/data_pythonkhdl_cleaned_phase.csv')

# 2. Tách biến đầu vào X và biến mục tiêu Y
features = ['Job_Title', 'Performance_Score', 'Department', 'Education_Level', 'Age', 
            'Years_At_Company', 'Work_Hours_Per_Week', 'Overtime_Hours', 'Projects_Handled', 
            'Sick_Days', 'Remote_Work_Frequency', 'Team_Size', 'Training_Hours', 'Promotions']
X = df[features].copy()
y = df['Monthly_Salary'].copy()

# Ánh xạ Education_Level
edu_map = {'High School': 0, 'Bachelor': 1, 'Master': 2, 'PhD': 3}
X['Education_Level'] = X['Education_Level'].map(edu_map)

# 3. Chia tập Train/Test (80/20)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 4. Pipeline tiền xử lý
categorical_cols = ['Job_Title', 'Department']
numerical_cols = [c for c in features if c not in categorical_cols]

preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), numerical_cols),
        ('cat', OneHotEncoder(drop='first', sparse_output=False), categorical_cols)
    ]
)

# 5. Huấn luyện 5 mô hình và in số liệu cho Bảng 4.2
models = {
    'OLS Linear Regression': LinearRegression(),
    'Ridge Regression (alpha=1.0)': Ridge(alpha=1.0),
    'Lasso Regression (alpha=0.1)': Lasso(alpha=0.1),
    'Decision Tree (depth=10)': DecisionTreeRegressor(max_depth=10, random_state=42),
    'Random Forest (n=100)': RandomForestRegressor(n_estimators=100, max_depth=15, random_state=42, n_jobs=-1)
}

print(f"{'Mô hình':<30} | {'R2 Train':<10} | {'R2 Test':<10} | {'RMSE':<10} | {'MAE':<10} | {'MAPE (%)':<10}")
print("-" * 90)

fitted_models = {}
for name, model in models.items():
    pipe = Pipeline(steps=[('prep', preprocessor), ('reg', model)])
    pipe.fit(X_train, y_train)
    fitted_models[name] = pipe
    
    y_pred_train = pipe.predict(X_train)
    y_pred_test = pipe.predict(X_test)
    
    r2_tr = r2_score(y_train, y_pred_train)
    r2_te = r2_score(y_test, y_pred_test)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred_test))
    mae = mean_absolute_error(y_test, y_pred_test)
    mape = mean_absolute_percentage_error(y_test, y_pred_test) * 100
    
    print(f"{name:<30} | {r2_tr:<10.4f} | {r2_te:<10.4f} | {rmse:<10.2f} | {mae:<10.2f} | {mape:<10.2f}%")

# 6. Lấy Feature Importance từ Random Forest cho Bảng 4.3
rf_model = fitted_models['Random Forest (n=100)'].named_steps['reg']
prep_step = fitted_models['Random Forest (n=100)'].named_steps['prep']
encoded_cat_names = prep_step.named_transformers_['cat'].get_feature_names_out(categorical_cols)
all_feat_names = numerical_cols + list(encoded_cat_names)

importances = rf_model.feature_importances_
df_fi = pd.DataFrame({'Đặc trưng': all_feat_names, 'Tầm quan trọng (%)': importances * 100})
df_fi = df_fi.sort_values(by='Tầm quan trọng (%)', ascending=False)
print("\n--- TOP ĐẶC TRƯNG QUAN TRỌNG NHẤT (RANDOM FOREST) ---")
print(df_fi.head(10).to_string(index=False))
```

*Lưu ý:* Môi trường Python trên máy tính cá nhân của nhóm cần cài đặt thư viện `scikit-learn` bằng lệnh:
```bash
pip install scikit-learn
```

---

## 4. HƯỚNG DẪN CÁC THAO TÁC THỦ CÔNG TRƯỚC KHI NỘP BÀI

1. **Cập nhật Mục lục Tự động trong Microsoft Word:**
   - Mở tệp `BAO_CAO_TIEU_LUAN_HOAN_CHINH.docx` bằng Microsoft Word.
   - Chuyển đến trang 4 (Mục lục tự động).
   - Nhấp chuột phải vào vùng mục lục và chọn **"Update Field"** -> chọn **"Update entire table"** (hoặc bấm phím tắt **F9**).
   - Toàn bộ số trang sẽ tự động căn chỉnh hoàn hảo theo phiên bản Word và máy in của bạn.

2. **Kiểm tra thông tin cá nhân và chữ ký:**
   - Tại trang Lời Cam đoan (Trang 2): Nhóm sinh viên ký tên tay hoặc chèn hình ảnh chữ ký số cá nhân phía trên dòng tên `Hồ Thị Hoài Ny & Đỗ Ngọc Liến`.
   - Trang Bìa chính: Kiểm tra lại tên Khoa, Bộ môn nếu có sự thay đổi quy ước của Khoa trong năm học 2026.

3. **Cập nhật số liệu thực nghiệm Chương 4 vào Word:**
   - Sau khi chạy đoạn code mẫu ở Mục 3.1 trên, nhóm hãy mở file Word, tìm đến:
     + **Bảng 4.2:** Thay thế các chữ `[CẦN BỔ SUNG]` bằng các số đo thực tế (ví dụ: `0.9421`, `285.50 USD`, `3.15%`...).
     + **Bảng 4.3:** Điền tỷ lệ % độ quan trọng của các biến (ví dụ: `Job_Title: 62.4%`, `Performance_Score: 31.8%`...).
     + Xóa bỏ khung cảnh báo màu đỏ `⚠️ [CẦN BỔ SUNG...]` trước khi in ấn.

4. **Xuất file PDF nghiệm thu:**
   - Trong Microsoft Word, vào **File -> Save As -> Chọn định dạng PDF (*.pdf)**.
   - Đặt tên file theo đúng chuẩn quy định tại mục 4.1 file `projects.pdf`:  
     `2521001086_Nhom24_TieuLuan.pdf`

---

## 5. BỘ CÂU HỎI & HƯỚNG DẪN TRẢ LỜI VẤN ĐÁP TRỰC TIẾP (LIVE DEFENSE)

Hội đồng chấm thi sẽ áp dụng cơ chế **Smart Cold-Calling** và **Code Reading / Tracing**. Dưới đây là 5 câu hỏi trọng điểm nhóm cần nắm vững để đạt điểm tuyệt đối ở Hợp phần 2 (4.0 điểm):

| Câu Hỏi Của Hội Đồng | Điểm Cốt Lõi Cần Trả Lời | Dòng Lệnh / Minh Chứng Trong Code |
|:---|:---|:---|
| **1. Tại sao nhóm dùng Median để điền khuyết mà không dùng Mean?** | Vì các biến định lượng như `Monthly_Salary` và `Age` trong dữ liệu gốc có chứa các mã lỗi dị biệt như `9999` hoặc `-1`. Giá trị Trung bình (Mean) rất nhạy cảm với cực trị và sẽ bị kéo lệch nghiêm trọng. Trung vị (Median) là đại lượng có tính vững (Robustness) cao nhất, phản ánh trung tâm phân phối thực tế mà không bị bóp méo. | `df[c] = df[c].fillna(df[c].median())` trong `xulydulieu.py`. |
| **2. Tại sao nhóm kết luận KHÔNG CẦN biến đổi Logarit cho biến Lương?** | Thông thường tiền lương xã hội bị lệch phải nặng, nhưng ở tập dữ liệu này độ lệch gốc $Skew = +0.0937$ (rất gần 0, đối xứng cao). Khi áp dụng `np.log1p`, hàm nén kéo dãn khiến $Skew = -0.2230$ (lệch trái gấp đôi độ lệch ban đầu). Do đó giữ nguyên đơn vị USD gốc vừa đảm bảo đối xứng, vừa giữ nguyên ý nghĩa kinh tế trực quan cho doanh nghiệp. | Cell 8 & 10 trong `trucquanhoa.ipynb`, Hình 3.3. |
| **3. Kiểm định ANOVA nói lên điều gì về tính Công bằng nội bộ?** | ANOVA theo Phòng ban đạt $F = 0.5776, p = 0.7972 > 0.05$, không đủ bằng chứng bác bỏ $H_0$. Nghĩa là không có sự chênh lệch lương có ý nghĩa thống kê giữa 9 phòng ban; mức lương trung vị của cùng một chức danh (ví dụ Specialist) ở mọi phòng ban đều đúng 6,300 USD. Điều này chứng minh doanh nghiệp duy trì tính công bằng nội bộ tuyệt đối. | Cell 24 trong `trucquanhoa.ipynb`, Bảng 3.8 & 3.10. |
| **4. Tại sao Levene Test bị vi phạm ở Chức danh mà nhóm vẫn dùng ANOVA?** | Ở kiểm định Chức danh, Levene test đạt $p < 0.001$, vi phạm giả định đồng nhất phương sai. Tuy nhiên, nhóm đã cẩn trọng chạy thêm kiểm định phi tham số Kruskal-Wallis (không đòi hỏi đồng nhất phương sai) và kết quả vẫn đạt $H = 45,779.26 (p < 0.001)$, qua đó khẳng định chắc chắn sự khác biệt lương giữa các chức danh là quy luật thực tế vững chắc. | Cell 23 trong `trucquanhoa.ipynb`. |
| **5. Cơ chế Pay-for-Performance được chứng minh như thế nào?** | Biến `Performance_Score` là biến duy nhất có tương quan thực chất ($r = +0.4336$). Dữ liệu cho thấy bước nhảy lương hoàn hảo: cứ mỗi bậc KPI tăng thêm từ 1 đến 5, mức lương cơ bản trung vị tăng đều đặn đúng **+$500 USD**. Người đạt KPI 5 nhận lương cao hơn 36.4% so với KPI 1. | Cell 17 trong `trucquanhoa.ipynb`, Thẻ KPI trong `dashboard.py`. |

---
*Bản đánh giá này được biên soạn bởi Antigravity IDE nhằm đồng hành và hỗ trợ tối đa cho nhóm sinh viên trong quá trình hoàn thiện đồ án và bảo vệ thành công trước Hội đồng chấm thi.*
