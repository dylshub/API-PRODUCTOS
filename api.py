from http.server import BaseHTTPRequestHandler, HTTPServer #Crear un servidor basico
import json #para enviar datos en formato JSON

#Simular una base de datos con una lista de productos
productos = [
    {"codigo": 1, "nombre": "Manzana", "precio":2.5},

    {"codigo": 2, "nombre": "Pera", "precio":5.0}
]

#Crear clase para manejar peticiones
class MiHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/productos':
            self.send_response(200)#Codigo 200 todo 👌
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')  # ← CORS
            self.send_header('Access-Control-Allow-Headers', '*')
            self.end_headers()
            self.wfile.write(json.dumps(productos).encode('utf-8'))
        else:
            self.send_error(404, "RUTA NO ENCONTRADA")

    def do_POST(self):
        if self.path == '/productos':
            content_length = int(self.headers['Content-Length'])
            body = self.rfile.read(content_length)
            nuevo_producto = json.loads(body)

            productos.append(nuevo_producto)

            self.send_response(201)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')  # ← CORS
            self.send_header('Access-Control-Allow-Headers', '*')
            self.end_headers()
            respuesta = {"mensaje":'Producto agregado correctamente'}
            self.wfile.write(json.dumps(respuesta).encode('utf-8'))
        else: 
            self.send_error(404, "RUTA NO ENCONTRADA")  

def ejecutar():
    puerto = 8000
    servidor = HTTPServer(("localhost", puerto), MiHandler)
    print(f"SERVIDOR INICIADO EN http://localhost:{puerto}/productos")
    servidor.serve_forever()


ejecutar()

            

