import sqlite3

conexion = sqlite3.connect("productos.db")

cursor = conexion.cursor()

# LIKE

cursor.execute("""
SELECT *
FROM productos
WHERE nombre LIKE 'M%'
""")
cursor.execute("""
SELECT *
FROM productos
WHERE nombre LIKE '%n'
""")
cursor.execute("""
SELECT *
FROM productos
WHERE nombre LIKE '%to%'
""")

productos = cursor.fetchall()

print(productos)

conexion.close()