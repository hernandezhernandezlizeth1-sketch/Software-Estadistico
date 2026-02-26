import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# ── Configuración de rutas (A prueba de fallos)
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.makedirs(os.path.join(BASE, 'outputs', 'graficos'), exist_ok=True)

# 1. Cargar los datos
print("Cargando datos y generando matriz...")
ruta_datos = os.path.join(BASE, 'data', 'datos_energia.csv')
df = pd.read_csv(ruta_datos, sep=';', thousands=',') 

# Renombramos las columnas para que el modelo matemático no truene
df = df.rename(columns={
    'maquinas': 'Maquinas',
    'Horas dia': 'Horas',
    'consumo KWh': 'Consumo'
})

# Generar estadísticas descriptivas
print("\n--- ESTADÍSTICAS DESCRIPTIVAS ---")
print(df.describe())

# 2. Matriz de Correlación (DARK MODE PERRÓN)
COLOR_BG    = '#0f1117'
COLOR_PANEL = '#1e2130'
COLOR_TEXT  = '#e0e0e0'

fig = plt.figure(figsize=(9, 7), facecolor=COLOR_BG)
ax = plt.gca()
ax.set_facecolor(COLOR_BG)

matriz_corr = df.corr()

# Dibujar el heatmap (mapa de calor)
# Usamos linecolor=COLOR_BG para que las divisiones se vean del color del fondo oscuro
heatmap = sns.heatmap(matriz_corr, annot=True, cmap='coolwarm', fmt=".2f", 
                      linewidths=2, linecolor=COLOR_BG, 
                      cbar_kws={"shrink": .8}, square=True, ax=ax)

# Estilo de títulos y ejes
plt.title('Matriz de Correlación de Variables', color=COLOR_TEXT, fontsize=15, fontweight='bold', pad=20)
ax.tick_params(colors=COLOR_TEXT, labelsize=11)

# Estilo de la barra lateral de colores (Colorbar)
cbar = heatmap.collections[0].colorbar
cbar.ax.tick_params(colors=COLOR_TEXT) 
cbar.outline.set_edgecolor('#444')
cbar.outline.set_linewidth(1)

plt.tight_layout()

# Guardar el gráfico en alta calidad
ruta_guardado = os.path.join(BASE, 'outputs', 'graficos', '01_matriz_correlacion.png')
plt.savefig(ruta_guardado, dpi=300, bbox_inches='tight', facecolor=COLOR_BG) 

print(f"\n ¡Éxito! Gráfico guardado en:\n   {ruta_guardado}")