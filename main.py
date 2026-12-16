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
     def ajouter_etudiant(etudiant):
         matricule = etudiant["matricule"] 
         for e in etudiants:
             if e["matricule"] == matricule:
                 print("Erreur : le matricule existe déjà.")
                 return False
             nom = input("Nom : ")
         prenom = input("Prénom : ")
         age = int(input("Âge : "))
         filiere = input("Filière : ")
         if age < 16:
                print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
                return False   
         if not verifier_filiere(filiere):
                return False
         etudiant = {
             
             "matricule": matricule,
             "nom": nom,
             "prenom": prenom,
             "age": age,
             "filiere": filiere
         }
         etudiants.append(etudiant)
         print("Étudiant enregistré avec succès ") 