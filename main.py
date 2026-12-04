taches = []

while True:
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer comme terminée")
    print("0. Quitter")

    choix = input("Votre choix : ")

    # Ajouter une tâche
    if choix == "1":
        titre = input("Titre de la tâche : ")

        if titre.strip() != "":
            taches.append({
                "titre": titre,
                "terminee": False
            })
            print("Tâche ajoutée avec succès.")
        else:
            print("Erreur : le titre ne peut pas être vide.")

    # Afficher les tâches
    elif choix == "2":
        if len(taches) == 0:
            print("Aucune tâche enregistrée.")
        else:
            print("\nListe des tâches :")

            for i, tache in enumerate(taches, start=1):
                if tache["terminee"]:
                    etat = "Terminée"
                else:
                    etat = "À faire"

                print(f"{i}. {tache['titre']} - {etat}")

    # Rechercher une tâche
    elif choix == "3":
        mot_cle = input("Mot-clé à rechercher : ").strip()

        if mot_cle == "":
            print("Erreur : le mot-clé ne peut pas être vide.")
        else:
            trouve = False

            for i, tache in enumerate(taches, start=1):
                if mot_cle.lower() in tache["titre"].lower():
                    print(f"{i}. {tache['titre']}")
                    trouve = True

            if not trouve:
                print("Aucune tâche trouvée.")

    # Modifier une tâche
    elif choix == "4":
        if len(taches) == 0:
            print("Aucune tâche à modifier.")
        else:
            for i, tache in enumerate(taches, start=1):
                print(f"{i}. {tache['titre']}")

            numero = input("Numéro de la tâche à modifier : ")

            if numero.isdigit() and 1 <= int(numero) <= len(taches):
                nouveau_titre = input("Nouveau titre : ")

                if nouveau_titre.strip() != "":
                    taches[int(numero) - 1]["titre"] = nouveau_titre
                    print("Tâche modifiée avec succès.")
                else:
                    print("Erreur : titre vide.")
            else:
                print("Erreur : numéro de tâche inexistant.")

    # Supprimer une tâche
    elif choix == "5":
        if len(taches) == 0:
            print("Aucune tâche à supprimer.")
        else:
            for i, tache in enumerate(taches, start=1):
                print(f"{i}. {tache['titre']}")

            numero = input("Numéro de la tâche à supprimer : ")

            if numero.isdigit() and 1 <= int(numero) <= len(taches):
                confirmation = input("Confirmer la suppression ? (oui/non) : ")

                if confirmation.lower() == "oui":
                    taches.pop(int(numero) - 1)
                    print("Tâche supprimée avec succès.")
                else:
                    print("Suppression annulée.")
            else:
                print("Erreur : numéro de tâche inexistant.")

    # Marquer comme terminée
    elif choix == "6":
        if len(taches) == 0:
            print("Aucune tâche enregistrée.")
        else:
            for i, tache in enumerate(taches, start=1):
                print(f"{i}. {tache['titre']}")

            numero = input("Numéro de la tâche terminée : ")

            if numero.isdigit() and 1 <= int(numero) <= len(taches):
                taches[int(numero) - 1]["terminee"] = True
                print("Tâche marquée comme terminée.")
            else:
                print("Erreur : numéro de tâche inexistant.")

    # Quitter
    elif choix == "0":
        print("Vous quittez le programme !")
        break

    else:
        print("Option non disponible.")