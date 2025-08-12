from http.server import BaseHTTPRequestHandler, HTTPServer #Crear un servidor basico
import json #para enviar datos en formato JSON
import sqlite3

#Crear clase para manejar peticiones
class MiHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/productos':
            #conectar a la base de datos
            conexion = sqlite3.connect("tienda.db")
            cursor = conexion.cursor()

            #OBTENER LOS PRODUCTOS
            cursor.execute("SELECT * FROM productos")
            filas = cursor.fetchall()
            conexion.close()

            #Convertir a lista de diccionarios
            productos = []
            for fila in filas:
                productos.append({"nombre":fila[0],"precio":fila[0]})

            #Enviar la respuesta
            self.send_response(200)
            self.send_header("Content-type", "application/json") 
            self.end_headers()
            self.wfile.write(json.dumps(productos).encode('utf-8'))
        else:
         self.send_error(404, "RUTA NO ENCONTRADA")

def ejecutar():
    puerto = 8000
    servidor = HTTPServer(("localhost", puerto), MiHandler)
    print(f"SERVIDOR INICIADO EN http://localhost:{puerto}/productos")
    servidor.serve_forever()


ejecutar()
