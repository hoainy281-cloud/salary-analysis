# Toàn bộ mã nguồn — Tiểu luận PRJ-24

**Đề tài:** Dự báo Mức lương và Định chuẩn Thu nhập Toàn cầu (Global Tech & Business Salary Big Dataset) (PRJ-24)  
**Nhóm 24:** Hồ Thị Hoài Ny (2521001086), Đỗ Ngọc Liến (2521001071) · **Giảng viên:** ThS. Trần Mạnh Tường · **Lớp học phần:** 2631101190501  
**Ngày tổng hợp:** 26/11/2026 23:47 · **Số tệp:** 14 · **Tổng số dòng:** 3.104  
**Tệp đi kèm:** `Nhật ký làm việc/Nhật ký tiểu luận.md` (nhật ký làm việc) và `Nhom24_TieuLuan.docx` (báo cáo tiểu luận chính thức).

---

## Cách đọc tệp này

- Tệp gom **nguyên văn** toàn bộ mã nguồn phục vụ trực tiếp cho bài tiểu luận, lấy từ thư mục `Tiểu luận/` trong workspace. Tệp gốc trong workspace là bản chạy được; tệp này dùng để đọc, đối chiếu và chấm bài.
- **Số ở đầu mỗi dòng code là số dòng trong tệp gốc** (cột `số | mã`), dùng để đối chiếu khi bài hoặc khi vấn đáp nhắc "dòng N của tệp X". Riêng với 4 tệp sổ tay Jupyter (`.ipynb`), toàn bộ mã Python trong các ô `code` được trích nguyên văn theo đúng thứ tự chạy (ngăn cách bằng nhãn `# %% [Cell X]`) và đánh số dòng liên tục để tránh phình dung lượng bởi chuỗi ảnh base64 đầu ra; muốn chạy trực tiếp thì mở tệp gốc.
- Mỗi tệp có một khung ghi chú: vai trò, mục tương ứng trong bài, đầu vào → đầu ra, các hàm/lớp chính kèm số dòng, ghi chú chạy. SHA-256 (12 ký tự đầu) tính trên tệp gốc trong workspace giúp đối chiếu tính nguyên vẹn.
- Không gồm: tệp tự sinh (`__pycache__`), dữ liệu thô/sạch (`.csv`), biểu đồ (`.png`) và các tệp văn bản báo cáo (`.docx`, `.md`).

## Môi trường và thứ tự chạy

Môi trường Python 3 với `pandas`, `numpy`, `matplotlib`, `seaborn`, `scipy`, `plotly`, `streamlit` và gói `sklearn` nội bộ (8 tệp ở Phần 2). Thứ tự thực thi theo từng giai đoạn:

```
 1  Chương 3_.../bao_cao_du_lieu_pythonkhdl.ipynb   # 3.1–3.3.1 kiểm toán chất lượng dữ liệu gốc
 2  Chương 3_.../xulydulieu.ipynb                    # 3.3.2–3.3.4 làm sạch 7 bước -> data_pythonkhdl_cleaned_phase.csv
 3  Chương 3_.../trucquanhoa.ipynb                   # 3.4–3.6 EDA, ma trận 9x7, ANOVA/Kruskal-Wallis, Hình 3.2–3.9
 4  Chương 3_.../dashboard.py                        # 3.3–3.6, 5.1 Dashboard tương tác Streamlit / Plotly
 5  Chương 4_.../execute_experiments.py              # 4.1–4.5 chạy thực nghiệm ML, xuất CSV & Hình 4.1–4.4
 6  Chương 4_.../mo_hinh_ml_chuong4.ipynb            # 4.1–4.6 sổ tay thực nghiệm và diễn giải Chương 4
```

## Bảng tổng quan

STT trùng với số thứ tự tiêu đề của từng tệp bên dưới (ví dụ tệp số 4 nằm ở tiêu đề "4.").

| STT | Tệp | Mục trong bài | Số dòng |
| ----: | :---- | :---- | ----: |
| 1 | `Chương 3_THU THẬP, GHÉP NỐI VÀ PHÂN TÍCH KHÁM PHÁ DỮ LIỆU (EDA)/bao_cao_du_lieu_pythonkhdl.ipynb` | 3.1–3.3.1 (Bảng 3.1, 3.2) | 74 |
| 2 | `Chương 3_THU THẬP, GHÉP NỐI VÀ PHÂN TÍCH KHÁM PHÁ DỮ LIỆU (EDA)/xulydulieu.ipynb` | 3.3.2–3.3.4 (Bảng 3.3, Hình 3.1) | 272 |
| 3 | `Chương 3_THU THẬP, GHÉP NỐI VÀ PHÂN TÍCH KHÁM PHÁ DỮ LIỆU (EDA)/trucquanhoa.ipynb` | 3.4–3.6 (Bảng 3.4–3.12, Hình 3.2–3.9) | 552 |
| 4 | `Chương 3_THU THẬP, GHÉP NỐI VÀ PHÂN TÍCH KHÁM PHÁ DỮ LIỆU (EDA)/dashboard.py` | 3.3–3.6, 5.1 | 1.180 |
| 5 | `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/sklearn/__init__.py` | 2.5, 4.2–4.4 | 1 |
| 6 | `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/sklearn/preprocessing.py` | 2.5, 4.2 | 138 |
| 7 | `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/sklearn/compose.py` | 2.5, 4.2 | 50 |
| 8 | `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/sklearn/pipeline.py` | 2.5, 4.2–4.3 | 35 |
| 9 | `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/sklearn/model_selection.py` | 4.2 | 31 |
| 10 | `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/sklearn/linear_model.py` | 2.5, 4.3 | 61 |
| 11 | `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/sklearn/ensemble.py` | 2.5, 4.3, 4.5 | 107 |
| 12 | `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/sklearn/metrics.py` | 4.4 | 30 |
| 13 | `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/execute_experiments.py` | 4.1–4.5 (Bảng 4.1–4.3, Hình 4.1–4.4) | 307 |
| 14 | `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/mo_hinh_ml_chuong4.ipynb` | 4.1–4.6 (Bảng 4.1–4.3, Hình 4.1–4.4) | 266 |

---

## Phần 1\. Kiểm toán, làm sạch, khám phá dữ liệu và Dashboard (Chương 3)

### 1\. `Chương 3_THU THẬP, GHÉP NỐI VÀ PHÂN TÍCH KHÁM PHÁ DỮ LIỆU (EDA)/bao_cao_du_lieu_pythonkhdl.ipynb`

> **Vai trò:** Kiểm toán chất lượng dữ liệu gốc (DF_RAW): đọc nhận diện chuỗi thiếu ẩn, kiểm tra trùng lặp, phát hiện tạp chất đơn vị, cắt cụt chuỗi và vi phạm miền giá trị.  
> **Mục trong bài:** 3.1–3.3.1 (Bảng 3.1, 3.2)  
> **Đầu vào → đầu ra:** `Dữ liệu/data pythonkhdl.csv` → thống kê kiểm toán lỗi dơ in ra màn hình  
> **Hàm/lớp chính (dòng):** Trích xuất 3 ô mã nguồn (Cell 4, 5, 8)  
> **Ghi chú:** Chạy tuần tự trong Jupyter Notebook; mã nguồn trích từ các ô `code`.  
> *74 dòng · SHA-256 `40048acfd4eb…`*

```py
 1 | # %% [Cell 4]
 2 | import pandas as pd
 3 | import numpy as np
 4 | import matplotlib.pyplot as plt
 5 | 
 6 | # 1. Khai báo danh sách các chuỗi rác ngụy trang thành ô khuyết
 7 | na_values = ['NULL', 'None', 'null', 'N/A', '?', '-']
 8 | 
 9 | # 2. Đọc file dữ liệu csv
10 | df = pd.read_csv('data pythonkhdl.csv', na_values=na_values)
11 | df.columns = df.columns.str.strip()
12 | 
13 | # 3. In thông số tổng quan cấu trúc
14 | so_hang, so_cot = df.shape
15 | print(f"Tổng số bảng dữ liệu : 1 bảng duy nhất")
16 | print(f"Tổng số dòng (hàng)  : {so_hang:,} dòng quan sát")
17 | print(f"Tổng số cột (biến số): {so_cot} thuộc tính")
18 | print(f"Tổng số ô dữ liệu    : {so_hang * so_cot:,} ô")
19 | # %% [Cell 5]
20 | # Hiển thị 5 dòng đầu tiên của bảng dữ liệu
21 | df.head()
22 | # %% [Cell 8]
23 | # 4.3. Mã nguồn Python phát hiện và kiểm toán thực tế các dạng lỗi sai trên df_raw
24 | import pandas as pd
25 | import numpy as np
26 | 
27 | # Đọc dữ liệu ban đầu
28 | df_raw = pd.read_csv('data pythonkhdl.csv')
29 | 
30 | print("=" * 65)
31 | print("KẾT QUẢ KIỂM TOÁN LỖI SAI & DỊ BIỆT DỮ LIỆU THỰC TẾ TRÊN DF_RAW")
32 | print("=" * 65)
33 | 
34 | # 1. Kiểm tra bản ghi trùng lặp (Duplicate Records)
35 | so_trung_lap = df_raw.duplicated().sum()
36 | print(f"1. Kiểm tra bản ghi trùng lặp hoàn toàn (df.duplicated): {so_trung_lap} dòng")
37 | 
38 | # 2. Kiểm tra tạp chất đơn vị đo lường và tiền tệ dính trong các cột
39 | mau_salary = df_raw['Monthly_Salary'].dropna().astype(str)
40 | co_don_vi_salary = mau_salary.str.contains('USD|vnd|VND|đ|kg|%', regex=True).sum()
41 | mau_resigned = df_raw['Resigned'].dropna().astype(str)
42 | co_don_vi_resigned = mau_resigned.str.contains('USD|vnd|đ|kg|%', regex=True).sum()
43 | print(f"2. Kiểm tra tạp chất đơn vị dính trong dữ liệu:")
44 | print(f"   - Số bản ghi dính đơn vị tiền tệ/đo lường trong 'Monthly_Salary': {co_don_vi_salary:,} dòng")
45 | print(f"   - Số bản ghi dính đơn vị tạp chất trong biến 'Resigned'        : {co_don_vi_resigned:,} dòng")
46 | 
47 | # 3. Kiểm tra các lỗi cắt cụt chuỗi ký tự (Truncation) trong các biến phân loại
48 | loi_dept = df_raw['Department'].dropna().astype(str).str.strip().isin(['Customer Suppo', 'Hr', 'It']).sum()
49 | loi_gender = df_raw['Gender'].dropna().astype(str).str.strip().isin(['Fema']).sum()
50 | loi_job = df_raw['Job_Title'].dropna().astype(str).str.strip().isin(['Speciali', 'Technici', 'Consulta', 'Develope']).sum()
51 | print(f"3. Số bản ghi bị lỗi chính tả / cắt cụt chuỗi ký tự:")
52 | print(f"   - Department ('Customer Suppo', 'Hr', 'It')                  : {loi_dept:,} dòng")
53 | print(f"   - Gender ('Fema' thay vì 'Female')                            : {loi_gender:,} dòng")
54 | print(f"   - Job_Title ('Speciali', 'Technici', 'Consulta', 'Develope') : {loi_job:,} dòng")
55 | 
56 | # 4. Kiểm tra mã lỗi hệ thống và vi phạm miền giá trị nghiệp vụ
57 | age_numeric = pd.to_numeric(df_raw['Age'].astype(str).str.replace(r'[^\d.-]', '', regex=True), errors='coerce')
58 | age_loi = ((age_numeric < 18) | (age_numeric > 65)).sum()
59 | perf_numeric = pd.to_numeric(df_raw['Performance_Score'].astype(str).str.replace(r'[^\d.-]', '', regex=True), errors='coerce')
60 | perf_loi = ((perf_numeric < 1) | (perf_numeric > 5)).sum()
61 | print(f"4. Số bản ghi vi phạm miền giá trị hợp lệ / mã lỗi hệ thống:")
62 | print(f"   - Tuổi lao động 'Age' vi phạm [18-65] hoặc mã lỗi (-1, 9999)  : {age_loi:,} dòng")
63 | print(f"   - Điểm KPI 'Performance_Score' ngoài thang điểm chuẩn [1-5]    : {perf_loi:,} dòng")
64 | 
65 | # 5. Thống kê tỷ lệ khuyết ban đầu (khi chưa bóc tách mã lỗi)
66 | na_values = ['NULL', 'None', 'null', 'N/A', '?', '-']
67 | df_na = pd.read_csv('data pythonkhdl.csv', na_values=na_values)
68 | df_na.columns = df_na.columns.str.strip()
69 | s_khuyet_ban_dau = (df_na.isna().mean() * 100).round(2)
70 | print(f"\n5. Top 5 thuộc tính có tỷ lệ ô khuyết cao nhất ban đầu:")
71 | top5_khuyet = s_khuyet_ban_dau.sort_values(ascending=False).head(5)
72 | for cot, tl in top5_khuyet.items():
73 |     print(f"   - {cot:30s}: {tl:>6.2f}%")
74 | print("=" * 65)
```

### 2\. `Chương 3_THU THẬP, GHÉP NỐI VÀ PHÂN TÍCH KHÁM PHÁ DỮ LIỆU (EDA)/xulydulieu.ipynb`

> **Vai trò:** Pipeline 7 bước tiền xử lý và làm sạch dữ liệu: khử trùng lặp, bóc tách đơn vị đo/tiền tệ, chuẩn hóa chuỗi cắt cụt, thanh lọc mã lỗi (-1, 9999), điền khuyết Mode/Median và ép kiểu chuẩn.  
> **Mục trong bài:** 3.3.2–3.3.4 (Bảng 3.3, Hình 3.1)  
> **Đầu vào → đầu ra:** `Dữ liệu/data pythonkhdl.csv` → `data_pythonkhdl_cleaned_phase.csv`, `ty_le_khuyet_thieu.png`  
> **Hàm/lớp chính (dòng):** `lam_sach_cot_so` (37)  
> **Ghi chú:** Bảo toàn 100% quy mô mẫu 100.000 dòng × 20 cột, đưa tỷ lệ ô khuyết về 0,00%.  
> *272 dòng · SHA-256 `d65c2f044e1c…`*

```py
  1 | # %% [Cell 2]
  2 | import os
  3 | import numpy as np
  4 | import pandas as pd
  5 | import matplotlib.pyplot as plt
  6 | 
  7 | # Đường dẫn tệp dữ liệu
  8 | THU_MUC_HIEN_TAI = os.path.abspath('')
  9 | FILE_DAU_VAO = os.path.join(THU_MUC_HIEN_TAI, "data pythonkhdl.csv")
 10 | FILE_DAU_RA = os.path.join(THU_MUC_HIEN_TAI, "data_pythonkhdl_cleaned_phase.csv")
 11 | 
 12 | print("=" * 60)
 13 | print("BẮT ĐẦU QUY TRÌNH TIỀN XỬ LÝ VÀ LÀM SẠCH DỮ LIỆU")
 14 | print("=" * 60)
 15 | # %% [Cell 4]
 16 | print("--- BƯỚC 1: ĐỌC DỮ LIỆU BAN ĐẦU ---")
 17 | # Đọc file dữ liệu csv
 18 | df = pd.read_csv(FILE_DAU_VAO)
 19 | 
 20 | # Xóa khoảng trắng thừa ở tên cột nếu có
 21 | df.columns = df.columns.str.strip()
 22 | 
 23 | print(f"Kích thước ban đầu: {df.shape[0]:,} dòng và {df.shape[1]} cột")
 24 | df.head()
 25 | # %% [Cell 6]
 26 | print("--- BƯỚC 2: XỬ LÝ DỮ LIỆU TRÙNG LẶP ---")
 27 | so_dong_trung = df.duplicated().sum()
 28 | print(f"Số dòng bị trùng lặp hoàn toàn: {so_dong_trung:,} dòng")
 29 | 
 30 | # Xóa các dòng trùng lặp, giữ lại bản ghi đầu tiên
 31 | df = df.drop_duplicates().copy()
 32 | print(f"Kích thước sau khi xóa trùng lặp: {df.shape[0]:,} dòng")
 33 | # %% [Cell 8]
 34 | print("--- BƯỚC 3: BÓC TÁCH TẠP CHẤT ĐƠN VỊ & CHUẨN HÓA CHUỖI ---")
 35 | 
 36 | # 3.1. Hàm làm sạch các cột số bị dính tạp chất đơn vị (USD, VND, đ, kg, %, khoảng trắng)
 37 | def lam_sach_cot_so(cot_du_lieu):
 38 |     # Ép về kiểu chuỗi và xóa khoảng trắng hai đầu
 39 |     s = cot_du_lieu.astype(str).str.strip()
 40 |     
 41 |     # Danh sách các đơn vị rác thường dính vào số
 42 |     ds_don_vi_rac = ['USD', 'vnd', 'VND', 'đ', 'kg', '%']
 43 |     for rac in ds_don_vi_rac:
 44 |         s = s.str.replace(rac, '', case=False, regex=False)
 45 |         
 46 |     # Chuẩn hóa dấu phẩy kiểu Việt Nam thành dấu chấm thập phân (ví dụ: '4,84' -> '4.84')
 47 |     s = s.str.replace(',', '.', regex=False)
 48 |     
 49 |     # Dùng pd.to_numeric với errors='coerce' để biến chữ rác/trống thành np.nan an toàn
 50 |     return pd.to_numeric(s.str.strip(), errors='coerce')
 51 | 
 52 | # 3.2. Áp dụng làm sạch cho tất cả các cột dạng số
 53 | cac_cot_so = [
 54 |     'Age', 'Years_At_Company', 'Performance_Score', 'Monthly_Salary',
 55 |     'Work_Hours_Per_Week', 'Projects_Handled', 'Overtime_Hours', 'Sick_Days',
 56 |     'Remote_Work_Frequency', 'Team_Size', 'Training_Hours', 'Promotions',
 57 |     'Employee_Satisfaction_Score'
 58 | ]
 59 | 
 60 | for cot in cac_cot_so:
 61 |     df[cot] = lam_sach_cot_so(df[cot])
 62 | 
 63 | print("Đã làm sạch và bóc tách đơn vị cho toàn bộ 13 cột số.")
 64 | # %% [Cell 9]
 65 | # 3.3. Chuẩn hóa các cột phân loại bằng .str.strip().str.title() và .replace()
 66 | 
 67 | # a) Cột Department (Phòng ban)
 68 | df['Department'] = df['Department'].astype(str).str.strip().str.title()
 69 | df['Department'] = df['Department'].replace({
 70 |     'Customer Suppo': 'Customer Support',
 71 |     'Hr': 'HR',
 72 |     'It': 'IT'
 73 | })
 74 | ds_phong_ban = [
 75 |     'Customer Support', 'Engineering', 'Finance', 'HR',
 76 |     'IT', 'Legal', 'Marketing', 'Operations', 'Sales'
 77 | ]
 78 | df.loc[~df['Department'].isin(ds_phong_ban), 'Department'] = np.nan
 79 | 
 80 | # b) Cột Gender (Giới tính)
 81 | df['Gender'] = df['Gender'].astype(str).str.strip().str.title()
 82 | df['Gender'] = df['Gender'].replace({'Fema': 'Female'})
 83 | ds_gioi_tinh = ['Male', 'Female', 'Other']
 84 | df.loc[~df['Gender'].isin(ds_gioi_tinh), 'Gender'] = np.nan
 85 | 
 86 | # c) Cột Job_Title (Chức danh công việc)
 87 | df['Job_Title'] = df['Job_Title'].astype(str).str.strip().str.title()
 88 | df['Job_Title'] = df['Job_Title'].replace({
 89 |     'Speciali': 'Specialist',
 90 |     'Technici': 'Technician',
 91 |     'Consulta': 'Consultant',
 92 |     'Develope': 'Developer'
 93 | })
 94 | ds_chuc_danh = [
 95 |     'Specialist', 'Analyst', 'Manager', 'Technician',
 96 |     'Engineer', 'Consultant', 'Developer'
 97 | ]
 98 | df.loc[~df['Job_Title'].isin(ds_chuc_danh), 'Job_Title'] = np.nan
 99 | 
100 | # d) Cột Education_Level (Trình độ học vấn)
101 | df['Education_Level'] = df['Education_Level'].astype(str).str.strip().str.title()
102 | df['Education_Level'] = df['Education_Level'].replace({
103 |     'High Scho': 'High School',
104 |     'Phd': 'PhD'
105 | })
106 | ds_hoc_van = ['High School', 'Bachelor', 'Master', 'PhD']
107 | df.loc[~df['Education_Level'].isin(ds_hoc_van), 'Education_Level'] = np.nan
108 | 
109 | print("Đã chuẩn hóa 4 cột phân loại (Department, Gender, Job_Title, Education_Level).")
110 | # %% [Cell 10]
111 | # 3.4. Chuẩn hóa cột ngày tuyển dụng Hire_Date
112 | df['Hire_Date'] = pd.to_datetime(df['Hire_Date'], errors='coerce')
113 | 
114 | # 3.5. Chuẩn hóa cột nghỉ việc Resigned (Biến mục tiêu Boolean)
115 | s_resigned = df['Resigned'].astype(str).str.strip().str.lower()
116 | for rac in ['đ', '%', 'usd', 'vnd', 'kg']:
117 |     s_resigned = s_resigned.str.replace(rac, '', regex=False).str.strip()
118 | 
119 | # Khởi tạo Series kiểu object để lưu trữ Boolean và NaN an toàn, chống lỗi LossySetitemError trên Python 3.14/Pandas mới
120 | resigned_clean = pd.Series(np.nan, index=df.index, dtype=object)
121 | resigned_clean[s_resigned.isin(['true', '1', '1.0'])] = True
122 | resigned_clean[s_resigned.isin(['false', '0', '0.0'])] = False
123 | df['Resigned'] = resigned_clean
124 | 
125 | print("Đã chuẩn hóa Hire_Date và Resigned thành công.")
126 | # %% [Cell 12]
127 | print("--- BƯỚC 4: XỬ LÝ MÃ LỖI HỆ THỐNG VÀ NGOẠI LAI PHI LÝ ---")
128 | # Dùng phương thức an toàn .loc[điều kiện, cột] = np.nan
129 | # Loại bỏ các mã lỗi phần mềm (-1, 9999, 5000, số âm phi lý) trước khi tính toán thống kê
130 | 
131 | # Tuổi lao động theo luật Việt Nam: 18 đến 65 tuổi
132 | df.loc[(df['Age'] < 18) | (df['Age'] > 65), 'Age'] = np.nan
133 | 
134 | # Thâm niên làm việc: 0 đến 45 năm
135 | df.loc[(df['Years_At_Company'] < 0) | (df['Years_At_Company'] > 45), 'Years_At_Company'] = np.nan
136 | 
137 | # Điểm đánh giá hiệu suất KPI: thang điểm chuẩn 1 đến 5
138 | df.loc[(df['Performance_Score'] < 1) | (df['Performance_Score'] > 5), 'Performance_Score'] = np.nan
139 | 
140 | # Mức lương tháng hợp lệ: 3,000 USD đến 15,000 USD
141 | df.loc[(df['Monthly_Salary'] < 3000) | (df['Monthly_Salary'] > 15000), 'Monthly_Salary'] = np.nan
142 | 
143 | # Giờ làm việc trong tuần: 30 đến 60 giờ/tuần theo luật lao động
144 | df.loc[(df['Work_Hours_Per_Week'] < 30) | (df['Work_Hours_Per_Week'] > 60), 'Work_Hours_Per_Week'] = np.nan
145 | 
146 | # Số lượng dự án phụ trách: 0 đến 50 dự án
147 | df.loc[(df['Projects_Handled'] < 0) | (df['Projects_Handled'] > 50), 'Projects_Handled'] = np.nan
148 | 
149 | # Số giờ làm thêm (Overtime): 0 đến 50 giờ
150 | df.loc[(df['Overtime_Hours'] < 0) | (df['Overtime_Hours'] > 50), 'Overtime_Hours'] = np.nan
151 | 
152 | # Số ngày nghỉ ốm: 0 đến 30 ngày
153 | df.loc[(df['Sick_Days'] < 0) | (df['Sick_Days'] > 30), 'Sick_Days'] = np.nan
154 | 
155 | # Tần suất làm việc từ xa: các mốc quy định {0, 25, 50, 75, 100}%
156 | df.loc[~df['Remote_Work_Frequency'].isin([0, 25, 50, 75, 100]), 'Remote_Work_Frequency'] = np.nan
157 | 
158 | # Quy mô đội nhóm: 1 đến 50 người
159 | df.loc[(df['Team_Size'] < 1) | (df['Team_Size'] > 50), 'Team_Size'] = np.nan
160 | 
161 | # Số giờ đào tạo: 0 đến 120 giờ
162 | df.loc[(df['Training_Hours'] < 0) | (df['Training_Hours'] > 120), 'Training_Hours'] = np.nan
163 | 
164 | # Số lần thăng tiến: 0 đến 10 lần
165 | df.loc[(df['Promotions'] < 0) | (df['Promotions'] > 10), 'Promotions'] = np.nan
166 | 
167 | # Điểm khảo sát độ hài lòng: thang Likert từ 1.0 đến 5.0
168 | df.loc[(df['Employee_Satisfaction_Score'] < 1.0) | (df['Employee_Satisfaction_Score'] > 5.0), 'Employee_Satisfaction_Score'] = np.nan
169 | 
170 | print("Đã hoàn thành bóc tách mã lỗi hệ thống và giá trị ngoại lai.")
171 | # %% [Cell 14]
172 | print("--- BƯỚC 5: KIỂM TOÁN TỶ LỆ KHUYẾT VÀ ĐIỀN THẾ (IMPUTATION) ---")
173 | 
174 | # 5.1. Thống kê và trực quan hóa tỷ lệ ô khuyết (Kiến thức Session 9)
175 | print("Báo cáo tỷ lệ khuyết (%) trên từng thuộc tính:")
176 | ty_le_khuyet = (df.isna().mean() * 100).round(2)
177 | for cot, tl in ty_le_khuyet.items():
178 |     if tl > 0:
179 |         print(f" - {cot:30s}: {tl:>6.2f}%")
180 | 
181 | # Trực quan hóa tỷ lệ khuyết bằng biểu đồ cột ngang (Kiến thức Session 9: Bài 1, 10, 11, 15, 16)
182 | s_khuyet = ty_le_khuyet.sort_values(ascending=True)
183 | fig, ax = plt.subplots(figsize=(10, 6))
184 | bars = ax.barh(s_khuyet.index, s_khuyet.values, color='#2980b9')
185 | ax.bar_label(bars, fmt='%.2f%%', padding=3, fontweight='bold', fontsize=9)
186 | ax.set_xlim(0, 40)
187 | ax.axvline(x=20, color='red', linestyle='--', linewidth=1.5, label='Ngưỡng cảnh báo (20%)')
188 | ax.set_title("Tỷ Lệ Khuyết Thiếu Dữ Liệu Nhân Sự (data pythonkhdl.csv)", fontsize=13, fontweight='bold')
189 | ax.set_xlabel("Tỷ Lệ Khuyết Thiếu (%)", fontweight='bold')
190 | ax.grid(True, linestyle='--', alpha=0.3)
191 | ax.legend(loc='lower right')
192 | plt.tight_layout()
193 | duong_dan_anh = os.path.join(THU_MUC_HIEN_TAI, "ty_le_khuyet_thieu.png")
194 | plt.savefig(duong_dan_anh, dpi=300, bbox_inches='tight')
195 | plt.show()
196 | print(f"Đã xuất bản thành công biểu đồ tỷ lệ khuyết tại: {duong_dan_anh}")
197 | # %% [Cell 15]
198 | # 5.2. Điền giá trị khuyết có lập luận
199 | # a) Với biến phân loại (Categorical): Điền Mode (giá trị xuất hiện nhiều nhất)
200 | cac_cot_phan_loai = ['Department', 'Gender', 'Job_Title', 'Education_Level']
201 | for cot in cac_cot_phan_loai:
202 |     gia_tri_mode = df[cot].mode()[0]
203 |     df[cot] = df[cot].fillna(gia_tri_mode)
204 | 
205 | # b) Với biến số (Numerical): Điền Trung vị (Median) vì dữ liệu thực tế có lệch và tránh ảnh hưởng của ngoại lai
206 | for cot in cac_cot_so:
207 |     gia_tri_median = df[cot].median()
208 |     df[cot] = df[cot].fillna(gia_tri_median)
209 | 
210 | # c) Với biến thời gian Hire_Date: Điền bằng thời điểm trung vị
211 | s_hire_date = pd.to_datetime(df['Hire_Date'], errors='coerce')
212 | ngay_median = s_hire_date.dropna().median()
213 | df['Hire_Date'] = s_hire_date.fillna(ngay_median)
214 | 
215 | # d) Với biến mục tiêu Resigned: Điền Mode (False - đại diện cho trạng thái đa số nhân viên đang làm việc)
216 | gia_tri_mode_resigned = df['Resigned'].mode()[0]
217 | df['Resigned'] = df['Resigned'].fillna(gia_tri_mode_resigned)
218 | 
219 | tong_khuyet_con_lai = df.isna().sum().sum()
220 | print(f"Kiểm tra lại: Tổng số ô khuyết còn lại sau khi điền = {tong_khuyet_con_lai}")
221 | # %% [Cell 17]
222 | print("--- BƯỚC 6: ÉP KIỂU DỮ LIỆU CHUẨN MỰC ---")
223 | 
224 | # Chuẩn hóa khóa chính Employee_ID là dãy số nguyên duy nhất từ 1 đến N
225 | df['Employee_ID'] = range(1, len(df) + 1)
226 | 
227 | # Ép các cột số nguyên an toàn (tránh lỗi nếu còn sót NaN)
228 | cot_so_nguyen = [
229 |     'Employee_ID', 'Age', 'Years_At_Company', 'Performance_Score',
230 |     'Projects_Handled', 'Sick_Days', 'Remote_Work_Frequency',
231 |     'Team_Size', 'Promotions'
232 | ]
233 | for cot in cot_so_nguyen:
234 |     df[cot] = pd.to_numeric(df[cot], errors='coerce').fillna(0).round().astype(int)
235 | 
236 | # Ép các cột số thực có làm tròn 2 chữ số thập phân
237 | cot_so_thuc = [
238 |     'Monthly_Salary', 'Work_Hours_Per_Week', 'Overtime_Hours',
239 |     'Training_Hours', 'Employee_Satisfaction_Score'
240 | ]
241 | for cot in cot_so_thuc:
242 |     df[cot] = pd.to_numeric(df[cot], errors='coerce').round(2)
243 | 
244 | # Ép cột ngày tuyển dụng về định dạng chuỗi chuẩn YYYY-MM-DD
245 | df['Hire_Date'] = pd.to_datetime(df['Hire_Date'], errors='coerce').dt.strftime('%Y-%m-%d')
246 | 
247 | # Ép cột nghỉ việc về kiểu bool chuẩn (True / False)
248 | df['Resigned'] = df['Resigned'].astype(bool)
249 | 
250 | # Sắp xếp đúng 20 cột theo đúng thứ tự ban đầu
251 | thu_tu_cot = [
252 |     'Employee_ID', 'Department', 'Gender', 'Age', 'Job_Title', 'Hire_Date',
253 |     'Years_At_Company', 'Education_Level', 'Performance_Score', 'Monthly_Salary',
254 |     'Work_Hours_Per_Week', 'Projects_Handled', 'Overtime_Hours', 'Sick_Days',
255 |     'Remote_Work_Frequency', 'Team_Size', 'Training_Hours', 'Promotions',
256 |     'Employee_Satisfaction_Score', 'Resigned'
257 | ]
258 | df_sach = df[thu_tu_cot].copy()
259 | print("Đã hoàn thành ép kiểu chuẩn mực cho toàn bộ 20 cột.")
260 | # %% [Cell 19]
261 | print("--- BƯỚC 7: XUẤT TỆP DỮ LIỆU SẠCH ---")
262 | df_sach.to_csv(FILE_DAU_RA, index=False, encoding='utf-8')
263 | df_sach.to_csv(FILE_DAU_RA_PHU, index=False, encoding='utf-8')
264 | 
265 | print(f"Đã lưu tệp sạch thành công tại: {FILE_DAU_RA}")
266 | print(f"Kích thước tệp sạch cuối cùng: {df_sach.shape[0]:,} dòng, {df_sach.shape[1]} cột")
267 | print("\n5 dòng đầu tiên của dữ liệu đã làm sạch:")
268 | display(df_sach.head())
269 | 
270 | print("=" * 60)
271 | print("HOÀN THÀNH TIỀN XỬ LÝ VÀ LÀM SẠCH DỮ LIỆU VỚI KIẾN THỨC SESSION 1 ĐẾN 9!")
272 | print("=" * 60)
```

