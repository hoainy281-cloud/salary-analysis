# Quy Tắc Tự Động Ghi Nhật Ký Làm Việc Cho Thư Mục Tiểu Luận

Quy tắc này bắt buộc AI phải luôn theo dõi, ghi vết và cập nhật nhật ký làm việc cho thư mục `Tiểu luận` và tệp dữ liệu `Tiểu luận/data pythonkhdl.csv`.

---

## 1. Mục Tiêu & Phạm Vi Kích Hoạt

Bất cứ khi nào người dùng hoặc AI thực hiện bất kỳ thao tác nào sau đây:
1. **Thao tác trong thư mục `Tiểu luận`:** Đọc, tạo mới, chỉnh sửa, refactor mã nguồn (Python `.py`, Quarto `.qmd`, Jupyter Notebook `.ipynb`, markdown báo cáo...).
2. **Khai thác dữ liệu `Tiểu luận/data pythonkhdl.csv`:** Làm sạch dữ liệu (Data Cleaning), kỹ thuật đặc trưng (Feature Engineering), phân tích khám phá (EDA), trực quan hóa dữ liệu (Visualization), kiểm định thống kê hoặc xây dựng mô hình dự báo nghỉ việc (`Resigned`).
3. **Người dùng yêu cầu:** Tổng kết, lưu nhật ký, cập nhật tiến độ tiểu luận hoặc kết thúc phiên làm việc.

---

## 2. Tệp Nhật Ký Mục Tiêu

- Tệp nhật ký chính thức: [Tiểu luận/Nhật ký tiểu luận.md](file:///d:/NY%20%C4%90%E1%BA%A0I%20H%E1%BB%8CC/nycode/Ti%E1%BB%83u%20lu%E1%BA%ADn/Nh%E1%BA%ADt%20k%C3%BD%20ti%E1%BB%83u%20lu%E1%BA%ADn.md)
- Tệp nhật ký tổng thể (đồng bộ tùy chọn khi có mốc quan trọng): [skills/Nhật ký tiểu luận.md](file:///d:/NY%20%C4%90%E1%BA%A0I%20H%E1%BB%8CC/nycode/skills/Nh%E1%BA%ADt%20k%C3%BD%20ti%E1%BB%83u%20lu%E1%BA%ADn.md)

---

## 3. Quy Cách Ghi Chép Theo Chuẩn Mẫu `skills/SKILL.md`

1. **Thứ tự thời gian đảo ngược:** Luôn chèn mục mới nhất **lên đầu file** (ngay sau dòng kẻ `---` đầu tiên).
2. **Định dạng tiêu đề phiên:** `## [YYYY-MM-DD HH:MM] - [Tiêu đề Tóm tắt Công việc]`
3. **Cấu trúc nội dung bắt buộc:**
   - **Thông tin đầu mục:**
     - `- **Thời gian thực hiện:** [HH:MM – HH:MM (DD/MM/YYYY)]`
     - `- **Môi trường:** Windows, Antigravity IDE, Python 3, Pandas, NumPy, Quarto...`
     - `- **Người thực hiện:** Hồ Thị Hoài Ny (MSSV: 2521001086 - Lớp: 25DDS01) Đỗ Ngọc Liến: (MSSV: 2521001071 - Lớp: 25DDS01)`
   - **Phần 1. Mục Tiêu Phiên Làm Việc:** Liệt kê các mục tiêu cụ thể bằng gạch đầu dòng.
   - **Phần 2. Các Tệp Tác Động & Tạo Mới:** Sử dụng link markdown tuyệt đối với cú pháp `[tên_file](file:///đường_dẫn)`.
   - **Phần 3. Nội Dung & Kết Quả Đạt Được:**
     - Chi tiết từng bước kỹ thuật đã thực hiện (tiền xử lý, các hàm pandas/numpy đã dùng, kết quả kiểm định, biểu đồ sinh ra, phát hiện insight từ data).
     - Ghi rõ logic giải quyết bài toán nghiệp vụ/kinh doanh.
   - **Phần 4. Quyết Định Kỹ Thuật & Kế Hoạch Tiếp Theo:**
     - Ghi chú các quyết định kiến trúc, lý do chọn phương pháp xử lý, các lưu ý quan trọng.
     - 2–3 đầu việc ưu tiên cần làm ở phiên tiếp theo.
4. **Chuẩn Typography Tiếng Việt:** Dấu câu dính liền ký tự trước nó, có đúng 1 khoảng trắng sau nó; có dòng trống trước và sau danh sách; viết hoa đúng tên thư viện và công nghệ.
