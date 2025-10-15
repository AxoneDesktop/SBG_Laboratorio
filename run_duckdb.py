import duckdb, pathlib

# Leer el contenido del archivo SQL
sql = pathlib.Path('p2_duckdb.sql').read_text(encoding='utf-8')

# Conectar a una base temporal en memoria
con = duckdb.connect()

# Ejecutar todas las sentencias del archivo
con.execute(sql)

print("\n✅ SQL ejecutado correctamente (CSV → Parquet + consultas).")
