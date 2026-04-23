from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Bienvenido"

@app.route("/datos", methods=['GET', 'POST'])
def perfil():
    if request.method == 'POST':
        return "Recibiste un POST"
    return """
        <form method='POST' action='/datos'>
            <button type='submit'>Enviar POST</button>
        </form>
    """

if __name__ == "__main__":
    app.run(debug=True, port=5000)