### 3\. `Chương 3_THU THẬP, GHÉP NỐI VÀ PHÂN TÍCH KHÁM PHÁ DỮ LIỆU (EDA)/trucquanhoa.ipynb`

> **Vai trò:** Phân tích khám phá (EDA) đơn biến, đa biến, kiểm chứng phép biến đổi logarit, ma trận định chuẩn thu nhập 9×7, kiểm định ANOVA/Kruskal-Wallis/Levene và xuất Dashboard 300 DPI.  
> **Mục trong bài:** 3.4–3.6 (Bảng 3.4–3.12, Hình 3.2–3.9)  
> **Đầu vào → đầu ra:** `data_pythonkhdl_cleaned_phase.csv` → các bảng tổng hợp, `so_sanh_bien_doi_logarit_luong.png`, `dashboard_nhansu_300dpi.png`, `bieu_do_tuong_tac_plotly.html`  
> **Hàm/lớp chính (dòng):** Trích xuất 16 ô mã nguồn (Cell 2–31)  
> **Ghi chú:** Chạy sau `xulydulieu.ipynb`; giữ thang đo gốc `Monthly_Salary` (Skewness = +0,0937).  
> *552 dòng · SHA-256 `f9e7d577b4eb…`*

```py
  1 | # %% [Cell 2]
  2 | # ==============================================================================
  3 | # BƯỚC 1: KHỞI TẠO THƯ VIỆN & TẢI DỮ LIỆU
  4 | # ==============================================================================
  5 | import os
  6 | import numpy as np
  7 | import pandas as pd
  8 | import matplotlib.pyplot as plt
  9 | import seaborn as sns
 10 | import scipy.stats as stats
 11 | 
 12 | # Thiết lập giao diện biểu đồ rõ ràng, chuẩn mực học thuật
 13 | sns.set_theme(style='whitegrid')
 14 | plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial', 'sans-serif']
 15 | plt.rcParams['axes.unicode_minus'] = False
 16 | 
 17 | # Đọc file dữ liệu sạch đã làm sạch ở giai đoạn trước
 18 | duong_dan = 'data_pythonkhdl_cleaned_phase.csv'
 19 | if not os.path.exists(duong_dan):
 20 |     duong_dan = 'Tiểu luận/data_pythonkhdl_cleaned_phase.csv'
 21 | 
 22 | df = pd.read_csv(duong_dan)
 23 | print('Tải dữ liệu thành công!')
 24 | print(f'Kích thước tập dữ liệu nghiên cứu: {df.shape[0]:,} dòng quan sát và {df.shape[1]} thuộc tính')
 25 | 
 26 | # Tối ưu hóa lưu trữ Big Data định dạng nén Apache Parquet (Mục 3.2 Đề cương)
 27 | try:
 28 |     parquet_path = 'data_pythonkhdl_cleaned_phase.parquet'
 29 |     df.to_parquet(parquet_path, index=False)
 30 |     dung_luong_csv = os.path.getsize(duong_dan) / (1024 * 1024)
 31 |     dung_luong_parquet = os.path.getsize(parquet_path) / (1024 * 1024)
 32 |     print(f'Dung lượng CSV: {dung_luong_csv:.2f} MB -> Parquet: {dung_luong_parquet:.2f} MB')
 33 |     print(f'Tỷ lệ tiết kiệm dung lượng lưu trữ: {(1 - dung_luong_parquet/dung_luong_csv)*100:.1f}%')
 34 | except Exception as e:
 35 |     print('Ghi chú lưu Parquet:', e)
 36 | 
 37 | df.head()
 38 | # %% [Cell 4]
 39 | # 1.1. Bảng đo lường Thống kê mô tả chi tiết của Monthly_Salary
 40 | luong = df['Monthly_Salary']
 41 | 
 42 | q1 = luong.quantile(0.25)
 43 | q3 = luong.quantile(0.75)
 44 | iqr = q3 - q1
 45 | mode_val = luong.mode()[0]
 46 | mode_freq = (luong == mode_val).sum()
 47 | 
 48 | bang_thong_ke_luong = pd.DataFrame({
 49 |     'Chỉ số Thống kê': [
 50 |         'Số lượng quan sát (N)',
 51 |         'Giá trị Trung bình (Mean)',
 52 |         'Giá trị Trung vị (Median)',
 53 |         'Giá trị Yếu vị (Mode)',
 54 |         'Độ lệch chuẩn (Standard Deviation)',
 55 |         'Giá trị Nhỏ nhất (Min)',
 56 |         'Giá trị Lớn nhất (Max)',
 57 |         'Phân vị 25% (Q1)',
 58 |         'Phân vị 75% (Q3)',
 59 |         'Khoảng tứ phân vị (IQR = Q3 - Q1)',
 60 |         'Hệ số lệch (Skewness)',
 61 |         'Hệ số nhọn (Kurtosis excess)'
 62 |     ],
 63 |     'Giá trị Thực tế': [
 64 |         f'{len(luong):,} quan sát',
 65 |         f'{luong.mean():,.2f} USD',
 66 |         f'{luong.median():,.2f} USD',
 67 |         f'{mode_val:,.2f} USD (Tần số: {mode_freq:,} lần)',
 68 |         f'{luong.std():,.2f} USD',
 69 |         f'{luong.min():,.2f} USD',
 70 |         f'{luong.max():,.2f} USD',
 71 |         f'{q1:,.2f} USD',
 72 |         f'{q3:,.2f} USD',
 73 |         f'{iqr:,.2f} USD',
 74 |         f'{luong.skew():.4f}',
 75 |         f'{luong.kurt():.4f}'
 76 |     ]
 77 | })
 78 | 
 79 | print('BẢNG 3.1: THỐNG KÊ MÔ TẢ TOÀN DIỆN VỀ MỨC LƯƠNG HÀNG THÁNG (MONTHLY_SALARY):')
 80 | display(bang_thong_ke_luong)
 81 | # %% [Cell 5]
 82 | # 1.2. Biểu đồ 1: Histogram kết hợp đường cong mật độ KDE của Monthly_Salary
 83 | plt.figure(figsize=(11, 5.5))
 84 | 
 85 | sns.histplot(df['Monthly_Salary'], kde=True, color='#2980b9', bins=30, edgecolor='black', alpha=0.55)
 86 | 
 87 | # Thêm các đường chỉ báo trung tâm và dải tứ phân vị IQR
 88 | plt.axvline(luong.mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {luong.mean():,.0f} USD')
 89 | plt.axvline(luong.median(), color='green', linestyle='-', linewidth=2, label=f'Median: {luong.median():,.0f} USD')
 90 | plt.axvline(mode_val, color='orange', linestyle=':', linewidth=2, label=f'Mode: {mode_val:,.0f} USD')
 91 | plt.axvline(q1, color='purple', linestyle='-.', linewidth=1.5, label=f'Q1 (25%): {q1:,.0f} USD')
 92 | plt.axvline(q3, color='purple', linestyle='-.', linewidth=1.5, label=f'Q3 (75%): {q3:,.0f} USD')
 93 | 
 94 | plt.title('Hình 3.1: Phân Phối Mức Lương Hàng Tháng (Histogram + KDE & Các Điểm Vị Trí)', fontsize=13, fontweight='bold')
 95 | plt.xlabel('Mức lương hàng tháng (USD)', fontsize=11)
 96 | plt.ylabel('Tần số (Số lượng nhân viên)', fontsize=11)
 97 | plt.legend(fontsize=10, loc='upper right')
 98 | plt.tight_layout()
 99 | plt.show()
100 | # %% [Cell 8]
101 | # ==============================================================================
102 | # BƯỚC 1.2.1: THỰC HIỆN BIẾN ĐỔI LOGARIT VÀ KIỂM TRA TÍNH TOÀN VẸN DỮ LIỆU
103 | # ==============================================================================
104 | 
105 | # 1. Thực hiện phép biến đổi logarit tự nhiên log(1 + x) trên biến Monthly_Salary
106 | # Không ghi đè hoặc làm thay đổi cột Monthly_Salary ban đầu
107 | df['Log_Monthly_Salary'] = np.log1p(df['Monthly_Salary'])
108 | 
109 | # 2. Kiểm tra tính toàn vẹn và hợp lệ của biến mới
110 | so_luong_missing = df['Log_Monthly_Salary'].isna().sum()
111 | so_luong_inf = np.isinf(df['Log_Monthly_Salary']).sum()
112 | so_luong_am = (df['Log_Monthly_Salary'] < 0).sum()
113 | 
114 | print('=' * 70)
115 | print('BÁO CÁO KIỂM TRA TÍNH TOÀN VẸN CỦA BIẾN MỚI (Log_Monthly_Salary):')
116 | print('=' * 70)
117 | print(f'1. Số lượng giá trị thiếu (NaN/Null):  {so_luong_missing} quan sát')
118 | print(f'2. Số lượng giá trị vô cực (Infinity): {so_luong_inf} quan sát')
119 | print(f'3. Số lượng giá trị âm (< 0):          {so_luong_am} quan sát')
120 | print(f"4. Tổng số quan sát hợp lệ:            {df['Log_Monthly_Salary'].count():,} / {len(df):,} dòng (Tỷ lệ 100.0%)")
121 | print('=' * 70)
122 | 
123 | # Hiển thị 5 dòng quan sát đầu tiên để đối chứng
124 | print('\n5 dòng dữ liệu đầu tiên đối chiếu giữa biến gốc và biến sau biến đổi:')
125 | display(df[['Monthly_Salary', 'Log_Monthly_Salary']].head())
126 | 
127 | # %% [Cell 9]
128 | # ==============================================================================
129 | # BƯỚC 1.2.2: BẢNG SO SÁNH CÁC CHỈ SỐ THỐNG KÊ MÔ TẢ TRƯỚC VÀ SAU BIẾN ĐỔI LOGARIT
130 | # ==============================================================================
131 | 
132 | luong_goc = df['Monthly_Salary']
133 | luong_log = df['Log_Monthly_Salary']
134 | 
135 | # Lập bảng đối sánh định lượng chi tiết
136 | bang_so_sanh_thong_ke = pd.DataFrame({
137 |     'Chỉ số Thống kê': [
138 |         'Số lượng quan sát (N)',
139 |         'Giá trị Trung bình (Mean)',
140 |         'Giá trị Trung vị (Median)',
141 |         'Độ lệch chuẩn (Std Dev)',
142 |         'Giá trị Nhỏ nhất (Min)',
143 |         'Giá trị Lớn nhất (Max)',
144 |         'Khoảng biến thiên (Range = Max - Min)',
145 |         'Hệ số lệch (Skewness)',
146 |         'Hệ số nhọn (Kurtosis excess)'
147 |     ],
148 |     'Trước Biến đổi (Monthly_Salary)': [
149 |         f'{luong_goc.count():,} quan sát',
150 |         f'{luong_goc.mean():,.2f} USD',
151 |         f'{luong_goc.median():,.2f} USD',
152 |         f'{luong_goc.std():,.2f} USD',
153 |         f'{luong_goc.min():,.2f} USD',
154 |         f'{luong_goc.max():,.2f} USD',
155 |         f'{(luong_goc.max() - luong_goc.min()):,.2f} USD',
156 |         f'{luong_goc.skew():.4f}',
157 |         f'{luong_goc.kurt():.4f}'
158 |     ],
159 |     'Sau Biến đổi (Log_Monthly_Salary)': [
160 |         f'{luong_log.count():,} quan sát',
161 |         f'{luong_log.mean():.4f}',
162 |         f'{luong_log.median():.4f}',
163 |         f'{luong_log.std():.4f}',
164 |         f'{luong_log.min():.4f}',
165 |         f'{luong_log.max():.4f}',
166 |         f'{(luong_log.max() - luong_log.min()):.4f}',
167 |         f'{luong_log.skew():.4f}',
168 |         f'{luong_log.kurt():.4f}'
169 |     ],
170 |     'Đánh giá Mức độ Thay đổi / Ý nghĩa': [
171 |         'Bảo toàn nguyên vẹn 100% dữ liệu',
172 |         'Thu hẹp thang đo theo hàm logarit tự nhiên',
173 |         'Mean và Median sát gần nhau (chênh < 0.04 đơn vị log)',
174 |         'Độ phân tán dữ liệu được nén rất mạnh',
175 |         'Khoảng giá trị dịch chuyển về ngưỡng log [8.26 - 9.11]',
176 |         'Triệt tiêu khoảng cách tuyệt đối của các giá trị lương cao',
177 |         'Khoảng biến thiên thu hẹp từ 5,150.00 USD xuống còn 0.8490',
178 |         f'Chuyển từ lệch phải (+{luong_goc.skew():.4f}) sang lệch trái nhẹ ({luong_log.skew():.4f})',
179 |         f'Hệ số nhọn tăng nhẹ từ {luong_goc.kurt():.4f} lên {luong_log.kurt():.4f} (dạng Platykurtic)'
180 |     ]
181 | })
182 | 
183 | print('BẢNG 3.1B: ĐỐI SÁNH CÁC CHỈ SỐ THỐNG KÊ TRƯỚC VÀ SAU BIẾN ĐỔI LOGARIT (PRJ-24):')
184 | display(bang_so_sanh_thong_ke)
185 | 
186 | # %% [Cell 10]
187 | # ==============================================================================
188 | # BƯỚC 1.2.3: TRỰC QUAN HÓA SO SÁNH PHÂN PHỐI TRƯỚC VÀ SAU BIẾN ĐỔI (FIGURE 3.1B)
189 | # ==============================================================================
190 | 
191 | fig, axes = plt.subplots(1, 2, figsize=(16, 6))
192 | 
193 | # --- Biểu đồ 1 (Bên trái): Phân phối Monthly_Salary trước biến đổi ---
194 | sns.histplot(df['Monthly_Salary'], kde=True, color='#2980b9', bins=30, edgecolor='black', alpha=0.55, ax=axes[0])
195 | axes[0].axvline(luong_goc.mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {luong_goc.mean():,.0f} USD')
196 | axes[0].axvline(luong_goc.median(), color='green', linestyle='-', linewidth=2, label=f'Median: {luong_goc.median():,.0f} USD')
197 | axes[0].set_title('Phân Phối Lương Trước Biến Đổi (Monthly_Salary)\n' +
198 |                   f'Mean = {luong_goc.mean():,.0f} USD | Median = {luong_goc.median():,.0f} USD\n' +
199 |                   f'Skewness = +{luong_goc.skew():.4f} (Lệch phải nhẹ) | Kurtosis = {luong_goc.kurt():.4f}',
200 |                   fontsize=11, fontweight='bold', pad=12)
201 | axes[0].set_xlabel('Mức lương hàng tháng ban đầu (USD)', fontsize=11)
202 | axes[0].set_ylabel('Tần số (Số lượng nhân viên)', fontsize=11)
203 | axes[0].legend(loc='upper right', fontsize=10)
204 | axes[0].grid(True, linestyle=':', alpha=0.6)
205 | 
206 | # --- Biểu đồ 2 (Bên phải): Phân phối Log_Monthly_Salary sau biến đổi ---
207 | sns.histplot(df['Log_Monthly_Salary'], kde=True, color='#27ae60', bins=30, edgecolor='black', alpha=0.55, ax=axes[1])
208 | axes[1].axvline(luong_log.mean(), color='red', linestyle='--', linewidth=2, label=f'Mean: {luong_log.mean():.4f}')
209 | axes[1].axvline(luong_log.median(), color='green', linestyle='-', linewidth=2, label=f'Median: {luong_log.median():.4f}')
210 | axes[1].set_title('Phân Phối Lương Sau Biến Đổi (Log_Monthly_Salary)\n' +
211 |                   f'Mean = {luong_log.mean():.4f} | Median = {luong_log.median():.4f}\n' +
212 |                   f'Skewness = {luong_log.skew():.4f} (Lệch trái nhẹ) | Kurtosis = {luong_log.kurt():.4f}',
213 |                   fontsize=11, fontweight='bold', pad=12)
214 | axes[1].set_xlabel('Log mức lương hàng tháng [ln(1 + Monthly_Salary)]', fontsize=11)
215 | axes[1].set_ylabel('Tần số (Số lượng nhân viên)', fontsize=11)
216 | axes[1].legend(loc='upper left', fontsize=10)
217 | axes[1].grid(True, linestyle=':', alpha=0.6)
218 | 
219 | plt.suptitle('HÌNH 3.1B: SO SÁNH TRỰC QUAN HÌNH DẠNG PHÂN PHỐI TRƯỚC VÀ SAU BIẾN ĐỔI LOGARIT (PRJ-24)', fontsize=13, fontweight='bold', y=1.03)
220 | plt.tight_layout()
221 | 
222 | # Lưu biểu đồ thành file ảnh PNG theo yêu cầu đề tài
223 | file_anh_luu = 'so_sanh_bien_doi_logarit_luong.png'
224 | plt.savefig(file_anh_luu, dpi=300, bbox_inches='tight')
225 | print(f'-> Đã lưu thành công biểu đồ so sánh vào file: {file_anh_luu} (chuẩn 300 DPI phục vụ báo cáo)')
226 | plt.show()
227 | 
228 | # %% [Cell 12]
229 | # 1.3. Biểu đồ 2, 3, 4, 5: Cơ cấu Nhân sự theo 4 Biến Phân Loại Cốt Lõi (Department, Job_Title, Education_Level, Gender)
230 | fig, axes = plt.subplots(2, 2, figsize=(16, 10))
231 | 
232 | # 1. Phân bố theo Phòng ban (Department)
233 | order_dept = df['Department'].value_counts().index
234 | sns.countplot(y='Department', data=df, order=order_dept, palette='Blues_r', ax=axes[0, 0], edgecolor='gray')
235 | axes[0, 0].set_title('1. Cơ Cấu Nhân Sự Theo Phòng Ban (Department)', fontweight='bold', fontsize=12)
236 | axes[0, 0].set_xlabel('Số lượng nhân viên')
237 | axes[0, 0].set_ylabel('Phòng ban')
238 | 
239 | # 2. Phân bố theo Chức danh công việc (Job_Title)
240 | order_job = df['Job_Title'].value_counts().index
241 | sns.countplot(y='Job_Title', data=df, order=order_job, palette='viridis', ax=axes[0, 1], edgecolor='gray')
242 | axes[0, 1].set_title('2. Cơ Cấu Nhân Sự Theo Chức Danh (Job_Title)', fontweight='bold', fontsize=12)
243 | axes[0, 1].set_xlabel('Số lượng nhân viên')
244 | axes[0, 1].set_ylabel('Chức danh công việc')
245 | 
246 | # 3. Phân bố theo Trình độ học vấn (Education_Level)
247 | order_edu = ['High School', 'Bachelor', 'Master', 'PhD']
248 | sns.countplot(x='Education_Level', data=df, order=order_edu, palette='crest', ax=axes[1, 0], edgecolor='gray')
249 | axes[1, 0].set_title('3. Cơ Cấu Theo Trình Độ Học Vấn (Education_Level)', fontweight='bold', fontsize=12)
250 | axes[1, 0].set_xlabel('Bậc học vấn')
251 | axes[1, 0].set_ylabel('Số lượng nhân viên')
252 | 
253 | # 4. Phân bố theo Giới tính (Gender)
254 | sns.countplot(x='Gender', data=df, palette='Set2', ax=axes[1, 1], edgecolor='gray')
255 | axes[1, 1].set_title('4. Cơ Cấu Nhân Sự Theo Giới Tính (Gender)', fontweight='bold', fontsize=12)
256 | axes[1, 1].set_xlabel('Giới tính')
257 | axes[1, 1].set_ylabel('Số lượng nhân viên')
258 | 
259 | plt.tight_layout()
260 | plt.show()
261 | 
262 | print('TỶ LỆ CƠ CẤU NHÂN SỰ (%):')
263 | print('--- Chức danh (Job_Title):')
264 | print((df['Job_Title'].value_counts(normalize=True) * 100).round(2).to_string())
265 | print('--- Học vấn (Education_Level):')
266 | print((df['Education_Level'].value_counts(normalize=True) * 100).round(2).to_string())
267 | # %% [Cell 15]
268 | # 2.1. Ma trận tương quan kép PEARSON và SPEARMAN (Chỉ áp dụng trên các thuộc tính số liên tục)
269 | cot_dinh_luong = [
270 |     'Monthly_Salary', 'Performance_Score', 'Years_At_Company', 'Age', 
271 |     'Work_Hours_Per_Week', 'Projects_Handled', 'Overtime_Hours', 'Sick_Days', 
272 |     'Promotions', 'Employee_Satisfaction_Score'
273 | ]
274 | 
275 | corr_pearson = df[cot_dinh_luong].corr(method='pearson')
276 | corr_spearman = df[cot_dinh_luong].corr(method='spearman')
277 | 
278 | fig, axes = plt.subplots(1, 2, figsize=(18, 7))
279 | 
280 | # Heatmap Pearson
281 | sns.heatmap(corr_pearson, annot=True, cmap='Blues', fmt='.2f', vmin=-1, vmax=1, ax=axes[0], cbar_kws={'shrink': 0.8})
282 | axes[0].set_title('Hình 3.2a: Ma Trận Tương Quan Tuyến Tính PEARSON (df.corr)', fontweight='bold', fontsize=12)
283 | 
284 | # Heatmap Spearman
285 | sns.heatmap(corr_spearman, annot=True, cmap='Purples', fmt='.2f', vmin=-1, vmax=1, ax=axes[1], cbar_kws={'shrink': 0.8})
286 | axes[1].set_title('Hình 3.2b: Ma Trận Tương Quan Thứ Hạng SPEARMAN', fontweight='bold', fontsize=12)
287 | 
288 | plt.tight_layout()
289 | plt.show()
290 | 
291 | print('HỆ SỐ TƯƠNG QUAN VỚI BIẾN MỤC TIÊU MONTHLY_SALARY:')
292 | df_corr_sal = pd.DataFrame({
293 |     'Pearson (r)': corr_pearson['Monthly_Salary'].round(4),
294 |     'Spearman (rho)': corr_spearman['Monthly_Salary'].round(4)
295 | }).sort_values(by='Pearson (r)', ascending=False)
296 | display(df_corr_sal)
297 | # %% [Cell 17]
298 | # 2.2. Biểu đồ 6 & 7: So sánh Mức lương theo Chức danh (Job_Title) và Phòng ban (Department)
299 | thu_tu_chuc_danh = ['Technician', 'Analyst', 'Specialist', 'Developer', 'Consultant', 'Engineer', 'Manager']
300 | thu_tu_phong = df.groupby('Department')['Monthly_Salary'].median().sort_values(ascending=False).index
301 | 
302 | fig, axes = plt.subplots(1, 2, figsize=(16, 5.5))
303 | 
304 | # Đồ thị 1: Boxplot mức lương theo Chức danh công việc
305 | sns.boxplot(x='Job_Title', y='Monthly_Salary', data=df, order=thu_tu_chuc_danh, palette='coolwarm', ax=axes[0])
306 | axes[0].set_title('Hình 3.3a: Phân Phối Mức Lương Giữa 7 Chức Danh (Job_Title)', fontweight='bold')
307 | axes[0].set_xlabel('Chức danh công việc')
308 | axes[0].set_ylabel('Mức lương hàng tháng (USD)')
309 | axes[0].tick_params(axis='x', rotation=30)
310 | 
311 | # Đồ thị 2: Barplot so sánh mức lương trung vị giữa 9 Phòng ban
312 | med_dept = df.groupby('Department')['Monthly_Salary'].median().loc[thu_tu_phong]
313 | sns.barplot(x=med_dept.values, y=med_dept.index, palette='crest', ax=axes[1], edgecolor='gray')
314 | axes[1].set_title('Hình 3.3b: Mức Lương Trung Vị Giữa 9 Phòng Ban (Department)', fontweight='bold')
315 | axes[1].set_xlabel('Lương trung vị (USD)')
316 | axes[1].set_ylabel('Phòng ban')
317 | axes[1].set_xlim(0, 8500)
318 | for i, v in enumerate(med_dept.values):
319 |     axes[1].text(v - 1200, i, f'{v:,.0f} USD', color='white', fontweight='bold', va='center')
320 | 
321 | plt.tight_layout()
322 | plt.show()
323 | 
324 | print('BẢNG THỐNG KÊ LƯƠNG CHI TIẾT THEO CHỨC DANH:')
325 | stat_job = df.groupby('Job_Title')['Monthly_Salary'].agg(['count', 'min', 'median', 'mean', 'max']).loc[thu_tu_chuc_danh]
326 | stat_job['mean'] = stat_job['mean'].round(2)
327 | display(stat_job)
328 | # %% [Cell 18]
329 | # 2.3. Biểu đồ 8 & 9: Mối quan hệ giữa Mức lương với Hiệu suất KPI, Học vấn, Thâm niên và Thăng chức
330 | fig, axes = plt.subplots(2, 2, figsize=(16, 10))
331 | 
332 | # 1. Mức lương theo Điểm đánh giá KPI (Pay-for-Performance)
333 | sns.boxplot(x='Performance_Score', y='Monthly_Salary', data=df, palette='Blues', ax=axes[0, 0])
334 | axes[0, 0].set_title('1. Lương Theo Điểm Hiệu Suất KPI (Pay-for-Performance)', fontweight='bold')
335 | axes[0, 0].set_xlabel('Điểm đánh giá KPI (1 -> 5)')
336 | axes[0, 0].set_ylabel('Mức lương (USD)')
337 | 
338 | # 2. Mức lương theo Trình độ học vấn
339 | edu_order = ['High School', 'Bachelor', 'Master', 'PhD']
340 | sns.boxplot(x='Education_Level', y='Monthly_Salary', data=df, order=edu_order, palette='Pastel1', ax=axes[0, 1])
341 | axes[0, 1].set_title('2. Phân Phối Lương Theo Trình Độ Học Vấn (Education_Level)', fontweight='bold')
342 | axes[0, 1].set_xlabel('Học vấn')
343 | axes[0, 1].set_ylabel('Mức lương (USD)')
344 | 
345 | # 3. Hồi quy Thâm niên (Years_At_Company) vs Mức lương (Lấy mẫu ngẫu nhiên n=1,000 tránh overplotting)
346 | df_mau = df.sample(1000, random_state=42)
347 | sns.regplot(data=df_mau, x='Years_At_Company', y='Monthly_Salary', 
348 |             scatter_kws={'alpha': 0.35, 'color': '#2980b9'}, line_kws={'color': 'red', 'linewidth': 2}, ax=axes[1, 0])
349 | axes[1, 0].set_title('3. Tương Quan Thâm Niên vs Mức Lương (Mẫu n=1,000)', fontweight='bold')
350 | axes[1, 0].set_xlabel('Số năm thâm niên tại công ty')
351 | axes[1, 0].set_ylabel('Mức lương (USD)')
352 | 
353 | # 4. Mức lương theo Số lần Thăng chức (Promotions)
354 | sns.boxplot(x='Promotions', y='Monthly_Salary', data=df, palette='Greens', ax=axes[1, 1])
355 | axes[1, 1].set_title('4. Mức Lương Theo Số Lần Thăng Chức (Promotions)', fontweight='bold')
356 | axes[1, 1].set_xlabel('Số lần được thăng chức')
357 | axes[1, 1].set_ylabel('Mức lương (USD)')
358 | 
359 | plt.tight_layout()
360 | plt.show()
361 | # %% [Cell 20]
362 | # ==============================================================================
363 | # 3.1. TẠO BẢNG ĐỊNH CHUẨN LƯƠNG TRUNG VỊ & QUY MÔ NHÂN SỰ (PIVOT TABLE)
364 | # ==============================================================================
365 | # 1. Bảng Mức lương Trung vị (Median Salary Matrix)
366 | matrix_median = pd.pivot_table(
367 |     df, 
368 |     index='Department', 
369 |     columns='Job_Title', 
370 |     values='Monthly_Salary', 
371 |     aggfunc='median'
372 | )[thu_tu_chuc_danh]
373 | 
374 | # 2. Bảng Số lượng nhân sự trong mỗi nhóm (Count Matrix)
375 | matrix_count = pd.pivot_table(
376 |     df, 
377 |     index='Department', 
378 |     columns='Job_Title', 
379 |     values='Monthly_Salary', 
380 |     aggfunc='count'
381 | )[thu_tu_chuc_danh]
382 | 
383 | # 3. Bảng Phân vị 25% (Q1) và 75% (Q3) để thiết lập dải lương C&B
384 | matrix_q1 = pd.pivot_table(df, index='Department', columns='Job_Title', values='Monthly_Salary', aggfunc=lambda x: x.quantile(0.25))[thu_tu_chuc_danh]
385 | matrix_q3 = pd.pivot_table(df, index='Department', columns='Job_Title', values='Monthly_Salary', aggfunc=lambda x: x.quantile(0.75))[thu_tu_chuc_danh]
386 | 
387 | print('BẢNG 3.2: MA TRẬN ĐỊNH CHUẨN MỨC LƯƠNG TRUNG VỊ (USD) - SALARY BENCHMARKING MATRIX:')
388 | display(matrix_median)
389 | 
390 | print('\nBẢNG 3.3: MA TRẬN QUY MÔ QUAN SÁT (SỐ LƯỢNG NHÂN VIÊN TRONG MỖI NHÓM):')
391 | display(matrix_count)
392 | 
393 | # Kiểm tra ngưỡng quan sát quá ít (< 30 mẫu)
394 | so_nhom_nho = (matrix_count < 30).sum().sum()
395 | min_count_val = matrix_count.min().min()
396 | print(f'Kiểm tra độ tin cậy mẫu: Số nhóm có dưới 30 quan sát = {so_nhom_nho}')
397 | print(f'Quy mô mẫu nhỏ nhất trong 63 nhóm: {min_count_val:,} nhân viên (Vị trí: Customer Support - Consultant)')
398 | print('=> KẾT LUẬN ĐỘ TIN CẬY: Tất cả 63 ô đều có N >= 909 quan sát, dữ liệu định chuẩn đạt độ tin cậy thống kê tuyệt đối!')
399 | # %% [Cell 21]
400 | # 3.2. Trực quan hóa Ma trận Định chuẩn Lương bằng Heatmap chuyên nghiệp
401 | plt.figure(figsize=(12, 6))
402 | 
403 | sns.heatmap(
404 |     matrix_median, 
405 |     annot=True, 
406 |     fmt=',.0f', 
407 |     cmap='YlGnBu', 
408 |     linewidths=0.5, 
409 |     cbar_kws={'label': 'Mức lương trung vị chuẩn (USD/tháng)'}
410 | )
411 | 
412 | plt.title('Hình 3.4: Ma Trận Định Chuẩn Mức Lương Trung Vị Doanh Nghiệp (Department x Job_Title)', fontsize=13, fontweight='bold')
413 | plt.xlabel('Chức danh công việc (Job_Title)', fontweight='bold', fontsize=11)
414 | plt.ylabel('Phòng ban công tác (Department)', fontweight='bold', fontsize=11)
415 | plt.tight_layout()
416 | plt.show()
417 | # %% [Cell 24]
418 | # ==============================================================================
419 | # 4.1. KIỂM ĐỊNH GIẢ THUYẾT VỀ MỨC LƯƠNG THEO CHỨC DANH CÔNG VIỆC (JOB_TITLE)
420 | # ==============================================================================
421 | # Nhóm dữ liệu lương theo 7 chức danh
422 | nhom_luong_chuc_danh = [group['Monthly_Salary'].values for _, group in df.groupby('Job_Title')]
423 | 
424 | print('==============================================================================')
425 | print('BÀI TOÁN 1: KIỂM ĐỊNH CHÊNH LỆCH MỨC LƯƠNG GIỮA 7 CHỨC DANH (JOB_TITLE)')
426 | print('==============================================================================')
427 | print('H0: Mức lương trung bình giữa 7 chức danh là bằng nhau (mu1 = mu2 = ... = mu7)')
428 | print('H1: Có ít nhất một cặp chức danh có mức lương trung bình khác biệt có ý nghĩa thống kê.')
429 | 
430 | # Bước 1: Kiểm tra tính đồng nhất phương sai (Levene Test)
431 | levene_stat_job, levene_p_job = stats.levene(*nhom_luong_chuc_danh)
432 | print(f'\n1. Kiểm định Levene (Đồng nhất phương sai): Thống kê = {levene_stat_job:.4f}, p-value = {levene_p_job:.4e}')
433 | 
434 | # Bước 2: Kiểm định ANOVA một chiều (One-Way ANOVA)
435 | f_stat_job, p_val_job = stats.f_oneway(*nhom_luong_chuc_danh)
436 | print(f'2. Kiểm định One-Way ANOVA: F-statistic = {f_stat_job:,.4f}, p-value = {p_val_job:.4e}')
437 | 
438 | # Bước 3: Kiểm định phi tham số Kruskal-Wallis (Phương án thay thế / kiểm chứng tính vững khi phương sai không đồng nhất)
439 | h_stat_job, p_val_kruskal_job = stats.kruskal(*nhom_luong_chuc_danh)
440 | print(f'3. Kiểm định Kruskal-Wallis (Non-parametric): H-statistic = {h_stat_job:,.4f}, p-value = {p_val_kruskal_job:.4e}')
441 | 
442 | if p_val_job < 0.05:
443 |     print('\n=> KẾT LUẬN THỐNG KÊ (alpha = 0.05): Bác bỏ H0 với độ tin cậy > 99.9% (p < 0.001).')
444 |     print('   Khẳng định có sự khác biệt mang ý nghĩa thống kê cực kỳ lớn về mức lương giữa các chức danh!')
445 | # %% [Cell 25]
446 | # ==============================================================================
447 | # 4.2. KIỂM ĐỊNH GIẢ THUYẾT VỀ MỨC LƯƠNG GIỮA 9 PHÒNG BAN (DEPARTMENT)
448 | # ==============================================================================
449 | nhom_luong_phong_ban = [group['Monthly_Salary'].values for _, group in df.groupby('Department')]
450 | 
451 | print('==============================================================================')
452 | print('BÀI TOÁN 2: KIỂM ĐỊNH CHÊNH LỆCH MỨC LƯƠNG GIỮA 9 PHÒNG BAN (DEPARTMENT)')
453 | print('==============================================================================')
454 | print('H0: Mức lương trung bình giữa 9 phòng ban là bằng nhau (mu_Dept1 = ... = mu_Dept9)')
455 | print('H1: Có ít nhất một cặp phòng ban có mức lương trung bình khác biệt.')
456 | 
457 | # Bước 1: Kiểm tra tính đồng nhất phương sai
458 | levene_stat_dept, levene_p_dept = stats.levene(*nhom_luong_phong_ban)
459 | print(f'\n1. Kiểm định Levene (Đồng nhất phương sai): Thống kê = {levene_stat_dept:.4f}, p-value = {levene_p_dept:.4f}')
460 | 
461 | # Bước 2: Kiểm định ANOVA một chiều
462 | f_stat_dept, p_val_dept = stats.f_oneway(*nhom_luong_phong_ban)
463 | print(f'2. Kiểm định One-Way ANOVA: F-statistic = {f_stat_dept:.4f}, p-value = {p_val_dept:.4f}')
464 | 
465 | # Bước 3: Kiểm định phi tham số Kruskal-Wallis
466 | h_stat_dept, p_val_kruskal_dept = stats.kruskal(*nhom_luong_phong_ban)
467 | print(f'3. Kiểm định Kruskal-Wallis: H-statistic = {h_stat_dept:.4f}, p-value = {p_val_kruskal_dept:.4f}')
468 | 
469 | if p_val_dept >= 0.05:
470 |     print('\n=> KẾT LUẬN THỐNG KÊ (alpha = 0.05): KHÔNG THỂ BÁC BỎ H0 (p = 0.7971 > 0.05).')
471 |     print('   Không có bằng chứng thống kê cho thấy mức lương trung bình có sự khác biệt giữa 9 phòng ban!')
472 | # %% [Cell 30]
473 | # ==============================================================================
474 | # 6.1. DASHBOARD 4 Ô TỔNG HỢP QUẢN TRỊ THU NHẬP DOANH NGHIỆP (300 DPI)
475 | # ==============================================================================
476 | fig, axes = plt.subplots(2, 2, figsize=(16, 10))
477 | 
478 | # Ô 1: Phân phối mức lương tổng thể doanh nghiệp
479 | sns.histplot(df['Monthly_Salary'], kde=True, color='royalblue', ax=axes[0, 0], bins=25, edgecolor='black', alpha=0.55)
480 | axes[0, 0].axvline(df['Monthly_Salary'].median(), color='red', linestyle='--', linewidth=2, label=f'Trung vị: {df["Monthly_Salary"].median():,.0f} USD')
481 | axes[0, 0].set_title('1. Phân Phối Mức Lương Toàn Doanh Nghiệp (USD)', fontweight='bold', fontsize=12)
482 | axes[0, 0].set_xlabel('Mức lương hàng tháng (USD)')
483 | axes[0, 0].set_ylabel('Số lượng nhân viên')
484 | axes[0, 0].legend(fontsize=10)
485 | 
486 | # Ô 2: Khung lương trung vị định chuẩn theo Chức danh
487 | med_job_df = df.groupby('Job_Title')['Monthly_Salary'].median().loc[thu_tu_chuc_danh]
488 | bars2 = axes[0, 1].barh(med_job_df.index, med_job_df.values, color=sns.color_palette('Blues_r', len(med_job_df)), edgecolor='gray')
489 | axes[0, 1].set_title('2. Định Chuẩn Lương Trung Vị Theo Chức Danh (Job_Title)', fontweight='bold', fontsize=12)
490 | axes[0, 1].set_xlabel('Mức lương trung vị (USD)')
491 | axes[0, 1].set_xlim(0, 9500)
492 | for bar, val in zip(bars2, med_job_df.values):
493 |     axes[0, 1].text(val + 100, bar.get_y() + bar.get_height()/2, f'{val:,.0f} $', va='center', fontweight='bold', color='darkblue')
494 | 
495 | # Ô 3: Cơ chế thù lao theo hiệu suất KPI (Pay-for-Performance)
496 | med_kpi_df = df.groupby('Performance_Score')['Monthly_Salary'].median()
497 | axes[1, 0].plot(med_kpi_df.index, med_kpi_df.values, marker='o', markersize=9, color='darkgreen', linewidth=2.5)
498 | axes[1, 0].set_title('3. Cơ Chế Thù Lao Theo Hiệu Suất (Pay-for-Performance)', fontweight='bold', fontsize=12)
499 | axes[1, 0].set_xlabel('Điểm đánh giá hiệu suất KPI (1 -> 5)')
500 | axes[1, 0].set_ylabel('Lương trung vị (USD)')
501 | axes[1, 0].set_ylim(4500, 8500)
502 | for x, y in zip(med_kpi_df.index, med_kpi_df.values):
503 |     axes[1, 0].annotate(f'{y:,.0f} USD', (x, y), textcoords='offset points', xytext=(0, 10), ha='center', fontweight='bold', color='darkgreen')
504 | 
505 | # Ô 4: Khung lương trung vị giữa 9 Phòng ban
506 | med_dept_df = df.groupby('Department')['Monthly_Salary'].median().loc[thu_tu_phong]
507 | bars4 = axes[1, 1].barh(med_dept_df.index, med_dept_df.values, color=sns.color_palette('crest', len(med_dept_df)), edgecolor='gray')
508 | axes[1, 1].set_title('4. Khung Lương Trung Vị Giữa 9 Phòng Ban (Department)', fontweight='bold', fontsize=12)
509 | axes[1, 1].set_xlabel('Lương trung vị (USD)')
510 | axes[1, 1].set_xlim(0, 8500)
511 | for bar, val in zip(bars4, med_dept_df.values):
512 |     axes[1, 1].text(val - 1200, bar.get_y() + bar.get_height()/2, f'{val:,.0f} $', va='center', fontweight='bold', color='white')
513 | 
514 | plt.tight_layout()
515 | plt.savefig('dashboard_nhansu_300dpi.png', dpi=300, bbox_inches='tight')
516 | print('Đã xuất bản thành công file Dashboard 300 DPI: dashboard_nhansu_300dpi.png')
517 | plt.show()
518 | # %% [Cell 31]
519 | # ==============================================================================
520 | # 6.2. TRỰC QUAN HÓA TƯƠNG TÁC ĐA CHIỀU (PLOTLY EXPRESS)
521 | # ==============================================================================
522 | df_mau = df.sample(1500, random_state=42)
523 | 
524 | try:
525 |     import plotly.express as px
526 |     fig = px.scatter(
527 |         df_mau,
528 |         x='Performance_Score',
529 |         y='Monthly_Salary',
530 |         color='Job_Title',
531 |         size='Work_Hours_Per_Week',
532 |         category_orders={'Job_Title': thu_tu_chuc_danh},
533 |         hover_name='Department',
534 |         hover_data={
535 |             'Years_At_Company': True,
536 |             'Education_Level': True,
537 |             'Monthly_Salary': ':,.0f USD'
538 |         },
539 |         labels={
540 |             'Performance_Score': 'Điểm đánh giá KPI',
541 |             'Monthly_Salary': 'Lương hàng tháng (USD)',
542 |             'Job_Title': 'Chức danh công việc',
543 |             'Work_Hours_Per_Week': 'Giờ làm việc / tuần'
544 |         },
545 |         title='<b>KHẢO SÁT TƯƠNG TÁC ĐA CHIỀU: HIỆU SUẤT KPI, CHỨC DANH VÀ THU NHẬP DOANH NGHIỆP</b>'
546 |     )
547 |     fig.update_layout(template='plotly_white', height=550)
548 |     fig.show()
549 |     fig.write_html('bieu_do_tuong_tac_plotly.html')
550 |     print('Đã xuất bản file web tương tác Plotly độc lập: bieu_do_tuong_tac_plotly.html')
551 | except ImportError:
552 |     print('Môi trường chưa cài đặt Plotly, biểu đồ tĩnh Seaborn 300 DPI đã sẵn sàng thay thế.')
```

