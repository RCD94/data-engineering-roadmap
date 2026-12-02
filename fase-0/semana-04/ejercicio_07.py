import sqlite3

conexion = sqlite3.connect("productos.db")

cursor = conexion.cursor()

# LIMIT

cursor.execute("""
SELECT *
FROM productos
LIMIT 2
""")
cursor.execute("""
SELECT nombre, precio
FROM productos
ORDER BY precio DESC
LIMIT 2
""")
cursor.execute("""
SELECT nombre, stock
FROM productos
ORDER BY stock DESC
LIMIT 1
""")
cursor.execute("""
SELECT nombre. precio, stock
FROM productos
WHERE stock < 20
ORDER BY precio DESC
LIMIT 2
""")

productos = cursor.fetchall()

print(productos)

conexion.close()