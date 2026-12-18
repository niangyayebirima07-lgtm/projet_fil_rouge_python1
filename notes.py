from etudiants import rechercher_etudiant

def calculer_moyenne(notes):

    return sum(notes.values()) / len(notes)

def saisir_notes(etudiants):

    e = rechercher_etudiant(etudiants)

    if e is None:

        return

    notes = {}

    for matiere in ["Python", "Mathématiques", "Anglais"]:

        note = float(input("Note en " + matiere + " : "))

        while note < 0 or note > 20:

            print("Note invalide.")

            note = float(input("Nouvelle note : "))

        notes[matiere] = note

    e["notes"] = notes

    e["moyenne"] = calculer_moyenne(notes)

    print("Notes enregistrées.")

def generer_bulletin(etudiants):

    e = rechercher_etudiant(etudiants)

    if e is None:

        return

    print("\n===== BULLETIN DE NOTES =====")

    print("Matricule :", e["matricule"])

    print("Nom :", e["nom"])

    print("Prénom :", e["prenom"])

    for matiere, note in e["notes"].items():

        print(matiere, ":", note)

    if e["moyenne"] is not None:

        print("Moyenne :", round(e["moyenne"], 2))

        if e["moyenne"] >= 10:

            print("Décision : ADMIS")

        else:

            print("Décision : AJOURNÉ")