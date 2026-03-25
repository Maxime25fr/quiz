import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
from logique import calcul_resultat
import os

# ------------------- Fenêtre -------------------
fenetre = tk.Tk()
fenetre.title("Quiz Célébrité")
fenetre.geometry("600x700")
fenetre.configure(bg="#f9c784")  # orange doux clair

# Label pour afficher la question / résultat
question_label = tk.Label(
    fenetre,
    text="",
    bg="#f9c784",
    fg="#2f2f2f",  # texte doux mais lisible
    font=("Arial", 15, "bold"),
    wraplength=500,
    justify="center"
)
question_label.pack(pady=20)

# Frame pour les boutons
frame_boutons = tk.Frame(fenetre, bg="#f9c784")
frame_boutons.pack(pady=20)

# ------------------- Questions -------------------
quiz = [
    ("Tu fais quoi quand tu t’ennuies ?", ["Sport", "Réviser", "Gaming"]),
    ("Ton plat préféré ?", ["Burger", "Pizza", "Lasagne", "Autre"]),
    ("Tu fais du sport ?", ["Oui", "Non"]),
    ("T’as combien d’abonnés sur les réseaux ?", ["0", "50", "1000", "10000"]),
    ("Sport préféré ?", ["Foot", "Tennis", "Ping-pong", "Danse", "Combat", "Autre", "Pas sport"]),
    ("Matière forte ?", ["Français", "Maths", "Histoire", "Sport", "Art", "Science", "Anglais"]),
    ("Jeu vidéo préféré ?", ["Fortnite", "Roblox", "Valorant", "Minecraft", "Aucun"]),
    ("T’aimes être populaire ?", ["Oui", "Non"]),
    ("T’aimes les compliments ?", ["Oui", "Non"]),
    ("Tu préfères ?", ["Riche seul", "Pauvre avec amis"]),
    ("Tu sais quoi faire plus tard ?", ["Oui", "Non"])
]

index = 0
reponses = []

# ------------------- Barre de progression -------------------
progress = ttk.Progressbar(fenetre, orient="horizontal", length=500, mode="determinate")
progress.pack(pady=10)
progress["maximum"] = len(quiz)
progress["value"] = 0

# ------------------- Afficher une question -------------------
def afficher_question():
    global index
    # Nettoyer les anciens boutons
    for widget in frame_boutons.winfo_children():
        widget.destroy()

    question, choix = quiz[index]
    question_label.config(text=question)

    for i, choix_txt in enumerate(choix):
        btn = tk.Button(
            frame_boutons,
            text=choix_txt,
            width=28,
            font=("Arial", 12),
            bg="#fcd9a1",
            fg="#2f2f2f",
            relief="raised",
            bd=3,
            command=lambda i=i: repondre(i + 1)
        )
        btn.pack(pady=5)

# ------------------- Réponse de l'utilisateur -------------------
def repondre(valeur):
    global index
    reponses.append(valeur)
    index += 1

    # Mettre à jour la barre
    progress["value"] = index

    if index < len(quiz):
        afficher_question()
    else:
        fin_quiz()

# ------------------- Fin du quiz -------------------
def fin_quiz():
    # Supprimer les boutons
    for widget in frame_boutons.winfo_children():
        widget.destroy()

    # Calculer le résultat
    resultats = calcul_resultat(reponses)

    # On prend la première célébrité si plusieurs
    celebrites = resultats[0]

    # Afficher le texte
    question_label.config(text=f"🎉 Tu ressembles à :\n{celebrites}")

    # Chemin absolu du script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    images_dir = os.path.join(script_dir, "images")

    fichiers = os.listdir(images_dir) if os.path.exists(images_dir) else []

    nom_simplifie = celebrites.replace(" ", "").lower()
    fichier_trouve = None
    for f in fichiers:
        if f.lower().startswith(nom_simplifie):
            fichier_trouve = f
            break

    # Affichage de l'image
    if fichier_trouve:
        image = Image.open(os.path.join(images_dir, fichier_trouve))
        image = image.resize((250, 250))
        photo = ImageTk.PhotoImage(image)

        image_label = tk.Label(fenetre, image=photo, bg="#f9c784")
        image_label.image = photo  # garder la référence
        image_label.pack(pady=20)

    # ------------------- Bouton Rejouer -------------------
    btn_rejouer = tk.Button(
        fenetre,
        text="Rejouer",
        font=("Arial", 12, "bold"),
        width=20,
        bg="#fcd9a1",
        fg="#2f2f2f",
        relief="raised",
        bd=3,
        command=rejouer
    )
    btn_rejouer.pack(pady=20)

# ------------------- Fonction Rejouer -------------------
def rejouer():
    global index, reponses
    index = 0
    reponses = []
    
    # Supprimer tous les widgets
    for widget in fenetre.winfo_children():
        widget.destroy()

    # Recréer le label, la frame boutons et la barre de progression
    global question_label, frame_boutons, progress

    question_label = tk.Label(
        fenetre,
        text="",
        bg="#f9c784",
        fg="#2f2f2f",
        font=("Arial", 15, "bold"),
        wraplength=500,
        justify="center"
    )
    question_label.pack(pady=20)

    frame_boutons = tk.Frame(fenetre, bg="#f9c784")
    frame_boutons.pack(pady=20)

    progress = ttk.Progressbar(fenetre, orient="horizontal", length=500, mode="determinate")
    progress.pack(pady=10)
    progress["maximum"] = len(quiz)
    progress["value"] = 0

    afficher_question()

# ------------------- Lancer le quiz -------------------
afficher_question()
fenetre.mainloop()