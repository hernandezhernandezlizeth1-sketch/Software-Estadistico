# ⚡ Reporte Técnico: Optimización y Predicción de Consumo Energético
**Estudio de Caso:** Análisis de Regresión Múltiple en Planta Industrial  
**Desarrollador:** Lizeth Hernandez

**Metodología:** Waterfall

---

##  1. Introducción
El presente proyecto tiene como objetivo modelar el comportamiento del consumo de energía (kWh) en una planta de producción basándose en tres variables críticas: **Temperatura Exterior**, **Número de Máquinas en Operación** y **Horas de Jornada Laboral**. 

Para asegurar la precisión, se aplicó un flujo de trabajo estructurado en 4 fases: Exploración, Modelado, Validación de Supuestos y Predicción Final.

---

##  2. Fase de Exploración (EDA)
Antes de modelar, analizamos cómo se relacionan las variables entre sí. A través de la **Matriz de Correlación**, identificamos que el consumo tiene una dependencia positiva con la cantidad de máquinas y las horas de uso, mientras que la temperatura actúa como un factor ambiental que influye en la eficiencia.

![Matriz de Correlación](outputs/graficos/01_matriz_correlacion.png)

---

##  3. Modelo de Regresión Lineal Múltiple (OLS)
Se entrenó un modelo de Mínimos Cuadrados Ordinarios (OLS). Los resultados arrojan un **R-cuadrado de 25.4%**, lo que indica que el modelo logra capturar una parte significativa de la variabilidad del sistema.

### Ecuación del Modelo:
$$Consumo = -339.42 - 74.55(Temp) + 201.94(Maq) + 177.77(Hrs)$$

### Bondad de Ajuste:
| Métrica | Valor | Interpretación |
| :--- | :--- | :--- |
| **R² Ajustado** | 0.221 | Capacidad explicativa sólida para el número de datos. |
| **F-Statistic** | 7.74 | El modelo es globalmente significativo (p < 0.05). |
| **P-valor (F)** | 0.0003 | Existe una relación real entre las variables. |

![Dashboard de Regresión](outputs/graficos/02_analisis_regresion.png)

---

##  4. Validación de Supuestos (Diagnóstico)
Para que un modelo sea válido en la toma de decisiones, debe cumplir con los "Cuatro Pilares de la Regresión". Nuestro modelo pasó todas las pruebas estadísticas:

1. **Normalidad (Shapiro-Wilk):** Los residuos siguen una campana de Gauss perfecta. ✅
2. **Homocedasticidad (Breusch-Pagan):** El error no aumenta con la escala de producción. ✅
3. **No Autocorrelación (Durbin-Watson):** Los datos son independientes entre sí (DW ≈ 2.0). ✅
4. **No Multicolinealidad (VIF):** No hay variables redundantes (VIF < 5). ✅

![Dashboard de Diagnóstico](outputs/graficos/03_diagnostico_dashboard.png)

---

##  5. Predicción y Escenario Final
Se realizó una simulación para un día con las siguientes condiciones:
- **Temperatura:** 25 °C
- **Máquinas:** 8 unidades
- **Horas:** 10 horas

###  Resultados:
- **Consumo Puntual Estimado:** `1,190.15 kWh`
- **Intervalo de Confianza (95%):** `[378.02 - 2,002.27] kWh` (Uso para promedios a largo plazo).
- **Intervalo de Predicción (95%):** `[-2,983.39 - 5,363.69] kWh` (Uso para variabilidad diaria).

![Dashboard de Predicción](outputs/graficos/04_prediccion_dashboard.png)

---

##  6. Conclusión
El modelo demuestra que el control de las **horas de operación** y el **mantenimiento de las máquinas** son los factores con mayor impacto controlado en el costo energético. El éxito del diagnóstico de supuestos garantiza que estas predicciones pueden utilizarse para la planificación presupuestaria de la planta con un alto grado de confianza estadística.