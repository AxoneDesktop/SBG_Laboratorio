import duckdb, time

con = duckdb.connect()

# 1ª ejecución
t0 = time.perf_counter()
con.execute("""
SELECT canal, strftime(fecha, '%Y-%m') AS mes, SUM(qty*price) AS total_ventas
FROM read_parquet('data/orders_flat.parquet')
GROUP BY canal, mes;
""").fetchall()
t1 = time.perf_counter()
print(f"Primera ejecución: {t1 - t0:.6f} segundos")

# 2ª ejecución
t0 = time.perf_counter()
con.execute("""
SELECT canal, strftime(fecha, '%Y-%m') AS mes, SUM(qty*price) AS total_ventas
FROM read_parquet('data/orders_flat.parquet')
GROUP BY canal, mes;
""").fetchall()
t1 = time.perf_counter()
print(f"Segunda ejecución: {t1 - t0:.6f} segundos")
