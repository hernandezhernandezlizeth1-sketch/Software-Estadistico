import pandas as pd
import statsmodels.formula.api as smf
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import os

# ── Configuración de rutas
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(BASE, 'outputs', 'graficos'), exist_ok=True)

print("Cargando datos y calculando predicciones...")
df = pd.read_csv(os.path.join(BASE, 'data', 'datos_energia.csv'), sep=';', thousands=',')
df = df.rename(columns={
    'maquinas': 'Maquinas',
    'Horas dia': 'Horas',
    'consumo KWh': 'Consumo'
})

# ── Entrenamiento y Predicción
modelo = smf.ols('Consumo ~ Temperatura + Maquinas + Horas', data=df).fit()

nuevos_datos = pd.DataFrame({'Temperatura': [25], 'Maquinas': [8], 'Horas': [10]})
prediccion   = modelo.get_prediction(nuevos_datos)
r            = prediccion.summary_frame(alpha=0.05)

consumo = r['mean'].values[0]
ic_inf  = r['mean_ci_lower'].values[0]
ic_sup  = r['mean_ci_upper'].values[0]
ip_inf  = r['obs_ci_lower'].values[0]
ip_sup  = r['obs_ci_upper'].values[0]

# ═══════════════════════════════════════════════════════════════
# ── GENERACIÓN DEL DASHBOARD FINAL EN PNG ──────────
print("Generando Dashboard de Resultados en PNG...")

COLOR_BG    = '#0f1117'
COLOR_PANEL = '#1e2130'
COLOR_TEXT  = '#e0e0e0'
COLOR_ACCENT= '#f39c12' # Dorado
COLOR_BLUE  = '#3498db'
COLOR_RED   = '#e74c3c'
COLOR_GREEN = '#2ecc71'

fig = plt.figure(figsize=(14, 12), facecolor=COLOR_BG)
gs = gridspec.GridSpec(3, 2, figure=fig, height_ratios=[1, 1.2, 1.5], hspace=0.4, wspace=0.3)

ax_cond = fig.add_subplot(gs[0, 0])
ax_metr = fig.add_subplot(gs[0, 1])
ax_res  = fig.add_subplot(gs[1, :])
ax_graf = fig.add_subplot(gs[2, :])

# Estilo base para los paneles de texto
for ax in [ax_cond, ax_metr, ax_res]:
    ax.set_facecolor(COLOR_PANEL)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_edgecolor('#444')
        spine.set_linewidth(1.5)

# ── Panel 1: Condiciones de Entrada
ax_cond.set_title('📥 CONDICIONES DE ENTRADA', color=COLOR_TEXT, fontsize=13, fontweight='bold', pad=15)
condiciones = [("Temperatura exterior:", "25 °C", COLOR_GREEN),
               ("Máquinas operando:", "8 unidades", COLOR_GREEN),
               ("Horas de producción:", "10 horas/día", COLOR_GREEN)]
for i, (label, val, col) in enumerate(condiciones):
    y_pos = 0.8 - (i * 0.3)
    ax_cond.text(0.05, y_pos, label, color=COLOR_TEXT, fontsize=12, va='center', transform=ax_cond.transAxes)
    ax_cond.text(0.95, y_pos, val, color=col, fontsize=13, fontweight='bold', ha='right', va='center', transform=ax_cond.transAxes)

# ── Panel 2: Métricas del Modelo
ax_metr.set_title('📊 BONDAD DE AJUSTE', color=COLOR_TEXT, fontsize=13, fontweight='bold', pad=15)
metricas = [("Varianza Explicada (R²):", f"{modelo.rsquared*100:.1f} %", COLOR_BLUE),
            ("Significancia global (p-valor):", f"{modelo.f_pvalue:.4f}", COLOR_BLUE),
            ("AIC (Criterio de info):", f"{modelo.aic:.1f}", COLOR_TEXT)]
for i, (label, val, col) in enumerate(metricas):
    y_pos = 0.8 - (i * 0.3)
    ax_metr.text(0.05, y_pos, label, color=COLOR_TEXT, fontsize=12, va='center', transform=ax_metr.transAxes)
    ax_metr.text(0.95, y_pos, val, color=col, fontsize=13, fontweight='bold', ha='right', va='center', transform=ax_metr.transAxes)

