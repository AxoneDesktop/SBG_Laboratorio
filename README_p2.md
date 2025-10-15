# P2 — Conclusiones

## Decisiones de modelado
A partir de `orders_flat.csv` generé la tabla `orders_flat` con dos campos nuevos:
- `importe = qty * price`
- `margen_u = price - cost`

Convertí los datos a **Parquet** porque ocupa menos, se lee más rápido y está optimizado para análisis por columnas.

## Consultas A–C (resumen)
- **A)** Ventas por canal y mes → totales mensuales por canal.  
- **B)** Top-5 SKUs por margen → productos más rentables (precio alto, coste bajo).  
- **C)** Clientes con más de 5 pedidos → identifica los clientes más activos del último mes.  

## Tamaños y tiempos
CSV: 1.02 MB | Parquet: 0,42 MB  
Primera ejecución: 0.004388 s | Segunda: 0.002546 s  

> Nota: los tiempos pueden variar ligeramente respecto a los mostrados en las capturas, ya que se volvió a ejecutar el benchmark al tomar las evidencias.  
> En todos los casos la diferencia es mínima y el comportamiento (segunda ejecución más rápida por caché) se mantiene igual.

**Conclusiones:**  
1. Parquet reduce el tamaño un 59 % respecto al CSV.  
2. Las consultas se ejecutan casi al instante, y la segunda es aún más rápida por la caché.  
3. Es mucho más eficiente para análisis y consultas repetidas.

## En producción
Usaría **Parquet particionado por fecha** con DuckDB o BigQuery para analítica rápida y económica.  
El modelo documental solo lo usaría para recuperar pedidos completos o datos detallados de clientes.

---

## Enfoque documental (MongoDB)
Cargué `orders.ndjson` en la base `sbd` y ejecuté tres consultas equivalentes a las del modelo analítico:

- **A)** Ventas por canal y mes →  
  web: 99 617 €, tienda: 97 423 €, app: 96 772 € (junio).  
- **B)** Top-5 SKUs por margen →  
  SKU0026, SKU0067, SKU0014, SKU0072, SKU0032.  
- **C)** Clientes con más de 5 pedidos desde julio 2024 →  
  ids: 1163, 906, 1116, 141, 1719 (7 pedidos cada uno).

### Comparativa analítico vs documental
- MongoDB guarda los pedidos con sus `items` anidados, más natural para datos reales.  
- DuckDB es mucho más rápido para agregaciones grandes (ventas, márgenes, etc.).  
- En producción combinaría ambos: MongoDB para las operaciones del día a día y Parquet + DuckDB para la parte analítica o BI.

---

## Conclusión
En producción usaría **Parquet particionado por fecha** con DuckDB o BigQuery para analítica rápida y económica.  
El modelo documental (MongoDB) lo usaría para gestionar pedidos y consultas operacionales rápidas, donde los datos están anidados por naturaleza.

## Evidencias
- **DuckDB (analítico):**
  - `capturas/conda-resultado/captura 1.png`: Resultados de consultas A–C.
  - `capturas/conda-resultado/captura 2.png`: Mini benchmark CSV vs Parquet.
- **MongoDB (documental):**
  - `capturas/mongo-resultado/captura 1.png`: Resultados equivalentes en Mongo.
