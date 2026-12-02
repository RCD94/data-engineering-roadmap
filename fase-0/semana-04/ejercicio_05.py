import sqlite3

conexion = sqlite3.connect("productos.db")

cursor = conexion.cursor()

# WHERE

cursor.execute("""
SELECT *
FROM productos
WHERE precio > 20
""")
cursor.execute("""
SELECT *
FROM productos
WHERE precio < 10
""")
cursor.execute("""
SELECT *
FROM productos
WHERE precio = 25
""")
cursor.execute("""
SELECT nombre, precio
FROM productos
WHERE precio >= 25
""")

productos = cursor.fetchall()

print(productos)

conexion.close()