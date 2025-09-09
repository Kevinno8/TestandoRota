from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')    

@app.route("/processar", methods=["POST"])
def processar():
    nome = request.form["nome"]
    return f"Olá, {nome}! Seu formulário foi processado com Python"

if __name__ == '__main__':
    app.run(debug=True)