from flask import Flask, render_template, request
from logique import calcul_resultat
import os

app = Flask(__name__, template_folder=os.path.join(os.path.dirname(__file__), "templates"))

quiz = [
    ("Tu fais quoi quand tu t’ennuies ?", ["Sport", "Réviser", "Gaming"]),
    ("Ton plat préféré ?", ["Burger", "Pizza", "Lasagne", "Autre"]),
    ("Tu fais du sport ?", ["Oui", "Non"]),
    ("T’as combien d’abonnés sur les réseaux (environ)?", ["0", "50", "1000", "10000"]),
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
        reponses = []
        for i in range(len(quiz)):
            reponses.append(int(request.form.get(f"q{i}")))
        
        resultats = calcul_resultat(reponses)
        return render_template("resultat.html", resultats=resultats)

    return render_template("index.html", quiz=quiz)

if __name__ == "__main__":
    app.run()
