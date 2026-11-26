import os
import sys
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Ensure local sklearn package can be imported
sys.path.insert(0, os.path.abspath('Chuong4_Machine_Learning'))
sys.path.insert(0, os.path.abspath('.'))

import sklearn
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder, OrdinalEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error, mean_absolute_percentage_error

print("=" * 70)
print(f"BẮT ĐẦU QUY TRÌNH THỰC NGHIỆM MACHINE LEARNING (scikit-learn v{sklearn.__version__})")
print("=" * 70)

# 1. Đọc và kiểm tra dữ liệu
csv_path = 'data_pythonkhdl_cleaned_phase.csv'
if not os.path.exists(csv_path):
    raise FileNotFoundError(f"Không tìm thấy file {csv_path}")

df = pd.read_csv(csv_path)
print(f"Kích thước tập dữ liệu: {df.shape[0]:,} dòng x {df.shape[1]} cột")

# Danh sách đặc trưng X và biến mục tiêu Y
features_X = [
    'Job_Title', 'Department', 'Education_Level', 'Gender',
    'Age', 'Years_At_Company', 'Performance_Score',
    'Work_Hours_Per_Week', 'Overtime_Hours', 'Projects_Handled',
    'Sick_Days', 'Remote_Work_Frequency', 'Team_Size', 'Training_Hours'
]
target_Y = 'Monthly_Salary'

# Kiểm tra sự tồn tại của các cột
for col in features_X + [target_Y]:
    assert col in df.columns, f"Cột {col} không tồn tại trong dữ liệu!"

# Kiểm tra phân phối biến mục tiêu
y_skew = df[target_Y].skew()
y_mean = df[target_Y].mean()
y_median = df[target_Y].median()
y_std = df[target_Y].std()
print(f"Biến mục tiêu {target_Y}: Mean=${y_mean:,.2f}, Median=${y_median:,.2f}, Std=${y_std:,.2f}, Skewness={y_skew:+.4f}")
print("-> Quyết định: Giữ nguyên thang đo gốc USD (không biến đổi logarit) do độ lệch Skewness xấp xỉ 0 (phân phối đối xứng).")

# 2. Tách X và Y (loại bỏ Employee_ID và Resigned)
X = df[features_X].copy()
y = df[target_Y].values.astype(np.float64)

# 3. Chia tập Train và Test (80% Train, 20% Test, random_state=42)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, shuffle=True)
print(f"Số lượng quan sát tập Huấn luyện (Train): {len(X_train):,} dòng ({len(X_train)/len(df)*100:.1f}%)")
print(f"Số lượng quan sát tập Kiểm tra (Test):    {len(X_test):,} dòng ({len(X_test)/len(df)*100:.1f}%)")

# 4. Xây dựng Pipeline và ColumnTransformer
numeric_features = [
    'Age', 'Years_At_Company', 'Performance_Score', 'Work_Hours_Per_Week',
    'Overtime_Hours', 'Projects_Handled', 'Sick_Days', 'Remote_Work_Frequency',
    'Team_Size', 'Training_Hours'
]
ordinal_features = ['Education_Level']
nominal_features = ['Job_Title', 'Department', 'Gender']

edu_categories = [['High School', 'Bachelor', 'Master', 'PhD']]

preprocessor = ColumnTransformer(
    transformers=[
        ('num', StandardScaler(), numeric_features),
        ('ord', OrdinalEncoder(categories=edu_categories), ordinal_features),
        ('nom', OneHotEncoder(handle_unknown='ignore', sparse_output=False), nominal_features)
    ],
    remainder='drop'
)

# 5. Huấn luyện 3 mô hình hồi quy
models = {
    'Linear Regression': LinearRegression(fit_intercept=True),
    'Ridge Regression': Ridge(alpha=1.0, fit_intercept=True),
    'Random Forest': RandomForestRegressor(
        n_estimators=30,
        max_depth=12,
        min_samples_split=20,
        max_features='sqrt',
        random_state=42,
        n_jobs=-1
    )
}

pipelines = {}
predictions = {}
metrics_list = []

print("\n" + "=" * 70)
print("HUẤN LUYỆN VÀ ĐÁNH GIÁ 3 MÔ HÌNH TRÊN TẬP TEST")
print("=" * 70)