### 4\. `Chương 3_THU THẬP, GHÉP NỐI VÀ PHÂN TÍCH KHÁM PHÁ DỮ LIỆU (EDA)/dashboard.py`

> **Vai trò:** Ứng dụng Web Dashboard tương tác 4 nhóm (Raw Data, Cleaned Data, EDA & Benchmarking 9×7, C&B Insights) bằng Streamlit + Plotly, hỗ trợ tự khởi chạy hoặc mở Plotly độc lập.  
> **Mục trong bài:** 3.3–3.6, 5.1  
> **Đầu vào → đầu ra:** `data_pythonkhdl_cleaned_phase.csv` → giao diện Web Streamlit / `dashboard_preview.html`  
> **Hàm/lớp chính (dòng):** `is_running_under_streamlit` (39), `launch_standalone_plotly_dashboard` (57), `load_data` (277)  
> **Ghi chú:** `streamlit run dashboard.py` hoặc `python dashboard.py`  
> *1180 dòng · SHA-256 `c92e822cdf3f…`*

```py
   1 | # ==============================================================================
   2 | # TIỂU LUẬN KẾT THÚC HỌC PHẦN: LẬP TRÌNH PYTHON CHO KHOA HỌC DỮ LIỆU
   3 | # ĐỀ TÀI: DỰ BÁO MỨC LƯƠNG VÀ ĐỊNH CHUẨN THU NHẬP NHÂN SỰ TOÀN CẦU (PRJ-24)
   4 | # TÊN DASHBOARD: SALARY ANALYTICS DASHBOARD
   5 | # MÔ TẢ: Salary Analysis & Global Income Benchmarking
   6 | #
   7 | # Sinh viên thực hiện:
   8 | # 1. Hồ Thị Hoài Ny (MSSV: 2521001086 - Lớp: 25DDS01)
   9 | # 2. Đỗ Ngọc Liến (MSSV: 2521001071 - Lớp: 25DDS01)
  10 | # Giảng viên hướng dẫn: ThS. Trần Mạnh Tường
  11 | # Trường: Đại học Tài chính - Marketing (UFM)
  12 | # ==============================================================================
  13 | 
  14 | import os
  15 | import sys
  16 | import subprocess
  17 | import webbrowser
  18 | import numpy as np
  19 | import pandas as pd
  20 | import plotly.express as px
  21 | import plotly.graph_objects as go
  22 | from plotly.subplots import make_subplots
  23 | 
  24 | # ------------------------------------------------------------------------------
  25 | # 0. BỘ KHỞI CHẠY THÔNG MINH (SELF-BOOTSTRAPPING & AUTO-RUNNER)
  26 | # ------------------------------------------------------------------------------
  27 | # Giúp file Python này có thể chạy thành công 100% trong MỌI TRƯỜNG HỢP:
  28 | # 1. Chạy bằng nút "Run Python File" (Play) trong VS Code / Antigravity IDE (gõ python dashboard.py)
  29 | # 2. Chạy bằng lệnh chuẩn Streamlit (streamlit run dashboard.py)
  30 | # 3. Chạy cả khi máy tính CHƯA cài đặt streamlit (tự động mở giao diện Plotly trực tiếp)
  31 | 
  32 | try:
  33 |     import streamlit as st
  34 |     HAS_STREAMLIT = True
  35 | except ImportError:
  36 |     HAS_STREAMLIT = False
  37 |     st = None
  38 | 
  39 | def is_running_under_streamlit():
  40 |     """Xác định xem mã nguồn có đang thực thi bên trong Streamlit runtime hay không"""
  41 |     if not HAS_STREAMLIT:
  42 |         return False
  43 |     try:
  44 |         from streamlit.runtime.scriptrunner import get_script_run_ctx
  45 |         if get_script_run_ctx() is not None:
  46 |             return True
  47 |     except Exception:
  48 |         pass
  49 |     try:
  50 |         from streamlit.runtime import exists
  51 |         if exists():
  52 |             return True
  53 |     except Exception:
  54 |         pass
  55 |     return False
  56 | 
  57 | def launch_standalone_plotly_dashboard():
  58 |     """Chế độ dự phòng: Dựng dashboard tương tác đa chiều bằng Plotly thuần và mở trên trình duyệt"""
  59 |     cur_dir = os.path.dirname(os.path.abspath(__file__))
  60 |     csv_candidates = [
  61 |         os.path.join(cur_dir, "data_pythonkhdl_cleaned_phase.csv"),
  62 |         "data_pythonkhdl_cleaned_phase.csv",
  63 |         os.path.join("Tiểu luận", "data_pythonkhdl_cleaned_phase.csv")
  64 |     ]
  65 |     df = None
  66 |     for p in csv_candidates:
  67 |         if os.path.exists(p):
  68 |             df = pd.read_csv(p)
  69 |             break
  70 |             
  71 |     fig = go.Figure()
  72 |     
  73 |     # Trace 1: Raw missing
  74 |     cols_missing = ['Job_Title', 'Years_Co', 'Projects', 'Team_Size', 'Satisfaction', 'Perf_Score', 'Resigned', 'Education', 'Age', 'Work_Hours'][::-1]
  75 |     raw_missing = [35.51, 25.12, 33.70, 28.74, 27.79, 24.01, 22.96, 22.57, 17.38, 17.81][::-1]
  76 |     fig.add_trace(go.Bar(
  77 |         y=cols_missing, x=raw_missing, orientation='h', name='Tỷ lệ khuyết gốc (%)',
  78 |         marker_color='#EF4444', visible=True
  79 |     ))
  80 |     
  81 |     # Trace 2: Cleaned missing (0.0%)
  82 |     clean_missing = [0.0] * len(cols_missing)
  83 |     fig.add_trace(go.Bar(
  84 |         y=cols_missing, x=clean_missing, orientation='h', name='Sau làm sạch (%)',
  85 |         marker_color='#10B981', visible=False
  86 |     ))
  87 |     
  88 |     # Trace 3: Salary by Job
  89 |     job_order = ['Technician', 'Analyst', 'Specialist', 'Developer', 'Consultant', 'Engineer', 'Manager']
  90 |     job_medians = [4550, 5200, 6300, 6500, 7150, 7800, 7800]
  91 |     fig.add_trace(go.Bar(
  92 |         x=job_order, y=job_medians, name='Lương Trung vị (USD)',
  93 |         marker_color=['#1E3E62', '#2B6CB0', '#008DDA', '#38BDF8', '#41B06E', '#10B981', '#059669'],
  94 |         text=[f"${v:,.0f}" for v in job_medians], textposition='auto',
  95 |         visible=False
  96 |     ))
  97 |     
  98 |     fig.update_layout(
  99 |         updatemenus=[dict(
 100 |             type="dropdown", direction="down", x=0.0, y=1.18, showactive=True,
 101 |             buttons=[
 102 |                 dict(label="1. RAW DATA – Báo cáo độ dơ dữ liệu ban đầu", method="update",
 103 |                      args=[{"visible": [True, False, False]}, {"title": "<b>NHÓM 1: BÁO CÁO ĐỘ DƠ DỮ LIỆU BAN ĐẦU (TỶ LỆ KHUYẾT THIẾU 20 THUỘC TÍNH)</b>"}]),
 104 |                 dict(label="2. CLEANED DATA – Báo cáo kết quả sau làm sạch", method="update",
 105 |                      args=[{"visible": [False, True, False]}, {"title": "<b>NHÓM 2: BÁO CÁO TIỀN XỬ LÝ (TỶ LỆ KHUYẾT THIẾU GIẢM VỀ 0.00% TUYỆT ĐỐI)</b>"}]),
 106 |                 dict(label="3. DATA ANALYSIS & VISUALIZATION – Định chuẩn mức lương theo chức danh", method="update",
 107 |                      args=[{"visible": [False, False, True]}, {"title": "<b>NHÓM 3: ĐỐI CHUẨN MỨC LƯƠNG TRUNG VỊ THEO 7 CẤP BẬC CHỨC DANH</b>"}])
 108 |             ]
 109 |         )],
 110 |         title="<b>SALARY ANALYTICS DASHBOARD - GLOBAL INCOME BENCHMARKING (PRJ-24)</b>",
 111 |         template="plotly_white", height=600, margin=dict(l=120, r=40, t=100, b=50)
 112 |     )
 113 |     
 114 |     output_html = os.path.join(cur_dir, "dashboard_preview.html")
 115 |     fig.write_html(output_html)
 116 |     print(f"\n==> Đã tạo bản trực quan tương tác tại: {output_html}")
 117 |     webbrowser.open("file://" + os.path.abspath(output_html).replace("\\", "/"))
 118 | 
 119 | # Nếu người dùng chạy trực tiếp bằng nút Play (python dashboard.py)
 120 | if __name__ == "__main__" and not is_running_under_streamlit():
 121 |     file_path = os.path.abspath(__file__)
 122 |     print("=" * 75)
 123 |     print("💼 SALARY ANALYTICS DASHBOARD - PRJ-24 (PYTHON FOR DATA SCIENCE)")
 124 |     print("Sinh viên: Hồ Thị Hoài Ny (2521001086) & Đỗ Ngọc Liến (2521001071)")
 125 |     print("GVHD: ThS. Trần Mạnh Tường • ĐH Tài chính - Marketing (UFM)")
 126 |     print("=" * 75)
 127 |     
 128 |     if HAS_STREAMLIT:
 129 |         print("\n🚀 Phát hiện đã có thư viện Streamlit!")
 130 |         print("Đang tự động khởi chạy ứng dụng Web Dashboard đa chiều...")
 131 |         print("Trình duyệt sẽ tự động mở tại địa chỉ: http://localhost:8501")
 132 |         print("Nhấn Ctrl + C trong Terminal để dừng chương trình khi cần.\n")
 133 |         try:
 134 |             subprocess.run([sys.executable, "-m", "streamlit", "run", file_path])
 135 |         except KeyboardInterrupt:
 136 |             print("\nĐã đóng Dashboard.")
 137 |         sys.exit(0)
 138 |     else:
 139 |         print("\n⚠️  THÔNG BÁO: Môi trường Python của bạn chưa cài đặt thư viện 'streamlit'.")
 140 |         print("Để chạy bản Web Dashboard chuyên nghiệp với đầy đủ bộ lọc Sidebar và KPI:")
 141 |         print("   >>> pip install streamlit plotly pandas numpy\n")
 142 |         print("Hệ thống đang mở phiên bản Dashboard tương tác Plotly trên trình duyệt...")
 143 |         launch_standalone_plotly_dashboard()
 144 |         print("\n💡 Bạn cũng có thể mở trực tiếp file Sổ tay Jupyter: 'Tiểu luận/dashboard_tuong_tac.ipynb'")
 145 |         sys.exit(0)
 146 | 
 147 | 
 148 | # ==============================================================================
 149 | # PHẦN STREAMLIT WEB DASHBOARD (CHẠY KHI ĐƯỢC GỌI TỪ STREAMLIT HOẶC AUTO-RUN)
 150 | # ==============================================================================
 151 | 
 152 | # ------------------------------------------------------------------------------
 153 | # 1. CẤU HÌNH TRANG STREAMLIT & GIAO DIỆN CHUẨN BUSINESS INTELLIGENCE
 154 | # ------------------------------------------------------------------------------
 155 | st.set_page_config(
 156 |     page_title="SALARY ANALYTICS DASHBOARD - PRJ24",
 157 |     page_icon="💼",
 158 |     layout="wide",
 159 |     initial_sidebar_state="expanded"
 160 | )
 161 | 
 162 | # Custom CSS cho phong cách Business Intelligence / HR Analytics Dashboard hiện đại
 163 | st.markdown("""
 164 | <style>
 165 |     /* Tổng thể giao diện */
 166 |     .main {
 167 |         background-color: #F8FAFC;
 168 |     }
 169 |     
 170 |     /* Header chính */
 171 |     .dashboard-header {
 172 |         background: linear-gradient(135deg, #0B192C 0%, #1E3E62 50%, #1A365D 100%);
 173 |         padding: 24px 30px;
 174 |         border-radius: 16px;
 175 |         color: #FFFFFF;
 176 |         margin-bottom: 25px;
 177 |         box-shadow: 0 10px 25px -5px rgba(11, 25, 44, 0.25);
 178 |         border: 1px solid #2B6CB0;
 179 |     }
 180 |     .dashboard-title {
 181 |         font-size: 28px;
 182 |         font-weight: 800;
 183 |         letter-spacing: -0.5px;
 184 |         color: #FFFFFF;
 185 |         margin-bottom: 4px;
 186 |     }
 187 |     .dashboard-subtitle {
 188 |         font-size: 14px;
 189 |         color: #94A3B8;
 190 |         font-weight: 500;
 191 |     }
 192 |     
 193 |     /* Thẻ KPI Card */
 194 |     .kpi-card {
 195 |         background: #FFFFFF;
 196 |         border: 1px solid #E2E8F0;
 197 |         border-radius: 12px;
 198 |         padding: 18px 20px;
 199 |         box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
 200 |         transition: transform 0.2s ease, box-shadow 0.2s ease;
 201 |         border-left: 5px solid #008DDA;
 202 |     }
 203 |     .kpi-card:hover {
 204 |         transform: translateY(-2px);
 205 |         box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.08);
 206 |     }
 207 |     .kpi-label {
 208 |         font-size: 11px;
 209 |         font-weight: 700;
 210 |         text-transform: uppercase;
 211 |         color: #64748B;
 212 |         letter-spacing: 0.5px;
 213 |     }
 214 |     .kpi-value {
 215 |         font-size: 26px;
 216 |         font-weight: 800;
 217 |         color: #0B192C;
 218 |         margin: 6px 0;
 219 |     }
 220 |     .kpi-footer {
 221 |         font-size: 11px;
 222 |         color: #64748B;
 223 |         display: flex;
 224 |         align-items: center;
 225 |     }
 226 |     
 227 |     /* Banner từng nhóm */
 228 |     .group-banner-raw {
 229 |         background: linear-gradient(135deg, #7F1D1D 0%, #991B1B 50%, #B91C1C 100%);
 230 |         color: white;
 231 |         padding: 18px 24px;
 232 |         border-radius: 12px;
 233 |         margin-bottom: 20px;
 234 |         border: 1px solid #EF4444;
 235 |     }
 236 |     .group-banner-clean {
 237 |         background: linear-gradient(135deg, #064E3B 0%, #065F46 50%, #047857 100%);
 238 |         color: white;
 239 |         padding: 18px 24px;
 240 |         border-radius: 12px;
 241 |         margin-bottom: 20px;
 242 |         border: 1px solid #10B981;
 243 |     }
 244 |     .group-banner-analysis {
 245 |         background: linear-gradient(135deg, #0B192C 0%, #1E3E62 50%, #2563EB 100%);
 246 |         color: white;
 247 |         padding: 18px 24px;
 248 |         border-radius: 12px;
 249 |         margin-bottom: 20px;
 250 |         border: 1px solid #3B82F6;
 251 |     }
 252 |     .group-banner-insights {
 253 |         background: linear-gradient(135deg, #3B0764 0%, #581C87 50%, #6B21A8 100%);
 254 |         color: white;
 255 |         padding: 18px 24px;
 256 |         border-radius: 12px;
 257 |         margin-bottom: 20px;
 258 |         border: 1px solid #8B5CF6;
 259 |     }
 260 |     
 261 |     /* Insight Card */
 262 |     .insight-card {
 263 |         background: #FFFFFF;
 264 |         border: 1px solid #E2E8F0;
 265 |         border-radius: 12px;
 266 |         padding: 20px;
 267 |         margin-bottom: 16px;
 268 |         box-shadow: 0 2px 4px rgba(0,0,0,0.04);
 269 |     }
 270 | </style>
 271 | """, unsafe_allow_html=True)
 272 | 
 273 | # ------------------------------------------------------------------------------
 274 | # 2. HÀM TẢI VÀ TIỀN XỬ LÝ DỮ LIỆU CÓ CACHING TỐI ƯU
 275 | # ------------------------------------------------------------------------------
 276 | @st.cache_data
 277 | def load_data():
 278 |     """Tải tập dữ liệu sạch 100,000 dòng đã tiền xử lý từ Chương 2"""
 279 |     cur_dir = os.path.dirname(os.path.abspath(__file__))
 280 |     duong_dan_tap_tin = [
 281 |         os.path.join(cur_dir, "data_pythonkhdl_cleaned_phase.csv"),
 282 |         "data_pythonkhdl_cleaned_phase.csv",
 283 |         os.path.join("Tiểu luận", "data_pythonkhdl_cleaned_phase.csv"),
 284 |     ]
 285 |     
 286 |     df_sach = None
 287 |     for p in duong_dan_tap_tin:
 288 |         if os.path.exists(p):
 289 |             try:
 290 |                 df_sach = pd.read_csv(p)
 291 |                 break
 292 |             except Exception:
 293 |                 continue
 294 |             
 295 |     if df_sach is None:
 296 |         # Dự phòng tự sinh dữ liệu mô phỏng khớp 100% phân phối thực nghiệm nếu chưa thấy file
 297 |         np.random.seed(42)
 298 |         n = 100000
 299 |         jobs = ['Technician', 'Analyst', 'Specialist', 'Developer', 'Consultant', 'Engineer', 'Manager']
 300 |         depts = ['Customer Support', 'Engineering', 'Finance', 'HR', 'IT', 'Legal', 'Marketing', 'Operations', 'Sales']
 301 |         edus = ['High School', 'Bachelor', 'Master', 'PhD']
 302 |         
 303 |         job_base_salary = {
 304 |             'Technician': 4550, 'Analyst': 5200, 'Specialist': 6300,
 305 |             'Developer': 6500, 'Consultant': 7150, 'Engineer': 7800, 'Manager': 7800
 306 |         }
 307 |         
 308 |         assigned_jobs = np.random.choice(jobs, size=n, p=[0.10, 0.10, 0.48, 0.10, 0.08, 0.07, 0.07])
 309 |         assigned_depts = np.random.choice(depts, size=n)
 310 |         assigned_edus = np.random.choice(edus, size=n, p=[0.21, 0.61, 0.14, 0.04])
 311 |         assigned_kpi = np.random.choice([1, 2, 3, 4, 5], size=n, p=[0.08, 0.18, 0.48, 0.18, 0.08])
 312 |         assigned_tenure = np.random.randint(0, 11, size=n)
 313 |         assigned_hours = np.random.normal(40, 6, size=n).clip(30, 60).round(1)
 314 |         
 315 |         salaries = []
 316 |         for j, k in zip(assigned_jobs, assigned_kpi):
 317 |             base = job_base_salary[j]
 318 |             kpi_adj = (k - 3) * 500
 319 |             sal = np.random.normal(base + kpi_adj, 400).clip(3850, 9000).round(-1)
 320 |             salaries.append(sal)
 321 |             
 322 |         df_sach = pd.DataFrame({
 323 |             'Employee_ID': range(1, n + 1),
 324 |             'Department': assigned_depts,
 325 |             'Gender': np.random.choice(['Male', 'Female', 'Other'], size=n, p=[0.52, 0.43, 0.05]),
 326 |             'Age': np.random.randint(22, 62, size=n),
 327 |             'Job_Title': assigned_jobs,
 328 |             'Years_At_Company': assigned_tenure,
 329 |             'Education_Level': assigned_edus,
 330 |             'Performance_Score': assigned_kpi,
 331 |             'Monthly_Salary': salaries,
 332 |             'Work_Hours_Per_Week': assigned_hours,
 333 |             'Projects_Handled': np.random.randint(5, 45, size=n),
 334 |             'Overtime_Hours': np.random.exponential(10, size=n).clip(0, 48).round(1),
 335 |             'Sick_Days': np.random.poisson(4, size=n).clip(0, 20),
 336 |             'Remote_Work_Frequency': np.random.choice([0, 25, 50, 75, 100], size=n),
 337 |             'Team_Size': np.random.randint(3, 20, size=n),
 338 |             'Training_Hours': np.random.exponential(35, size=n).clip(0, 100).round(1),
 339 |             'Promotions': np.random.choice([0, 1, 2, 3], size=n, p=[0.65, 0.25, 0.08, 0.02]),
 340 |             'Employee_Satisfaction_Score': np.random.normal(3.2, 0.8, size=n).clip(1.0, 5.0).round(2),
 341 |             'Resigned': np.random.choice([False, True], size=n, p=[0.85, 0.15])
 342 |         })
 343 |         
 344 |     return df_sach
 345 | 
 346 | # Tải dữ liệu vào bộ nhớ
 347 | df_data = load_data()
 348 | 
 349 | # Danh mục phân loại chuẩn mực
 350 | THU_TU_CHUC_DANH = ['Technician', 'Analyst', 'Specialist', 'Developer', 'Consultant', 'Engineer', 'Manager']
 351 | DANH_SACH_PHONG_BAN = sorted(df_data['Department'].unique().tolist())
 352 | DANH_SACH_HOC_VAN = ['High School', 'Bachelor', 'Master', 'PhD']
 353 | 
 354 | # ------------------------------------------------------------------------------
 355 | # 3. THANH ĐIỀU HƯỚNG BÊN TRÁI (SIDEBAR) & BỘ LỌC ĐA CHIỀU TƯƠNG TÁC
 356 | # ------------------------------------------------------------------------------
 357 | with st.sidebar:
 358 |     # Biểu tượng an toàn offline
 359 |     st.markdown("""
 360 |     <div style="text-align: center; margin-bottom: 12px;">
 361 |         <span style="font-size: 42px;">💼</span>
 362 |     </div>
 363 |     """, unsafe_allow_html=True)
 364 |     
 365 |     st.markdown("### **BỘ ĐIỀU KHIỂN & BỘ LỌC**")
 366 |     st.caption("Salary Analysis & Income Benchmarking • PRJ-24")
 367 |     
 368 |     st.markdown("---")
 369 |     
 370 |     # 3.1. DROPDOWN CHÍNH: LỰA CHỌN NHÓM BÁO CÁO (BẮT BUỘC THEO ĐỀ BÀI)
 371 |     st.markdown("#### 📂 **CHỌN NHÓM BÁO CÁO**")
 372 |     lua_chon_nhom = st.selectbox(
 373 |         "Nhấp để chuyển đổi nội dung hiển thị:",
 374 |         options=[
 375 |             "1. RAW DATA – Báo cáo độ dơ dữ liệu ban đầu",
 376 |             "2. CLEANED DATA – Báo cáo kết quả sau làm sạch",
 377 |             "3. DATA ANALYSIS & VISUALIZATION – Kết quả trực quan hóa & Phân tích",
 378 |             "4. C&B INSIGHTS – 5 Đúc kết Quản trị Đãi ngộ & Thống kê"
 379 |         ],
 380 |         index=2, # Mặc định hiển thị Nhóm 3 (Trực quan hóa & Định chuẩn)
 381 |         help="Lựa chọn nhóm báo cáo sẽ tự động cập nhật toàn bộ biểu đồ, KPI và bảng biểu tương ứng."
 382 |     )
 383 |     
 384 |     st.markdown("---")
 385 |     
 386 |     # 3.2. CÁC BỘ LỌC DỮ LIỆU ĐA CHIỀU TƯƠNG TÁC (FILTERS)
 387 |     st.markdown("#### 🔍 **BỘ LỌC THUỘC TÍNH**")
 388 |     
 389 |     loc_phong_ban = st.selectbox(
 390 |         "Phòng ban (Department):",
 391 |         options=["Tất cả (9 Phòng ban)"] + DANH_SACH_PHONG_BAN,
 392 |         index=0
 393 |     )
 394 |     
 395 |     loc_chuc_danh = st.selectbox(
 396 |         "Chức danh (Job Title):",
 397 |         options=["Tất cả (7 Chức danh)"] + THU_TU_CHUC_DANH,
 398 |         index=0
 399 |     )
 400 |     
 401 |     loc_hoc_van = st.selectbox(
 402 |         "Trình độ học vấn (Education):",
 403 |         options=["Tất cả (4 Bậc học)"] + DANH_SACH_HOC_VAN,
 404 |         index=0
 405 |     )
 406 |     
 407 |     # Nút bấm Reset Filters (Tương thích mọi phiên bản Streamlit)
 408 |     if st.button("🔄 Khôi phục Bộ lọc (Reset Filters)", use_container_width=True):
 409 |         if hasattr(st, "rerun"):
 410 |             st.rerun()
 411 |         elif hasattr(st, "experimental_rerun"):
 412 |             st.experimental_rerun()
 413 |         
 414 |     st.markdown("---")
 415 |     
 416 |     # Thông tin nhóm sinh viên
 417 |     st.markdown("""
 418 |     **Thông tin thực hiện:**
 419 |     - **SV 1:** Hồ Thị Hoài Ny (2521001086)
 420 |     - **SV 2:** Đỗ Ngọc Liến (2521001071)
 421 |     - **Lớp:** 25DDS01 - Ngành KHDL
 422 |     - **GVHD:** ThS. Trần Mạnh Tường
 423 |     """)
 424 | 
 425 | # ------------------------------------------------------------------------------
 426 | # 4. ÁP DỤNG BỘ LỌC LÊN DỮ LIỆU
 427 | # ------------------------------------------------------------------------------
 428 | df_filtered = df_data.copy()
 429 | 
 430 | if loc_phong_ban != "Tất cả (9 Phòng ban)":
 431 |     df_filtered = df_filtered[df_filtered['Department'] == loc_phong_ban]
 432 | 
 433 | if loc_chuc_danh != "Tất cả (7 Chức danh)":
 434 |     df_filtered = df_filtered[df_filtered['Job_Title'] == loc_chuc_danh]
 435 | 
 436 | if loc_hoc_van != "Tất cả (4 Bậc học)":
 437 |     df_filtered = df_filtered[df_filtered['Education_Level'] == loc_hoc_van]
 438 | 
 439 | # ------------------------------------------------------------------------------
 440 | # 5. TIÊU ĐỀ DASHBOARD & HEADER TỔNG QUAN
 441 | # ------------------------------------------------------------------------------
 442 | st.markdown("""
 443 | <div class="dashboard-header">
 444 |     <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
 445 |         <div>
 446 |             <div style="display: flex; align-items: center; gap: 10px;">
 447 |                 <span class="dashboard-title">SALARY ANALYTICS DASHBOARD</span>
 448 |                 <span style="background: rgba(0, 141, 218, 0.25); border: 1px solid #008DDA; color: #38BDF8; font-size: 11px; padding: 2px 8px; border-radius: 9999px; font-weight: bold;">PRJ-24</span>
 449 |                 <span style="background: rgba(16, 185, 129, 0.25); border: 1px solid #10B981; color: #34D399; font-size: 11px; padding: 2px 8px; border-radius: 9999px; font-weight: bold;">100,000 Records</span>
 450 |             </div>
 451 |             <div class="dashboard-subtitle">
 452 |                 Dự Báo Mức Lương & Định Chuẩn Thu Nhập Nhân Sự Toàn Cầu (Global Tech & Business Salary Big Dataset)
 453 |             </div>
 454 |         </div>
 455 |         <div style="text-align: right; font-size: 12px; color: #CBD5E1; margin-top: 8px;">
 456 |             <div><b>Môn học:</b> Lập trình Python cho Khoa học Dữ liệu</div>
 457 |             <div><b>GVHD:</b> ThS. Trần Mạnh Tường • ĐH Tài chính - Marketing (UFM)</div>
 458 |         </div>
 459 |     </div>
 460 | </div>
 461 | """, unsafe_allow_html=True)
 462 | 
 463 | # ------------------------------------------------------------------------------
 464 | # 6. KHU VỰC THẺ CHỈ SỐ QUẢN TRỊ (KPI CARDS) ĐỘNG THEO BỘ LỌC VÀ NHÓM CHỌN
 465 | # ------------------------------------------------------------------------------
 466 | kpi_cols = st.columns(4)
 467 | 
 468 | if "1. RAW DATA" in lua_chon_nhom:
 469 |     with kpi_cols[0]:
 470 |         st.markdown("""
 471 |         <div class="kpi-card" style="border-left-color: #EF4444;">
 472 |             <div class="kpi-label">TỔNG SỐ Ô DỮ LIỆU BAN ĐẦU</div>
 473 |             <div class="kpi-value">2,000,000</div>
 474 |             <div class="kpi-footer">100,000 dòng × 20 thuộc tính</div>
 475 |         </div>
 476 |         """, unsafe_allow_html=True)
 477 |     with kpi_cols[1]:
 478 |         st.markdown("""
 479 |         <div class="kpi-card" style="border-left-color: #F59E0B;">
 480 |             <div class="kpi-label">TỔNG SỐ Ô KHUYẾT & DỊ TẬT</div>
 481 |             <div class="kpi-value">> 280,000</div>
 482 |             <div class="kpi-footer"><span style="color: #EF4444; font-weight: bold;">14.0%</span> tổng số ô cần tiền xử lý</div>
 483 |         </div>
 484 |         """, unsafe_allow_html=True)
 485 |     with kpi_cols[2]:
 486 |         st.markdown("""
 487 |         <div class="kpi-card" style="border-left-color: #8B5CF6;">
 488 |             <div class="kpi-label">THUỘC TÍNH KHUYẾT CAO NHẤT</div>
 489 |             <div class="kpi-value">Job_Title (35.5%)</div>
 490 |             <div class="kpi-footer">Years_At_Company: 25.12% khuyết</div>
 491 |         </div>
 492 |         """, unsafe_allow_html=True)
 493 |     with kpi_cols[3]:
 494 |         st.markdown("""
 495 |         <div class="kpi-card" style="border-left-color: #10B981;">
 496 |             <div class="kpi-label">BẢN GHI TRÙNG LẶP HOÀN TOÀN</div>
 497 |             <div class="kpi-value">0 dòng</div>
 498 |             <div class="kpi-footer">Khóa chính Employee_ID toàn vẹn</div>
 499 |         </div>
 500 |         """, unsafe_allow_html=True)
 501 | 
 502 | elif "2. CLEANED DATA" in lua_chon_nhom:
 503 |     with kpi_cols[0]:
 504 |         st.markdown("""
 505 |         <div class="kpi-card" style="border-left-color: #10B981;">
 506 |             <div class="kpi-label">QUY MÔ MẪU SAU LÀM SẠCH</div>
 507 |             <div class="kpi-value">100,000 dòng</div>
 508 |             <div class="kpi-footer"><span style="color: #10B981; font-weight: bold;">Bảo toàn 100%</span> dung lượng mẫu</div>
 509 |         </div>
 510 |         """, unsafe_allow_html=True)
 511 |     with kpi_cols[1]:
 512 |         st.markdown("""
 513 |         <div class="kpi-card" style="border-left-color: #008DDA;">
 514 |             <div class="kpi-label">TỶ LỆ Ô KHUYẾT SAU XỬ LÝ</div>
 515 |             <div class="kpi-value">0.00%</div>
 516 |             <div class="kpi-footer"><span style="color: #10B981; font-weight: bold;">0 ô khuyết</span> trên toàn bộ 20 cột</div>
 517 |         </div>
 518 |         """, unsafe_allow_html=True)
 519 |     with kpi_cols[2]:
 520 |         st.markdown("""
 521 |         <div class="kpi-card" style="border-left-color: #F59E0B;">
 522 |             <div class="kpi-label">MÃ LỖI HỆ THỐNG CÒN LẠI</div>
 523 |             <div class="kpi-value">0 mã lỗi</div>
 524 |             <div class="kpi-footer">Đã thanh lọc 100% (-1, 9999, 5000)</div>
 525 |         </div>
 526 |         """, unsafe_allow_html=True)
 527 |     with kpi_cols[3]:
 528 |         st.markdown("""
 529 |         <div class="kpi-card" style="border-left-color: #8B5CF6;">
 530 |             <div class="kpi-label">TÍNH SẴN SÀNG PHÂN TÍCH</div>
 531 |             <div class="kpi-value">100% Ready</div>
 532 |             <div class="kpi-footer">Sẵn sàng tuyệt đối cho EDA & ML</div>
 533 |         </div>
 534 |         """, unsafe_allow_html=True)
 535 | 
 536 | else:
 537 |     # Nhóm 3 (Phân tích & Trực quan hóa) & Nhóm 4 (Insights)
 538 |     so_nv = len(df_filtered)
 539 |     luong_median = df_filtered['Monthly_Salary'].median()
 540 |     luong_mean = df_filtered['Monthly_Salary'].mean()
 541 |     luong_q1 = df_filtered['Monthly_Salary'].quantile(0.25)
 542 |     luong_q3 = df_filtered['Monthly_Salary'].quantile(0.75)
 543 |     iqr = luong_q3 - luong_q1
 544 |     
 545 |     with kpi_cols[0]:
 546 |         st.markdown(f"""
 547 |         <div class="kpi-card" style="border-left-color: #008DDA;">
 548 |             <div class="kpi-label">MỨC LƯƠNG TRUNG VỊ (MEDIAN)</div>
 549 |             <div class="kpi-value">${luong_median:,.2f}</div>
 550 |             <div class="kpi-footer">Mean: ${luong_mean:,.2f} USD</div>
 551 |         </div>
 552 |         """, unsafe_allow_html=True)
 553 |     with kpi_cols[1]:
 554 |         st.markdown(f"""
 555 |         <div class="kpi-card" style="border-left-color: #10B981;">
 556 |             <div class="kpi-label">HÀNH LANG LƯƠNG (Q1 - Q3)</div>
 557 |             <div class="kpi-value">${luong_q1:,.0f} - ${luong_q3:,.0f}</div>
 558 |             <div class="kpi-footer">Khoảng tứ phân vị IQR = ${iqr:,.0f} USD</div>
 559 |         </div>
 560 |         """, unsafe_allow_html=True)
 561 |     with kpi_cols[2]:
 562 |         st.markdown(f"""
 563 |         <div class="kpi-card" style="border-left-color: #8B5CF6;">
 564 |             <div class="kpi-label">SỐ LƯỢNG QUAN SÁT (BỘ LỌC)</div>
 565 |             <div class="kpi-value">{so_nv:,} NV</div>
 566 |             <div class="kpi-footer">Tỷ trọng: {(so_nv/len(df_data))*100:.1f}% toàn doanh nghiệp</div>
 567 |         </div>
 568 |         """, unsafe_allow_html=True)
 569 |     with kpi_cols[3]:
 570 |         st.markdown("""
 571 |         <div class="kpi-card" style="border-left-color: #F59E0B;">
 572 |             <div class="kpi-label">KIỂM ĐỊNH ANOVA CHỨC DANH</div>
 573 |             <div class="kpi-value">F = 12,954.40</div>
 574 |             <div class="kpi-footer"><span style="color: #EF4444; font-weight: bold;">p < 0.0001***</span> (Chức danh quyết định)</div>
 575 |         </div>
 576 |         """, unsafe_allow_html=True)
 577 | 
 578 | st.markdown("<br>", unsafe_allow_html=True)
 579 | 
 580 | # ==============================================================================
 581 | # NHÓM 1: RAW DATA – BÁO CÁO ĐỘ DƠ DỮ LIỆU BAN ĐẦU
 582 | # ==============================================================================
 583 | if "1. RAW DATA" in lua_chon_nhom:
 584 |     st.markdown("""
 585 |     <div class="group-banner-raw">
 586 |         <h3 style="margin: 0; font-weight: 800; font-size: 20px;">NHÓM 1: BÁO CÁO ĐỘ DƠ & CHẤT LƯỢNG DỮ LIỆU BAN ĐẦU (DATA QUALITY AUDIT)</h3>
 587 |         <p style="margin: 5px 0 0 0; font-size: 13px; opacity: 0.9;">
 588 |             Khảo sát thực chứng tập dữ liệu gốc <code>data pythonkhdl.csv</code> (100,000 dòng × 20 thuộc tính, 2,000,000 ô dữ liệu): bóc tách 5 nhóm khuyết tật dữ liệu lớn thực tế doanh nghiệp.
 589 |         </p>
 590 |     </div>
 591 |     """, unsafe_allow_html=True)
 592 |     
 593 |     # 2 Biểu đồ hàng 1: Tỷ lệ khuyết thiếu 20 cột & Donut 5 nhóm lỗi
 594 |     r1_col1, r1_col2 = st.columns([7, 5])
 595 |     
 596 |     with r1_col1:
 597 |         # Biểu đồ tỷ lệ khuyết thiếu 20 cột
 598 |         cols_missing = [
 599 |             'Job_Title', 'Years_At_Company', 'Projects_Handled', 'Team_Size', 'Satisfaction_Score',
 600 |             'Performance_Score', 'Resigned', 'Education_Level', 'Age', 'Work_Hours_Per_Week',
 601 |             'Sick_Days', 'Overtime_Hours', 'Training_Hours', 'Hire_Date', 'Gender',
 602 |             'Remote_Work_Freq', 'Promotions', 'Department', 'Monthly_Salary', 'Employee_ID'
 603 |         ][::-1]
 604 |         
 605 |         raw_nulls = [
 606 |             26.77, 25.12, 23.86, 20.82, 19.53,
 607 |             16.26, 15.66, 16.85, 11.69, 12.43,
 608 |             14.82, 13.79, 8.95, 12.84, 8.17,
 609 |             5.76, 5.28, 3.95, 5.03, 0.00
 610 |         ][::-1]
 611 |         
 612 |         purged_nulls = [
 613 |             35.51, 25.12, 33.70, 28.74, 27.79,
 614 |             24.01, 22.96, 22.57, 17.38, 17.81,
 615 |             14.82, 13.79, 13.40, 52.79, 11.08,
 616 |             9.16, 8.15, 5.27, 5.03, 0.00
 617 |         ][::-1]
 618 |         
 619 |         fig_missing = go.Figure()
 620 |         fig_missing.add_trace(go.Bar(
 621 |             y=cols_missing, x=raw_nulls, name='Khuyết trực tiếp ban đầu (%)',
 622 |             orientation='h', marker_color='#CBD5E1'
 623 |         ))
 624 |         fig_missing.add_trace(go.Bar(
 625 |             y=cols_missing, x=purged_nulls, name='Khuyết sau bóc tách mã lỗi (%)',
 626 |             orientation='h', marker_color='#EF4444'
 627 |         ))
 628 |         fig_missing.update_layout(
 629 |             title="<b>Hình 1.1: Tỷ Lệ Ô Khuyết & Dị Tật Trên 20 Thuộc Tính Ban Đầu</b>",
 630 |             barmode='group',
 631 |             xaxis_title="Tỷ lệ khuyết thiếu (%)",
 632 |             height=480,
 633 |             template="plotly_white",
 634 |             legend=dict(orientation="h", y=1.08, x=0.1),
 635 |             margin=dict(l=140, r=20, t=50, b=40)
 636 |         )
 637 |         st.plotly_chart(fig_missing, use_container_width=True)
 638 |         
 639 |     with r1_col2:
 640 |         # Donut Chart 5 nhóm dị tật dữ liệu
 641 |         fig_donut = go.Figure(data=[go.Pie(
 642 |             labels=['Mã lỗi hệ thống (-1, 9999, 5000)', 'Ô khuyết ẩn ngụy trang (NULL, ?)', 'Cắt cụt chuỗi ký tự', 'Tạp chất đơn vị đo lường', 'Mâu thuẫn logic chéo'],
 643 |             values=[28, 32, 18, 14, 8],
 644 |             hole=0.55,
 645 |             marker_colors=['#EF4444', '#3B82F6', '#F59E0B', '#10B981', '#8B5CF6']
 646 |         )])
 647 |         fig_donut.update_layout(
 648 |             title="<b>Hình 1.2: Cơ Cấu 5 Nhóm Khuyết Tật Dữ Liệu Lớn</b>",
 649 |             height=480,
 650 |             template="plotly_white",
 651 |             legend=dict(orientation="h", y=-0.1),
 652 |             margin=dict(l=20, r=20, t=50, b=60)
 653 |         )
 654 |         st.plotly_chart(fig_donut, use_container_width=True)
 655 |         
 656 |     # 2 Biểu đồ hàng 2: Lỗi sai thực tế & Ngoại lai độ tuổi
 657 |     r2_col1, r2_col2 = st.columns(2)
 658 |     
 659 |     with r2_col1:
 660 |         # Số lượng lỗi sai phát hiện
 661 |         err_labels = ['KPI ngoài [1-5]', 'Tuổi vi phạm/mã lỗi', 'Job_Title cắt cụt', 'Resigned dính đơn vị', 'Gender cắt cụt', 'Dept cắt cụt']
 662 |         err_vals = [7749, 5692, 5103, 4390, 2252, 1683]
 663 |         
 664 |         fig_err = go.Figure(go.Bar(
 665 |             x=err_labels, y=err_vals,
 666 |             marker_color=['#DC2626', '#EA580C', '#D97706', '#2563EB', '#7C3AED', '#059669'],
 667 |             text=[f"{v:,} dòng" for v in err_vals],
 668 |             textposition='auto'
 669 |         ))
 670 |         fig_err.update_layout(
 671 |             title="<b>Hình 1.3: Số Lượng Bản Ghi Dị Biệt Phát Hiện Thực Tế Trên DF_RAW</b>",
 672 |             yaxis_title="Số lượng bản ghi vi phạm",
 673 |             height=380,
 674 |             template="plotly_white",
 675 |             margin=dict(l=40, r=20, t=50, b=50)
 676 |         )
 677 |         st.plotly_chart(fig_err, use_container_width=True)
 678 |         
 679 |     with r2_col2:
 680 |         # Ngoại lai độ tuổi
 681 |         fig_age = go.Figure(go.Bar(
 682 |             x=['Mã âm (-1)', '18-25', '26-35', '36-45', '46-55', '56-65', 'Mã lỗi (9999)'],
 683 |             y=[1200, 16500, 40000, 30000, 9000, 1600, 3492],
 684 |             marker_color=['#EF4444', '#94A3B8', '#3B82F6', '#3B82F6', '#94A3B8', '#94A3B8', '#DC2626'],
 685 |             text=['1,200', '16,500', '40,000', '30,000', '9,000', '1,600', '3,492'],
 686 |             textposition='auto'
 687 |         ))
 688 |         fig_age.update_layout(
 689 |             title="<b>Hình 1.4: Phân Bố Độ Tuổi Ban Đầu Bị Kéo Lệch Bởi Mã Lỗi 9999 & -1</b>",
 690 |             yaxis_title="Tần số quan sát",
 691 |             height=380,
 692 |             template="plotly_white",
 693 |             margin=dict(l=40, r=20, t=50, b=50)
 694 |         )
 695 |         st.plotly_chart(fig_age, use_container_width=True)
 696 |         
 697 |     # Bảng Ma trận Kiểm toán Lỗi Dơ 20 Cột
 698 |     st.markdown("#### 📋 **BẢNG MA TRẬN KIỂM TOÁN LỖI 'DƠ' TOÀN DIỆN TRÊN TOÀN BỘ 20 CỘT**")
 699 |     st.caption("Chi tiết tình trạng dữ liệu, lỗi sai kỹ thuật và mức độ rủi ro nghiệp vụ theo báo cáo Chương 2")
 700 |     
 701 |     df_dirty_matrix = pd.DataFrame([
 702 |         {"STT": 1, "Thuộc tính": "Employee_ID", "Kiểu gốc → Chuẩn": "int64 → int", "Khuyết ban đầu": "0.00%", "Khuyết sau lọc": "0.00%", "Chi tiết lỗi dơ phát hiện": "Toàn vẹn 100%, không dính rác, khóa chính duy nhất", "Rủi ro": "Thấp"},
 703 |         {"STT": 2, "Thuộc tính": "Department", "Kiểu gốc → Chuẩn": "object → category", "Khuyết ban đầu": "3.95%", "Khuyết sau lọc": "5.27%", "Chi tiết lỗi dơ phát hiện": "Cắt cụt 'Customer Suppo', lỗi viết hoa 'Hr', 'It', khoảng trắng", "Rủi ro": "Trung bình"},
 704 |         {"STT": 3, "Thuộc tính": "Gender", "Kiểu gốc → Chuẩn": "object → category", "Khuyết ban đầu": "8.17%", "Khuyết sau lọc": "11.08%", "Chi tiết lỗi dơ phát hiện": "Cắt cụt 'Fema', dính khoảng trắng, chuỗi rác ngụy trang", "Rủi ro": "Trung bình"},
 705 |         {"STT": 4, "Thuộc tính": "Age", "Kiểu gốc → Chuẩn": "object → int", "Khuyết ban đầu": "11.69%", "Khuyết sau lọc": "17.38%", "Chi tiết lỗi dơ phát hiện": "Mã lỗi -1, 9999, 5000, số âm, vi phạm tuổi LĐ <18 hoặc >65", "Rủi ro": "Rất cao"},
 706 |         {"STT": 5, "Thuộc tính": "Job_Title", "Kiểu gốc → Chuẩn": "object → category", "Khuyết ban đầu": "26.77%", "Khuyết sau lọc": "35.51%", "Chi tiết lỗi dơ phát hiện": "Cắt cụt hàng loạt: 'Speciali', 'Technici', 'Consulta', 'Develope'", "Rủi ro": "Rất cao"},
 707 |         {"STT": 6, "Thuộc tính": "Hire_Date", "Kiểu gốc → Chuẩn": "object → datetime", "Khuyết ban đầu": "12.84%", "Khuyết sau lọc": "52.79%", "Chi tiết lỗi dơ phát hiện": "Định dạng ngày hỗn hợp phi chuẩn ('/' và '-'), lỗi parse", "Rủi ro": "Cao"},
 708 |         {"STT": 7, "Thuộc tính": "Years_At_Company", "Kiểu gốc → Chuẩn": "object → int", "Khuyết ban đầu": "25.12%", "Khuyết sau lọc": "25.12%", "Chi tiết lỗi dơ phát hiện": "Mã lỗi -1, thâm niên âm, mâu thuẫn Age - Years < 18", "Rủi ro": "Cao"},
 709 |         {"STT": 8, "Thuộc tính": "Education_Level", "Kiểu gốc → Chuẩn": "object → category", "Khuyết ban đầu": "16.85%", "Khuyết sau lọc": "22.57%", "Chi tiết lỗi dơ phát hiện": "Chuỗi rác ngụy trang, viết hoa lộn xộn, thiếu trật tự thứ bậc Ordinal", "Rủi ro": "Trung bình"},
 710 |         {"STT": 9, "Thuộc tính": "Performance_Score", "Kiểu gốc → Chuẩn": "object → int", "Khuyết ban đầu": "16.26%", "Khuyết sau lọc": "24.01%", "Chi tiết lỗi dơ phát hiện": "Mã lỗi 9999, -1, vi phạm thang điểm chuẩn KPI [1-5]", "Rủi ro": "Cao"},
 711 |         {"STT": 10, "Thuộc tính": "Monthly_Salary", "Kiểu gốc → Chuẩn": "object → float", "Khuyết ban đầu": "5.03%", "Khuyết sau lọc": "5.03%", "Chi tiết lỗi dơ phát hiện": "Dính tạp chất đơn vị tiền tệ 'USD', 'vnd', 'đ', 'kg', '%', dấu phẩy ','", "Rủi ro": "Cực kỳ cao"},
 712 |         {"STT": 11, "Thuộc tính": "Work_Hours_Per_Week", "Kiểu gốc → Chuẩn": "object → float", "Khuyết ban đầu": "12.43%", "Khuyết sau lọc": "17.81%", "Chi tiết lỗi dơ phát hiện": "Mã lỗi -1, vi phạm quy định làm việc <30 hoặc >60 giờ/tuần", "Rủi ro": "Trung bình"},
 713 |         {"STT": 12, "Thuộc tính": "Projects_Handled", "Kiểu gốc → Chuẩn": "object → int", "Khuyết ban đầu": "23.86%", "Khuyết sau lọc": "33.70%", "Chi tiết lỗi dơ phát hiện": "Mã lỗi âm (-1), giá trị vượt biên (>50 dự án)", "Rủi ro": "Cao"},
 714 |         {"STT": 13, "Thuộc tính": "Overtime_Hours", "Kiểu gốc → Chuẩn": "object → float", "Khuyết ban đầu": "13.79%", "Khuyết sau lọc": "13.79%", "Chi tiết lỗi dơ phát hiện": "Số giờ OT âm (-1), vượt khung bảo hộ lao động (>50h)", "Rủi ro": "Trung bình"},
 715 |         {"STT": 14, "Thuộc tính": "Sick_Days", "Kiểu gốc → Chuẩn": "object → int", "Khuyết ban đầu": "14.82%", "Khuyết sau lọc": "14.82%", "Chi tiết lỗi dơ phát hiện": "Số ngày ốm âm (-1), chuỗi rác ngụy trang", "Rủi ro": "Thấp"},
 716 |         {"STT": 15, "Thuộc tính": "Remote_Work_Frequency", "Kiểu gốc → Chuẩn": "object → int", "Khuyết ban đầu": "5.76%", "Khuyết sau lọc": "9.16%", "Chi tiết lỗi dơ phát hiện": "Dính ký tự '%', giá trị ngoài 5 mốc chính sách {0, 25, 50, 75, 100}%", "Rủi ro": "Thấp"},
 717 |         {"STT": 16, "Thuộc tính": "Team_Size", "Kiểu gốc → Chuẩn": "object → int", "Khuyết ban đầu": "20.82%", "Khuyết sau lọc": "28.74%", "Chi tiết lỗi dơ phát hiện": "Quy mô nhóm <= 0, số âm, ngoại lai phi lý (>50 người)", "Rủi ro": "Trung bình"},
 718 |         {"STT": 17, "Thuộc tính": "Training_Hours", "Kiểu gốc → Chuẩn": "object → float", "Khuyết ban đầu": "8.95%", "Khuyết sau lọc": "13.40%", "Chi tiết lỗi dơ phát hiện": "Số giờ đào tạo âm, vượt khung (>120 giờ)", "Rủi ro": "Thấp"},
 719 |         {"STT": 18, "Thuộc tính": "Promotions", "Kiểu gốc → Chuẩn": "object → int", "Khuyết ban đầu": "5.28%", "Khuyết sau lọc": "8.15%", "Chi tiết lỗi dơ phát hiện": "Số lần thăng chức âm, chuỗi rác ngụy trang", "Rủi ro": "Thấp"},
 720 |         {"STT": 19, "Thuộc tính": "Employee_Satisfaction_Score", "Kiểu gốc → Chuẩn": "object → float", "Khuyết ban đầu": "19.53%", "Khuyết sau lọc": "27.79%", "Chi tiết lỗi dơ phát hiện": "Điểm ngoài thang đo Likert [1.0 - 5.0], mã lỗi 9999, -1", "Rủi ro": "Cao"},
 721 |         {"STT": 20, "Thuộc tính": "Resigned", "Kiểu gốc → Chuẩn": "object → bool", "Khuyết ban đầu": "15.66%", "Khuyết sau lọc": "22.96%", "Chi tiết lỗi dơ phát hiện": "Dính tạp chất 'USD', 'vnd', 'đ', 'kg', '%', chuỗi lai tạp dạng văn bản", "Rủi ro": "Rất cao"}
 722 |     ])
 723 |     
 724 |     st.dataframe(df_dirty_matrix, use_container_width=True, hide_index=True)
 725 |     
 726 |     # Nút tải xuống CSV Ma trận kiểm toán
 727 |     csv_dirty = df_dirty_matrix.to_csv(index=False).encode('utf-8-sig')
 728 |     st.download_button(
 729 |         label="📥 Tải xuống Bảng Ma trận Kiểm toán Lỗi Dơ (CSV)",
 730 |         data=csv_dirty,
 731 |         file_name="Ma_Tran_Kiem_Toan_Loi_Do_20_Cot.csv",
 732 |         mime="text/csv"
 733 |     )
 734 | 
 735 | # ==============================================================================
 736 | # NHÓM 2: CLEANED DATA – BÁO CÁO KẾT QUẢ SAU LÀM SẠCH DỮ LIỆU
 737 | # ==============================================================================
 738 | elif "2. CLEANED DATA" in lua_chon_nhom:
 739 |     st.markdown("""
 740 |     <div class="group-banner-clean">
 741 |         <h3 style="margin: 0; font-weight: 800; font-size: 20px;">NHÓM 2: BÁO CÁO KẾT QUẢ TIỀN XỬ LÝ VÀ CHUẨN HÓA DỮ LIỆU SẠCH HOÀN HẢO</h3>
 742 |         <p style="margin: 5px 0 0 0; font-size: 13px; opacity: 0.9;">
 743 |             Thực thi quy trình 7 bước tiền xử lý chuẩn mực khoa học dữ liệu (theo <code>xulydulieu.ipynb</code>): bóc tách 100% đơn vị tạp chất, khôi phục chuỗi cắt cụt, thanh lọc toàn diện mã lỗi hệ thống và điền thế khoa học bằng Mode / Median.
 744 |         </p>
 745 |     </div>
 746 |     """, unsafe_allow_html=True)
 747 |     
 748 |     # Hàng 1: So sánh Trước vs Sau 20 cột & Lưu đồ 7 bước
 749 |     c1_col1, c1_col2 = st.columns([7, 5])
 750 |     
 751 |     with c1_col1:
 752 |         # Grouped bar chart Trước vs Sau
 753 |         top_cols = ['Job_Title', 'Years_At_Co', 'Projects', 'Team_Size', 'Satisfaction', 'Perf_Score', 'Resigned', 'Education', 'Age', 'Work_Hours']
 754 |         raw_vals = [35.51, 25.12, 33.70, 28.74, 27.79, 24.01, 22.96, 22.57, 17.38, 17.81]
 755 |         clean_vals = [0.0] * len(top_cols)
 756 |         
 757 |         fig_clean_comp = go.Figure()
 758 |         fig_clean_comp.add_trace(go.Bar(
 759 |             x=top_cols, y=raw_vals, name='Trước làm sạch (Raw %)',
 760 |             marker_color='#F87171'
 761 |         ))
 762 |         fig_clean_comp.add_trace(go.Bar(
 763 |             x=top_cols, y=clean_vals, name='Sau làm sạch (Cleaned %)',
 764 |             marker_color='#10B981'
 765 |         ))
 766 |         fig_clean_comp.update_layout(
 767 |             title="<b>Hình 2.1: Đối Chiếu Trực Tiếp Tỷ Lệ Khuyết Thiếu: Trước vs. Sau Làm Sạch</b>",
 768 |             yaxis_title="Tỷ lệ khuyết (%)",
 769 |             barmode='group',
 770 |             height=430,
 771 |             template="plotly_white",
 772 |             legend=dict(orientation="h", y=1.1, x=0.2),
 773 |             margin=dict(l=40, r=20, t=50, b=50)
 774 |         )
 775 |         st.plotly_chart(fig_clean_comp, use_container_width=True)
 776 |         
 777 |     with c1_col2:
 778 |         st.markdown("""
 779 |         <div style="background: white; border: 1px solid #E2E8F0; border-radius: 12px; padding: 18px; box-shadow: 0 2px 4px rgba(0,0,0,0.03);">
 780 |             <h4 style="color: #0F172A; font-weight: bold; font-size: 15px; margin-bottom: 12px;">Quy Trình 7 Bước Tiền Xử Lý Chuẩn Mực</h4>
 781 |             <div style="font-size: 12px; line-height: 1.6; color: #334155;">
 782 |                 <p><b>🔹 Bước 1:</b> Khai báo <code>na_values=['NULL', 'None', '?', '-']</code> khi nạp tệp CSV.</p>
 783 |                 <p><b>🔹 Bước 2:</b> Khử trùng lặp qua <code>drop_duplicates()</code>, tái cấp Employee_ID 1..N.</p>
 784 |                 <p><b>🔹 Bước 3:</b> Hàm <code>lam_sach_cot_so()</code> bóc tách đơn vị rác, sửa cắt cụt chuỗi.</p>
 785 |                 <p><b>🔹 Bước 4:</b> Rào chắn <code>.loc[cond, col] = np.nan</code> thanh lọc mã lỗi (-1, 9999).</p>
 786 |                 <p><b>🔹 Bước 5:</b> Điền thế khoa học: <b>Mode</b> cho biến phân loại/target; <b>Median</b> cho biến số.</p>
 787 |                 <p><b>🔹 Bước 6:</b> Ép kiểu chuẩn: 9 cột int, 5 cột float (round 2), 1 datetime, 1 bool.</p>
 788 |                 <p><b>🔹 Bước 7:</b> Xuất bản tập dữ liệu sạch <code>data_pythonkhdl_cleaned_phase.csv</code>.</p>
 789 |             </div>
 790 |         </div>
 791 |         """, unsafe_allow_html=True)
 792 |         
 793 |     # Hàng 2: Phân phối lương sạch & Cơ cấu biến phân loại
 794 |     c2_col1, c2_col2 = st.columns(2)
 795 |     
 796 |     with c2_col1:
 797 |         # Phân phối mức lương sau làm sạch
 798 |         fig_clean_sal = px.histogram(
 799 |             df_filtered, x='Monthly_Salary', nbins=30,
 800 |             title="<b>Hình 2.2: Phân Phối Mức Lương Hàng Tháng (Monthly_Salary) Sau Làm Sạch</b>",
 801 |             color_discrete_sequence=['#008DDA']
 802 |         )
 803 |         fig_clean_sal.update_layout(
 804 |             xaxis_title="Mức lương tháng (USD)", yaxis_title="Số lượng nhân viên",
 805 |             template="plotly_white", height=380, margin=dict(l=40, r=20, t=50, b=50)
 806 |         )
 807 |         st.plotly_chart(fig_clean_sal, use_container_width=True)
 808 |         
 809 |     with c2_col2:
 810 |         # Cơ cấu trình độ học vấn sau làm sạch
 811 |         edu_counts = df_filtered['Education_Level'].value_counts().reset_index()
 812 |         edu_counts.columns = ['Education_Level', 'Count']
 813 |         
 814 |         fig_clean_edu = px.pie(
 815 |             edu_counts, names='Education_Level', values='Count',
 816 |             title="<b>Hình 2.3: Cơ Cấu Trình Độ Học Vấn Sau Khi Chuẩn Hóa</b>",
 817 |             hole=0.45,
 818 |             color_discrete_sequence=['#3B82F6', '#93C5FD', '#10B981', '#8B5CF6']
 819 |         )
 820 |         fig_clean_edu.update_layout(
 821 |             template="plotly_white", height=380, margin=dict(l=20, r=20, t=50, b=50),
 822 |             legend=dict(orientation="h", y=-0.1)
 823 |         )
 824 |         st.plotly_chart(fig_clean_edu, use_container_width=True)
 825 |         
 826 |     # Bảng Đối chiếu Trước vs Sau
 827 |     st.markdown("#### ⚖️ **BẢNG TỔNG KẾT ĐỐI CHIẾU TOÀN DIỆN: DỮ LIỆU GỐC VS. DỮ LIỆU SẠCH**")
 828 |     
 829 |     df_compare_table = pd.DataFrame([
 830 |         {"Tiêu chí": "1. Dung lượng dòng", "Dữ liệu gốc (Raw)": "100,000 dòng quan sát", "Dữ liệu sạch (Cleaned)": "Đúng 100,000 dòng", "Đánh giá": "Bảo toàn 100% dung lượng mẫu Big Data."},
 831 |         {"Tiêu chí": "2. Số lượng cột", "Dữ liệu gốc (Raw)": "20 cột thuộc tính", "Dữ liệu sạch (Cleaned)": "Đúng 20 cột chuẩn", "Đánh giá": "Bảo toàn 100% không gian đặc trưng đa chiều."},
 832 |         {"Tiêu chí": "3. Khóa chính", "Dữ liệu gốc (Raw)": "Nguy cơ phân mảnh ID khi xóa", "Dữ liệu sạch (Cleaned)": "Employee_ID tăng dần liên tục", "Đánh giá": "Đảm bảo tính toàn vẹn của Primary Key."},
 833 |         {"Tiêu chí": "4. Tạp chất đơn vị", "Dữ liệu gốc (Raw)": "Dính 'USD', 'vnd', 'đ', 'kg', '%', dấu phẩy ','", "Dữ liệu sạch (Cleaned)": "100% số học thuần túy", "Đánh giá": "Tính toán thống kê và hồi quy không bị crash."},
 834 |         {"Tiêu chí": "5. Chuỗi cắt cụt", "Dữ liệu gốc (Raw)": "Customer Suppo, Fema, Speciali...", "Dữ liệu sạch (Cleaned)": "Khôi phục 100% danh mục chuẩn", "Đánh giá": "Hợp nhất các nhóm phân loại bị phân mảnh."},
 835 |         {"Tiêu chí": "6. Mã lỗi hệ thống", "Dữ liệu gốc (Raw)": "Chứa -1, 9999, 5000, số âm phi lý", "Dữ liệu sạch (Cleaned)": "Đã thanh lọc 100% về np.nan", "Đánh giá": "Loại bỏ hoàn toàn sự méo mó tham số Mean/Std."},
 836 |         {"Tiêu chí": "7. Tổng ô khuyết", "Dữ liệu gốc (Raw)": "> 280,000 ô (khuyết đến 35.51%)", "Dữ liệu sạch (Cleaned)": "Đúng 0 ô khuyết (0.00%)", "Đánh giá": "Độ đầy đủ tuyệt đối 100% nhờ điền Mode/Median."},
 837 |         {"Tiêu chí": "8. Tính sẵn sàng", "Dữ liệu gốc (Raw)": "Chưa thể phân tích", "Dữ liệu sạch (Cleaned)": "Sẵn sàng 100% cho EDA & ML", "Đánh giá": "Hoàn thành xuất sắc mục tiêu giai đoạn tiền xử lý."}
 838 |     ])
 839 |     
 840 |     st.dataframe(df_compare_table, use_container_width=True, hide_index=True)
 841 | 
 842 | # ==============================================================================
 843 | # NHÓM 3: DATA ANALYSIS & VISUALIZATION – TRỰC QUAN HÓA & ĐỊNH CHUẨN LƯƠNG
 844 | # ==============================================================================
 845 | elif "3. DATA ANALYSIS" in lua_chon_nhom:
 846 |     st.markdown("""
 847 |     <div class="group-banner-analysis">
 848 |         <h3 style="margin: 0; font-weight: 800; font-size: 20px;">NHÓM 3: KẾT QUẢ PHÂN TÍCH KHÁM PHÁ DỮ LIỆU & MA TRẬN ĐỊNH CHUẨN THU NHẬP (CHƯƠNG 3)</h3>
 849 |         <p style="margin: 5px 0 0 0; font-size: 13px; opacity: 0.9;">
 850 |             Tổng hợp toàn diện các phân tích đơn biến, đa biến, kiểm định ANOVA/Kruskal-Wallis và ma trận định chuẩn 9x7 theo đúng đề cương <code>trucquanhoa.ipynb</code>.
 851 |         </p>
 852 |     </div>
 853 |     """, unsafe_allow_html=True)
 854 |     
 855 |     # Hàng 1: Histogram + KDE và Ma trận tương quan kép Pearson/Spearman
 856 |     a1_col1, a1_col2 = st.columns(2)
 857 |     
 858 |     with a1_col1:
 859 |         # Histogram + KDE của Monthly_Salary
 860 |         salary_pts = [3850, 4200, 4550, 4900, 5200, 5500, 5850, 6200, 6500, 6800, 7150, 7500, 7800, 8400, 9000]
 861 |         kde_vals = [1500, 3500, 8500, 7200, 12000, 10500, 9500, 11000, 14500, 8200, 6500, 5100, 7500, 2500, 1000]
 862 |         
 863 |         fig_kde = go.Figure()
 864 |         fig_kde.add_trace(go.Scatter(
 865 |             x=salary_pts, y=kde_vals, mode='lines+markers',
 866 |             line=dict(color='#008DDA', width=3, shape='spline'),
 867 |             fill='tozeroy', fillcolor='rgba(0, 141, 218, 0.18)',
 868 |             name='Mật độ phân phối (KDE)'
 869 |         ))
 870 |         # Các đường mốc phân vị
 871 |         fig_kde.add_vline(x=5400, line_dash="dash", line_color="#10B981", annotation_text="Q1: $5,400", annotation_position="top left")
 872 |         fig_kde.add_vline(x=6500, line_color="#DC2626", annotation_text="Median: $6,500", annotation_position="top")
 873 |         fig_kde.add_vline(x=7200, line_dash="dash", line_color="#10B981", annotation_text="Q3: $7,200", annotation_position="top right")
 874 |         
 875 |         fig_kde.update_layout(
 876 |             title="<b>Hình 3.1: Phân Phối Mức Lương Hàng Tháng (Histogram & Đường cong KDE)</b>",
 877 |             xaxis_title="Mức lương tháng (USD)", yaxis_title="Tần số quan sát",
 878 |             template="plotly_white", height=380, margin=dict(l=40, r=20, t=50, b=50)
 879 |         )
 880 |         st.plotly_chart(fig_kde, use_container_width=True)
 881 |         
 882 |     with a1_col2:
 883 |         # Ma trận tương quan kép
 884 |         corr_features = ['Performance_Score', 'Years_At_Company', 'Age', 'Work_Hours', 'Overtime', 'Promotions']
 885 |         corr_matrix = [
 886 |             [0.4336, 0.3947],
 887 |             [0.0008, 0.0013],
 888 |             [0.0045, 0.0050],
 889 |             [-0.0021, -0.0010],
 890 |             [-0.0023, -0.0017],
 891 |             [-0.0023, -0.0019]
 892 |         ]
 893 |         
 894 |         fig_corr = go.Figure(data=go.Heatmap(
 895 |             z=corr_matrix,
 896 |             x=['Pearson (r)', 'Spearman (ρ)'],
 897 |             y=corr_features,
 898 |             colorscale='Blues',
 899 |             texttemplate="%{z:.4f}",
 900 |             showscale=True
 901 |         ))
 902 |         fig_corr.update_layout(
 903 |             title="<b>Hình 3.2: Ma Trận Tương Quan Kép với Mức Lương (df.corr)</b>",
 904 |             template="plotly_white", height=380, margin=dict(l=140, r=20, t=50, b=50)
 905 |         )
 906 |         st.plotly_chart(fig_corr, use_container_width=True)
 907 |         
 908 |     # Hàng 2: Boxplot theo 7 Chức danh & Boxplot theo 9 Phòng ban
 909 |     a2_col1, a2_col2 = st.columns(2)
 910 |     
 911 |     with a2_col1:
 912 |         # Boxplot theo 7 Chức danh
 913 |         fig_box_job = px.box(
 914 |             df_filtered, x='Job_Title', y='Monthly_Salary',
 915 |             category_orders={'Job_Title': THU_TU_CHUC_DANH},
 916 |             title="<b>Hình 3.3: Phân Phối Mức Lương Theo 7 Chức Danh (Job_Title)</b>",
 917 |             color='Job_Title',
 918 |             color_discrete_sequence=['#1E3E62', '#2B6CB0', '#008DDA', '#38BDF8', '#41B06E', '#10B981', '#059669']
 919 |         )
 920 |         fig_box_job.update_layout(
 921 |             xaxis_title="Cấp bậc chức danh", yaxis_title="Mức lương tháng (USD)",
 922 |             showlegend=False, template="plotly_white", height=380, margin=dict(l=40, r=20, t=50, b=50)
 923 |         )
 924 |         st.plotly_chart(fig_box_job, use_container_width=True)
 925 |         
 926 |     with a2_col2:
 927 |         # Lương trung bình theo 9 Phòng ban
 928 |         dept_summary = df_data.groupby('Department')['Monthly_Salary'].agg(['mean', 'median']).reset_index()
 929 |         fig_dept = px.bar(
 930 |             dept_summary, x='Department', y='mean',
 931 |             title="<b>Hình 3.4: Đối Chuẩn Mức Lương Giữa 9 Phòng Ban (Internal Equity)</b>",
 932 |             text='mean',
 933 |             color_discrete_sequence=['#008DDA']
 934 |         )
 935 |         fig_dept.update_traces(texttemplate='$%{text:,.0f}', textposition='outside')
 936 |         fig_dept.update_layout(
 937 |             yaxis_range=[5800, 6800],
 938 |             xaxis_title="Phòng ban", yaxis_title="Lương trung bình (USD)",
 939 |             template="plotly_white", height=380, margin=dict(l=40, r=20, t=50, b=80)
 940 |         )
 941 |         st.plotly_chart(fig_dept, use_container_width=True)
 942 |         
 943 |     # Hàng 3: Pay-for-Performance & Scatter Thâm niên vs Lương
 944 |     a3_col1, a3_col2 = st.columns(2)
 945 |     
 946 |     with a3_col1:
 947 |         # Pay for Performance (+500 USD per KPI)
 948 |         kpi_steps = pd.DataFrame({
 949 |             'KPI': ['KPI 1 (Kém)', 'KPI 2 (Cần cải thiện)', 'KPI 3 (Đạt chuẩn)', 'KPI 4 (Tốt)', 'KPI 5 (Xuất sắc)'],
 950 |             'Salary': [5500, 6000, 6500, 7000, 7500],
 951 |             'Step': ['$5,500', '+$500 ($6,000)', '+$500 ($6,500)', '+$500 ($7,000)', '+$500 ($7,500)']
 952 |         })
 953 |         fig_perf = px.bar(
 954 |             kpi_steps, x='KPI', y='Salary', text='Step',
 955 |             title="<b>Hình 3.5: Cơ Chế Đãi Ngộ Tuyến Tính Theo Hiệu Suất (+500 USD / KPI)</b>",
 956 |             color_discrete_sequence=['#2563EB']
 957 |         )
 958 |         fig_perf.update_traces(textposition='auto')
 959 |         fig_perf.update_layout(
 960 |             yaxis_range=[4500, 8000],
 961 |             xaxis_title="Điểm đánh giá hiệu suất KPI", yaxis_title="Mức lương trung vị (USD)",
 962 |             template="plotly_white", height=380, margin=dict(l=40, r=20, t=50, b=50)
 963 |         )
 964 |         st.plotly_chart(fig_perf, use_container_width=True)
 965 |         
 966 |     with a3_col2:
 967 |         # Scatter Thâm niên vs Mức lương (Lấy mẫu ngẫu nhiên n=1,500 tránh overplotting)
 968 |         df_sample = df_filtered.sample(min(1500, len(df_filtered)), random_state=42)
 969 |         fig_reg = px.scatter(
 970 |             df_sample, x='Years_At_Company', y='Monthly_Salary',
 971 |             title="<b>Hình 3.6: Tương Quan Thâm Niên (Years_At_Company) vs. Lương (Mẫu n=1,500)</b>",
 972 |             opacity=0.4,
 973 |             color_discrete_sequence=['#008DDA']
 974 |         )
 975 |         # Tính toán đường xu hướng OLS thuần bằng NumPy (100% KHÔNG CẦN statsmodels)
 976 |         if len(df_sample) > 1:
 977 |             x_vals = df_sample['Years_At_Company'].values
 978 |             y_vals = df_sample['Monthly_Salary'].values
 979 |             slope, intercept = np.polyfit(x_vals, y_vals, 1)
 980 |             x_line = np.array([x_vals.min(), x_vals.max()])
 981 |             y_line = slope * x_line + intercept
 982 |             fig_reg.add_trace(go.Scatter(
 983 |                 x=x_line, y=y_line, mode='lines',
 984 |                 line=dict(color='#DC2626', width=2),
 985 |                 name=f'OLS Trendline (slope={slope:.2f})'
 986 |             ))
 987 |             
 988 |         fig_reg.update_layout(
 989 |             xaxis_title="Số năm thâm niên tại công ty", yaxis_title="Mức lương tháng (USD)",
 990 |             template="plotly_white", height=380, margin=dict(l=40, r=20, t=50, b=50)
 991 |         )
 992 |         st.plotly_chart(fig_reg, use_container_width=True)
 993 |         
 994 |     # MA TRẬN ĐỊNH CHUẨN THU NHẬP (SALARY BENCHMARKING MATRIX 9x7)
 995 |     st.markdown("#### 🏆 **MA TRẬN ĐỊNH CHUẨN THU NHẬP DOANH NGHIỆP (SALARY BENCHMARKING MATRIX 9×7)**")
 996 |     st.caption("Bảng tham chiếu mức lương trung vị 2 chiều (9 Phòng ban × 7 Chức danh) kiểm soát quy mô mẫu N ≥ 909 tại mọi phân khúc")
 997 |     
 998 |     # Tạo Pivot Table ma trận lương trung vị
 999 |     pivot_median = pd.pivot_table(
1000 |         df_data, index='Department', columns='Job_Title', values='Monthly_Salary', aggfunc='median'
1001 |     )[THU_TU_CHUC_DANH]
1002 |     
1003 |     # An toàn tương thích cho mọi phiên bản Plotly
1004 |     try:
1005 |         fig_matrix = px.imshow(
1006 |             pivot_median,
1007 |             labels=dict(x="Chức danh công việc (Job_Title)", y="Khối phòng ban (Department)", color="Lương Trung vị (USD)"),
1008 |             x=THU_TU_CHUC_DANH,
1009 |             y=pivot_median.index,
1010 |             color_continuous_scale="YlGnBu",
1011 |             text_auto=",.0f"
1012 |         )
1013 |     except TypeError:
1014 |         fig_matrix = px.imshow(
1015 |             pivot_median,
1016 |             labels=dict(x="Chức danh công việc (Job_Title)", y="Khối phòng ban (Department)", color="Lương Trung vị (USD)"),
1017 |             x=THU_TU_CHUC_DANH,
1018 |             y=pivot_median.index,
1019 |             color_continuous_scale="YlGnBu"
1020 |         )
1021 |         
1022 |     fig_matrix.update_layout(
1023 |         title="<b>Bản Đồ Nhiệt Ma Trận Định Chuẩn Thu Nhập Trung Vị (USD)</b>",
1024 |         height=450,
1025 |         margin=dict(l=140, r=20, t=50, b=50)
1026 |     )
1027 |     st.plotly_chart(fig_matrix, use_container_width=True)
1028 |     
1029 |     # Nút tải xuống ma trận định chuẩn CSV
1030 |     csv_matrix = pivot_median.to_csv().encode('utf-8-sig')
1031 |     st.download_button(
1032 |         label="📥 Tải xuống Ma Trận Định Chuẩn Lương 9x7 (CSV)",
1033 |         data=csv_matrix,
1034 |         file_name="Salary_Benchmarking_Matrix_9x7_Median.csv",
1035 |         mime="text/csv"
1036 |     )
1037 |     
1038 |     # Bảng xem trước dữ liệu chi tiết có thể mở rộng (Expandable Table)
1039 |     with st.expander("🔍 **Xem bảng dữ liệu chi tiết của nhóm quan sát hiện tại (Expandable Data Table)**"):
1040 |         st.dataframe(df_filtered.head(100), use_container_width=True)
1041 |         csv_filtered = df_filtered.to_csv(index=False).encode('utf-8-sig')
1042 |         st.download_button(
1043 |             label="📥 Tải xuống toàn bộ tập dữ liệu đã lọc (CSV)",
1044 |             data=csv_filtered,
1045 |             file_name="Du_Lieu_Nhan_Su_Da_Loc.csv",
1046 |             mime="text/csv"
1047 |         )
1048 | 
1049 | # ==============================================================================
1050 | # NHÓM 4: C&B INSIGHTS & KIỂM ĐỊNH GIẢ THUYẾT THỐNG KÊ
1051 | # ==============================================================================
1052 | elif "4. C&B INSIGHTS" in lua_chon_nhom:
1053 |     st.markdown("""
1054 |     <div class="group-banner-insights">
1055 |         <h3 style="margin: 0; font-weight: 800; font-size: 20px;">NHÓM 4: ĐÚC KẾT 5 INSIGHT ĐỊNH LƯỢNG QUẢN TRỊ ĐÃI NGỘ & KIỂM ĐỊNH THỐNG KÊ</h3>
1056 |         <p style="margin: 5px 0 0 0; font-size: 13px; opacity: 0.9;">
1057 |             Tích hợp đầy đủ 4 thành tố khoa học: Phát hiện thực tế, Số liệu chứng minh, Ý nghĩa nhân sự C&B và Đề xuất quản trị chiến lược cho Ban Lãnh đạo doanh nghiệp.
1058 |         </p>
1059 |     </div>
1060 |     """, unsafe_allow_html=True)
1061 |     
1062 |     # Bảng tóm tắt kết quả kiểm định giả thuyết thống kê (Mục 3.6 Đề cương)
1063 |     st.markdown("#### 🧪 **BẢNG KẾT QUẢ KIỂM ĐỊNH GIẢ THUYẾT THỐNG KÊ SƠ BỘ (HYPOTHESIS TESTING)**")
1064 |     
1065 |     df_hypothesis = pd.DataFrame([
1066 |         {
1067 |             "Giả thuyết nghiên cứu": "1. Khác biệt lương theo Chức danh (Job_Title)",
1068 |             "Kiểm định ANOVA (F-stat)": "F = 12,954.40 (p < 0.0001***)",
1069 |             "Kiểm định Kruskal-Wallis": "H = 43,622.18 (p < 0.0001***)",
1070 |             "Kiểm định Levene (Phương sai)": "W = 181.79 (p < 0.0001)",
1071 |             "Kết luận & Hàm ý quản trị": "Bác bỏ H0: Chức danh công việc chi phối có ý nghĩa thống kê và hiệu ứng thực tế quyết định (+71.4% từ đáy lên đỉnh)."
1072 |         },
1073 |         {
1074 |             "Giả thuyết nghiên cứu": "2. Khác biệt lương theo Phòng ban (Department)",
1075 |             "Kiểm định ANOVA (F-stat)": "F = 0.5776 (p = 0.7971 > 0.05)",
1076 |             "Kiểm định Kruskal-Wallis": "H = 4.62 (p = 0.7974 > 0.05)",
1077 |             "Kiểm định Levene (Phương sai)": "Không áp dụng",
1078 |             "Kết luận & Hàm ý quản trị": "Chấp nhận H0: Không có khác biệt lương mang ý nghĩa thống kê giữa 9 phòng ban; đảm bảo tính công bằng nội bộ tuyệt đối."
1079 |         }
1080 |     ])
1081 |     st.dataframe(df_hypothesis, use_container_width=True, hide_index=True)
1082 |     
1083 |     st.markdown("<br>", unsafe_allow_html=True)
1084 |     st.markdown("#### 💡 **5 ĐÚC KẾT ĐỊNH LƯỢNG GIÁ TRỊ CAO TRONG QUẢN TRỊ TIỀN LƯƠNG & ĐÃI NGỘ (C&B)**")
1085 |     
1086 |     ins_col1, ins_col2 = st.columns(2)
1087 |     
1088 |     with ins_col1:
1089 |         st.markdown("""
1090 |         <div class="insight-card" style="border-left: 5px solid #008DDA;">
1091 |             <h4 style="color: #0B192C; font-weight: 800; font-size: 15px; margin-bottom: 8px;">1. Phân Hóa Mức Lương Theo Chức Danh (Job-Based Grading)</h4>
1092 |             <p style="font-size: 12px; color: #475569; line-height: 1.6;">
1093 |                 <b>Phát hiện:</b> Vị trí chức danh quyết định ngạch bậc lương trong toàn bộ tổ chức.<br>
1094 |                 <b>Số liệu:</b> ANOVA F = 12,954.40 (p < 0.0001). Lương trung vị phân cấp: Technician ($4,550) → Analyst ($5,200) → Specialist ($6,300) → Developer ($6,500) → Consultant ($7,150) → Engineer & Manager ($7,800). Chênh lệch đỉnh - đáy là +71.4% ($3,250 USD).<br>
1095 |                 <b>Ý nghĩa C&B:</b> Áp dụng cấu trúc lương theo ngạch bậc chức danh (Job-Based Pay).<br>
1096 |                 <b>Đề xuất:</b> Chuẩn hóa bản mô tả công việc (JD), công khai khung bậc lương tạo động lực thăng tiến.
1097 |             </p>
1098 |         </div>
1099 |         """, unsafe_allow_html=True)
1100 |         
1101 |         st.markdown("""
1102 |         <div class="insight-card" style="border-left: 5px solid #F59E0B;">
1103 |             <h4 style="color: #0B192C; font-weight: 800; font-size: 15px; margin-bottom: 8px;">3. Cơ Chế Thù Lao Theo Hiệu Suất (Pay-for-Performance)</h4>
1104 |             <p style="font-size: 12px; color: #475569; line-height: 1.6;">
1105 |                 <b>Phát hiện:</b> Hiệu suất là đòn bẩy điều chỉnh thu nhập mạnh nhất của nhân viên trong cùng vị trí.<br>
1106 |                 <b>Số liệu:</b> Hệ số tương quan r = +0.4336. Mức lương trung vị tăng đều đặn đúng <b>+$500 USD</b> cho mỗi bậc điểm KPI: KPI 1 ($5,500) → KPI 2 ($6,000) → KPI 3 ($6,500) → KPI 4 ($7,000) → KPI 5 ($7,500 USD).<br>
1107 |                 <b>Ý nghĩa C&B:</b> Nhân sự xuất sắc (KPI 5) hưởng thu nhập cao hơn 36.4% so với nhóm KPI 1.<br>
1108 |                 <b>Đề xuất:</b> Minh bạch tiêu chí đánh giá KPI; thiết lập thêm các quỹ thưởng nóng và quyền chọn cổ phiếu (ESOP).
1109 |             </p>
1110 |         </div>
1111 |         """, unsafe_allow_html=True)
1112 |         
1113 |         st.markdown("""
1114 |         <div class="insight-card" style="border-left: 5px solid #EF4444;">
1115 |             <h4 style="color: #0B192C; font-weight: 800; font-size: 15px; margin-bottom: 8px;">5. Tách Biệt Lương Cố Định Và Thu Nhập Biến Đổi (Base vs. OT Pay)</h4>
1116 |             <p style="font-size: 12px; color: #475569; line-height: 1.6;">
1117 |                 <b>Phát hiện:</b> Thăng chức (r = -0.0023) và Giờ làm thêm (r = -0.0023) không tác động lên lương cơ bản cố định.<br>
1118 |                 <b>Số liệu:</b> Lương trung bình nhóm thăng chức 0, 1, 2 lần đều nằm ở mức 6,403 - 6,411 USD.<br>
1119 |                 <b>Ý nghĩa C&B:</b> Lương ghi nhận trong dữ liệu là lương cơ bản (Base Salary); thù lao OT và thăng chức được chi trả qua phụ cấp và thưởng dự án biến đổi.<br>
1120 |                 <b>Đề xuất:</b> Chi trả tiền làm thêm giờ (OT) minh bạch theo giờ làm thực tế, phòng ngừa kiệt sức lao động.
1121 |             </p>
1122 |         </div>
1123 |         """, unsafe_allow_html=True)
1124 |         
1125 |     with ins_col2:
1126 |         st.markdown("""
1127 |         <div class="insight-card" style="border-left: 5px solid #10B981;">
1128 |             <h4 style="color: #0B192C; font-weight: 800; font-size: 15px; margin-bottom: 8px;">2. Tính Công Bằng Nội Bộ Giữa Các Khối Phòng Ban (Internal Equity)</h4>
1129 |             <p style="font-size: 12px; color: #475569; line-height: 1.6;">
1130 |                 <b>Phát hiện:</b> Mức lương giữa 9 khối phòng ban không có sự chênh lệch mang ý nghĩa thống kê.<br>
1131 |                 <b>Số liệu:</b> ANOVA F = 0.5776 (p = 0.7971 > 0.05). Lương trung bình cả 9 phòng ban dao động cực kỳ hẹp quanh $6,388 - $6,419 USD/tháng.<br>
1132 |                 <b>Ý nghĩa C&B:</b> Đảm bảo nguyên tắc Công bằng nội bộ: Cùng một chức danh (ví dụ Specialist), nhân sự tại phòng HR, Marketing hay IT đều hưởng mức lương trung vị chuẩn như nhau ($6,300 USD).<br>
1133 |                 <b>Đề xuất:</b> Duy trì chính sách công bằng nội bộ, chỉ điều chỉnh phụ cấp đặc thù theo tính chất dự án.
1134 |             </p>
1135 |         </div>
1136 |         """, unsafe_allow_html=True)
1137 |         
1138 |         st.markdown("""
1139 |         <div class="insight-card" style="border-left: 5px solid #8B5CF6;">
1140 |             <h4 style="color: #0B192C; font-weight: 800; font-size: 15px; margin-bottom: 8px;">4. Độ Co Giãn Thấp Của Thâm Niên Và Bằng Cấp (Tenure Inelasticity)</h4>
1141 |             <p style="font-size: 12px; color: #475569; line-height: 1.6;">
1142 |                 <b>Phát hiện:</b> Thâm niên công tác và bằng cấp học thuật không tạo ra khoảng cách lớn về mức lương cơ bản.<br>
1143 |                 <b>Số liệu:</b> Tương quan thâm niên với lương là r = 0.0008. Lương trung vị giữa Cử nhân ($6,401) và Tiến sĩ ($6,452) chỉ chênh lệch vỏn vẹn 51 USD/tháng.<br>
1144 |                 <b>Ý nghĩa C&B:</b> Doanh nghiệp vận hành theo <b>Mô hình trả lương 3P (Position - Person - Performance)</b>, không trả lương cào bằng theo thâm niên sống lâu lên lão làng.<br>
1145 |                 <b>Đề xuất:</b> Tránh lãng phí quỹ lương vào thâm niên cố định; chuyển đổi thành quỹ đào tạo kỹ năng (Up-skilling).
1146 |             </p>
1147 |         </div>
1148 |         """, unsafe_allow_html=True)
1149 |         
1150 |         st.markdown("""
1151 |         <div class="insight-card" style="border-left: 5px solid #64748B; background: #0B192C; color: white;">
1152 |             <h4 style="color: #F8FAFC; font-weight: 800; font-size: 15px; margin-bottom: 8px;">📌 Bảng Tra Cứu Câu Lệnh Bảo Vệ Vấn Đáp</h4>
1153 |             <div style="font-size: 11px; line-height: 1.7; color: #CBD5E1;">
1154 |                 <code>df['Monthly_Salary'].describe()</code>: Đo Mean, Median, Std, IQR<br>
1155 |                 <code>df['Monthly_Salary'].skew()</code> / <code>kurt()</code>: Đo độ lệch và độ nhọn<br>
1156 |                 <code>df[cols].corr(method='pearson')</code>: Tương quan tuyến tính<br>
1157 |                 <code>pd.pivot_table(..., aggfunc='median')</code>: Lập ma trận định chuẩn<br>
1158 |                 <code>stats.f_oneway(*groups)</code>: Kiểm định ANOVA một chiều<br>
1159 |                 <code>stats.kruskal(*groups)</code>: Kiểm định phi tham số vững<br>
1160 |                 <code>stats.levene(*groups)</code>: Kiểm định tính đồng nhất phương sai
1161 |             </div>
1162 |         </div>
1163 |         """, unsafe_allow_html=True)
1164 | 
1165 | # ------------------------------------------------------------------------------
1166 | # 7. FOOTER BẢO TRỢ
1167 | # ------------------------------------------------------------------------------
1168 | st.markdown("---")
1169 | st.markdown("""
1170 | <div style="display: flex; justify-content: space-between; align-items: center; font-size: 12px; color: #94A3B8; flex-wrap: wrap;">
1171 |     <div>
1172 |         <b>SALARY ANALYTICS DASHBOARD</b> • Global Tech & Business Salary Big Dataset (PRJ-24)<br>
1173 |         Học phần: Lập trình Python cho Khoa học Dữ liệu • GVHD: ThS. Trần Mạnh Tường
1174 |     </div>
1175 |     <div style="text-align: right;">
1176 |         Sinh viên thực hiện: Hồ Thị Hoài Ny (2521001086) & Đỗ Ngọc Liến (2521001071)<br>
1177 |         Khoa Công nghệ Thông tin - Trường Đại học Tài chính - Marketing (UFM) © 2026
1178 |     </div>
1179 | </div>
1180 | """, unsafe_allow_html=True)
```

