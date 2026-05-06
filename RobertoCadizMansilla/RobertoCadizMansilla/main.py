from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    promedio, estado = None, None
    if request.method == 'POST':
        n1 = float(request.form['nota1'])
        n2 = float(request.form['nota2'])
        n3 = float(request.form['nota3'])
        asist = float(request.form['asistencia'])
        promedio = (n1 + n2 + n3) / 3
        estado = "APROBADO" if promedio >= 40 and asist >= 75 else "REPROBADO"
    return render_template('ejercicio1.html', promedio=promedio, estado=estado)

@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    resultado = None
    if request.method == 'POST':
        n1 = request.form['nombre1']
        n2 = request.form['nombre2']
        n3 = request.form['nombre3']
        lista = [n1, n2, n3]
        mas_largo = max(lista, key=len)
        resultado = {"nombre": mas_largo, "largo": len(mas_largo)}
    return render_template('ejercicio2.html', resultado=resultado)

if __name__ == '__main__':
    app.run(debug=True)