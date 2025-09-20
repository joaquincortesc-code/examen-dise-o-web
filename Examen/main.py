from flask import Flask, render_template, request

app = Flask(__name__)
@app.route('/')
def index():
    return render_template('index.html')
@app.route('/calculodescedad', methods=['GET','POST'])
def calculodescedad():
    if request.method == 'POST':
        nombre = str(request.form['nombre'])
        edad = int(request.form['edad'])
        cantidad = int(request.form['cantidad'])
        desc= 0
        subtotal = cantidad * 9000
        resultado:float = subtotal - (subtotal * (desc/100))
        if edad >= 18 or edad <= 30:
            desc = 15
        elif edad > 30:
            desc = 25
        else:
            desc = 0
        return render_template('calculodescedad.html', resultado=resultado,
                               nombre=nombre, edad=edad,cantidad=cantidad,subtotal=subtotal, desc=desc)
    return render_template('calculodescedad.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        usuario = request.form['usuario']
        password = request.form['password']
        mensaje = ''
        if usuario == 'juan' and password == 'admin':
            mensaje = 'Bienvenido administrador juan'
        elif usuario == 'pepe' and password == 'user':
            mensaje = 'Bienvenido usuario pepe'
        else:
            mensaje = 'Usuario o contraseña incorrectos'
        return render_template('login.html',mensaje=mensaje)
    return render_template('/login.html')

if __name__ == '__main__':
    app.run()