for name, model in models.items():
    print(f"Đang huấn luyện mô hình: {name}...")
    pipe = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('regressor', model)
    ])
    
    # Chỉ fit trên tập Train
    pipe.fit(X_train, y_train)
    pipelines[name] = pipe
    
    # Dự báo trên tập Test
    y_pred = pipe.predict(X_test)
    predictions[name] = y_pred
    
    # Tính 4 chỉ số
    r2 = r2_score(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))
    mae = mean_absolute_error(y_test, y_pred)
    mape = mean_absolute_percentage_error(y_test, y_pred) * 100.0
    
    metrics_list.append({
        'Mô hình': name,
        'R² Score': round(r2, 4),
        'RMSE (USD)': round(rmse, 2),
        'MAE (USD)': round(mae, 2),
        'MAPE (%)': round(mape, 2)
    })
    print(f"  -> {name}: R² = {r2:.4f} | RMSE = ${rmse:,.2f} | MAE = ${mae:,.2f} | MAPE = {mape:.2f}%")

df_results = pd.DataFrame(metrics_list)
print("\nBẢNG TỔNG HỢP HIỆU NĂNG 3 MÔ HÌNH TRÊN TẬP TEST:")
print(df_results.to_string(index=False))

# Xuất kết quả so sánh mô hình ra CSV
out_dir = 'Chuong4_Machine_Learning'
os.makedirs(out_dir, exist_ok=True)
csv_results_path = os.path.join(out_dir, 'ket_qua_so_sanh_mo_hinh.csv')
df_results.to_csv(csv_results_path, index=False, encoding='utf-8-sig')
print(f"-> Đã lưu bảng kết quả vào: {csv_results_path}")

# 6. Trích xuất Feature Importance từ Random Forest
rf_model = pipelines['Random Forest'].named_steps['regressor']
prep_fitted = pipelines['Random Forest'].named_steps['preprocessor']
feature_names_out = prep_fitted.get_feature_names_out()

rf_importances = rf_model.feature_importances_ * 100.0

df_importance = pd.DataFrame({
    'Dac_Trung': feature_names_out,
    'Do_Quan_Trong_Phan_Tram': rf_importances
}).sort_values(by='Do_Quan_Trong_Phan_Tram', ascending=False).reset_index(drop=True)

df_importance['Thu_Hang'] = range(1, len(df_importance) + 1)
df_importance['Do_Quan_Trong_Tich_Luy_%'] = df_importance['Do_Quan_Trong_Phan_Tram'].cumsum()

csv_importance_path = os.path.join(out_dir, 'feature_importance.csv')
df_importance.to_csv(csv_importance_path, index=False, encoding='utf-8-sig')
print(f"-> Đã lưu bảng Feature Importance vào: {csv_importance_path}")

print("\nTOP 10 ĐẶC TRƯNG QUAN TRỌNG NHẤT (RANDOM FOREST):")
print(df_importance.head(10)[['Thu_Hang', 'Dac_Trung', 'Do_Quan_Trong_Phan_Tram', 'Do_Quan_Trong_Tich_Luy_%']].to_string(index=False))

# 7. Xuất file dự báo trên tập Test
df_test_preds = X_test.copy()
df_test_preds['Actual_Monthly_Salary'] = y_test
df_test_preds['Pred_LinearRegression'] = np.round(predictions['Linear Regression'], 2)
df_test_preds['Pred_RidgeRegression'] = np.round(predictions['Ridge Regression'], 2)
df_test_preds['Pred_RandomForest'] = np.round(predictions['Random Forest'], 2)
df_test_preds['Residual_BestModel_OLS'] = np.round(y_test - predictions['Linear Regression'], 2)

csv_preds_path = os.path.join(out_dir, 'du_bao_test.csv')
df_test_preds.to_csv(csv_preds_path, index=False, encoding='utf-8-sig')
print(f"-> Đã lưu file dự báo tập Test vào: {csv_preds_path}")

# 8. Trực quan hóa kết quả (Lưu >= 300 DPI)
bieudo_dir = os.path.join(out_dir, 'bieudo')
os.makedirs(bieudo_dir, exist_ok=True)

# Thiết lập phong cách đồ họa chuyên nghiệp
plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['axes.edgecolor'] = '#cccccc'
plt.rcParams['axes.linewidth'] = 0.8

