from flask import Flask, render_template, request, session
import random
 
app = Flask(__name__)
app.secret_key = "secreto"
 
palabras = ["python", "computadora", "ingenieria", "algoritmo", "programacion"]
 
@app.route("/", methods=["GET", "POST"])
def juego():
 
   if "palabra" not in session:
       session["palabra"] = random.choice(palabras)
       session["letras"] = []
       session["intentos"] = 6
 
   palabra = session["palabra"]
   letras = session["letras"]
   intentos = session["intentos"]
 
   if request.method == "POST":
       letra = request.form["letra"]
 
       if letra not in letras:
           letras.append(letra)
 
           if letra not in palabra:
               intentos -= 1
 
       session["letras"] = letras
       session["intentos"] = intentos
 
   progreso = ""
   for l in palabra:
       if l in letras:
           progreso += l + " "
       else:
           progreso += "_ "
 
   ganado = all(l in letras for l in palabra)
   perdido = intentos <= 0
 
   return render_template(
       "index.html",
       progreso=progreso,
       intentos=intentos,
       ganado=ganado,
       perdido=perdido,
       palabra=palabra
   )
 
@app.route("/reiniciar")
def reiniciar():
   session.clear()
   return "Juego reiniciado <a href='/'>Volver</a>"
 
if __name__ == "__main__":
   app.run(debug=True)