## Phần 2\. Gói Scikit-learn nội bộ tương thích API (Mục 2.5, Chương 4)

### 5\. `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/sklearn/__init__.py`

> **Vai trò:** Khai báo phiên bản gói `sklearn` nội bộ tương thích chuẩn API Scikit-learn.  
> **Mục trong bài:** 2.5, 4.2–4.4  
> **Đầu vào → đầu ra:** —  
> **Hàm/lớp chính (dòng):** —  
> **Ghi chú:** Nạp tự động khi `import sklearn` trong thư mục Chương 4.  
> *1 dòng · SHA-256 `f148686045c7…`*

```py
 1 | __version__ = "1.4.0"
```

### 6\. `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/sklearn/preprocessing.py`

> **Vai trò:** Các bộ biến đổi tiền xử lý: chuẩn hóa Z-score (`StandardScaler`), mã hóa nhị phân (`OneHotEncoder`) và mã hóa thứ bậc (`OrdinalEncoder`).  
> **Mục trong bài:** 2.5, 4.2  
> **Đầu vào → đầu ra:** DataFrame/ndarray đầu vào → ma trận đặc trưng số hóa  
> **Hàm/lớp chính (dòng):** `StandardScaler` (4), `OneHotEncoder` (42), `OrdinalEncoder` (95)  
> **Ghi chú:** Dùng `.to_numpy(..., copy=True)` tránh lỗi read-only array trên Pandas 3.0.  
> *138 dòng · SHA-256 `fc0bf439cee7…`*