# Biểu đồ 1: So sánh R² của 3 mô hình
fig, ax = plt.subplots(figsize=(8, 5), dpi=300)
colors = ['#1f77b4', '#2ca02c', '#ff7f0e']
bars = ax.bar(df_results['Mô hình'], df_results['R² Score'], color=colors, width=0.5, edgecolor='black', linewidth=0.8)

for bar in bars:
    height = bar.get_height()
    ax.annotate(f'{height:.4f}\n({height*100:.1f}%)',
                xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 4), textcoords="offset points",
                ha='center', va='bottom', fontsize=11, fontweight='bold')

ax.set_ylim(0, 0.8)
ax.set_title('HÌNH 4.1: SO SÁNH HỆ SỐ XÁC ĐỊNH ($R^2$) TRÊN TẬP KIỂM TRA (TESTING SET)', fontsize=12, fontweight='bold', pad=15)
ax.set_xlabel('Thuật Toán Hồi Quy', fontsize=11, fontweight='bold', labelpad=10)
ax.set_ylabel('Hệ Số Xác Định ($R^2$)', fontsize=11, fontweight='bold', labelpad=10)
ax.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
fig1_path = os.path.join(bieudo_dir, 'so_sanh_R2.png')
plt.savefig(fig1_path, dpi=300)
plt.close()
print(f"-> Đã lưu biểu đồ: {fig1_path}")

# Biểu đồ 2: So sánh RMSE và MAE
fig, ax = plt.subplots(figsize=(9, 5.5), dpi=300)
x_pos = np.arange(len(df_results))
bar_width = 0.35

bars_rmse = ax.bar(x_pos - bar_width/2, df_results['RMSE (USD)'], width=bar_width, label='RMSE (USD)', color='#d62728', edgecolor='black', linewidth=0.8)
bars_mae = ax.bar(x_pos + bar_width/2, df_results['MAE (USD)'], width=bar_width, label='MAE (USD)', color='#1f77b4', edgecolor='black', linewidth=0.8)

for bar in bars_rmse:
    h = bar.get_height()
    ax.annotate(f'${h:,.0f}', xy=(bar.get_x() + bar.get_width()/2, h), xytext=(0, 3), textcoords="offset points", ha='center', va='bottom', fontsize=9, fontweight='bold')

for bar in bars_mae:
    h = bar.get_height()
    ax.annotate(f'${h:,.0f}', xy=(bar.get_x() + bar.get_width()/2, h), xytext=(0, 3), textcoords="offset points", ha='center', va='bottom', fontsize=9, fontweight='bold')

ax.set_xticks(x_pos)
ax.set_xticklabels(df_results['Mô hình'], fontsize=11, fontweight='bold')
ax.set_ylim(0, 1050)
ax.set_title('HÌNH 4.2: SO SÁNH SAI SỐ RMSE VÀ MAE GIỮA CÁC MÔ HÌNH HỒI QUY', fontsize=12, fontweight='bold', pad=15)
ax.set_xlabel('Thuật Toán Hồi Quy', fontsize=11, fontweight='bold', labelpad=10)
ax.set_ylabel('Mức Sai Số (USD)', fontsize=11, fontweight='bold', labelpad=10)
ax.legend(frameon=True, facecolor='white', framealpha=0.9)
ax.grid(axis='y', linestyle='--', alpha=0.5)
plt.tight_layout()
fig2_path = os.path.join(bieudo_dir, 'so_sanh_RMSE_MAE.png')
plt.savefig(fig2_path, dpi=300)
plt.close()
print(f"-> Đã lưu biểu đồ: {fig2_path}")

# Biểu đồ 3: Actual vs Predicted của mô hình tốt nhất (Linear Regression)
fig, ax = plt.subplots(figsize=(7.5, 6.5), dpi=300)
y_pred_best = predictions['Linear Regression']

# Lấy mẫu 2,000 điểm ngẫu nhiên để biểu đồ phân tán rõ nét, không bị đen đặc
sample_mask = np.random.RandomState(42).choice(len(y_test), size=2500, replace=False)
ax.scatter(y_test[sample_mask], y_pred_best[sample_mask], alpha=0.35, color='#1f77b4', edgecolors='none', s=25, label='Điểm quan sát (Mẫu N=2,500)')

