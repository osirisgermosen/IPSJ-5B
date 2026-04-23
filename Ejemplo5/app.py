from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def inicio():
    nombre = "Melvin"
    edad = 16
    materias = ["Matematica", "Naturales", "Sociales", "Biologia"]
    return render_template("index.html", nombre=nombre, edad=edad, materias=materias)

if __name__ == "__main__":
    app.run(debug=True)