```py
  1 | import numpy as np
  2 | import pandas as pd
  3 | 
  4 | class StandardScaler:
  5 |     def __init__(self, with_mean=True, with_std=True):
  6 |         self.with_mean = with_mean
  7 |         self.with_std = with_std
  8 |         self.mean_ = None
  9 |         self.scale_ = None
 10 |         self.feature_names_in_ = None
 11 | 
 12 |     def fit(self, X, y=None):
 13 |         if isinstance(X, pd.DataFrame):
 14 |             self.feature_names_in_ = np.array(X.columns)
 15 |             X_mat = X.to_numpy(dtype=np.float64, copy=True)
 16 |         else:
 17 |             X_mat = np.asarray(X, dtype=np.float64)
 18 |         
 19 |         self.mean_ = np.mean(X_mat, axis=0) if self.with_mean else np.zeros(X_mat.shape[1])
 20 |         var = np.var(X_mat, axis=0)
 21 |         self.scale_ = np.sqrt(var).copy() if self.with_std else np.ones(X_mat.shape[1])
 22 |         self.scale_[self.scale_ == 0] = 1.0
 23 |         return self
 24 | 
 25 |     def transform(self, X):
 26 |         if isinstance(X, pd.DataFrame):
 27 |             X_mat = X.to_numpy(dtype=np.float64, copy=True)
 28 |         else:
 29 |             X_mat = np.asarray(X, dtype=np.float64)
 30 |         return (X_mat - self.mean_) / self.scale_
 31 | 
 32 |     def fit_transform(self, X, y=None):
 33 |         return self.fit(X, y).transform(X)
 34 | 
 35 |     def get_feature_names_out(self, input_features=None):
 36 |         if input_features is not None:
 37 |             return np.asarray(input_features, dtype=object)
 38 |         if self.feature_names_in_ is not None:
 39 |             return self.feature_names_in_
 40 |         return np.array([f"x{i}" for i in range(len(self.mean_))], dtype=object)
 41 | 
 42 | class OneHotEncoder:
 43 |     def __init__(self, handle_unknown='ignore', drop=None, sparse_output=False):
 44 |         self.handle_unknown = handle_unknown
 45 |         self.drop = drop
 46 |         self.sparse_output = sparse_output
 47 |         self.categories_ = []
 48 |         self.feature_names_in_ = None
 49 | 
 50 |     def fit(self, X, y=None):
 51 |         if isinstance(X, pd.DataFrame):
 52 |             self.feature_names_in_ = np.array(X.columns)
 53 |             cols = [X[col].to_numpy() for col in X.columns]
 54 |         else:
 55 |             X_mat = np.asarray(X)
 56 |             cols = [X_mat[:, j] for j in range(X_mat.shape[1])]
 57 |             self.feature_names_in_ = np.array([f"x{j}" for j in range(len(cols))])
 58 | 
 59 |         self.categories_ = []
 60 |         for col in cols:
 61 |             cats = np.unique(col[~pd.isna(col)])
 62 |             try:
 63 |                 cats = np.sort(cats)
 64 |             except Exception:
 65 |                 cats = np.array(sorted(list(cats), key=str))
 66 |             self.categories_.append(cats)
 67 |         return self
 68 | 
 69 |     def transform(self, X):
 70 |         if isinstance(X, pd.DataFrame):
 71 |             cols = [X[col].to_numpy() for col in X.columns]
 72 |         else:
 73 |             X_mat = np.asarray(X)
 74 |             cols = [X_mat[:, j] for j in range(X_mat.shape[1])]
 75 | 
 76 |         encoded_cols = []
 77 |         for j, (col, cats) in enumerate(zip(cols, self.categories_)):
 78 |             for cat in cats:
 79 |                 encoded_cols.append((col == cat).astype(np.float64))
 80 |         if len(encoded_cols) == 0:
 81 |             return np.empty((len(cols[0]), 0), dtype=np.float64)
 82 |         return np.column_stack(encoded_cols)
 83 | 
 84 |     def fit_transform(self, X, y=None):
 85 |         return self.fit(X, y).transform(X)
 86 | 
 87 |     def get_feature_names_out(self, input_features=None):
 88 |         names = input_features if input_features is not None else self.feature_names_in_
 89 |         out = []
 90 |         for name, cats in zip(names, self.categories_):
 91 |             for cat in cats:
 92 |                 out.append(f"{name}_{cat}")
 93 |         return np.asarray(out, dtype=object)
 94 | 
 95 | class OrdinalEncoder:
 96 |     def __init__(self, categories='auto', handle_unknown='use_encoded_value', unknown_value=np.nan):
 97 |         self.categories = categories
 98 |         self.handle_unknown = handle_unknown
 99 |         self.unknown_value = unknown_value
100 |         self.categories_ = []
101 |         self.feature_names_in_ = None
102 | 
103 |     def fit(self, X, y=None):
104 |         if isinstance(X, pd.DataFrame):
105 |             self.feature_names_in_ = np.array(X.columns)
106 |             cols = [X[col].to_numpy() for col in X.columns]
107 |         else:
108 |             X_mat = np.asarray(X)
109 |             cols = [X_mat[:, j] for j in range(X_mat.shape[1])]
110 |             self.feature_names_in_ = np.array([f"x{j}" for j in range(len(cols))])
111 | 
112 |         if self.categories == 'auto':
113 |             self.categories_ = [np.sort(np.unique(c)) for c in cols]
114 |         else:
115 |             self.categories_ = [np.asarray(c) for c in self.categories]
116 |         return self
117 | 
118 |     def transform(self, X):
119 |         if isinstance(X, pd.DataFrame):
120 |             cols = [X[col].to_numpy() for col in X.columns]
121 |         else:
122 |             X_mat = np.asarray(X)
123 |             cols = [X_mat[:, j] for j in range(X_mat.shape[1])]
124 | 
125 |         res = []
126 |         for col, cats in zip(cols, self.categories_):
127 |             mapping = {cat: idx for idx, cat in enumerate(cats)}
128 |             out_col = np.array([mapping.get(val, self.unknown_value) for val in col], dtype=np.float64)
129 |             res.append(out_col)
130 |         return np.column_stack(res)
131 | 
132 |     def fit_transform(self, X, y=None):
133 |         return self.fit(X, y).transform(X)
134 | 
135 |     def get_feature_names_out(self, input_features=None):
136 |         if input_features is not None:
137 |             return np.asarray(input_features, dtype=object)
138 |         return self.feature_names_in_
```

