import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

# Nilai Input
rho = float(input("Masukkan massa jenis zat cair (kg/m^3): "))
g = float(input("Masukkan nilai gravitasi (m/s^2): "))
h_max = float(input("Masukkan nilai ketinggian muka air (m): "))

# Perhitungan Tekanan Hidrostatis
h = np.linspace(0, h_max, 100)
p = rho * g * h  # dalam Pascal (Pa)
p_max = rho * g * h_max  # dalam Pascal (Pa)

# Konversi ke kiloPascal (kPa)
p_kpa = p / 1000.0
p_max_kpa = p_max / 1000.0

# Menampilkan Hasil di Konsol
print("\n=== HASIL PERHITUNGAN TEKANAN HIDROSTATIS ===")
print("---------------------------------------------")
print(f"Massa jenis air       : {rho} kg/m^3")
print(f"Percepatan gravitasi  : {g} m/s^2")
print(f"Tinggi muka air       : {h_max} m")
print(f"Tekanan maksimum      : {p_max:.2f} Pa")
print(f"Tekanan maksimum      : {p_max_kpa:.2f} kPa")
print("---------------------------------------------")

# Visualisasi Grafik
fig, ax = plt.subplots(figsize=(10, 7))

# Geometri Bendungan (Trapesium siku-siku)
# Sisi hulu tegak pada x = 0, sisi hilir miring ke kiri (x negatif)
lebar_puncak = 0.15 * p_max_kpa
lebar_dasar = 0.50 * p_max_kpa

bendungan = Polygon(
    [
        (-lebar_puncak, 0),       # Sudut kiri puncak
        (0, 0),                   # Sudut kanan puncak
        (0, h_max),               # Kaki hulu
        (-lebar_dasar, h_max)     # Kaki hilir
    ],
    closed=True,
    facecolor='darkgray',
    edgecolor='black',
    linewidth=2,
    alpha=0.9,
    label='Tubuh Bendung'
)
ax.add_patch(bendungan)

# Garis muka hulu bendungan tepat pada x = 0
ax.plot([0, 0], [0, h_max], color='black', linewidth=3, zorder=4)

# Distribusi tekanan hidrostatis (sebelah kanan x = 0)
ax.plot(p_kpa, h, color='blue', linewidth=2.5, label='Tekanan Hidrostatis', zorder=3)
ax.fill_betweenx(h, 0, p_kpa, color='skyblue', alpha=0.45)

# Titik tekanan maksimum
ax.scatter([p_max_kpa], [h_max], color='red', s=55, label='Tekanan Maksimum', zorder=5)

# Panah vektor tekanan hidrostatis
for i in np.linspace(8, 99, 8, dtype=int):
    ax.annotate(
        '',
        xy=(0, h[i]),
        xytext=(p_kpa[i], h[i]),
        arrowprops=dict(arrowstyle='->', color='navy', lw=1.2)
    )

# Pemberian label teks pada grafik
ax.text(-0.30 * lebar_dasar, 0.5 * h_max, 'BENDUNGAN', rotation=90,
        ha='center', va='center', fontsize=10, color='white', fontweight='bold')

ax.text(0.25 * p_max_kpa, 0.65 * h_max, 'TEKANAN AIR',
        ha='center', va='center', fontsize=10, color='navy', fontweight='bold')

ax.text(0, -0.035 * h_max, 'x = 0',
        ha='center', va='bottom', fontsize=9)

# Dimensi tinggi air (H)
x_dim = -lebar_dasar - 0.08 * p_max_kpa
ax.annotate(
    '',
    xy=(x_dim, 0),
    xytext=(x_dim, h_max),
    arrowprops=dict(arrowstyle='<->', color='black', lw=1.2)
)
ax.text(x_dim - 0.025 * p_max_kpa, h_max / 2.0, f'H = {h_max} m',
        rotation=90, ha='right', va='center', fontsize=9)

# Pengaturan sumbu dan judul grafik
ax.set_xlabel('Tekanan Hidrostatis (kPa)')
ax.set_ylabel('Kedalaman Air (m)')
ax.set_title('Distribusi Tekanan Hidrostatis pada Bendungan')

ax.set_xlim(x_dim - 0.08 * p_max_kpa, p_max_kpa * 1.18)
ax.set_ylim(h_max * 1.06, -0.08 * h_max)  # Sumbu Y dibalik (0 di permukaan, H_max di dasar)

ax.grid(True, alpha=0.6)
ax.legend(loc='upper right')

plt.tight_layout()
plt.show()
