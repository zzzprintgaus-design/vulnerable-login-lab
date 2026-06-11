from flask import Flask, render_template, request

app = Flask(__name__)

usuarios = {
    "admin": "123456",
    "mariano": "python"
}

@app.route("/")
def home():
    return render_template("login.html")

@app.route("/login", methods=["POST"])
def login():

    username = request.form["username"]
    password = request.form["password"]

    if username in usuarios and usuarios[username] == password:
        return f"Bienvenido {username}"

    return "Usuario o contraseña incorrectos"

app.run(debug=True)
