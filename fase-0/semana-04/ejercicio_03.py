import sqlite3

conexion = sqlite3.connect("productos.db")

cursor = conexion.cursor()

# SELECT ALL ---> *
# El SELECT no modifica los cambios, no hace falta hacer el commit()

cursor.execute("SELECT * FROM productos")

productos = cursor.fetchall()

print(productos)

conexion.close()