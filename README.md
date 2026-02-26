# 🏭 Predicción de Consumo de Energía - Tarea 4 (Regresión Múltiple)

![Python](https://img.shields.io/badge/Python-3.12+-blue.svg)
![Metodología](https://img.shields.io/badge/Metodología-Waterfall-success.svg)
![Estado](https://img.shields.io/badge/Estado-Completado-brightgreen.svg)

## 📖 Resumen del Proyecto
Este repositorio contiene el análisis estadístico y la implementación de un modelo de **Regresión Lineal Múltiple** para predecir el consumo de energía (kWh) de una fábrica. El modelo utiliza como variables predictoras la temperatura exterior, el número de máquinas operando y las horas de producción al día.

El proyecto se desarrolló siguiendo la **Metodología Waterfall**, estructurando el código de manera secuencial para garantizar la calidad y reproducibilidad del análisis.

---

## 🌊 Fases de la Metodología (Waterfall)
El código fuente (`src/`) está dividido según las fases de nuestro ciclo de vida:
1. **Fase 1: `01_exploracion.py`** - Importación de datos, estadística descriptiva y matriz de correlación.
2. **Fase 2: `02_regresion.py`** - Entrenamiento del modelo OLS, obtención de tabla ANOVA y p-valores.
3. **Fase 3: `03_diagnostico.py`** - Validación de supuestos (Normalidad de residuos y Homocedasticidad).
4. **Fase 4: `04_prediccion.py`** - Predicción final con intervalos de confianza al 95%.

---

## ⚙️ Requisitos Previos (Instalación desde cero)

Si quieres clonar y ejecutar este proyecto en tu máquina local, sigue estos pasos:

### 1. Instalar Python
Necesitas tener instalado **Python 3.12** o superior. 
* Descárgalo desde [python.org](https://www.python.org/downloads/).
* **⚠️ IMPORTANTE (Windows):** Al ejecutar el instalador, asegúrate de marcar la casilla que dice **"Add python.exe to PATH"** antes de darle en Instalar.

### 2. Instalar Git
Si no tienes Git, descárgalo e instálalo desde [git-scm.com](https://git-scm.com/).

---

## 🚀 Guía de Despliegue (Cómo ejecutar el proyecto)

Abre tu terminal (PowerShell, CMD o Bash) y ejecuta los siguientes comandos en orden:

**1. Clonar el repositorio:**
```bash
git clone [https://github.com/TU_USUARIO/TU_REPOSITORIO.git](https://github.com/TU_USUARIO/TU_REPOSITORIO.git)
cd TU_REPOSITORIO