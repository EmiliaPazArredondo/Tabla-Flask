from flask import Flask, render_template, request

app = Flask(__name__)

# Base de datos ficticia
datos = [
    {"nombre": "Spotify", "usuarios": "515M", "fundado": 2006, "pais": "Suecia"},
    {"nombre": "Netflix", "usuarios": "247M", "fundado": 1997, "pais": "EE.UU."},
    {"nombre": "YouTube", "usuarios": "2.5B", "fundado": 2005, "pais": "EE.UU."},
    {"nombre": "Twitch", "usuarios": "140M", "fundado": 2011, "pais": "EE.UU."},
    {"nombre": "TikTok", "usuarios": "1.7B", "fundado": 2016, "pais": "China"},
    {"nombre": "Instagram", "usuarios": "2.35B", "fundado": 2010, "pais": "EE.UU."},
    {"nombre": "Discord", "usuarios": "250M", "fundado": 2015, "pais": "EE.UU."},
]

@app.route("/", methods=["GET"])
def tabla():
    pais_filtro = request.args.get("pais", "Todos")
    ordenar_por = request.args.get("ordenar", "nombre")
    direccion = request.args.get("direccion", "asc")

    # Filtrar por país
    if pais_filtro != "Todos":
        plataformas = [p for p in datos if p["pais"] == pais_filtro]
    else:
        plataformas = datos.copy()

    # Ordenar
    reverse = True if direccion == "desc" else False
    plataformas.sort(key=lambda x: x[ordenar_por], reverse=reverse)

    # Lista de países
    paises = ["Todos"] + sorted(list({p["pais"] for p in datos}))

    return render_template(
        "tabla.html",
        plataformas=plataformas,
        paises=paises,
        pais_filtro=pais_filtro,
        ordenar_por=ordenar_por,
        direccion=direccion,
    )

if __name__ == "__main__":
    app.run(debug=True)
