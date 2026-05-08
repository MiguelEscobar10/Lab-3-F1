import pandas as pd
import matplotlib.pyplot as plt


# ============================================================
# DATOS TABLA 5 - GOMA
# ============================================================

tabla5_goma = pd.DataFrame({
    "Masa agregada (g)": [0, 100, 200, 300, 400],
    "Peso total (N)": [1.02024, 2.00124, 2.98224, 3.96324, 4.94424],
    "Incerteza peso total (N)": [0.000491, 0.000491, 0.000491, 0.000491, 0.000491],
    "X (cm)": [28.90, 24.50, 23.90, 21.80, 20.70],
    "Incerteza X (cm)": [0.05, 0.05, 0.05, 0.05, 0.05]
})


# ============================================================
# DATOS TABLA 5 - TEFLÓN
# ============================================================

tabla5_teflon = pd.DataFrame({
    "Masa agregada (g)": [0, 100, 200, 300, 400],
    "Peso total (N)": [1.036917, 2.017917, 2.998917, 3.979917, 4.960917],
    "Incerteza peso total (N)": [0.000491, 0.000491, 0.000491, 0.000491, 0.000491],
    "X (cm)": [38.60, 35.60, 33.00, 36.50, 42.00],
    "Incerteza X (cm)": [0.05, 0.05, 0.05, 0.05, 0.05]
})


# ============================================================
# GRÁFICA: X VS PESO TOTAL
# ============================================================

plt.figure(figsize=(8, 5))

plt.errorbar(
    tabla5_goma["X (cm)"],
    tabla5_goma["Peso total (N)"],
    xerr=tabla5_goma["Incerteza X (cm)"],
    yerr=tabla5_goma["Incerteza peso total (N)"],
    marker="o",
    capsize=4,
    label="Azul con tiras de goma"
)

plt.errorbar(
    tabla5_teflon["X (cm)"],
    tabla5_teflon["Peso total (N)"],
    xerr=tabla5_teflon["Incerteza X (cm)"],
    yerr=tabla5_teflon["Incerteza peso total (N)"],
    marker="o",
    capsize=4,
    label="Azul con tiras de teflón"
)

plt.title("Tabla 5: X vs Peso total")
plt.xlabel("X (cm)")
plt.ylabel("Peso total (N)")
plt.grid(True)
plt.legend()
plt.tight_layout()

plt.savefig("tabla5_x_vs_peso_total.png", dpi=300)
plt.show()


print("Gráfica generada correctamente:")
print("tabla5_x_vs_peso_total.png")