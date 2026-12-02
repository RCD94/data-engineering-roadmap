import sqlite3

conexion = sqlite3.connect("productos.db")

cursor = conexion.cursor()

# CREATE TABLE IF NOT EXISTS

cursor.execute("""
CREATE TABLE IF NOT EXISTS productos (
    id INTEGER PRIMARY KEY,
    nombre TEXT,
    precio REAL,
    stock INTEGER
)
""")

# INSERT INTO

cursor.execute("""
INSERT INTO productos (id, nombre, precio, stock)
VALUES (1, 'Teclado', 25, 10)
""")

cursor.execute("""
INSERT INTO productos (id, nombre, precio, stock)
VALUES (2, 'Ratón', 15, 20)
""")

cursor.execute("""
INSERT INTO productos (id, nombre, precio, stock)
VALUES (3, 'Monitor', 150, 5)
""")

conexion.commit()

conexion.close()

print("Datos insertados correctamente.")