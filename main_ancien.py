matricules_existants = ["ETU001", "ETU002"]

matricule = input("Matricule : ").strip().upper()
nom = input("Nom : ").strip().upper()
prenom = input("Prénom : ").strip().capitalize()
age_saisi = input("Âge : ").strip()
filiere = input("Filière : ").strip()

if not age_saisi.isdigit():
    print("Erreur : l'âge doit être un nombre entier.")
else:
    age = int(age_saisi)
    if age < 16:
        print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
    elif matricule in matricules_existants:
        print(f"Erreur : le matricule {matricule} existe déjà.")
    else:
        matricules_existants.append(matricule)
        print("Étudiant enregistré avec succès !")
        print("--------------------------------")
        print("RÉSUMÉ DE L'ÉTUDIANT")
        print("--------------------------------")
        print(f"Matricule : {matricule}")
        print(f"Nom       : {nom}")
        print(f"Prénom    : {prenom}")
        print(f"Âge       : {age} ans")
        print(f"Filière   : {filiere}")
        print("--------------------------------")
        matricules_existants = ["ETU001", "ETU002"]

choix = ""
while choix != "7":
    print("========================================")
    print(" GESTION DES ETUDIANTS")
    print("========================================")
    print("1. Ajouter un étudiant")
    print("2. " \
    "" \
    "étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("========================================")
    choix = input("Votre choix : ").strip()

    if choix == "1":
        matricule = input("Matricule : ").strip().upper()
        nom = input("Nom : ").strip().upper()
        prenom = input("Prénom : ").strip().capitalize()
        age_saisi = input("Âge : ").strip()
        filiere = input("Filière : ").strip()

        if not age_saisi.isdigit():
            print("Erreur : l'âge doit être un nombre entier.")
        else:
            age = int(age_saisi)
            if age < 16:
                print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
            elif matricule in matricules_existants:
                print(f"Erreur : le matricule {matricule} existe déjà.")
            else:
                matricules_existants.append(matricule)
                print("Étudiant enregistré avec succès !")
                print("--------------------------------")
                print("RÉSUMÉ DE L'ÉTUDIANT")
                print("--------------------------------")
                print(f"Matricule : {matricule}")
                print(f"Nom       : {nom}")
                print(f"Prénom    : {prenom}")
                print(f"Âge       : {age} ans")
                print(f"Filière   : {filiere}")
                print("--------------------------------")
    elif choix in ("2", "3", "4", "5", "6"):
        print("Fonctionnalité à venir.")
    elif choix == "7":
        print("Au revoir !")
    else:
        print("Choix invalide, entrez un nombre entre 1 et 7.")

        etudiant = {
    "matricule": matricule,
    "nom": nom,
    "prenom": prenom,
    "age": age,
    "filiere": filiere
}
        filieres=("GELO", "SRT","Devweb")

        def afficher_filieres():
         print("LISTE DES FILIERES")

    for filiere in filieres:

        print(filiere)

    print("Nombre total de filières :", len(filieres))

    def verifier_filiere(filiere):
     
     if filiere in filieres:

        print("Filière valide")

        return True
     
     else:

        print("Filière invalide")

        return False
     etudiants = []
     def ajouter_plusieurs_etudiants():
         nombre_etudiants = int(input("Combien d'étudiants voulez-vous ajouter ? "))
         for _ in range(nombre_etudiants):
             print(f"Etudiant {_ + 1}")
             ajouter_etudiant()    
    def afficher_etudiants():
        for etudiant in etudiants:
            print(etudiant)
            def nombre_etudiants():
                print("Nombre total d'étudiants :", len(etudiants))
def rechercher_etudiant(matricule):
    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            print(etudiant)
            return etudiant
    print("Etudiant introuvable")
    return None

def afficher_indice(indice):
    if 0 <= indice < len(etudiants):
        print(etudiants[indice])
    else:
        print("Indice invalide")
def verifier_etudiant(matricule):

    for etudiant in etudiants:

        if etudiant["matricule"] == matricule:

            print("Etudiant présent dans la liste")

            return True

    print("Etudiant absent")

    return False
def trier_etudiants():
    etudiants.sort(key=lambda e: e["nom"])
    afficher_etudiants()

    def saisir_notes(matricule):

     etudiant = rechercher_etudiant(matricule)

    if etudiant is None:

        return

    notes = {}

    matieres = ["Python", "Mathématiques", "Anglais"]

    for matiere in matieres:

        note = float(input("Note en " + matiere + " : "))

        while note < 0 or note > 20:

            print("La note doit être comprise entre 0 et 20")

            note = float(input("Saisir une nouvelle note : "))

        notes[matiere] = note

    etudiant["notes"] = notes

    print("Notes enregistrées avec succès")
    def calculer_moyenne(matricule):
     etudiant = rechercher_etudiant(matricule)
    if etudiant is None:
        return
    notes = etudiant["notes"]
    if len(notes) != 3:
        print("Les notes ne sont pas encore complètes")
        return
    moyenne = sum(notes.values()) / 3
    print("Moyenne :", round(moyenne, 2))
    return moyenne
def generer_bulletin(etudiants):
    matricule = input("Entrez le matricule : ")

    # 1. On cherche l'étudiant
    etudiant_trouve = None
    for e in etudiants:
        if e["matricule"] == matricule:
            etudiant_trouve = e
            break

    if etudiant_trouve is None:
        print("Erreur : aucun étudiant avec ce matricule.")
        return False

    # 2. On récupère ses notes
    # Si l'étudiant n'a pas encore de notes, on les demande
    if "notes" not in etudiant_trouve:
        print("Saisie des notes :")
        python = float(input("Note Python : "))
        maths = float(input("Note Mathématiques : "))
        anglais = float(input("Note Anglais : "))
        etudiant_trouve["notes"] = {
            "Python": python,
            "Mathématiques": maths,
            "Anglais": anglais
        }

    notes = etudiant_trouve["notes"]

    # 3. Calcul de la moyenne
    moyenne = sum(notes.values()) / len(notes)

    # 4. Décision
    if moyenne >= 10:
        decision = "ADMIS"
    else:
        decision = "AJOURNÉ"

    # 5. Affichage du bulletin
    print("==================================")
    print("BULLETIN DE NOTES")
    print("==================================")
    print(f"Matricule : {etudiant_trouve['matricule']}")
    print(f"Nom : {etudiant_trouve['nom']}")
    print(f"Prénom : {etudiant_trouve['prenom']}")
    print("Matières Notes")
    print("-----------------------------------------------------")
    for matiere, note in notes.items():
        print(f"{matiere} {note}")
    print("--------------------------------------------------")
    print(f"Moyenne générale {moyenne:.2f}")
    print(f"Décision : {decision}")
    print("==================================")
    return True
def statistiques_classe(etudiants):

    total = len(etudiants)

    evalues = []

    admis = 0

    ajournes = 0

    for etudiant in etudiants:

        if etudiant.get("moyenne") is not None:

            evalues.append(etudiant)

    for etudiant in evalues:

        if etudiant["moyenne"] >= 10:

            admis += 1

        else:

            ajournes += 1

    print("\n==================================")

    print("     STATISTIQUES DE LA CLASSE")

    print("==================================")

    print("Nombre d'étudiants :", total)

    print("Étudiants évalués :", len(evalues))

    print("Étudiants admis :", admis)

    print("Étudiants ajournés :", ajournes)

    if len(evalues) > 0:  
        

        moyennes = []

        for etudiant in evalues:

            moyennes.append(etudiant["moyenne"])

        moyenne_classe = sum(moyennes) / len(moyennes)
        print("Moyenne de la classe :", round(moyenne_classe, 2))
        print("Meilleure moyenne :", max(moyennes))
        print("Plus faible moyenne :", min(moyennes))
        print("\nÉtudiants ayant une moyenne >= 15 :")
        for etudiant in evalues:
            if etudiant["moyenne"] >= 15:
              print(etudiant["prenom"], etudiant["nom"],

                      ":", etudiant["moyenne"])
    else:
        print("Aucun étudiant évalué.")
print("==================================") 
statistiques_classe(etudiant)
    # 1. Fonction pour ajouter un étudiant

def ajouter_etudiant(etudiants):

    matricule = input("Matricule : ")

    for etudiant in etudiants:

        if etudiant["matricule"] == matricule:

            print("Ce matricule existe déjà.")

            return

    nom = input("Nom : ")

    prenom = input("Prénom : ")

    age = int(input("Âge : "))

    filiere = input("Filière : ")

    if age < 16:

        print("Âge invalide.")

        return

    nouvel_etudiant = {

        "matricule": matricule,

        "nom": nom,

        "prenom": prenom,

        "age": age,

        "filiere": filiere,

        "notes": {},

        "moyenne": None

    }

    etudiants.append(nouvel_etudiant)

    print("Étudiant ajouté avec succès.")

# 2. Fonction pour afficher les étudiants

def afficher_etudiants(etudiants):

    for etudiant in etudiants:

        print(etudiant)

# 3. Fonction pour rechercher un étudiant

def rechercher_etudiant(etudiants):

    matricule = input("Entrez le matricule : ")

    for etudiant in etudiants:

        if etudiant["matricule"] == matricule:

            print("Étudiant trouvé :", etudiant)

            return etudiant

    print("Étudiant introuvable.")

    return None

# 4. Fonction pour saisir les notes

def saisir_notes(etudiants):

    etudiant = rechercher_etudiant(etudiants)

    if etudiant is None:

        return

    notes = {}

    for matiere in ["Python", "Mathématiques", "Anglais"]:

        note = float(input("Note en " + matiere + " : "))

        while note < 0 or note > 20:

            print("La note doit être comprise entre 0 et 20.")

            note = float(input("Nouvelle note : "))

        notes[matiere] = note

    etudiant["notes"] = notes

    etudiant["moyenne"] = calculer_moyenne(notes)

    print("Notes enregistrées avec succès.")

# 5. Fonction pour calculer la moyenne

def calculer_moyenne(notes):

    return sum(notes.values()) / len(notes)

# 6. Fonction pour générer le bulletin

def generer_bulletin(etudiants):

    etudiant = rechercher_etudiant(etudiants)

    if etudiant is None:

        return

    print("\n===== BULLETIN DE NOTES =====")

    print("Matricule :", etudiant["matricule"])

    print("Nom :", etudiant["nom"])

    print("Prénom :", etudiant["prenom"])

    for matiere, note in etudiant["notes"].items():

        print(matiere, ":", note)

    if etudiant["moyenne"] is not None:

        print("Moyenne :", round(etudiant["moyenne"], 2))

        if etudiant["moyenne"] >= 10:

            print("Décision : ADMIS")

        else:

            print("Décision : AJOURNÉ")

# 7. Fonction pour produire les statistiques

def statistiques_classe(etudiants):
    evalues = []
    for etudiant in etudiants:
        if etudiant.get("moyenne") is not None:
            evalues.append(etudiant)
    admis = 0
    ajournes = 0
    for etudiant in evalues:
        if etudiant["moyenne"] >= 10:
            admis += 1
        else:
            ajournes += 1
    print("\n===== STATISTIQUES DE LA CLASSE =====")
    print("Nombre d'étudiants :", len(etudiants))
    print("Étudiants évalués :", len(evalues))
    print("Étudiants admis :", admis)
    print("Étudiants ajournés :", ajournes)
    if len(evalues) > 0:
        moyennes = [e["moyenne"] for e in evalues]
        print("Moyenne de la classe :", round(sum(moyennes) / len(moyennes), 2))
        print("Meilleure moyenne :", max(moyennes))
        print("Plus faible moyenne :", min(moyennes))
        print("Étudiants ayant une moyenne >= 15 :")
        for e in evalues:
            if e["moyenne"] >= 15:
                print(e["prenom"], e["nom"], ":", e["moyenne"])
# 8. Fonction pour afficher le menu
def afficher_menu():
    print("\n===== GESTION DES ETUDIANTS =====")
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin")
    print("6. Afficher les statistiques")
    print("7. Quitter")
print("==================================")

# Fonction lambda pour calculer la moyenne de trois notes

moyenne = lambda note1, note2, note3: (note1 + note2 + note3) / 3

# Test de la fonction

resultat = moyenne(15, 12, 16)

print("La moyenne des trois notes est :", round(resultat, 2))

from etudiants import (

    ajouter_etudiant,

    afficher_etudiants,

    rechercher_etudiant

)

from notes import (

    saisir_notes,

    generer_bulletin

)

from statistiques import statistiques_classe

from menu import afficher_menu

# Liste des étudiants

etudiants = []

# Programme principal

while True:

    afficher_menu()

    choix = input("Votre choix : ")

    if choix == "1":

        ajouter_etudiant(etudiants)

    elif choix == "2":

        afficher_etudiants(etudiants)

    elif choix == "3":

        rechercher_etudiant(etudiants)

    elif choix == "4":

        saisir_notes(etudiants)

    elif choix == "5":

        generer_bulletin(etudiants)

    elif choix == "6":

        statistiques_classe(etudiants)

    elif choix == "7":

        print("Au revoir !")

        break

    else:

        print("Choix invalide.")