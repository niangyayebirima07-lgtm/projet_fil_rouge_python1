def statistiques_classe(etudiants):

    evalues = []

    for e in etudiants:

        if e["moyenne"] is not None:

            evalues.append(e)

    admis = 0

    ajournes = 0

    for e in evalues:

        if e["moyenne"] >= 10:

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

        print("Moyenne de la classe :",

              round(sum(moyennes) / len(moyennes), 2))

        print("Meilleure moyenne :", max(moyennes))

        print("Plus faible moyenne :", min(moyennes))

        print("\nÉtudiants ayant une moyenne >= 15 :")

        for e in evalues:

            if e["moyenne"] >= 15:

                print(e["prenom"], e["nom"], e["moyenne"])

    else:

        print("Aucun étudiant évalué.")