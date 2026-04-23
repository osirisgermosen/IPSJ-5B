from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/perfil")
def perfil():
    nombre
    materia
    curso
    return render_template("perfil.html")

if __name__ == "__main__":
    app.run(debug=True, port=5050)