# Đường chéo lý tưởng 45 độ (y = x)
min_val = min(y_test.min(), y_pred_best.min()) - 200
max_val = max(y_test.max(), y_pred_best.max()) + 200
ax.plot([min_val, max_val], [min_val, max_val], color='#d62728', linestyle='--', linewidth=2.0, label='Đường chuẩn tuyệt đối (Actual = Predicted)')

ax.set_xlim(min_val, max_val)
ax.set_ylim(min_val, max_val)
ax.set_title('HÌNH 4.3: ĐỐI CHIẾU LƯƠNG THỰC TẾ VS. DỰ BÁO (MÔ HÌNH LINEAR REGRESSION)', fontsize=11, fontweight='bold', pad=15)
ax.set_xlabel('Mức Lương Thực Tế (Monthly_Salary - USD)', fontsize=10, fontweight='bold', labelpad=10)
ax.set_ylabel('Mức Lương Dự Báo (Predicted Salary - USD)', fontsize=10, fontweight='bold', labelpad=10)
ax.legend(loc='upper left', frameon=True, facecolor='white', framealpha=0.9)
ax.grid(True, linestyle='--', alpha=0.5)
plt.tight_layout()
fig3_path = os.path.join(bieudo_dir, 'actual_vs_predicted.png')
plt.savefig(fig3_path, dpi=300)
plt.close()
print(f"-> Đã lưu biểu đồ: {fig3_path}")

# Biểu đồ 4: Top 10 Feature Importance
top10_imp = df_importance.head(10).sort_values(by='Do_Quan_Trong_Phan_Tram', ascending=True)

# Đặt tên tiếng Việt rõ nghĩa cho biểu đồ
vietnamese_names = {
    'nom__Job_Title_Technician': 'Chức danh: Technician (Kỹ thuật viên)',
    'num__Performance_Score': 'Điểm Hiệu suất (Performance Score)',
    'nom__Job_Title_Manager': 'Chức danh: Manager (Trưởng phòng/Quản lý)',
    'nom__Job_Title_Engineer': 'Chức danh: Engineer (Kỹ sư)',
    'nom__Job_Title_Analyst': 'Chức danh: Analyst (Chuyên viên phân tích)',
    'nom__Job_Title_Specialist': 'Chức danh: Specialist (Chuyên viên)',
    'nom__Job_Title_Consultant': 'Chức danh: Consultant (Tư vấn viên)',
    'nom__Job_Title_Developer': 'Chức danh: Developer (Lập trình viên)',
    'num__Training_Hours': 'Số Giờ Đào tạo (Training Hours)',
    'num__Overtime_Hours': 'Số Giờ Làm thêm (Overtime Hours)',
    'num__Years_At_Company': 'Thâm niên (Years at Company)',
    'ord__Education_Level': 'Trình độ Học vấn (Education Level)'
}
labels_vn = [vietnamese_names.get(x, x) for x in top10_imp['Dac_Trung']]

fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
bars_imp = ax.barh(labels_vn, top10_imp['Do_Quan_Trong_Phan_Tram'], color='#2ca02c', edgecolor='black', linewidth=0.8, height=0.6)

for bar in bars_imp:
    w = bar.get_width()
    ax.annotate(f'{w:.2f}%', xy=(w, bar.get_y() + bar.get_height()/2), xytext=(5, 0), textcoords="offset points", ha='left', va='center', fontsize=10, fontweight='bold')

ax.set_xlim(0, max(top10_imp['Do_Quan_Trong_Phan_Tram']) * 1.15)
ax.set_title('HÌNH 4.4: TOP 10 ĐẶC TRƯNG QUAN TRỌNG NHẤT (MÔ HÌNH RANDOM FOREST)', fontsize=12, fontweight='bold', pad=15)
ax.set_xlabel('Độ Quan Trọng Giảm Thiểu Tạp Chất - MDI (%)', fontsize=11, fontweight='bold', labelpad=10)
ax.grid(axis='x', linestyle='--', alpha=0.5)
plt.tight_layout()
fig4_path = os.path.join(bieudo_dir, 'feature_importance_top10.png')
plt.savefig(fig4_path, dpi=300)
plt.close()
print(f"-> Đã lưu biểu đồ: {fig4_path}")

print("\n" + "=" * 70)
print("HOÀN THÀNH TOÀN BỘ QUY TRÌNH THỰC NGHIỆM VÀ XUẤT BẢN FILE ĐẦU RA!")
print("=" * 70)
