import sqlite3

conexion = sqlite3.connect("productos.db")

cursor = conexion.cursor()

# CREATE TABLE

cursor.execute("""
CREATE TABLE productos ( 
    id INTEGER PRIMARY KEY,
    nombre TEXT,
    precio REAL,
    stock INTEGER
)
""")

conexion.commit()

conexion.close()

print("Base de datos creada correctamente.")