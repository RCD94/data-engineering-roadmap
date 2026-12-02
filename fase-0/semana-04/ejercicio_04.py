import sqlite3

conexion = sqlite3.connect("productos.db")

cursor = conexion.cursor()

# SELECT columnas
# FROM tabla;

cursor.execute("""
SELECT nombre, precio
FROM productos
""")
cursor.execute("""
SELECT nombre
FROM productos
""")
cursor.execute("""
SELECT precio, stock
FROM productos
""")
cursor.execute("""
SELECT id, nombre, precio, stock
FROM productos
""")


productos = cursor.fetchall()

print(productos)

conexion.close()