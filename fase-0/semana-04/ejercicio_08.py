import sqlite3

conexion = sqlite3.connect("productos.db")

cursor = conexion.cursor()

# AND, OR

cursor.execute("""
SELECT nombre, precio, stock
FROM productos
WHERE precio > 20 AND stock < 20
""")
cursor.execute("""
SELECT nombre, precio, stock
FROM productos
WHERE precio > 100 OR stock < 10
""")

productos = cursor.fetchall()

print(productos)

conexion.close()