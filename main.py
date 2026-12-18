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