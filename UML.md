# 📐 Arquitectura del Proyecto y Flujo de Datos (Waterfall)

Este diagrama representa el ciclo de vida del análisis de regresión, mostrando cómo fluyen los datos desde su importación hasta la generación de los dashboards finales, siguiendo una estructura secuencial (Cascada).

```mermaid
flowchart TD
    %% Estilos Perros
    classDef data fill:#2ecc71,stroke:#27ae60,stroke-width:2px,color:#fff,font-weight:bold;
    classDef script fill:#3498db,stroke:#2980b9,stroke-width:2px,color:#fff,font-weight:bold;
    classDef output fill:#f39c12,stroke:#e67e22,stroke-width:2px,color:#fff,font-weight:bold;

    %% Nodos de Datos
    A[(datos_energia.csv)]:::data

    %% Nodos de Scripts (Fases Waterfall)
    subgraph Fases Metodología Waterfall
        S1["01_exploracion.py<br/>Importación y EDA"]:::script
        S2["02_regresion.py<br/>Modelo OLS y ANOVA"]:::script
        S3["03_diagnostico.py<br/>Validación de Supuestos"]:::script
        S4["04_prediccion.py<br/>Predicción e Intervalos"]:::script
        
        S1 --> S2 --> S3 --> S4
    end

    %% Flujo de Datos a Scripts
    A -.-> S1
    A -.-> S2
    A -.-> S3
    A -.-> S4

    %% Nodos de Salida (Outputs)
    subgraph Entregables Gráficos
        O1["01_matriz_correlacion.png"]:::output
        O2["02_analisis_regresion.png"]:::output
        O3["03_diagnostico_dashboard.png"]:::output
        O4["04_prediccion_dashboard.png"]:::output
    end

    %% Conexiones a Outputs
    S1 ===> O1
    S2 ===> O2
    S3 ===> O3
    S4 ===> O4