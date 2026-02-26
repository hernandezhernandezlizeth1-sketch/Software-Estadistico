import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import numpy as np
import os

# Obtener la ruta base dinámica
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(BASE, 'outputs', 'graficos'), exist_ok=True)

print("Cargando datos y generando dashboard...")
df = pd.read_csv(os.path.join(BASE, 'data', 'datos_energia.csv'), sep=';', thousands=',')
df = df.rename(columns={
    'maquinas': 'Maquinas',
    'Horas dia': 'Horas',
    'consumo KWh': 'Consumo'
})

# Ajustar modelo y sacar ANOVA
modelo = smf.ols('Consumo ~ Temperatura + Maquinas + Horas', data=df).fit()
anova = sm.stats.anova_lm(modelo, typ=2)

# --- CONFIGURACIÓN VISUAL  ---
fig = plt.figure(figsize=(14, 10), facecolor='#0f1117')
gs = gridspec.GridSpec(2, 2, figure=fig, hspace=0.55, wspace=0.4)

ax_anova    = fig.add_subplot(gs[0, :])
ax_coef     = fig.add_subplot(gs[1, 0])
ax_metricas = fig.add_subplot(gs[1, 1])

COLOR_BG    = '#1e2130'
COLOR_TEXT  = '#e0e0e0'
COLOR_BLUE  = '#3498db'
COLOR_GREEN = '#2ecc71'
COLOR_RED   = '#e74c3c'
COLOR_GOLD  = '#f39c12'

for ax in [ax_anova, ax_coef, ax_metricas]:
    ax.set_facecolor(COLOR_BG)
    for spine in ax.spines.values():
        spine.set_edgecolor('#444')

# ── 1. TABLA ANOVA ──────────────────────────────────────────────
ax_anova.set_title('📋 Tabla ANOVA — Análisis de Varianza (Tipo II)',
                   color=COLOR_TEXT, fontsize=13, fontweight='bold', pad=12)
ax_anova.axis('off')

col_labels = ['Variable', 'Suma de Cuadrados', 'gl', 'F-statistic', 'p-valor', 'Significancia']
filas = []

for var in anova.index:
    ss  = anova.loc[var, 'sum_sq']
    df_ = anova.loc[var, 'df']
    f   = anova.loc[var, 'F']
    p   = anova.loc[var, 'PR(>F)']
    
    # Manejo de los valores nulos para la fila "Residual"
    if pd.isna(p):
        f_str, p_str, sig = "-", "-", "-"
    else:
        f_str = f"{f:.4f}"
        p_str = f"{p:.4f}"
        sig = '★★★' if p < 0.001 else ('★★' if p < 0.01 else ('★' if p < 0.05 else 'ns'))
        
    filas.append([var, f"{ss:,.2f}", f"{int(df_)}", f_str, p_str, sig])

tabla = ax_anova.table(
    cellText=filas,
    colLabels=col_labels,
    cellLoc='center',
    loc='center',
    bbox=[0, 0, 1, 1]
)
tabla.auto_set_font_size(False)
tabla.set_fontsize(10)

for (row, col), cell in tabla.get_celld().items():
    cell.set_facecolor('#2c3150' if row == 0 else ('#1e2130' if row % 2 == 0 else '#252840'))
    cell.set_text_props(color=COLOR_TEXT, fontweight='bold' if row == 0 else 'normal')
    cell.set_edgecolor('#444')
    
    # Colorear el p-valor solo si no es la fila Residual ("-")
    if col == 4 and row > 0:
        val = filas[row-1][4]
        if val != "-":
            p_val = float(val)
            cell.set_text_props(color=COLOR_GREEN if p_val < 0.05 else COLOR_RED, fontweight='bold')
            
    # Colorear las estrellitas de significancia
    if col == 5 and row > 0:
        cell.set_text_props(color=COLOR_GOLD, fontweight='bold')

# ── 2. COEFICIENTES ─────────────────────────────────────────────
ax_coef.set_title('Coeficientes e IC 95%', color=COLOR_TEXT,
                  fontsize=11, fontweight='bold', pad=10)

coef_df = pd.DataFrame({
    'Coef':   modelo.params,
    'IC_inf': modelo.conf_int()[0],
    'IC_sup': modelo.conf_int()[1],
    'p':      modelo.pvalues
}).drop('Intercept')

errores = [coef_df['Coef'] - coef_df['IC_inf'],
           coef_df['IC_sup'] - coef_df['Coef']]
colores = [COLOR_GREEN if p < 0.05 else COLOR_RED for p in coef_df['p']]

ax_coef.errorbar(x=coef_df['Coef'], y=range(len(coef_df)),
                 xerr=errores, fmt='none',
                 ecolor=COLOR_BLUE, elinewidth=3, capsize=6)
ax_coef.scatter(coef_df['Coef'], range(len(coef_df)),
                color=colores, s=100, zorder=5)
ax_coef.axvline(0, color=COLOR_RED, linestyle='--', linewidth=1.5, alpha=0.7)
ax_coef.set_yticks(range(len(coef_df)))
ax_coef.set_yticklabels(coef_df.index, color=COLOR_TEXT, fontsize=10)
ax_coef.set_xlabel('Impacto en Consumo (kWh)', color=COLOR_TEXT, fontsize=9)
ax_coef.tick_params(colors=COLOR_TEXT)

for i, (idx, row) in enumerate(coef_df.iterrows()):
    ax_coef.annotate(f"p={row['p']:.3f}",
                     xy=(row['Coef'], i), xytext=(6, 6),
                     textcoords='offset points',
                     color=COLOR_GOLD, fontsize=8)

# ── 3. MÉTRICAS ─────────────────────────────────────────────────
ax_metricas.set_title('Métricas de Ajuste del Modelo', color=COLOR_TEXT,
                      fontsize=11, fontweight='bold', pad=10)
ax_metricas.axis('off')

metricas = [
    ("R²",            f"{modelo.rsquared:.4f}",     COLOR_GREEN),
    ("R² ajustado",   f"{modelo.rsquared_adj:.4f}", COLOR_GREEN),
    ("F-statistic",   f"{modelo.fvalue:.4f}",       COLOR_BLUE),
    ("p-valor (F)",   f"{modelo.f_pvalue:.6f}",     COLOR_GREEN),
    ("AIC",           f"{modelo.aic:.2f}",          COLOR_TEXT),
    ("BIC",           f"{modelo.bic:.2f}",          COLOR_TEXT),
    ("Observaciones", f"{int(modelo.nobs)}",        COLOR_TEXT),
]

for i, (nombre, valor, color) in enumerate(metricas):
    y = 0.92 - i * 0.13
    ax_metricas.text(0.05, y, nombre, transform=ax_metricas.transAxes,
                     color=COLOR_TEXT, fontsize=10, va='center')
    ax_metricas.text(0.95, y, valor,  transform=ax_metricas.transAxes,
                     color=color, fontsize=11, fontweight='bold',
                     va='center', ha='right')
    ax_metricas.plot([0.02, 0.98], [y - 0.05, y - 0.05],
                     color='#444', linewidth=0.5,
                     transform=ax_metricas.transAxes)

fig.suptitle('Análisis de Regresión Múltiple — Consumo de Energía (kWh)',
             color=COLOR_TEXT, fontsize=15, fontweight='bold', y=0.98)

ruta = os.path.join(BASE, 'outputs', 'graficos', '02_analisis_regresion.png')
plt.savefig(ruta, dpi=300, bbox_inches='tight', facecolor=fig.get_facecolor())
print(f" ¡Éxito! Gráfico guardado en: {ruta}")