import pandas as pd
import numpy as np
import statsmodels.api as sm
import statsmodels.formula.api as smf
import matplotlib.pyplot as plt
import seaborn as sns
import os
from scipy import stats
from statsmodels.stats.diagnostic import het_breuschpagan
from statsmodels.stats.stattools import durbin_watson
from statsmodels.stats.outliers_influence import variance_inflation_factor

# ── Configuración de rutas ───────────────────────────────────
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(BASE, 'outputs', 'graficos'), exist_ok=True)

# ── Cargar datos y modelo ────────────────────────────────────
print("Cargando datos y validando supuestos...")
df = pd.read_csv(os.path.join(BASE, 'data', 'datos_energia.csv'), sep=';', thousands=',')
df = df.rename(columns={
    'maquinas': 'Maquinas',
    'Horas dia': 'Horas',
    'consumo KWh': 'Consumo'
})
modelo = smf.ols('Consumo ~ Temperatura + Maquinas + Horas', data=df).fit()

residuos = modelo.resid
ajustados = modelo.fittedvalues

# ── ANÁLISIS ESTADÍSTICO EN TERMINAL ─────────────────────────
print("\n" + "="*60)
print("DIAGNÓSTICO: ¿SE CUMPLEN LOS SUPUESTOS?")
print("="*60)

# 1. Normalidad — Shapiro-Wilk
stat_sw, p_sw = stats.shapiro(residuos)
print(f"\n📌 NORMALIDAD (Shapiro-Wilk)")
print(f"   W = {stat_sw:.4f},  p = {p_sw:.4f}")
if p_sw > 0.05:
    print("   ✅ SE CUMPLE: Los residuos siguen una distribución normal")
else:
    print("   ❌ NO se cumple: Los residuos NO son normales (p < 0.05)")

# 2. Homocedasticidad — Breusch-Pagan
X_const = sm.add_constant(df[['Temperatura', 'Maquinas', 'Horas']])
bp_lm, bp_p, _, _ = het_breuschpagan(residuos, X_const)
print(f"\n📌 HOMOCEDASTICIDAD (Breusch-Pagan)")
print(f"   LM = {bp_lm:.4f},  p = {bp_p:.4f}")
if bp_p > 0.05:
    print("   ✅ SE CUMPLE: Varianza constante en los residuos")
else:
    print("   ❌ NO se cumple: Posible heterocedasticidad (p < 0.05)")

# 3. Autocorrelación — Durbin-Watson
dw = durbin_watson(residuos)
print(f"\n📌 AUTOCORRELACIÓN (Durbin-Watson)")
print(f"   DW = {dw:.4f}  (valor ideal ≈ 2.0)")
if 1.5 < dw < 2.5:
    print("   ✅ SE CUMPLE: No hay autocorrelación significativa")
else:
    print("   ❌ Posible autocorrelación (DW fuera del rango 1.5 - 2.5)")

# 4. Multicolinealidad — VIF
print(f"\n📌 MULTICOLINEALIDAD (Factor de Inflación de Varianza - VIF)")
vif_data = pd.DataFrame()
vif_data['Variable'] = ['Temperatura', 'Maquinas', 'Horas']
vif_data['VIF'] = [variance_inflation_factor(X_const.values, i+1) for i in range(3)]
print(vif_data.round(3).to_string(index=False))
print("   (VIF < 5 = sin multicolinealidad, VIF > 10 = problema grave)")
print("\n" + "="*60)

# ── DASHBOARD GRÁFICO ─────────────────────
COLOR_BG = '#0f1117'
COLOR_PANEL = '#1e2130'
COLOR_TEXT = '#e0e0e0'
COLOR_BLUE = '#3498db'
COLOR_RED = '#e74c3c'

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6), facecolor=COLOR_BG)

for ax in [ax1, ax2]:
    ax.set_facecolor(COLOR_PANEL)
    for spine in ax.spines.values():
        spine.set_edgecolor('#444')
    ax.tick_params(colors=COLOR_TEXT)
    ax.xaxis.label.set_color(COLOR_TEXT)
    ax.yaxis.label.set_color(COLOR_TEXT)

# Gráfico 1: Residuos vs Valores Ajustados
sns.residplot(x=ajustados, y=residuos, lowess=True, ax=ax1,
              scatter_kws={'alpha': 0.7, 'color': COLOR_BLUE, 's': 60},
              line_kws={'color': COLOR_RED, 'lw': 3})
ax1.axhline(0, color=COLOR_TEXT, linestyle='--', linewidth=1.5, alpha=0.5)
ax1.set_title('Residuos vs Valores Ajustados\n(Prueba de Homocedasticidad)', 
              color=COLOR_TEXT, fontsize=13, fontweight='bold', pad=15)
ax1.set_xlabel('Predicciones (Valores Ajustados)')
ax1.set_ylabel('Residuos')

# Gráfico 2: Q-Q Plot
sm.qqplot(residuos, line='45', fit=True, ax=ax2)
ax2.set_title('Gráfico Q-Q de Normalidad\n(Prueba de Shapiro-Wilk)', 
              color=COLOR_TEXT, fontsize=13, fontweight='bold', pad=15)

for line in ax2.get_lines():
    line.set_color(COLOR_RED)
    line.set_linewidth(2)
for collection in ax2.collections:
    collection.set_facecolor(COLOR_BLUE)
    collection.set_edgecolor(COLOR_BLUE)
    collection.set_alpha(0.7)

fig.suptitle('Diagnóstico de Supuestos del Modelo de Regresión', 
             color=COLOR_TEXT, fontsize=16, fontweight='bold', y=1.02)

plt.tight_layout()
ruta = os.path.join(BASE, 'outputs', 'graficos', '03_diagnostico_dashboard.png')
plt.savefig(ruta, dpi=300, bbox_inches='tight', facecolor=fig.get_facecolor())
print(f" ¡Dashboard de diagnóstico guardado en: {ruta}")