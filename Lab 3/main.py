import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# ============================================================
# FUNCIONES BÁSICAS
# ============================================================

def pedir_float(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Error: ingresá un número válido.")


def calcular_peso(masa_g, inc_masa_g, g):
    """
    Calcula peso e incerteza del peso.

    P = m*g
    ΔP = Δm*g
    """
    masa_kg = masa_g / 1000
    inc_masa_kg = inc_masa_g / 1000

    peso_N = masa_kg * g
    inc_peso_N = inc_masa_kg * g

    return peso_N, inc_peso_N


def calcular_peso_total_con_incerteza_fija(masa_cazuela_g, inc_masa_cazuela_g, masa_agregada_g, g):
    """
    Calcula el peso total:

    Peso total = Peso cazuela + Peso masa agregada

    PERO la incerteza del peso total se deja fija.
    Es decir, solo se usa la primera incerteza:

    ΔPtotal = ΔPcazuela

    Por eso, para 0 g, 100 g, 200 g, 300 g y 400 g
    la incerteza será la misma.
    """

    peso_cazuela_N, inc_peso_cazuela_N = calcular_peso(
        masa_cazuela_g,
        inc_masa_cazuela_g,
        g
    )

    peso_agregado_N, _ = calcular_peso(
        masa_agregada_g,
        0,
        g
    )

    peso_total_N = peso_cazuela_N + peso_agregado_N
    masa_total_g = masa_cazuela_g + masa_agregada_g

    inc_peso_total_N = inc_peso_cazuela_N

    return (
        masa_total_g,
        peso_cazuela_N,
        inc_peso_cazuela_N,
        peso_agregado_N,
        peso_total_N,
        inc_peso_total_N
    )


def incertidumbre_division(resultado, A, inc_A, B, inc_B):
    """
    Para R = A/B:

    ΔR = R * sqrt((ΔA/A)^2 + (ΔB/B)^2)
    """
    if A == 0 or B == 0:
        return np.nan

    return resultado * np.sqrt((inc_A / A) ** 2 + (inc_B / B) ** 2)


def calcular_mu_fuerza(fuerza_N, inc_fuerza_N, peso_total_N, inc_peso_total_N):
    """
    μC = F / N
    """
    mu = fuerza_N / peso_total_N

    inc_mu = incertidumbre_division(
        resultado=mu,
        A=fuerza_N,
        inc_A=inc_fuerza_N,
        B=peso_total_N,
        inc_B=inc_peso_total_N
    )

    return mu, inc_mu


def calcular_mu_xy(x_cm, inc_x_cm, y_cm, inc_y_cm):
    """
    μC = Y / X
    """
    mu = y_cm / x_cm

    inc_mu = incertidumbre_division(
        resultado=mu,
        A=y_cm,
        inc_A=inc_y_cm,
        B=x_cm,
        inc_B=inc_x_cm
    )

    return mu, inc_mu


def promedio_con_incertidumbre(valores, incertidumbres):
    valores = np.array(valores, dtype=float)
    incertidumbres = np.array(incertidumbres, dtype=float)

    promedio = np.mean(valores)
    inc_promedio = np.sqrt(np.sum(incertidumbres ** 2)) / len(incertidumbres)

    return promedio, inc_promedio


def banner(texto):
    print("\n" + "=" * 80)
    print(texto)
    print("=" * 80)


def separador_masa(masa_agregada):
    print("\n" + "-" * 60)
    print(f"Masa agregada: {masa_agregada} g")
    print("-" * 60)


def mostrar_resultado_tabla(nombre_tabla, tabla, tipo_mu=None):
    print("\n" + "#" * 80)
    print(f"RESULTADO DE {nombre_tabla}")
    print("#" * 80)

    pd.set_option("display.max_columns", None)
    pd.set_option("display.width", 220)

    print(tabla)

    if tipo_mu is not None:
        mu_prom = tabla.loc[0, f"{tipo_mu} PROM"]
        inc_mu_prom = tabla.loc[0, f"Incerteza {tipo_mu} PROM"]
        print(f"\n{tipo_mu} promedio = {mu_prom:.4f} ± {inc_mu_prom:.4f}")


# ============================================================
# TABLA 1
# ============================================================

def pedir_tabla_1(g):
    banner("TABLA 1: MASA Y PESO DE LAS CAZUELAS")

    cazuelas = [
        "Azul con tiras de goma",
        "Azul con tiras de teflón"
    ]

    datos = []

    for cazuela in cazuelas:
        print(f"\nDatos para: {cazuela}")

        masa_g = pedir_float("Masa de la cazuela (g): ")
        inc_masa_g = pedir_float("Incerteza de la masa de la cazuela (g): ")

        peso_N, inc_peso_N = calcular_peso(masa_g, inc_masa_g, g)

        print(f"Peso calculado: {peso_N:.5f} N ± {inc_peso_N:.5f} N")

        datos.append({
            "Cazuela": cazuela,
            "Masa (g)": masa_g,
            "Incerteza masa (g)": inc_masa_g,
            "Peso (N)": peso_N,
            "Incerteza peso (N)": inc_peso_N
        })

    tabla = pd.DataFrame(datos)

    mostrar_resultado_tabla("TABLA 1", tabla)

    return tabla


# ============================================================
# TABLA 4
# COEFICIENTE DE FRICCIÓN CINÉTICO - PRIMER MÉTODO
# μC = F / N
# ============================================================

def pedir_tabla_4_fuerza(nombre_cazuela, masa_cazuela_g, inc_masa_cazuela_g, g):
    banner(f"TABLA 4: COEFICIENTE DE FRICCIÓN CINÉTICO - PRIMER MÉTODO - {nombre_cazuela}")

    masas_agregadas = [0, 100, 200, 300, 400]
    resultados = []

    for masa_agregada_g in masas_agregadas:
        separador_masa(masa_agregada_g)

        (
            masa_total_g,
            peso_cazuela_N,
            inc_peso_cazuela_N,
            peso_agregado_N,
            peso_total_N,
            inc_peso_total_N
        ) = calcular_peso_total_con_incerteza_fija(
            masa_cazuela_g,
            inc_masa_cazuela_g,
            masa_agregada_g,
            g
        )

        print(f"Peso cazuela: {peso_cazuela_N:.5f} N ± {inc_peso_cazuela_N:.5f} N")
        print(f"Peso masa agregada: {peso_agregado_N:.5f} N")
        print(f"Peso total: {peso_total_N:.5f} N ± {inc_peso_total_N:.5f} N")

        fuerza_N = pedir_float("Fuerza medida / necesaria para mover la cazuela (N): ")
        inc_fuerza_N = pedir_float("Incerteza de la fuerza (N): ")

        mu, inc_mu = calcular_mu_fuerza(
            fuerza_N,
            inc_fuerza_N,
            peso_total_N,
            inc_peso_total_N
        )

        resultados.append({
            "Cazuela": nombre_cazuela,
            "Masa agregada (g)": masa_agregada_g,
            "Masa total (g)": masa_total_g,
            "Peso cazuela (N)": peso_cazuela_N,
            "Incerteza peso cazuela (N)": inc_peso_cazuela_N,
            "Peso masa agregada (N)": peso_agregado_N,
            "Peso total (N)": peso_total_N,
            "Incerteza peso total (N)": inc_peso_total_N,
            "Fuerza medida (N)": fuerza_N,
            "Incerteza fuerza (N)": inc_fuerza_N,
            "μC": mu,
            "Incerteza μC": inc_mu
        })

    tabla = pd.DataFrame(resultados)

    mu_prom, inc_mu_prom = promedio_con_incertidumbre(
        tabla["μC"],
        tabla["Incerteza μC"]
    )

    tabla["μC PROM"] = np.nan
    tabla["Incerteza μC PROM"] = np.nan

    tabla.loc[0, "μC PROM"] = mu_prom
    tabla.loc[0, "Incerteza μC PROM"] = inc_mu_prom

    mostrar_resultado_tabla(f"TABLA 4 - {nombre_cazuela}", tabla, "μC")

    return tabla


# ============================================================
# TABLA 5
# COEFICIENTE DE FRICCIÓN CINÉTICO - SEGUNDO MÉTODO
# μC = Y / X
# ============================================================

def pedir_tabla_5_xy(nombre_cazuela, masa_cazuela_g, inc_masa_cazuela_g, g):
    banner(f"TABLA 5: COEFICIENTE DE FRICCIÓN CINÉTICO - SEGUNDO MÉTODO - {nombre_cazuela}")

    masas_agregadas = [0, 100, 200, 300, 400]
    resultados = []

    for masa_agregada_g in masas_agregadas:
        separador_masa(masa_agregada_g)

        (
            masa_total_g,
            peso_cazuela_N,
            inc_peso_cazuela_N,
            peso_agregado_N,
            peso_total_N,
            inc_peso_total_N
        ) = calcular_peso_total_con_incerteza_fija(
            masa_cazuela_g,
            inc_masa_cazuela_g,
            masa_agregada_g,
            g
        )

        print(f"Peso cazuela: {peso_cazuela_N:.5f} N ± {inc_peso_cazuela_N:.5f} N")
        print(f"Peso masa agregada: {peso_agregado_N:.5f} N")
        print(f"Peso total: {peso_total_N:.5f} N ± {inc_peso_total_N:.5f} N")

        x_cm = pedir_float("X (cm): ")
        inc_x_cm = pedir_float("Incerteza de X (cm): ")

        y_cm = pedir_float("Y (cm): ")
        inc_y_cm = pedir_float("Incerteza de Y (cm): ")

        mu, inc_mu = calcular_mu_xy(
            x_cm,
            inc_x_cm,
            y_cm,
            inc_y_cm
        )

        resultados.append({
            "Cazuela": nombre_cazuela,
            "Masa agregada (g)": masa_agregada_g,
            "Masa total (g)": masa_total_g,
            "Peso cazuela (N)": peso_cazuela_N,
            "Incerteza peso cazuela (N)": inc_peso_cazuela_N,
            "Peso masa agregada (N)": peso_agregado_N,
            "Peso total (N)": peso_total_N,
            "Incerteza peso total (N)": inc_peso_total_N,
            "X (cm)": x_cm,
            "Incerteza X (cm)": inc_x_cm,
            "Y (cm)": y_cm,
            "Incerteza Y (cm)": inc_y_cm,
            "μC": mu,
            "Incerteza μC": inc_mu
        })

    tabla = pd.DataFrame(resultados)

    mu_prom, inc_mu_prom = promedio_con_incertidumbre(
        tabla["μC"],
        tabla["Incerteza μC"]
    )

    tabla["μC PROM"] = np.nan
    tabla["Incerteza μC PROM"] = np.nan

    tabla.loc[0, "μC PROM"] = mu_prom
    tabla.loc[0, "Incerteza μC PROM"] = inc_mu_prom

    mostrar_resultado_tabla(f"TABLA 5 - {nombre_cazuela}", tabla, "μC")

    return tabla


# ============================================================
# GRÁFICAS
# ============================================================

def graficar_peso_vs_fuerza(tabla_goma, tabla_teflon):
    plt.figure(figsize=(8, 5))

    for tabla in [tabla_goma, tabla_teflon]:
        nombre = tabla["Cazuela"].iloc[0]

        plt.errorbar(
            tabla["Peso total (N)"],
            tabla["Fuerza medida (N)"],
            xerr=tabla["Incerteza peso total (N)"],
            yerr=tabla["Incerteza fuerza (N)"],
            marker="o",
            capsize=4,
            label=nombre
        )

    plt.title("Peso total vs Fuerza necesaria - Fricción cinética")
    plt.xlabel("Peso total (N)")
    plt.ylabel("Fuerza necesaria para mover la cazuela (N)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    nombre_archivo = "grafica_peso_vs_fuerza_cinetica.png"
    plt.savefig(nombre_archivo, dpi=300)
    plt.show()

    print(f"Gráfica guardada: {nombre_archivo}")


def graficar_x_vs_fuerza(tabla_5_goma, tabla_4_goma, tabla_5_teflon, tabla_4_teflon):
    plt.figure(figsize=(8, 5))

    pares = [
        (tabla_5_goma, tabla_4_goma),
        (tabla_5_teflon, tabla_4_teflon)
    ]

    for tabla_xy, tabla_fuerza in pares:
        nombre = tabla_xy["Cazuela"].iloc[0]

        plt.errorbar(
            tabla_xy["X (cm)"],
            tabla_fuerza["Fuerza medida (N)"],
            xerr=tabla_xy["Incerteza X (cm)"],
            yerr=tabla_fuerza["Incerteza fuerza (N)"],
            marker="o",
            capsize=4,
            label=nombre
        )

    plt.title("X vs Fuerza necesaria - Fricción cinética")
    plt.xlabel("X (cm)")
    plt.ylabel("Fuerza necesaria para mover la cazuela (N)")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    nombre_archivo = "grafica_x_vs_fuerza_cinetica.png"
    plt.savefig(nombre_archivo, dpi=300)
    plt.show()

    print(f"Gráfica guardada: {nombre_archivo}")


def graficar_coeficiente_vs_masa(tabla_goma, tabla_teflon, metodo):
    plt.figure(figsize=(8, 5))

    for tabla in [tabla_goma, tabla_teflon]:
        nombre = tabla["Cazuela"].iloc[0]

        plt.errorbar(
            tabla["Masa agregada (g)"],
            tabla["μC"],
            yerr=tabla["Incerteza μC"],
            marker="o",
            capsize=4,
            label=nombre
        )

    plt.title(f"μC vs Masa agregada - {metodo}")
    plt.xlabel("Masa agregada (g)")
    plt.ylabel("Coeficiente de fricción cinética μC")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()

    nombre_archivo = f"grafica_muC_vs_masa_{metodo}.png"
    plt.savefig(nombre_archivo, dpi=300)
    plt.show()

    print(f"Gráfica guardada: {nombre_archivo}")


# ============================================================
# PROGRAMA PRINCIPAL
# ============================================================

banner("CÁLCULO DE FRICCIÓN CINÉTICA, INCERTEZAS Y GRÁFICAS")

g = pedir_float("Valor de gravedad, normalmente 9.81 m/s²: ")


# ============================================================
# TABLA 1
# ============================================================

tabla_1 = pedir_tabla_1(g)

masa_goma = tabla_1.loc[0, "Masa (g)"]
inc_masa_goma = tabla_1.loc[0, "Incerteza masa (g)"]

masa_teflon = tabla_1.loc[1, "Masa (g)"]
inc_masa_teflon = tabla_1.loc[1, "Incerteza masa (g)"]


# ============================================================
# TABLA 4
# ============================================================

tabla_4_goma = pedir_tabla_4_fuerza(
    "Azul con tiras de goma",
    masa_goma,
    inc_masa_goma,
    g
)

tabla_4_teflon = pedir_tabla_4_fuerza(
    "Azul con tiras de teflón",
    masa_teflon,
    inc_masa_teflon,
    g
)


# ============================================================
# TABLA 5
# ============================================================

tabla_5_goma = pedir_tabla_5_xy(
    "Azul con tiras de goma",
    masa_goma,
    inc_masa_goma,
    g
)

tabla_5_teflon = pedir_tabla_5_xy(
    "Azul con tiras de teflón",
    masa_teflon,
    inc_masa_teflon,
    g
)


# ============================================================
# RESUMEN FINAL
# ============================================================

banner("RESUMEN FINAL")

resumen = pd.DataFrame({
    "Tabla": [
        "Tabla 4",
        "Tabla 4",
        "Tabla 5",
        "Tabla 5"
    ],
    "Cazuela": [
        "Goma",
        "Teflón",
        "Goma",
        "Teflón"
    ],
    "Método": [
        "Cinética primer método - Fuerza",
        "Cinética primer método - Fuerza",
        "Cinética segundo método - X/Y",
        "Cinética segundo método - X/Y"
    ],
    "Coeficiente promedio μC": [
        tabla_4_goma.loc[0, "μC PROM"],
        tabla_4_teflon.loc[0, "μC PROM"],
        tabla_5_goma.loc[0, "μC PROM"],
        tabla_5_teflon.loc[0, "μC PROM"]
    ],
    "Incerteza promedio μC": [
        tabla_4_goma.loc[0, "Incerteza μC PROM"],
        tabla_4_teflon.loc[0, "Incerteza μC PROM"],
        tabla_5_goma.loc[0, "Incerteza μC PROM"],
        tabla_5_teflon.loc[0, "Incerteza μC PROM"]
    ]
})

print(resumen)


# ============================================================
# EXPORTAR A EXCEL
# ============================================================

nombre_excel = "resultados_tabla_1_4_5.xlsx"

with pd.ExcelWriter(nombre_excel, engine="openpyxl") as writer:
    tabla_1.to_excel(writer, sheet_name="Tabla 1", index=False)

    tabla_4_goma.to_excel(writer, sheet_name="Tabla 4 Goma", index=False)
    tabla_4_teflon.to_excel(writer, sheet_name="Tabla 4 Teflon", index=False)

    tabla_5_goma.to_excel(writer, sheet_name="Tabla 5 Goma", index=False)
    tabla_5_teflon.to_excel(writer, sheet_name="Tabla 5 Teflon", index=False)

    resumen.to_excel(writer, sheet_name="Resumen", index=False)

print(f"\nExcel generado correctamente: {nombre_excel}")


# ============================================================
# GENERAR GRÁFICAS
# ============================================================

banner("GENERANDO GRÁFICAS")

graficar_peso_vs_fuerza(tabla_4_goma, tabla_4_teflon)

graficar_x_vs_fuerza(
    tabla_5_goma,
    tabla_4_goma,
    tabla_5_teflon,
    tabla_4_teflon
)

graficar_coeficiente_vs_masa(
    tabla_4_goma,
    tabla_4_teflon,
    "tabla_4_metodo_fuerza"
)

graficar_coeficiente_vs_masa(
    tabla_5_goma,
    tabla_5_teflon,
    "tabla_5_metodo_xy"
)

print("\nProceso terminado correctamente.")
print("Se generó el Excel y las gráficas en formato PNG.")