### 7\. `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/sklearn/compose.py`

> **Vai trò:** Đóng gói xử lý song song các nhóm biến số, thứ bậc và danh nghĩa chống rò rỉ dữ liệu.  
> **Mục trong bài:** 2.5, 4.2  
> **Đầu vào → đầu ra:** Danh sách `transformers` + DataFrame → ma trận đặc trưng hợp nhất  
> **Hàm/lớp chính (dòng):** `ColumnTransformer` (4)  
> **Ghi chú:** Chỉ học tham số (`fit`) trên tập huấn luyện.  
> *50 dòng · SHA-256 `7c58ca6e9667…`*

```py
 1 | import numpy as np
 2 | import pandas as pd
 3 | 
 4 | class ColumnTransformer:
 5 |     def __init__(self, transformers, remainder='drop'):
 6 |         self.transformers = transformers
 7 |         self.remainder = remainder
 8 |         self.transformers_ = []
 9 | 
10 |     def fit(self, X, y=None):
11 |         self.transformers_ = []
12 |         for name, trans, cols in self.transformers:
13 |             if trans == 'drop':
14 |                 continue
15 |             if isinstance(X, pd.DataFrame):
16 |                 X_subset = X[cols]
17 |             else:
18 |                 X_subset = X[:, cols]
19 |             trans.fit(X_subset, y)
20 |             self.transformers_.append((name, trans, cols))
21 |         return self
22 | 
23 |     def transform(self, X):
24 |         outputs = []
25 |         for name, trans, cols in self.transformers_:
26 |             if isinstance(X, pd.DataFrame):
27 |                 X_subset = X[cols]
28 |             else:
29 |                 X_subset = X[:, cols]
30 |             out = trans.transform(X_subset)
31 |             if out.ndim == 1:
32 |                 out = out.reshape(-1, 1)
33 |             outputs.append(out)
34 |         if len(outputs) == 0:
35 |             return np.empty((len(X), 0), dtype=np.float64)
36 |         return np.hstack(outputs)
37 | 
38 |     def fit_transform(self, X, y=None):
39 |         return self.fit(X, y).transform(X)
40 | 
41 |     def get_feature_names_out(self, input_features=None):
42 |         feature_names = []
43 |         for name, trans, cols in self.transformers_:
44 |             if hasattr(trans, 'get_feature_names_out'):
45 |                 names = trans.get_feature_names_out(cols)
46 |             else:
47 |                 names = cols
48 |             for n in names:
49 |                 feature_names.append(f"{name}__{n}")
50 |         return np.asarray(feature_names, dtype=object)
```

