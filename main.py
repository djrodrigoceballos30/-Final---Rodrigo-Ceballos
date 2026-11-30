from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():

    resultado = None
    error = None

    if request.method == "POST":

        nombre = request.form.get("nombre", "").strip()
        edad = request.form.get("edad", "")
        cantidad = request.form.get("cantidad", "")

        try:
            edad = int(edad)
            cantidad = int(cantidad)

            if nombre == "":
                error = "Debes ingresar tu nombre."

            elif edad < 0:
                error = "La edad no puede ser negativa."

            elif cantidad <= 0:
                error = "La cantidad de tarros debe ser mayor a cero."

            else:

                precio = 9000
                total = cantidad * precio

                if edad < 18:
                    descuento = 0

                elif edad <= 30:
                    descuento = 15

                else:
                    descuento = 25

                monto_descuento = total * descuento / 100
                total_pagar = total - monto_descuento

                resultado = {
                    "nombre": nombre,
                    "edad": edad,
                    "cantidad": cantidad,
                    "precio": precio,
                    "total": total,
                    "descuento": descuento,
                    "monto_descuento": monto_descuento,
                    "total_pagar": total_pagar
                }

        except ValueError:
            error = "Debes ingresar datos válidos."

    return render_template(
        "ejercicio1.html",
        resultado=resultado,
        error=error
    )

@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():

    mensaje = None
    error = None

    if request.method == "POST":

        usuario = request.form.get("usuario", "").strip().lower()
        contrasena = request.form.get("contrasena", "")

        if usuario == "juan" and contrasena == "admin":

            mensaje = "Bienvenido administrador juan"

        elif usuario == "pepe" and contrasena == "user":

            mensaje = "Bienvenido usuario pepe"

        else:

            error = "Usuario o contraseña incorrectos."

    return render_template(
        "ejercicio2.html",
        mensaje=mensaje,
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)