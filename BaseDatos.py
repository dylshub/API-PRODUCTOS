import sqlite3

#conectarse a una base de datos llamada tienda.db, la crea si no existe
conexion = sqlite3.connect('tienda.db')
cursor = conexion.cursor()

#CREAR TABLA DE PRODUCTOS
cursor.execute("""
    CREATE TABLE IF NOT EXISTS productos(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               nombre TEXT NOT NULL,
               precio REAL NOT NULL
               )
""")
conexion.commit()

#INSERTAR DATOS DE PRUEBA
cursor.execute("INSERT INTO productos(nombre, precio) VALUES ('kiwi', 2.50), ('fresa', 5.25)")

conexion.commit()
conexion.close()

print("Base de datos creada con exito")