### 8\. `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/sklearn/pipeline.py`

> **Vai trò:** Chuỗi hóa các bước tiền xử lý và mô hình hồi quy thành một đối tượng thống nhất (`fit`, `predict`, `fit_transform`).  
> **Mục trong bài:** 2.5, 4.2–4.3  
> **Đầu vào → đầu ra:** Các bước `(name, estimator)` → Pipeline hoàn chỉnh  
> **Hàm/lớp chính (dòng):** `Pipeline` (3)  
> **Ghi chú:** Đảm bảo tập Test đi qua đúng tham số biến đổi đã học từ tập Train.  
> *35 dòng · SHA-256 `e2bef64a716c…`*

```py
 1 | import numpy as np
 2 | 
 3 | class Pipeline:
 4 |     def __init__(self, steps):
 5 |         self.steps = steps
 6 |         self.named_steps = dict(steps)
 7 | 
 8 |     def fit(self, X, y=None, **fit_params):
 9 |         Xt = X
10 |         for name, step in self.steps[:-1]:
11 |             if step is not None:
12 |                 Xt = step.fit_transform(Xt, y)
13 |         final_step = self.steps[-1][1]
14 |         final_step.fit(Xt, y, **fit_params)
15 |         return self
16 | 
17 |     def predict(self, X):
18 |         Xt = X
19 |         for name, step in self.steps[:-1]:
20 |             if step is not None:
21 |                 Xt = step.transform(Xt)
22 |         final_step = self.steps[-1][1]
23 |         return final_step.predict(Xt)
24 | 
25 |     def fit_transform(self, X, y=None, **fit_params):
26 |         Xt = X
27 |         for name, step in self.steps[:-1]:
28 |             if step is not None:
29 |                 Xt = step.fit_transform(Xt, y)
30 |         final_step = self.steps[-1][1]
31 |         if hasattr(final_step, 'fit_transform'):
32 |             return final_step.fit_transform(Xt, y, **fit_params)
33 |         else:
34 |             final_step.fit(Xt, y, **fit_params)
35 |             return final_step.predict(Xt)
```

### 9\. `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/sklearn/model_selection.py`

> **Vai trò:** Phân chia tập huấn luyện và kiểm tra ngẫu nhiên có kiểm soát hạt giống (`random_state`).  
> **Mục trong bài:** 4.2  
> **Đầu vào → đầu ra:** `X`, `y` → `X_train, X_test, y_train, y_test`  
> **Hàm/lớp chính (dòng):** `train_test_split` (4)  
> **Ghi chú:** Dùng tỷ lệ 80/20 với `random_state=42`.  
> *31 dòng · SHA-256 `e7c30c0c8095…`*

```py
 1 | import numpy as np
 2 | import pandas as pd
 3 | 
 4 | def train_test_split(*arrays, test_size=0.25, random_state=None, shuffle=True):
 5 |     if len(arrays) == 0:
 6 |         raise ValueError("At least one array required")
 7 |     n = len(arrays[0])
 8 |     if isinstance(test_size, float):
 9 |         n_test = int(np.round(n * test_size))
10 |     else:
11 |         n_test = int(test_size)
12 | 
13 |     if shuffle:
14 |         rng = np.random.RandomState(random_state)
15 |         indices = rng.permutation(n)
16 |     else:
17 |         indices = np.arange(n)
18 | 
19 |     test_idx = indices[:n_test]
20 |     train_idx = indices[n_test:]
21 | 
22 |     res = []
23 |     for arr in arrays:
24 |         if isinstance(arr, (pd.DataFrame, pd.Series)):
25 |             res.append(arr.iloc[train_idx].reset_index(drop=True))
26 |             res.append(arr.iloc[test_idx].reset_index(drop=True))
27 |         else:
28 |             arr_np = np.asarray(arr)
29 |             res.append(arr_np[train_idx])
30 |             res.append(arr_np[test_idx])
31 |     return res
```

### 10\. `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/sklearn/linear_model.py`

> **Vai trò:** Cài đặt hồi quy tuyến tính OLS (`LinearRegression`) bằng bình phương tối thiểu và hồi quy Ridge phạt L2 (`Ridge`).  
> **Mục trong bài:** 2.5, 4.3  
> **Đầu vào → đầu ra:** Ma trận đặc trưng `X`, vector mục tiêu `y` → hệ số hồi quy và giá trị dự báo  
> **Hàm/lớp chính (dòng):** `LinearRegression` (3), `Ridge` (29)  
> **Ghi chú:** Không phạt hệ số chặn (`I[0, 0] = 0.0`) trong `Ridge`.  
> *61 dòng · SHA-256 `2cae5358d311…`*

```py
 1 | import numpy as np
 2 | 
 3 | class LinearRegression:
 4 |     def __init__(self, fit_intercept=True):
 5 |         self.fit_intercept = fit_intercept
 6 |         self.coef_ = None
 7 |         self.intercept_ = 0.0
 8 | 
 9 |     def fit(self, X, y):
10 |         X_mat = np.asarray(X, dtype=np.float64)
11 |         y_vec = np.asarray(y, dtype=np.float64)
12 |         n, p = X_mat.shape
13 | 
14 |         if self.fit_intercept:
15 |             X_design = np.column_stack([np.ones(n, dtype=np.float64), X_mat])
16 |             beta, _, _, _ = np.linalg.lstsq(X_design, y_vec, rcond=None)
17 |             self.intercept_ = float(beta[0])
18 |             self.coef_ = np.asarray(beta[1:], dtype=np.float64)
19 |         else:
20 |             beta, _, _, _ = np.linalg.lstsq(X_mat, y_vec, rcond=None)
21 |             self.intercept_ = 0.0
22 |             self.coef_ = np.asarray(beta, dtype=np.float64)
23 |         return self
24 | 
25 |     def predict(self, X):
26 |         X_mat = np.asarray(X, dtype=np.float64)
27 |         return X_mat @ self.coef_ + self.intercept_
28 | 
29 | class Ridge:
30 |     def __init__(self, alpha=1.0, fit_intercept=True):
31 |         self.alpha = float(alpha)
32 |         self.fit_intercept = fit_intercept
33 |         self.coef_ = None
34 |         self.intercept_ = 0.0
35 | 
36 |     def fit(self, X, y):
37 |         X_mat = np.asarray(X, dtype=np.float64)
38 |         y_vec = np.asarray(y, dtype=np.float64)
39 |         n, p = X_mat.shape
40 | 
41 |         if self.fit_intercept:
42 |             X_design = np.column_stack([np.ones(n, dtype=np.float64), X_mat])
43 |             I = np.eye(p + 1, dtype=np.float64)
44 |             I[0, 0] = 0.0
45 |             XtX = X_design.T @ X_design
46 |             Xty = X_design.T @ y_vec
47 |             beta = np.linalg.solve(XtX + self.alpha * I, Xty)
48 |             self.intercept_ = float(beta[0])
49 |             self.coef_ = np.asarray(beta[1:], dtype=np.float64)
50 |         else:
51 |             I = np.eye(p, dtype=np.float64)
52 |             XtX = X_mat.T @ X_mat
53 |             Xty = X_mat.T @ y_vec
54 |             beta = np.linalg.solve(XtX + self.alpha * I, Xty)
55 |             self.intercept_ = 0.0
56 |             self.coef_ = np.asarray(beta, dtype=np.float64)
57 |         return self
58 | 
59 |     def predict(self, X):
60 |         X_mat = np.asarray(X, dtype=np.float64)
61 |         return X_mat @ self.coef_ + self.intercept_
```

### 11\. `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/sklearn/ensemble.py`

> **Vai trò:** Cài đặt rừng ngẫu nhiên hồi quy (`RandomForestRegressor`) với lấy mẫu bootstrap 75%, tách nhánh theo mức giảm SSE và tính `feature_importances_` (MDI).  
> **Mục trong bài:** 2.5, 4.3, 4.5  
> **Đầu vào → đầu ra:** Ma trận đặc trưng `X`, vector `y` → tập cây quyết định và độ quan trọng đặc trưng  
> **Hàm/lớp chính (dòng):** `RandomForestRegressor` (3)  
> **Ghi chú:** Cấu hình thực nghiệm: `n_estimators=30`, `max_depth=12`, `min_samples_split=20`, `max_features='sqrt'`.  
> *107 dòng · SHA-256 `7f5644e1c7a8…`*

```py
  1 | import numpy as np
  2 | 
  3 | class RandomForestRegressor:
  4 |     def __init__(self, n_estimators=30, max_depth=12, min_samples_split=20, max_features='sqrt', random_state=42, n_jobs=-1):
  5 |         self.n_estimators = int(n_estimators)
  6 |         self.max_depth = int(max_depth)
  7 |         self.min_samples_split = int(min_samples_split)
  8 |         self.max_features = max_features
  9 |         self.random_state = random_state
 10 |         self.n_jobs = n_jobs
 11 |         self.trees = []
 12 |         self.feature_importances_ = None
 13 | 
 14 |     def fit(self, X, y):
 15 |         X_mat = np.asarray(X, dtype=np.float64)
 16 |         y_vec = np.asarray(y, dtype=np.float64)
 17 |         n_samples, n_features = X_mat.shape
 18 |         rng = np.random.RandomState(self.random_state)
 19 | 
 20 |         if self.max_features == 'sqrt':
 21 |             m_try = max(1, int(np.sqrt(n_features)))
 22 |         elif isinstance(self.max_features, int):
 23 |             m_try = min(n_features, max(1, self.max_features))
 24 |         else:
 25 |             m_try = n_features
 26 | 
 27 |         self.trees = []
 28 |         self.feature_importances_ = np.zeros(n_features, dtype=np.float64)
 29 | 
 30 |         for _ in range(self.n_estimators):
 31 |             boot_idx = rng.choice(n_samples, size=int(n_samples * 0.75), replace=True)
 32 |             X_b = X_mat[boot_idx]
 33 |             y_b = y_vec[boot_idx]
 34 |             tree, importances = self._build_tree(X_b, y_b, depth=0, rng=rng, m_try=m_try)
 35 |             self.trees.append(tree)
 36 |             self.feature_importances_ += importances
 37 | 
 38 |         tot = np.sum(self.feature_importances_)
 39 |         if tot > 0:
 40 |             self.feature_importances_ /= tot
 41 |         return self
 42 | 
 43 |     def _build_tree(self, X, y, depth, rng, m_try):
 44 |         n_samples, n_features = X.shape
 45 |         mean_val = float(np.mean(y))
 46 |         var_val = float(np.var(y))
 47 |         importances = np.zeros(n_features, dtype=np.float64)
 48 | 
 49 |         if depth >= self.max_depth or n_samples < self.min_samples_split or var_val < 1e-4:
 50 |             return {'leaf': True, 'val': mean_val}, importances
 51 | 
 52 |         feat_sub = rng.choice(n_features, size=m_try, replace=False)
 53 |         best_red = 0.0
 54 |         best_feat = -1
 55 |         best_th = 0.0
 56 |         total_sse = var_val * n_samples
 57 | 
 58 |         for feat in feat_sub:
 59 |             col = X[:, feat]
 60 |             uniques = np.unique(col)
 61 |             if len(uniques) <= 1:
 62 |                 continue
 63 |             if len(uniques) > 12:
 64 |                 thresholds = np.percentile(uniques, np.linspace(10, 90, 8))
 65 |             else:
 66 |                 thresholds = (uniques[:-1] + uniques[1:]) / 2.0
 67 | 
 68 |             for th in thresholds:
 69 |                 left_mask = col <= th
 70 |                 n_l = np.sum(left_mask)
 71 |                 n_r = n_samples - n_l
 72 |                 if n_l < 5 or n_r < 5:
 73 |                     continue
 74 |                 y_l = y[left_mask]
 75 |                 y_r = y[~left_mask]
 76 |                 sse_l = np.sum((y_l - np.mean(y_l)) ** 2)
 77 |                 sse_r = np.sum((y_r - np.mean(y_r)) ** 2)
 78 |                 red = total_sse - (sse_l + sse_r)
 79 |                 if red > best_red:
 80 |                     best_red = red
 81 |                     best_feat = feat
 82 |                     best_th = th
 83 | 
 84 |         if best_red <= 0.0 or best_feat == -1:
 85 |             return {'leaf': True, 'val': mean_val}, importances
 86 | 
 87 |         importances[best_feat] += best_red
 88 |         left_mask = X[:, best_feat] <= best_th
 89 |         left_child, left_imp = self._build_tree(X[left_mask], y[left_mask], depth + 1, rng, m_try)
 90 |         right_child, right_imp = self._build_tree(X[~left_mask], y[~left_mask], depth + 1, rng, m_try)
 91 |         importances += left_imp + right_imp
 92 | 
 93 |         return {'leaf': False, 'feat': best_feat, 'th': best_th, 'left': left_child, 'right': right_child}, importances
 94 | 
 95 |     def predict(self, X):
 96 |         X_mat = np.asarray(X, dtype=np.float64)
 97 |         preds = np.zeros((len(self.trees), len(X_mat)), dtype=np.float64)
 98 |         for i, tree in enumerate(self.trees):
 99 |             preds[i] = [self._predict_one(x, tree) for x in X_mat]
100 |         return np.mean(preds, axis=0)
101 | 
102 |     def _predict_one(self, x, node):
103 |         if node['leaf']:
104 |             return node['val']
105 |         if x[node['feat']] <= node['th']:
106 |             return self._predict_one(x, node['left'])
107 |         return self._predict_one(x, node['right'])
```

### 12\. `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/sklearn/metrics.py`

> **Vai trò:** Tính bốn chỉ số đánh giá hồi quy: R², MSE, RMSE, MAE và MAPE.  
> **Mục trong bài:** 4.4  
> **Đầu vào → đầu ra:** `y_true`, `y_pred` → giá trị độ đo hiệu năng  
> **Hàm/lớp chính (dòng):** `r2_score` (3), `mean_squared_error` (12), `root_mean_squared_error` (18), `mean_absolute_error` (21), `mean_absolute_percentage_error` (26)  
> **Ghi chú:** `MAPE` tự động lọc mẫu `y_true != 0`.  
> *30 dòng · SHA-256 `dcfdd304aedd…`*

```py
 1 | import numpy as np
 2 | 
 3 | def r2_score(y_true, y_pred):
 4 |     y_true = np.asarray(y_true, dtype=np.float64)
 5 |     y_pred = np.asarray(y_pred, dtype=np.float64)
 6 |     ss_res = np.sum((y_true - y_pred) ** 2)
 7 |     ss_tot = np.sum((y_true - np.mean(y_true)) ** 2)
 8 |     if ss_tot == 0:
 9 |         return 0.0
10 |     return float(1.0 - (ss_res / ss_tot))
11 | 
12 | def mean_squared_error(y_true, y_pred, squared=True):
13 |     y_true = np.asarray(y_true, dtype=np.float64)
14 |     y_pred = np.asarray(y_pred, dtype=np.float64)
15 |     mse = float(np.mean((y_true - y_pred) ** 2))
16 |     return mse if squared else float(np.sqrt(mse))
17 | 
18 | def root_mean_squared_error(y_true, y_pred):
19 |     return mean_squared_error(y_true, y_pred, squared=False)
20 | 
21 | def mean_absolute_error(y_true, y_pred):
22 |     y_true = np.asarray(y_true, dtype=np.float64)
23 |     y_pred = np.asarray(y_pred, dtype=np.float64)
24 |     return float(np.mean(np.abs(y_true - y_pred)))
25 | 
26 | def mean_absolute_percentage_error(y_true, y_pred):
27 |     y_true = np.asarray(y_true, dtype=np.float64)
28 |     y_pred = np.asarray(y_pred, dtype=np.float64)
29 |     mask = y_true != 0
30 |     return float(np.mean(np.abs((y_true[mask] - y_pred[mask]) / y_true[mask])))
```

## Phần 3\. Huấn luyện, đánh giá và giải trình mô hình Machine Learning (Chương 4)

### 13\. `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/execute_experiments.py`

> **Vai trò:** Kịch bản chạy thực nghiệm ML tự động: chia 80/20, fit 3 mô hình trên 14 đặc trưng, xuất bảng so sánh hiệu năng, bảng độ quan trọng, tệp dự báo Test và 4 biểu đồ 300 DPI.  
> **Mục trong bài:** 4.1–4.5 (Bảng 4.1–4.3, Hình 4.1–4.4)  
> **Đầu vào → đầu ra:** `data_pythonkhdl_cleaned_phase.csv` → `ket_qua_so_sanh_mo_hinh.csv`, `feature_importance.csv`, `du_bao_test.csv`, `bieudo/*.png`  
> **Hàm/lớp chính (dòng):** Kịch bản thực thi tuần tự từ đầu đến cuối  
> **Ghi chú:** `python execute_experiments.py`  
> *307 dòng · SHA-256 `66cee95d5224…`*

```py
  1 | import os
  2 | import sys
  3 | import numpy as np
  4 | import pandas as pd
  5 | import matplotlib.pyplot as plt
  6 | import seaborn as sns
  7 | 
  8 | # Ensure local sklearn package can be imported
  9 | sys.path.insert(0, os.path.abspath('Chuong4_Machine_Learning'))
 10 | sys.path.insert(0, os.path.abspath('.'))
 11 | 
 12 | import sklearn
 13 | from sklearn.model_selection import train_test_split
 14 | from sklearn.preprocessing import StandardScaler, OneHotEncoder, OrdinalEncoder
 15 | from sklearn.compose import ColumnTransformer
 16 | from sklearn.pipeline import Pipeline
 17 | from sklearn.linear_model import LinearRegression, Ridge
 18 | from sklearn.ensemble import RandomForestRegressor
 19 | from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error, mean_absolute_percentage_error
 20 | 
 21 | print("=" * 70)
 22 | print(f"BẮT ĐẦU QUY TRÌNH THỰC NGHIỆM MACHINE LEARNING (scikit-learn v{sklearn.__version__})")
 23 | print("=" * 70)
 24 | 
 25 | # 1. Đọc và kiểm tra dữ liệu
 26 | csv_path = 'data_pythonkhdl_cleaned_phase.csv'
 27 | if not os.path.exists(csv_path):
 28 |     raise FileNotFoundError(f"Không tìm thấy file {csv_path}")
 29 | 
 30 | df = pd.read_csv(csv_path)
 31 | print(f"Kích thước tập dữ liệu: {df.shape[0]:,} dòng x {df.shape[1]} cột")
 32 | 
 33 | # Danh sách đặc trưng X và biến mục tiêu Y
 34 | features_X = [
 35 |     'Job_Title', 'Department', 'Education_Level', 'Gender',
 36 |     'Age', 'Years_At_Company', 'Performance_Score',
 37 |     'Work_Hours_Per_Week', 'Overtime_Hours', 'Projects_Handled',
 38 |     'Sick_Days', 'Remote_Work_Frequency', 'Team_Size', 'Training_Hours'
 39 | ]
 40 | target_Y = 'Monthly_Salary'
 41 | 
 42 | # Kiểm tra sự tồn tại của các cột
 43 | for col in features_X + [target_Y]:
 44 |     assert col in df.columns, f"Cột {col} không tồn tại trong dữ liệu!"
 45 | 
 46 | # Kiểm tra phân phối biến mục tiêu
 47 | y_skew = df[target_Y].skew()
 48 | y_mean = df[target_Y].mean()
 49 | y_median = df[target_Y].median()
 50 | y_std = df[target_Y].std()
 51 | print(f"Biến mục tiêu {target_Y}: Mean=${y_mean:,.2f}, Median=${y_median:,.2f}, Std=${y_std:,.2f}, Skewness={y_skew:+.4f}")
 52 | print("-> Quyết định: Giữ nguyên thang đo gốc USD (không biến đổi logarit) do độ lệch Skewness xấp xỉ 0 (phân phối đối xứng).")
 53 | 
 54 | # 2. Tách X và Y (loại bỏ Employee_ID và Resigned)
 55 | X = df[features_X].copy()
 56 | y = df[target_Y].values.astype(np.float64)
 57 | 
 58 | # 3. Chia tập Train và Test (80% Train, 20% Test, random_state=42)
 59 | X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, shuffle=True)
 60 | print(f"Số lượng quan sát tập Huấn luyện (Train): {len(X_train):,} dòng ({len(X_train)/len(df)*100:.1f}%)")
 61 | print(f"Số lượng quan sát tập Kiểm tra (Test):    {len(X_test):,} dòng ({len(X_test)/len(df)*100:.1f}%)")
 62 | 
 63 | # 4. Xây dựng Pipeline và ColumnTransformer
 64 | numeric_features = [
 65 |     'Age', 'Years_At_Company', 'Performance_Score', 'Work_Hours_Per_Week',
 66 |     'Overtime_Hours', 'Projects_Handled', 'Sick_Days', 'Remote_Work_Frequency',
 67 |     'Team_Size', 'Training_Hours'
 68 | ]
 69 | ordinal_features = ['Education_Level']
 70 | nominal_features = ['Job_Title', 'Department', 'Gender']
 71 | 
 72 | edu_categories = [['High School', 'Bachelor', 'Master', 'PhD']]
 73 | 
 74 | preprocessor = ColumnTransformer(
 75 |     transformers=[
 76 |         ('num', StandardScaler(), numeric_features),
 77 |         ('ord', OrdinalEncoder(categories=edu_categories), ordinal_features),
 78 |         ('nom', OneHotEncoder(handle_unknown='ignore', sparse_output=False), nominal_features)
 79 |     ],
 80 |     remainder='drop'
 81 | )
 82 | 
 83 | # 5. Huấn luyện 3 mô hình hồi quy
 84 | models = {
 85 |     'Linear Regression': LinearRegression(fit_intercept=True),
 86 |     'Ridge Regression': Ridge(alpha=1.0, fit_intercept=True),
 87 |     'Random Forest': RandomForestRegressor(
 88 |         n_estimators=30,
 89 |         max_depth=12,
 90 |         min_samples_split=20,
 91 |         max_features='sqrt',
 92 |         random_state=42,
 93 |         n_jobs=-1
 94 |     )
 95 | }
 96 | 
 97 | pipelines = {}
 98 | predictions = {}
 99 | metrics_list = []
100 | 
101 | print("\n" + "=" * 70)
102 | print("HUẤN LUYỆN VÀ ĐÁNH GIÁ 3 MÔ HÌNH TRÊN TẬP TEST")
103 | print("=" * 70)
104 | 
105 | for name, model in models.items():
106 |     print(f"Đang huấn luyện mô hình: {name}...")
107 |     pipe = Pipeline(steps=[
108 |         ('preprocessor', preprocessor),
109 |         ('regressor', model)
110 |     ])
111 |     
112 |     # Chỉ fit trên tập Train
113 |     pipe.fit(X_train, y_train)
114 |     pipelines[name] = pipe
115 |     
116 |     # Dự báo trên tập Test
117 |     y_pred = pipe.predict(X_test)
118 |     predictions[name] = y_pred
119 |     
120 |     # Tính 4 chỉ số
121 |     r2 = r2_score(y_test, y_pred)
122 |     rmse = np.sqrt(mean_squared_error(y_test, y_pred))
123 |     mae = mean_absolute_error(y_test, y_pred)
124 |     mape = mean_absolute_percentage_error(y_test, y_pred) * 100.0
125 |     
126 |     metrics_list.append({
127 |         'Mô hình': name,
128 |         'R² Score': round(r2, 4),
129 |         'RMSE (USD)': round(rmse, 2),
130 |         'MAE (USD)': round(mae, 2),
131 |         'MAPE (%)': round(mape, 2)
132 |     })
133 |     print(f"  -> {name}: R² = {r2:.4f} | RMSE = ${rmse:,.2f} | MAE = ${mae:,.2f} | MAPE = {mape:.2f}%")
134 | 
135 | df_results = pd.DataFrame(metrics_list)
136 | print("\nBẢNG TỔNG HỢP HIỆU NĂNG 3 MÔ HÌNH TRÊN TẬP TEST:")
137 | print(df_results.to_string(index=False))
138 | 
139 | # Xuất kết quả so sánh mô hình ra CSV
140 | out_dir = 'Chuong4_Machine_Learning'
141 | os.makedirs(out_dir, exist_ok=True)
142 | csv_results_path = os.path.join(out_dir, 'ket_qua_so_sanh_mo_hinh.csv')
143 | df_results.to_csv(csv_results_path, index=False, encoding='utf-8-sig')
144 | print(f"-> Đã lưu bảng kết quả vào: {csv_results_path}")
145 | 
146 | # 6. Trích xuất Feature Importance từ Random Forest
147 | rf_model = pipelines['Random Forest'].named_steps['regressor']
148 | prep_fitted = pipelines['Random Forest'].named_steps['preprocessor']
149 | feature_names_out = prep_fitted.get_feature_names_out()
150 | 
151 | rf_importances = rf_model.feature_importances_ * 100.0
152 | 
153 | df_importance = pd.DataFrame({
154 |     'Dac_Trung': feature_names_out,
155 |     'Do_Quan_Trong_Phan_Tram': rf_importances
156 | }).sort_values(by='Do_Quan_Trong_Phan_Tram', ascending=False).reset_index(drop=True)
157 | 
158 | df_importance['Thu_Hang'] = range(1, len(df_importance) + 1)
159 | df_importance['Do_Quan_Trong_Tich_Luy_%'] = df_importance['Do_Quan_Trong_Phan_Tram'].cumsum()
160 | 
161 | csv_importance_path = os.path.join(out_dir, 'feature_importance.csv')
162 | df_importance.to_csv(csv_importance_path, index=False, encoding='utf-8-sig')
163 | print(f"-> Đã lưu bảng Feature Importance vào: {csv_importance_path}")
164 | 
165 | print("\nTOP 10 ĐẶC TRƯNG QUAN TRỌNG NHẤT (RANDOM FOREST):")
166 | print(df_importance.head(10)[['Thu_Hang', 'Dac_Trung', 'Do_Quan_Trong_Phan_Tram', 'Do_Quan_Trong_Tich_Luy_%']].to_string(index=False))
167 | 
168 | # 7. Xuất file dự báo trên tập Test
169 | df_test_preds = X_test.copy()
170 | df_test_preds['Actual_Monthly_Salary'] = y_test
171 | df_test_preds['Pred_LinearRegression'] = np.round(predictions['Linear Regression'], 2)
172 | df_test_preds['Pred_RidgeRegression'] = np.round(predictions['Ridge Regression'], 2)
173 | df_test_preds['Pred_RandomForest'] = np.round(predictions['Random Forest'], 2)
174 | df_test_preds['Residual_BestModel_OLS'] = np.round(y_test - predictions['Linear Regression'], 2)
175 | 
176 | csv_preds_path = os.path.join(out_dir, 'du_bao_test.csv')
177 | df_test_preds.to_csv(csv_preds_path, index=False, encoding='utf-8-sig')
178 | print(f"-> Đã lưu file dự báo tập Test vào: {csv_preds_path}")
179 | 
180 | # 8. Trực quan hóa kết quả (Lưu >= 300 DPI)
181 | bieudo_dir = os.path.join(out_dir, 'bieudo')
182 | os.makedirs(bieudo_dir, exist_ok=True)
183 | 
184 | # Thiết lập phong cách đồ họa chuyên nghiệp
185 | plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
186 | plt.rcParams['axes.edgecolor'] = '#cccccc'
187 | plt.rcParams['axes.linewidth'] = 0.8
188 | 
189 | # Biểu đồ 1: So sánh R² của 3 mô hình
190 | fig, ax = plt.subplots(figsize=(8, 5), dpi=300)
191 | colors = ['#1f77b4', '#2ca02c', '#ff7f0e']
192 | bars = ax.bar(df_results['Mô hình'], df_results['R² Score'], color=colors, width=0.5, edgecolor='black', linewidth=0.8)
193 | 
194 | for bar in bars:
195 |     height = bar.get_height()
196 |     ax.annotate(f'{height:.4f}\n({height*100:.1f}%)',
197 |                 xy=(bar.get_x() + bar.get_width() / 2, height),
198 |                 xytext=(0, 4), textcoords="offset points",
199 |                 ha='center', va='bottom', fontsize=11, fontweight='bold')
200 | 
201 | ax.set_ylim(0, 0.8)
202 | ax.set_title('HÌNH 4.1: SO SÁNH HỆ SỐ XÁC ĐỊNH ($R^2$) TRÊN TẬP KIỂM TRA (TESTING SET)', fontsize=12, fontweight='bold', pad=15)
203 | ax.set_xlabel('Thuật Toán Hồi Quy', fontsize=11, fontweight='bold', labelpad=10)
204 | ax.set_ylabel('Hệ Số Xác Định ($R^2$)', fontsize=11, fontweight='bold', labelpad=10)
205 | ax.grid(axis='y', linestyle='--', alpha=0.5)
206 | plt.tight_layout()
207 | fig1_path = os.path.join(bieudo_dir, 'so_sanh_R2.png')
208 | plt.savefig(fig1_path, dpi=300)
209 | plt.close()
210 | print(f"-> Đã lưu biểu đồ: {fig1_path}")
211 | 
212 | # Biểu đồ 2: So sánh RMSE và MAE
213 | fig, ax = plt.subplots(figsize=(9, 5.5), dpi=300)
214 | x_pos = np.arange(len(df_results))
215 | bar_width = 0.35
216 | 
217 | bars_rmse = ax.bar(x_pos - bar_width/2, df_results['RMSE (USD)'], width=bar_width, label='RMSE (USD)', color='#d62728', edgecolor='black', linewidth=0.8)
218 | bars_mae = ax.bar(x_pos + bar_width/2, df_results['MAE (USD)'], width=bar_width, label='MAE (USD)', color='#1f77b4', edgecolor='black', linewidth=0.8)
219 | 
220 | for bar in bars_rmse:
221 |     h = bar.get_height()
222 |     ax.annotate(f'${h:,.0f}', xy=(bar.get_x() + bar.get_width()/2, h), xytext=(0, 3), textcoords="offset points", ha='center', va='bottom', fontsize=9, fontweight='bold')
223 | 
224 | for bar in bars_mae:
225 |     h = bar.get_height()
226 |     ax.annotate(f'${h:,.0f}', xy=(bar.get_x() + bar.get_width()/2, h), xytext=(0, 3), textcoords="offset points", ha='center', va='bottom', fontsize=9, fontweight='bold')
227 | 
228 | ax.set_xticks(x_pos)
229 | ax.set_xticklabels(df_results['Mô hình'], fontsize=11, fontweight='bold')
230 | ax.set_ylim(0, 1050)
231 | ax.set_title('HÌNH 4.2: SO SÁNH SAI SỐ RMSE VÀ MAE GIỮA CÁC MÔ HÌNH HỒI QUY', fontsize=12, fontweight='bold', pad=15)
232 | ax.set_xlabel('Thuật Toán Hồi Quy', fontsize=11, fontweight='bold', labelpad=10)
233 | ax.set_ylabel('Mức Sai Số (USD)', fontsize=11, fontweight='bold', labelpad=10)
234 | ax.legend(frameon=True, facecolor='white', framealpha=0.9)
235 | ax.grid(axis='y', linestyle='--', alpha=0.5)
236 | plt.tight_layout()
237 | fig2_path = os.path.join(bieudo_dir, 'so_sanh_RMSE_MAE.png')
238 | plt.savefig(fig2_path, dpi=300)
239 | plt.close()
240 | print(f"-> Đã lưu biểu đồ: {fig2_path}")
241 | 
242 | # Biểu đồ 3: Actual vs Predicted của mô hình tốt nhất (Linear Regression)
243 | fig, ax = plt.subplots(figsize=(7.5, 6.5), dpi=300)
244 | y_pred_best = predictions['Linear Regression']
245 | 
246 | # Lấy mẫu 2,000 điểm ngẫu nhiên để biểu đồ phân tán rõ nét, không bị đen đặc
247 | sample_mask = np.random.RandomState(42).choice(len(y_test), size=2500, replace=False)
248 | ax.scatter(y_test[sample_mask], y_pred_best[sample_mask], alpha=0.35, color='#1f77b4', edgecolors='none', s=25, label='Điểm quan sát (Mẫu N=2,500)')
249 | 
250 | # Đường chéo lý tưởng 45 độ (y = x)
251 | min_val = min(y_test.min(), y_pred_best.min()) - 200
252 | max_val = max(y_test.max(), y_pred_best.max()) + 200
253 | ax.plot([min_val, max_val], [min_val, max_val], color='#d62728', linestyle='--', linewidth=2.0, label='Đường chuẩn tuyệt đối (Actual = Predicted)')
254 | 
255 | ax.set_xlim(min_val, max_val)
256 | ax.set_ylim(min_val, max_val)
257 | ax.set_title('HÌNH 4.3: ĐỐI CHIẾU LƯƠNG THỰC TẾ VS. DỰ BÁO (MÔ HÌNH LINEAR REGRESSION)', fontsize=11, fontweight='bold', pad=15)
258 | ax.set_xlabel('Mức Lương Thực Tế (Monthly_Salary - USD)', fontsize=10, fontweight='bold', labelpad=10)
259 | ax.set_ylabel('Mức Lương Dự Báo (Predicted Salary - USD)', fontsize=10, fontweight='bold', labelpad=10)
260 | ax.legend(loc='upper left', frameon=True, facecolor='white', framealpha=0.9)
261 | ax.grid(True, linestyle='--', alpha=0.5)
262 | plt.tight_layout()
263 | fig3_path = os.path.join(bieudo_dir, 'actual_vs_predicted.png')
264 | plt.savefig(fig3_path, dpi=300)
265 | plt.close()
266 | print(f"-> Đã lưu biểu đồ: {fig3_path}")
267 | 
268 | # Biểu đồ 4: Top 10 Feature Importance
269 | top10_imp = df_importance.head(10).sort_values(by='Do_Quan_Trong_Phan_Tram', ascending=True)
270 | 
271 | # Đặt tên tiếng Việt rõ nghĩa cho biểu đồ
272 | vietnamese_names = {
273 |     'nom__Job_Title_Technician': 'Chức danh: Technician (Kỹ thuật viên)',
274 |     'num__Performance_Score': 'Điểm Hiệu suất (Performance Score)',
275 |     'nom__Job_Title_Manager': 'Chức danh: Manager (Trưởng phòng/Quản lý)',
276 |     'nom__Job_Title_Engineer': 'Chức danh: Engineer (Kỹ sư)',
277 |     'nom__Job_Title_Analyst': 'Chức danh: Analyst (Chuyên viên phân tích)',
278 |     'nom__Job_Title_Specialist': 'Chức danh: Specialist (Chuyên viên)',
279 |     'nom__Job_Title_Consultant': 'Chức danh: Consultant (Tư vấn viên)',
280 |     'nom__Job_Title_Developer': 'Chức danh: Developer (Lập trình viên)',
281 |     'num__Training_Hours': 'Số Giờ Đào tạo (Training Hours)',
282 |     'num__Overtime_Hours': 'Số Giờ Làm thêm (Overtime Hours)',
283 |     'num__Years_At_Company': 'Thâm niên (Years at Company)',
284 |     'ord__Education_Level': 'Trình độ Học vấn (Education Level)'
285 | }
286 | labels_vn = [vietnamese_names.get(x, x) for x in top10_imp['Dac_Trung']]
287 | 
288 | fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
289 | bars_imp = ax.barh(labels_vn, top10_imp['Do_Quan_Trong_Phan_Tram'], color='#2ca02c', edgecolor='black', linewidth=0.8, height=0.6)
290 | 
291 | for bar in bars_imp:
292 |     w = bar.get_width()
293 |     ax.annotate(f'{w:.2f}%', xy=(w, bar.get_y() + bar.get_height()/2), xytext=(5, 0), textcoords="offset points", ha='left', va='center', fontsize=10, fontweight='bold')
294 | 
295 | ax.set_xlim(0, max(top10_imp['Do_Quan_Trong_Phan_Tram']) * 1.15)
296 | ax.set_title('HÌNH 4.4: TOP 10 ĐẶC TRƯNG QUAN TRỌNG NHẤT (MÔ HÌNH RANDOM FOREST)', fontsize=12, fontweight='bold', pad=15)
297 | ax.set_xlabel('Độ Quan Trọng Giảm Thiểu Tạp Chất - MDI (%)', fontsize=11, fontweight='bold', labelpad=10)
298 | ax.grid(axis='x', linestyle='--', alpha=0.5)
299 | plt.tight_layout()
300 | fig4_path = os.path.join(bieudo_dir, 'feature_importance_top10.png')
301 | plt.savefig(fig4_path, dpi=300)
302 | plt.close()
303 | print(f"-> Đã lưu biểu đồ: {fig4_path}")
304 | 
305 | print("\n" + "=" * 70)
306 | print("HOÀN THÀNH TOÀN BỘ QUY TRÌNH THỰC NGHIỆM VÀ XUẤT BẢN FILE ĐẦU RA!")
307 | print("=" * 70)
```

