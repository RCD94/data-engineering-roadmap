import sqlite3

conexion = sqlite3.connect("productos.db")

cursor = conexion.cursor()

# ALTER TABLE --- sirve para modificar la ESTRUCTURA de una tabla que ya existe

cursor.execute("""
ALTER TABLE productos
ADD COLUMN categoria TEXT
""")

# UPDATE --- sirve para modificar datos que ya existen DENTRO de una tabla
# SET --- asigna los valores que queremos cambiar

cursor.execute("""
UPDATE productos
SET categoria = 'Periférico'
WHERE nombre IN ('Teclado', 'Ratón')
""")

cursor.execute("""
UPDATE productos
SET categoria = 'Pantalla'
WHERE nombre = 'Monitor'
""")

conexion.commit()

# GROUP BY

cursor.execute("""
SELECT categoria, AVG(precio)
FROM productos
GROUP BY categoria
""")

resultado = cursor.fetchall()

print(resultado)
cursor.execute("""
SELECT categoria, SUM(stock)
FROM productos
GROUP BY categoria
""")

resultado = cursor.fetchall()

print(resultado)
cursor.execute("""
SELECT categoria, COUNT(*)
FROM productos
GROUP BY categoria
""")

resultado = cursor.fetchall()

print(resultado)

# HAVING --- filtra grupos DESPUÉS de agrupar (o sea después del WHERE que filtra filas ANTES de agrupar)

cursor.execute("""
SELECT categoria, AVG(precio)
FROM productos
WHERE precio > 20
GROUP BY categoria
HAVING AVG(precio) > 50
""")

resultado = cursor.fetchall()

print(resultado)

conexion.close()