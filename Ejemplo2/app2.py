from flask import Flask # Importar libreria Flask

app = Flask(__name__) # Crear un objeto. (Representa nuestra Aplicacion web)


@app.route("/") # Creamos la ruta
def inicio():   # Funcion vinculada a la ruta
    return "Desarrollo de Aplicaciones Web con Flask."

if __name__ == '__main__': # Verificamos el modulo principal de la App
    app.run(debug=True) # Iniciamos a correr la App en modo prueba (debug=True)
