from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('formulario.html')

@app.route('/calcular', methods=['POST'])
def calcular():
    peso = float(request.form['peso'])
    altura = float(request.form['altura'])

    imc = peso / (altura ** 2)

    if imc < 18.5:
        clasificacion = "Bajo peso"
    elif 18.5 <= imc < 24.9:
        clasificacion = "Normal"
    elif 25 <= imc < 29.9:
        clasificacion = "Sobrepeso"
    else:
        clasificacion = "Obesidad"

    return render_template('resultados.html', imc=imc, clasificacion=clasificacion)

if __name__ == '__main__':
    app.run(debug=True)
