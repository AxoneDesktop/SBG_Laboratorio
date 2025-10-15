import duckdb, pathlib

# Leer el contenido del archivo SQL
sql = pathlib.Path('p2_duckdb.sql').read_text(encoding='utf-8')

# Conectar a una base temporal en memoria
con = duckdb.connect()

# Ejecutar paso a paso
con.execute("INSTALL parquet; LOAD parquet;")
con.execute("""
CREATE OR REPLACE TABLE orders_flat AS
SELECT *, qty * price AS importe, price - cost AS margen_u
FROM read_csv('data/orders_flat.csv', AUTO_DETECT=TRUE);
""")

# Exportar a Parquet
con.execute("COPY (SELECT * FROM orders_flat) TO 'data/orders_flat.parquet' (FORMAT 'parquet');")

print("\n✅ Tabla creada y exportada a Parquet.\n")

# Consulta A
print("🔹 Consulta A) Ventas por canal y mes:")
qA = con.execute("""
SELECT canal, strftime(fecha, '%Y-%m') AS ym, ROUND(SUM(importe), 2) AS venta
FROM orders_flat GROUP BY 1, 2 ORDER BY 2, 3 DESC;
""").fetchdf()
print(qA.head(), "\n")

# Consulta B
print("🔹 Consulta B) Top-5 SKUs por margen total:")
qB = con.execute("""
SELECT sku, ROUND(SUM((price - cost) * qty), 2) AS margen_total
FROM orders_flat GROUP BY 1 ORDER BY margen_total DESC LIMIT 5;
""").fetchdf()
print(qB, "\n")

# Consulta C
print("🔹 Consulta C) Clientes con más de 5 pedidos en el último mes:")
qC = con.execute("""
WITH pedidos AS (
  SELECT order_id, customer_id, MAX(fecha) AS fecha
  FROM orders_flat GROUP BY 1, 2
)
SELECT customer_id, COUNT(*) AS n_pedidos
FROM pedidos
WHERE fecha >= DATE '2024-07-01'
GROUP BY 1 HAVING COUNT(*) > 5
ORDER BY n_pedidos DESC;
""").fetchdf()
print(qC.head(), "\n")

print("✅ SQL ejecutado correctamente (CSV → Parquet + consultas).")
