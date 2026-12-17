import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Tiêu đề trang
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# 1. Tạo dữ liệu
data = {
    'Họ tên': ['An', 'Bình', 'Chi', 'Dũng', 'Hà', 'Lan', 'Minh', 'Nam', 'Phúc', 'Trang'],
    'Chuyên cần': [8.0, 8.5, 7.0, 9.5, 7.5, 6.0, 9.0, 7.0, 8.0, 9.5],
    'Giữa kỳ': [7.5, 8.0, 6.5, 9.0, 7.0, 6.0, 8.5, 6.5, 7.5, 9.0],
    'Cuối kỳ': [8.0, 8.5, 6.0, 9.0, 7.0, 5.5, 8.5, 7.0, 7.5, 9.5]
}
df = pd.DataFrame(data)

# 2. Tính điểm tổng kết
df['Tổng kết'] = ((0.2 * df['Chuyên cần']) + (0.3 * df['Giữa kỳ']) + (0.5 * df['Cuối kỳ'])).round(2)

# 3. Xếp loại
def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7.0:
        return 'Khá'
    elif diem >= 5.0:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xếp loại'] = df['Tổng kết'].apply(xep_loai)

# Hiển thị bảng điểm
st.subheader("1. Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True)

# 4. Thống kê
st.subheader("2. Thống kê chung")
diem_tb = df['Tổng kết'].mean()
sv_max = df.loc[df['Tổng kết'].idxmax()]
sv_min = df.loc[df['Tổng kết'].idxmin()]
sv_dat = (df['Tổng kết'] >= 5.0).sum()

col1, col2 = st.columns(2)
with col1:
    st.write(f"- **Điểm trung bình của lớp:** {diem_tb:.2f}")
    st.write(f"- **Số sinh viên đạt (≥ 5.0):** {sv_dat}")
with col2:
    st.write(f"- **Cao nhất:** {sv_max['Họ tên']} ({sv_max['Tổng kết']} điểm)")
    st.write(f"- **Thấp nhất:** {sv_min['Họ tên']} ({sv_min['Tổng kết']} điểm)")

# 5. Selectbox chọn sinh viên
st.subheader("3. Tra cứu điểm từng sinh viên")
ten_chon = st.selectbox("Chọn sinh viên cần xem:", df['Họ tên'])
sv_chon = df[df['Họ tên'] == ten_chon].iloc[0]

st.info(
    f"**Họ tên:** {sv_chon['Họ tên']} | "
    f"**Chuyên cần:** {sv_chon['Chuyên cần']} | "
    f"**Giữa kỳ:** {sv_chon['Giữa kỳ']} | "
    f"**Cuối kỳ:** {sv_chon['Cuối kỳ']} | "
    f"**Tổng kết:** {sv_chon['Tổng kết']} | "
    f"**Xếp loại:** {sv_chon['Xếp loại']}"
)

# 6. Biểu đồ
st.subheader("4. Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(8, 4.5))
ax.barh(df['Họ tên'], df['Tổng kết'], color='#4A90E2')
ax.set_xlabel('Điểm tổng kết')
ax.set_ylabel('Tên sinh viên')
ax.set_title('BIỂU ĐỒ ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN')
ax.set_xlim(0, 10)
ax.invert_yaxis()
ax.grid(axis='x', linestyle='--', alpha=0.5)
st.pyplot(fig)

# 7. Thông tin người tạo ứng dụng ở cuối trang (chữ nhỏ)
st.markdown("---")
st.caption("Người tạo ứng dụng: Lưu Ngọc Như Ý - MSSV: [082308004380]")