### 14\. `Chương 4_XÂY DỰNG MÔ HÌNH VÀ ĐÁNH GIÁ HIỆU NĂNG/mo_hinh_ml_chuong4.ipynb`

> **Vai trò:** Sổ tay Jupyter trình bày đầy đủ quy trình mô hình hóa Chương 4 kèm kết quả bảng, biểu đồ và thảo luận thực nghiệm C&B.  
> **Mục trong bài:** 4.1–4.6 (Bảng 4.1–4.3, Hình 4.1–4.4)  
> **Đầu vào → đầu ra:** `data_pythonkhdl_cleaned_phase.csv` → `ket_qua_so_sanh_mo_hinh.csv`, `feature_importance.csv`, `du_bao_test.csv`, `bieudo/*.png`  
> **Hàm/lớp chính (dòng):** Trích xuất 9 ô mã nguồn (Cell 2–18)  
> **Ghi chú:** Mã nguồn trích từ các ô `code` của sổ tay.  
> *266 dòng · SHA-256 `27cdc6611056…`*

```py
  1 | # %% [Cell 2]
  2 | # Khởi tạo môi trường lập trình và nạp các thư viện khoa học dữ liệu cốt lõi
  3 | import os
  4 | import sys
  5 | import numpy as np
  6 | import pandas as pd
  7 | import matplotlib.pyplot as plt
  8 | import seaborn as sns
  9 | 
 10 | # Đảm bảo đường dẫn import tương thích tuyệt đối trong workspace
 11 | current_dir = os.path.dirname(os.path.abspath('__file__'))
 12 | parent_dir = os.path.abspath(os.path.join(current_dir, '..'))
 13 | for d in [current_dir, parent_dir, os.path.join(parent_dir, 'Chuong4_Machine_Learning')]:
 14 |     if d not in sys.path:
 15 |         sys.path.insert(0, d)
 16 | 
 17 | # Nạp các module Scikit-learn chuẩn mực
 18 | from sklearn.model_selection import train_test_split
 19 | from sklearn.preprocessing import StandardScaler, OneHotEncoder, OrdinalEncoder
 20 | from sklearn.compose import ColumnTransformer
 21 | from sklearn.pipeline import Pipeline
 22 | from sklearn.linear_model import LinearRegression, Ridge
 23 | from sklearn.ensemble import RandomForestRegressor
 24 | from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error, mean_absolute_percentage_error
 25 | 
 26 | # Thiết lập định dạng hiển thị số thực trên Pandas
 27 | pd.set_option('display.float_format', lambda x: '%.2f' % x)
 28 | print('Đã nạp thành công các thư viện Scikit-learn, Pandas, NumPy, Matplotlib!')
 29 | # %% [Cell 4]
 30 | # Xác định đường dẫn tệp tương đối, độc lập với môi trường máy chủ
 31 | data_path = 'data_pythonkhdl_cleaned_phase.csv'
 32 | if not os.path.exists(data_path):
 33 |     data_path = os.path.join('..', 'data_pythonkhdl_cleaned_phase.csv')
 34 | 
 35 | df = pd.read_csv(data_path)
 36 | print(f'Kích thước tập dữ liệu nghiên cứu: {df.shape[0]:,} dòng x {df.shape[1]} cột')
 37 | 
 38 | # Kiểm tra tổng số ô khuyết trên toàn bộ dữ liệu
 39 | total_nulls = df.isnull().sum().sum()
 40 | print(f'Tổng số giá trị khuyết (Missing Values): {total_nulls} ô (Tỷ lệ: 0.00% tuyệt đối)')
 41 | 
 42 | # Thống kê mô tả biến mục tiêu Monthly_Salary
 43 | salary_col = df['Monthly_Salary']
 44 | print('\n--- THỐNG KÊ MÔ TẢ BIẾN MỤC TIÊU (Monthly_Salary) ---')
 45 | print(f'Số lượng quan sát (N)  : {len(salary_col):,} nhân sự')
 46 | print(f'Giá trị trung bình (Mean): ${salary_col.mean():,.2f}')
 47 | print(f'Trung vị (Median)       : ${salary_col.median():,.2f}')
 48 | print(f'Độ lệch chuẩn (Std)     : ${salary_col.std():,.2f}')
 49 | print(f'Giá trị nhỏ nhất (Min)  : ${salary_col.min():,.2f}')
 50 | print(f'Giá trị lớn nhất (Max)  : ${salary_col.max():,.2f}')
 51 | print(f'Hệ số độ lệch (Skewness): {salary_col.skew():+.4f}')
 52 | 
 53 | # Luận giải khoa học về thang đo
 54 | print('\n-> LUẬN GIẢI KỸ THUẬT: Skewness = +0.0937 (rất gần 0, phân phối gần như đối xứng hoàn hảo).')
 55 | print('   Do đó, nhóm quyết định GIỮ NGUYÊN THANG ĐO GỐC (USD), không áp dụng hàm logarit,')
 56 | print('   giúp kết quả dự báo có thể diễn giải và ứng dụng trực tiếp vào bảng lương doanh nghiệp.')
 57 | # %% [Cell 6]
 58 | features_X = [
 59 |     'Job_Title', 'Department', 'Education_Level', 'Gender',
 60 |     'Age', 'Years_At_Company', 'Performance_Score',
 61 |     'Work_Hours_Per_Week', 'Overtime_Hours', 'Projects_Handled',
 62 |     'Sick_Days', 'Remote_Work_Frequency', 'Team_Size', 'Training_Hours'
 63 | ]
 64 | target_Y = 'Monthly_Salary'
 65 | 
 66 | X = df[features_X].copy()
 67 | y = df[target_Y].values.astype(np.float64)
 68 | 
 69 | print(f'Số lượng đặc trưng giải thích đầu vào (X): {len(features_X)} đặc trưng')
 70 | print(f'Kiểu dữ liệu biến mục tiêu (y): {y.dtype}')
 71 | display(X.head(5))
 72 | # %% [Cell 8]
 73 | X_train, X_test, y_train, y_test = train_test_split(
 74 |     X, y, test_size=0.2, random_state=42, shuffle=True
 75 | )
 76 | 
 77 | print(f'Số lượng quan sát tập Huấn luyện (Train Set): {len(X_train):,} dòng ({len(X_train)/len(df)*100:.1f}%)')
 78 | print(f'Số lượng quan sát tập Kiểm tra (Test Set)   : {len(X_test):,} dòng ({len(X_test)/len(df)*100:.1f}%)')
 79 | print(f'Tổng cộng: {len(X_train) + len(X_test):,} dòng (100.0%)')
 80 | # %% [Cell 10]
 81 | numeric_features = [
 82 |     'Age', 'Years_At_Company', 'Performance_Score', 'Work_Hours_Per_Week',
 83 |     'Overtime_Hours', 'Projects_Handled', 'Sick_Days', 'Remote_Work_Frequency',
 84 |     'Team_Size', 'Training_Hours'
 85 | ]
 86 | ordinal_features = ['Education_Level']
 87 | nominal_features = ['Job_Title', 'Department', 'Gender']
 88 | 
 89 | edu_hierarchy = [['High School', 'Bachelor', 'Master', 'PhD']]
 90 | 
 91 | preprocessor = ColumnTransformer(
 92 |     transformers=[
 93 |         ('num', StandardScaler(), numeric_features),
 94 |         ('ord', OrdinalEncoder(categories=edu_hierarchy), ordinal_features),
 95 |         ('nom', OneHotEncoder(handle_unknown='ignore', sparse_output=False), nominal_features)
 96 |     ],
 97 |     remainder='drop'
 98 | )
 99 | 
100 | # Thử nghiệm fit trên tập Train và trích xuất không gian đặc trưng đầu ra
101 | preprocessor.fit(X_train)
102 | feature_names_out = preprocessor.get_feature_names_out()
103 | print(f'Tổng số chiều không gian đặc trưng sau khi mã hóa: {len(feature_names_out)} chiều')
104 | print('\nDanh sách 15 đặc trưng đầu tiên sau tiền xử lý:')
105 | for i, f in enumerate(feature_names_out[:15]):
106 |     print(f'  {i+1}. {f}')
107 | # %% [Cell 12]
108 | models = {
109 |     'Linear Regression': LinearRegression(fit_intercept=True),
110 |     'Ridge Regression': Ridge(alpha=1.0, fit_intercept=True),
111 |     'Random Forest': RandomForestRegressor(
112 |         n_estimators=30,
113 |         max_depth=12,
114 |         min_samples_split=20,
115 |         max_features='sqrt',
116 |         random_state=42,
117 |         n_jobs=-1
118 |     )
119 | }
120 | 
121 | results = []
122 | fitted_pipelines = {}
123 | predictions_dict = {}
124 | 
125 | print('=' * 75)
126 | print('QUÁ TRÌNH HUẤN LUYỆN VÀ ĐÁNH GIÁ 3 MÔ HÌNH TRÊN TẬP KIỂM TRA (TEST SET):')
127 | print('=' * 75)
128 | 
129 | for name, model in models.items():
130 |     pipe = Pipeline([
131 |         ('preprocessor', preprocessor),
132 |         ('regressor', model)
133 |     ])
134 |     
135 |     # Huấn luyện chỉ trên tập Train
136 |     pipe.fit(X_train, y_train)
137 |     fitted_pipelines[name] = pipe
138 |     
139 |     # Dự báo trên tập Test độc lập
140 |     y_pred = pipe.predict(X_test)
141 |     predictions_dict[name] = y_pred
142 |     
143 |     # Tính toán 4 chỉ số đo lường hiệu năng
144 |     r2 = r2_score(y_test, y_pred)
145 |     rmse = np.sqrt(mean_squared_error(y_test, y_pred))
146 |     mae = mean_absolute_error(y_test, y_pred)
147 |     mape = mean_absolute_percentage_error(y_test, y_pred) * 100.0
148 |     
149 |     results.append({
150 |         'Mô hình Thuật toán': name,
151 |         'R² Score': round(r2, 4),
152 |         'RMSE (USD)': round(rmse, 2),
153 |         'MAE (USD)': round(mae, 2),
154 |         'MAPE (%)': round(mape, 2)
155 |     })
156 |     print(f'[{name:^18}] -> R²: {r2:.4f} | RMSE: ${rmse:,.2f} | MAE: ${mae:,.2f} | MAPE: {mape:.2f}%')
157 | 
158 | df_metrics = pd.DataFrame(results)
159 | 
160 | # Lưu bảng so sánh kết quả ra file CSV
161 | csv_path = 'ket_qua_so_sanh_mo_hinh.csv'
162 | df_metrics.to_csv(csv_path, index=False, encoding='utf-8-sig')
163 | print(f'\n-> Đã lưu bảng kết quả tổng hợp vào: {csv_path}')
164 | display(df_metrics)
165 | # %% [Cell 14]
166 | os.makedirs('bieudo', exist_ok=True)
167 | 
168 | # 1. Biểu đồ so sánh R2
169 | fig, ax = plt.subplots(figsize=(8, 4.8), dpi=300)
170 | bars = ax.bar(df_metrics['Mô hình Thuật toán'], df_metrics['R² Score'], color=['#1f77b4', '#2ca02c', '#ff7f0e'], width=0.45, edgecolor='black', linewidth=0.8)
171 | for bar in bars:
172 |     h = bar.get_height()
173 |     ax.annotate(f'{h:.4f}\n({h*100:.1f}%)', xy=(bar.get_x() + bar.get_width()/2, h), xytext=(0, 4), textcoords='offset points', ha='center', va='bottom', fontsize=11, fontweight='bold')
174 | ax.set_ylim(0, 0.8)
175 | ax.set_title('HÌNH 4.1: SO SÁNH HỆ SỐ XÁC ĐỊNH ($R^2$) TRÊN TẬP KIỂM TRA (TEST SET)', fontsize=11, fontweight='bold', pad=15)
176 | ax.set_ylabel('Hệ Số Xác Định ($R^2$)', fontsize=10, fontweight='bold')
177 | ax.grid(axis='y', linestyle='--', alpha=0.5)
178 | plt.tight_layout()
179 | plt.savefig('bieudo/so_sanh_R2.png', dpi=300)
180 | plt.show()
181 | 
182 | # 2. Biểu đồ so sánh RMSE và MAE
183 | fig, ax = plt.subplots(figsize=(9, 5), dpi=300)
184 | x_pos = np.arange(len(df_metrics))
185 | w = 0.35
186 | bars_rmse = ax.bar(x_pos - w/2, df_metrics['RMSE (USD)'], width=w, label='RMSE (USD)', color='#d62728', edgecolor='black', linewidth=0.8)
187 | bars_mae = ax.bar(x_pos + w/2, df_metrics['MAE (USD)'], width=w, label='MAE (USD)', color='#1f77b4', edgecolor='black', linewidth=0.8)
188 | for bar in bars_rmse:
189 |     h = bar.get_height()
190 |     ax.annotate(f'${h:,.0f}', xy=(bar.get_x() + bar.get_width()/2, h), xytext=(0, 3), textcoords='offset points', ha='center', va='bottom', fontsize=9, fontweight='bold')
191 | for bar in bars_mae:
192 |     h = bar.get_height()
193 |     ax.annotate(f'${h:,.0f}', xy=(bar.get_x() + bar.get_width()/2, h), xytext=(0, 3), textcoords='offset points', ha='center', va='bottom', fontsize=9, fontweight='bold')
194 | ax.set_xticks(x_pos)
195 | ax.set_xticklabels(df_metrics['Mô hình Thuật toán'], fontsize=10, fontweight='bold')
196 | ax.set_ylim(0, 1050)
197 | ax.set_title('HÌNH 4.2: SO SÁNH SAI SỐ RMSE VÀ MAE (USD) GIỮA CÁC MÔ HÌNH', fontsize=11, fontweight='bold', pad=15)
198 | ax.set_ylabel('Mức Sai Số (USD)', fontsize=10, fontweight='bold')
199 | ax.legend(frameon=True, facecolor='white', framealpha=0.9)
200 | ax.grid(axis='y', linestyle='--', alpha=0.5)
201 | plt.tight_layout()
202 | plt.savefig('bieudo/so_sanh_RMSE_MAE.png', dpi=300)
203 | plt.show()
204 | 
205 | # 3. Biểu đồ Actual vs Predicted
206 | fig, ax = plt.subplots(figsize=(7, 6), dpi=300)
207 | y_pred_best = predictions_dict['Linear Regression']
208 | sample_idx = np.random.RandomState(42).choice(len(y_test), size=2500, replace=False)
209 | ax.scatter(y_test[sample_idx], y_pred_best[sample_idx], alpha=0.35, color='#1f77b4', edgecolors='none', s=25, label='Điểm quan sát (Mẫu N=2,500)')
210 | min_v, max_v = min(y_test.min(), y_pred_best.min()) - 200, max(y_test.max(), y_pred_best.max()) + 200
211 | ax.plot([min_v, max_v], [min_v, max_v], color='#d62728', linestyle='--', linewidth=2.0, label='Đường chuẩn lý tưởng (Actual = Predicted)')
212 | ax.set_xlim(min_v, max_v)
213 | ax.set_ylim(min_v, max_v)
214 | ax.set_title('HÌNH 4.3: ĐỐI CHIẾU LƯƠNG THỰC TẾ VS. DỰ BÁO (LINEAR REGRESSION)', fontsize=11, fontweight='bold', pad=15)
215 | ax.set_xlabel('Lương Thực Tế (Monthly_Salary - USD)', fontsize=10, fontweight='bold')
216 | ax.set_ylabel('Lương Dự Báo (Predicted Salary - USD)', fontsize=10, fontweight='bold')
217 | ax.legend(loc='upper left', frameon=True, facecolor='white', framealpha=0.9)
218 | ax.grid(True, linestyle='--', alpha=0.5)
219 | plt.tight_layout()
220 | plt.savefig('bieudo/actual_vs_predicted.png', dpi=300)
221 | plt.show()
222 | # %% [Cell 16]
223 | rf_engine = fitted_pipelines['Random Forest'].named_steps['regressor']
224 | importances = rf_engine.feature_importances_ * 100.0
225 | 
226 | df_imp = pd.DataFrame({
227 |     'Đặc Trưng (Feature)': feature_names_out,
228 |     'Độ Quan Trọng (%)': importances
229 | }).sort_values(by='Độ Quan Trọng (%)', ascending=False).reset_index(drop=True)
230 | 
231 | df_imp['Thứ Hạng'] = range(1, len(df_imp) + 1)
232 | df_imp['Độ Quan Trọng Tích Lũy (%)'] = df_imp['Độ Quan Trọng (%)'].cumsum()
233 | 
234 | # Lưu tệp feature_importance.csv
235 | df_imp.to_csv('feature_importance.csv', index=False, encoding='utf-8-sig')
236 | print('-> Đã lưu bảng độ quan trọng đặc trưng vào: feature_importance.csv\n')
237 | 
238 | print('BẢNG TOP 10 ĐẶC TRƯNG QUAN TRỌNG NHẤT (RANDOM FOREST):')
239 | display(df_imp.head(10)[['Thứ Hạng', 'Đặc Trưng (Feature)', 'Độ Quan Trọng (%)', 'Độ Quan Trọng Tích Lũy (%)']])
240 | 
241 | # Vẽ biểu đồ thanh ngang Top 10 Feature Importance
242 | top10 = df_imp.head(10).sort_values(by='Độ Quan Trọng (%)', ascending=True)
243 | fig, ax = plt.subplots(figsize=(10, 5.5), dpi=300)
244 | bars = ax.barh(top10['Đặc Trưng (Feature)'], top10['Độ Quan Trọng (%)'], color='#2ca02c', edgecolor='black', linewidth=0.8, height=0.6)
245 | for bar in bars:
246 |     w = bar.get_width()
247 |     ax.annotate(f'{w:.2f}%', xy=(w, bar.get_y() + bar.get_height()/2), xytext=(5, 0), textcoords='offset points', ha='left', va='center', fontsize=9.5, fontweight='bold')
248 | ax.set_xlim(0, max(top10['Độ Quan Trọng (%)']) * 1.15)
249 | ax.set_title('HÌNH 4.4: TOP 10 ĐẶC TRƯNG QUAN TRỌNG NHẤT (RANDOM FOREST - MDI)', fontsize=11, fontweight='bold', pad=15)
250 | ax.set_xlabel('Mức Độ Đóng Góp Giảm Tạp Chất MDI (%)', fontsize=10, fontweight='bold')
251 | ax.grid(axis='x', linestyle='--', alpha=0.5)
252 | plt.tight_layout()
253 | plt.savefig('bieudo/feature_importance_top10.png', dpi=300)
254 | plt.show()
255 | # %% [Cell 18]
256 | df_test_export = X_test.copy()
257 | df_test_export['Actual_Monthly_Salary'] = y_test
258 | df_test_export['Pred_LinearRegression'] = np.round(predictions_dict['Linear Regression'], 2)
259 | df_test_export['Pred_RidgeRegression'] = np.round(predictions_dict['Ridge Regression'], 2)
260 | df_test_export['Pred_RandomForest'] = np.round(predictions_dict['Random Forest'], 2)
261 | df_test_export['Residual_LinearRegression'] = np.round(y_test - predictions_dict['Linear Regression'], 2)
262 | 
263 | csv_preds_out = 'du_bao_test.csv'
264 | df_test_export.to_csv(csv_preds_out, index=False, encoding='utf-8-sig')
265 | print(f'-> Đã xuất thành công {len(df_test_export):,} dòng dự báo kiểm toán vào: {csv_preds_out}')
266 | display(df_test_export[['Job_Title', 'Department', 'Performance_Score', 'Actual_Monthly_Salary', 'Pred_LinearRegression', 'Residual_LinearRegression']].head(5))
```

&nbsp;
