# -*- coding: utf-8 -*-
from pymongo import MongoClient
from pprint import pprint

# 1️⃣ Conexión al servidor local
client = MongoClient("mongodb://localhost:27017/")
db = client["sbd"]
orders = db["orders"]

print("✅ Conectado a MongoDB")

# 2️⃣ Consulta A — Ventas por canal y mes
print("\n🔹 Consulta A) Ventas por canal y mes:")
consulta_A = list(orders.aggregate([
    {"$unwind": "$items"},
    {"$group": {
        "_id": {
            "canal": "$canal",
            "ym": {"$substr": ["$ts", 0, 7]}
        },
        "venta": {"$sum": {"$multiply": ["$items.qty", "$items.price"]}}
    }},
    {"$project": {
        "_id": 0,
        "canal": "$_id.canal",
        "ym": "$_id.ym",
        "venta": {"$round": ["$venta", 2]}
    }},
    {"$sort": {"ym": 1, "venta": -1}}
]))
pprint(consulta_A[:5])  # muestra solo los primeros 5 resultados

# 3️⃣ Consulta B — Top-5 SKUs por margen total
print("\n🔹 Consulta B) Top-5 SKUs por margen total:")
consulta_B = list(orders.aggregate([
    {"$unwind": "$items"},
    {"$group": {
        "_id": "$items.sku",
        "margen_total": {
            "$sum": {
                "$multiply": [
                    "$items.qty",
                    {"$subtract": ["$items.price", "$items.cost"]}
                ]
            }
        }
    }},
    {"$project": {
        "_id": 0,
        "sku": "$_id",
        "margen_total": {"$round": ["$margen_total", 2]}
    }},
    {"$sort": {"margen_total": -1}},
    {"$limit": 5}
]))
pprint(consulta_B)

# 4️⃣ Consulta C — Clientes con más de 5 pedidos (último mes)
print("\n🔹 Consulta C) Clientes con más de 5 pedidos desde julio 2024:")
consulta_C = list(orders.aggregate([
    {"$match": {"ts": {"$gte": "2024-07-01T00:00:00"}}},
    {"$group": {"_id": "$customer_id", "n_pedidos": {"$sum": 1}}},
    {"$match": {"n_pedidos": {"$gt": 5}}},
    {"$sort": {"n_pedidos": -1}}
]))
pprint(consulta_C[:5])
