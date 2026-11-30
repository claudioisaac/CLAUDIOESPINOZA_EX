from flask import Flask, render_template, request
app = Flask(__name__)
@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    nombre = ""
    total = None
    descuento = None
    total_pagar = None
    error = ""
    if request.method == "POST":
        try:
            nombre = request.form["nombre"].strip()
            edad = int(request.form["edad"])
            cantidad = int(request.form["cantidad"])
            if nombre == "" or edad < 0 or cantidad <= 0:
                error = "Debes ingresar datos válidos."
            else:
                precio = 9000
                total = cantidad * precio
                if edad < 18:
                    porcentaje = 0
                elif edad <= 30:
                    porcentaje = 15
                else:
                    porcentaje = 25
                descuento = round(total * porcentaje / 100)
                total_pagar = total - descuento
        except (ValueError, KeyError):
            error = "Debes ingresar datos válidos."
    return render_template("ejercicio1.html",
                           nombre=nombre,
                           total=total,
                           descuento=descuento,
                           total_pagar=total_pagar,
                           error=error)

@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = ""
    if request.method == "POST":
        usuario = request.form.get("usuario", "")
        clave = request.form.get("clave", "")
        if usuario == "juan" and clave == "admin":
            mensaje = "Bienvenido Administrador juan"
        elif usuario == "pepe" and clave == "user":
            mensaje = "Bienvenido Usuario pepe"
        else:
            mensaje = "Usuario o Contraseña incorrectos"
    return render_template("ejercicio2.html", mensaje=mensaje)
if __name__ == "__main__":
    app.run(debug=True)
