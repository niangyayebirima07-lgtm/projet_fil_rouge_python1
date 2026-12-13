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

