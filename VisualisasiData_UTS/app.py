import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Judul halaman
st.title("📊 Dashboard Penjualan 2022")

# Load data
df = pd.read_csv("Copy of finalProj_df - 2022.csv")

# Ubah kolom tanggal jadi datetime
df['order_date'] = pd.to_datetime(df['order_date'])

# --- Line Chart: Tren Penjualan per Bulan ---
monthly = df.groupby(df['order_date'].dt.to_period('M')).sum(numeric_only=True)
monthly.index = monthly.index.to_timestamp()

st.subheader("Tren Penjualan per Bulan")
fig1, ax1 = plt.subplots(figsize=(8,4))
ax1.plot(monthly.index, monthly['before_discount'], marker='o', label='Sebelum Diskon')
ax1.plot(monthly.index, monthly['after_discount'], marker='s', label='Setelah Diskon')
ax1.set_title("Tren Penjualan 2022")
ax1.set_xlabel("Bulan")
ax1.set_ylabel("Nilai Penjualan (Rp)")
ax1.legend()
st.pyplot(fig1)

# --- Bar Chart: Penjualan per Kategori ---
st.subheader("Total Penjualan per Kategori Produk")
category_sales = df.groupby('category')['after_discount'].sum().sort_values(ascending=False)

fig2, ax2 = plt.subplots(figsize=(8,4))
category_sales.plot(kind='bar', color='skyblue', ax=ax2, edgecolor='black')
ax2.set_title("Total Penjualan per Kategori")
ax2.set_xlabel("Kategori")
ax2.set_ylabel("Total Penjualan (Rp)")
st.pyplot(fig2)

# Insight sederhana
st.markdown("""
### 💡 Insight:
- Penjualan tertinggi terjadi pada pertengahan tahun 2022.
- Kategori **Elektronik** mendominasi total penjualan.
""")
