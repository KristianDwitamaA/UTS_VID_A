# Import library
import pandas as pd
import matplotlib.pyplot as plt

# Baca data Excel
df = pd.read_csv(r"E:\ATMA\SEMESTER 5\VisualisasiData_UTS\Copy of finalProj_df - 2022.csv")


# Cek kolom apa saja yang ada
print("Kolom tersedia:", df.columns.tolist())

# Pastikan kolom tanggal dikonversi ke datetime
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")

# Hitung total penjualan (before_discount) dan laba bersih (after_discount - cogs)
df["profit"] = df["after_discount"] - df["cogs"]

# Kelompokkan data per bulan (2022)
monthly = df.groupby(df["order_date"].dt.to_period("M")).agg({
    "before_discount": "sum",
    "profit": "sum"
}).reset_index()
monthly["order_date"] = monthly["order_date"].dt.to_timestamp()

# Buat grafik
plt.figure(figsize=(10,5))
plt.plot(monthly["order_date"], monthly["before_discount"], marker='o', label='Value Sales (Before Discount)')
plt.plot(monthly["order_date"], monthly["profit"], marker='s', label='Net Profit')
plt.title("Campaign Performance 2022")
plt.xlabel("Month")
plt.ylabel("Value (Rp)")
plt.legend()
plt.grid(True)
plt.tight_layout()

# Simpan dan tampilkan grafik
plt.savefig("grafik_sales.png")
plt.show()

category_sales = df.groupby('category')['after_discount'].sum().sort_values(ascending=False)

plt.figure(figsize=(10,5))
category_sales.plot(kind='bar', color='skyblue', edgecolor='black')
plt.title('Total Penjualan per Kategori Produk (2022)')
plt.xlabel('Kategori Produk')
plt.ylabel('Total Penjualan (Rp)')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig("grafik_kategori.png")
plt.show()