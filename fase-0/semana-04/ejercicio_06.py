import sqlite3

conexion = sqlite3.connect("productos.db")

cursor = conexion.cursor()

# ORDER BY - ASC - DESC

cursor.execute("""
SELECT nombre, precio
FROM productos
ORDER BY precio ASC
""")
cursor.execute("""
SELECT nombre, precio
FROM productos
WHERE precio > 20
ORDER BY precio DESC
""")

productos = cursor.fetchall()

print(productos)

conexion.close()