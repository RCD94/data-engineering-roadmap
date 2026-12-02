import sqlite3

conexion = sqlite3.connect("productos.db")

cursor = conexion.cursor()

# COUNT() - SUM() - AVG() - MIN() - MAX()

cursor.execute("""
SELECT COUNT(*)
FROM productos
""")

# fetchone() devuelve una fila, y esa fila es una tupla
# fetchall() devuelve todas las filas

productos = cursor.fetchone()

print(productos)

cursor.execute("""
SELECT SUM(stock)
FROM productos
""")

resultado = cursor.fetchone()

print(resultado)

cursor.execute("""
SELECT AVG(precio)
FROM productos
""")

resultado = cursor.fetchone()

print(resultado)

cursor.execute("""
SELECT MIN(precio)
FROM productos
""")

resultado = cursor.fetchone()

print(resultado)

cursor.execute("""
SELECT MAX(precio)
FROM productos
""")

resultado = cursor.fetchone()

print(resultado)

conexion.close()