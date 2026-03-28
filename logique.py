def calcul_resultat(reponses):
    CristianoRonaldo = 0
    EmmaWatson = 0
    Ninja = 0
    DwayneJohnson = 0
    SelenaGomez = 0
    LeonardoDiCaprio = 0
    LeBronJames = 0
    ArianaGrande = 0
    ShawnMendes = 0
    BillieEilish = 0
    KeanuReeves = 0
    ElonMusk = 0
    SerenaWilliams = 0

    guess1 = reponses[0]
    guess2 = reponses[1]
    guess3 = reponses[2]
    guess4 = reponses[3]
    guess5 = reponses[4]
    guess6 = reponses[5]
    guess7 = reponses[6]
    guess8 = reponses[7]
    guess9 = reponses[8]
    guess10 = reponses[9]
    guess11 = reponses[10]

    if guess1 == 1:
        CristianoRonaldo += 1
        LeBronJames += 1
    elif guess1 == 2:
        EmmaWatson += 1
        KeanuReeves += 1
    else:
        Ninja += 1
        BillieEilish += 1

    if guess2 == 1:
        DwayneJohnson += 1
        LeBronJames += 1
    elif guess2 == 2:
        SelenaGomez += 1
        BillieEilish += 1
    elif guess2 == 3:
        LeonardoDiCaprio += 1
        Ninja += 1

    if guess3 == 1:
        CristianoRonaldo += 1
        LeBronJames += 1
    else:
        ArianaGrande += 1
        EmmaWatson += 1

    if guess4 == 1:
        KeanuReeves += 1
        LeonardoDiCaprio += 1
    elif guess4 == 2:
        ShawnMendes += 1
        SelenaGomez += 1
    else:
        Ninja += 1
        BillieEilish += 1

    if guess5 == 1:
        CristianoRonaldo += 1
        LeBronJames += 1
    elif guess5 == 2:
        SerenaWilliams += 4
    elif guess5 == 3:
        Ninja += 1
        KeanuReeves += 1
    elif guess5 == 4:
        BillieEilish += 1
        EmmaWatson += 1
    elif guess5 == 5:
        DwayneJohnson += 1
        ShawnMendes += 1

    if guess6 == 1:
        EmmaWatson += 1
        KeanuReeves += 1
    elif guess6 == 2:
        ElonMusk += 2
    elif guess6 == 3:
        LeonardoDiCaprio += 1
        BillieEilish += 1
    elif guess6 == 4:
        CristianoRonaldo += 1
        DwayneJohnson += 1
    elif guess6 == 5:
        Ninja += 1
        SelenaGomez += 1
    elif guess6 == 6:
        ArianaGrande += 1
        LeBronJames += 1
    else:
        EmmaWatson += 1
        KeanuReeves += 1

    if guess7 == 1:
        Ninja += 2
    elif guess7 == 2:
        BillieEilish += 1
    elif guess7 == 3:
        LeBronJames += 1

    if guess8 == 1:
        BillieEilish += 1
        DwayneJohnson += 1
    else:
        KeanuReeves += 1

    if guess9 == 1:
        SelenaGomez += 1
        ArianaGrande += 1
        EmmaWatson += 1
    else:
        KeanuReeves += 1
        LeonardoDiCaprio += 1

    if guess10 == 1:
        ElonMusk += 1
    else:
        ShawnMendes += 1
        BillieEilish += 1

    if guess11 == 1:
        LeBronJames += 1
        CristianoRonaldo += 1
    else:
        BillieEilish += 1
        ArianaGrande += 1

    scores = {
        "Cristiano Ronaldo": CristianoRonaldo,
        "Emma Watson": EmmaWatson,
        "Ninja": Ninja,
        "Dwayne Johnson": DwayneJohnson,
        "Selena Gomez": SelenaGomez,
        "Leonardo DiCaprio": LeonardoDiCaprio,
        "LeBron James": LeBronJames,
        "Ariana Grande": ArianaGrande,
        "Shawn Mendes": ShawnMendes,
        "Billie Eilish": BillieEilish,
        "Keanu Reeves": KeanuReeves,
        "Elon Musk": ElonMusk,
        "Serena Williams": SerenaWilliams
    }

    max_score = max(scores.values())

    resultats = []
    for nom, score in scores.items():
        if score == max_score:
            resultats.append(nom)

    return resultats




















































	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
	
