import sqlite3

conexion = sqlite3.connect("productos.db")

cursor = conexion.cursor()

# IN

cursor.execute("""
SELECT *
FROM productos
WHERE id IN (1, 3)
""")
cursor.execute("""
SELECT nombre, precio
FROM productos
WHERE nombre IN ('Teclado', 'Ratón')
""")
cursor.execute("""
SELECT *
FROM productos
WHERE id NOT IN (1)
""")

productos = cursor.fetchall()

print(productos)

conexion.close()