from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Bienvenido a mi Aplicación"

@app.route("/perfil/<nombre>")
def perfil(nombre):
    return f"Mi nombre es {nombre}"

@app.route("/contacto")
def contacto():
    return f"Telefono: 809-859-8548, Dirección: 27 de Febrero #34"

if __name__ == '__main__':
    app.run(debug=True)
