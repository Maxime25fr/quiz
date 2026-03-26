from flask import Flask, render_template, request, redirect, url_for
from logique import calcul_resultat
import os

app = Flask(__name__)

# Questions et choix
quiz = [
    ("Tu fais quoi quand tu t’ennuies ?", ["Sport", "Réviser", "Gaming"]),
    ("Ton plat préféré ?", ["Burger", "Pizza", "Lasagne", "Autre"]),
    ("Tu fais du sport ?", ["Oui", "Non"]),
    ("T’as combien d’abonnés ?", ["50", "1000", "10000"]),
    ("Sport préféré ?", ["Foot", "Tennis", "Ping-pong", "Danse", "Combat", "Autre", "Pas sport"]),
    ("Matière forte ?", ["Français", "Maths", "Histoire", "Sport", "Art", "Science", "Anglais"]),
    ("Jeu vidéo préféré ?", ["Fortnite", "Roblox", "Valorant", "Minecraft", "Aucun"]),
    ("T’aimes être populaire ?", ["Oui", "Non"]),
    ("T’aimes les compliments ?", ["Oui", "Non"]),
    ("Tu préfères ?", ["Riche seul", "Pauvre avec amis"]),
    ("Tu sais quoi faire plus tard ?", ["Oui", "Non"])
]

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        # récupérer les réponses
        reponses = []
        for i in range(len(quiz)):
            reponses.append(int(request.form.get(f"q{i}")))
        return redirect(url_for("resultat", reponses=",".join(map(str, reponses))))
    
    return render_template("index.html", quiz=quiz)

@app.route("/resultat")
def resultat():
    reponses_str = request.args.get("reponses", "")
    reponses = list(map(int, reponses_str.split(",")))
    resultats = calcul_resultat(reponses)
    celebrites = resultats[0]

    # Trouver l'image
    image_file = None
    images_dir = os.path.join("static", "images")
    for f in os.listdir(images_dir):
        if f.lower().startswith(celebrites.replace(" ", "").lower()):
            image_file = f
            break

    return render_template("resultat.html", celebrites=celebrites, image_file=image_file)
    
if __name__ == "__main__":
    app.run(debug=True)
    if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
