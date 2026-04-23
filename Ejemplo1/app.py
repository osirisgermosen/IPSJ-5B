from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    usuario = {
        "nombre": "Osiris",
        "mensaje": "Bienvenido"
    }
    return render_template("index.html", usuario=usuario)

@app.route("/perfil")
def perfil():
    return "Soy Osiris!"

@app.route("/contacato")
def contacto():
    return "Tel: 829-855-8589"

if __name__ == '__main__':
    app.run(port=5050, debug=True)