# ── Panel 3: Resultados de Predicción
ax_res.set_title('⚡ RESULTADO DE LA PREDICCIÓN', color=COLOR_TEXT, fontsize=14, fontweight='bold', pad=15)
ax_res.text(0.5, 0.75, f"Consumo Estimado: {consumo:.2f} kWh", color=COLOR_ACCENT, fontsize=20, fontweight='bold', ha='center', va='center', transform=ax_res.transAxes)

# Intervalo de Confianza
ax_res.text(0.25, 0.4, 'Intervalo de Confianza (95%)\n(Promedio Esperado)', color=COLOR_BLUE, fontsize=11, ha='center', va='center', transform=ax_res.transAxes)
ax_res.text(0.25, 0.2, f"[{ic_inf:.2f}  —  {ic_sup:.2f}]", color=COLOR_TEXT, fontsize=14, fontweight='bold', ha='center', va='center', transform=ax_res.transAxes)

# Intervalo de Predicción
ax_res.text(0.75, 0.4, 'Intervalo de Predicción (95%)\n(Caso Individual)', color=COLOR_RED, fontsize=11, ha='center', va='center', transform=ax_res.transAxes)
ax_res.text(0.75, 0.2, f"[{ip_inf:.2f}  —  {ip_sup:.2f}]", color=COLOR_TEXT, fontsize=14, fontweight='bold', ha='center', va='center', transform=ax_res.transAxes)

# ── Panel 4: Gráfico Visual de Intervalos
ax_graf.set_facecolor(COLOR_PANEL)
for spine in ax_graf.spines.values():
    spine.set_edgecolor('#444')
ax_graf.tick_params(colors=COLOR_TEXT, labelsize=11)

# Dibujar líneas de intervalos
ax_graf.plot([ip_inf, ip_sup], [0, 0], color=COLOR_RED, linewidth=5, label='Int. Predicción (Individual)', zorder=1)
ax_graf.plot([ic_inf, ic_sup], [0, 0], color=COLOR_BLUE, linewidth=12, label='Int. Confianza (Promedio)', zorder=2)
# Punto central
ax_graf.scatter([consumo], [0], color=COLOR_ACCENT, s=300, label='Predicción Puntual', zorder=3, edgecolor=COLOR_BG, linewidth=2)

ax_graf.set_yticks([])
ax_graf.set_xlabel('Consumo de Energía (kWh)', color=COLOR_TEXT, fontsize=12, fontweight='bold')
ax_graf.set_title('Visualización de Intervalos a 95%', color=COLOR_TEXT, fontsize=13, fontweight='bold', pad=15)

# Etiquetas numéricas en el gráfico
for val, color, y_offset in [(ic_inf, COLOR_BLUE, 0.08), (ic_sup, COLOR_BLUE, 0.08), 
                             (ip_inf, COLOR_RED, -0.08), (ip_sup, COLOR_RED, -0.08)]:
    ax_graf.text(val, y_offset, f"{val:.1f}", color=color, ha='center', fontweight='bold', fontsize=11)

ax_graf.legend(facecolor=COLOR_PANEL, edgecolor='#444', labelcolor=COLOR_TEXT, loc='upper center', bbox_to_anchor=(0.5, -0.2), ncol=3)

fig.suptitle('Reporte Final — Predicción de Consumo Energético', color=COLOR_TEXT, fontsize=18, fontweight='bold', y=0.96)

plt.tight_layout()
ruta_grafico = os.path.join(BASE, 'outputs', 'graficos', '04_prediccion_dashboard.png')
plt.savefig(ruta_grafico, dpi=300, bbox_inches='tight', facecolor=COLOR_BG)

print(f"✅ ¡Misión cumplida! Tu Dashboard final mamalón en formato PNG se guardó en:\n   {ruta_grafico}")

# Imprimir un resumen pequeñito en terminal para no dejarla vacía
print("\n--- RESUMEN RÁPIDO ---")
print(f"Predicción: {consumo:.2f} kWh")
print(f"IC 95%: [{ic_inf:.2f} - {ic_sup:.2f}]")
print(f"IP 95%: [{ip_inf:.2f} - {ip_sup:.2f}]")