def ajouter_etudiant(etudiants):

    matricule = input("Matricule : ")

    for e in etudiants:

        if e["matricule"] == matricule:

            print("Matricule déjà utilisé.")

            return

    nom = input("Nom : ")

    prenom = input("Prénom : ")

    age = int(input("Âge : "))

    filiere = input("Filière : ")

    if age < 16:

        print("Âge invalide.")

        return

    etudiant = {

        "matricule": matricule,

        "nom": nom,

        "prenom": prenom,

        "age": age,

        "filiere": filiere,

        "notes": {},

        "moyenne": None

    }

    etudiants.append(etudiant)

    print("Étudiant ajouté avec succès.")

def afficher_etudiants(etudiants):

    for e in etudiants:

        print(e)

def rechercher_etudiant(etudiants):

    matricule = input("Matricule à rechercher : ")

    for e in etudiants:

        if e["matricule"] == matricule:

            print(e)

            return e

    print("Étudiant introuvable.")

    return None