# ==========================================
# PARTIE 1 : OUTILS COMMUNS (LE LIEN CPU <-> MÉMOIRE)
# ==========================================

def ajouter_acces(choisi, duree, nom, pages_proc, etape, chaine_memoire):
    # Cette fonction note les pages demandées par le processus pendant qu'il utilise le CPU
    for k in range(duree):
        liste_p = pages_proc[choisi]                       # liste des pages de ce processus
        page = liste_p[etape[choisi] % len(liste_p)]       # on prend sa page suivante (boucle avec % si besoin)
        chaine_memoire.append(nom[choisi] + ":" + page)    # ex: "P1:0" = page 0 du processus P1
        etape[choisi] = etape[choisi] + 1                  # on passe à sa page suivante pour la prochaine fois


def afficher_resultats_cpu(nom, arrivee, burst, fin):
    # Affiche fin, séjour et attente pour chaque processus
    print("\n--- Résultats Ordonnancement (CPU) ---")
    for i in range(len(nom)):
        sejour = fin[i] - arrivee[i]
        attente = sejour - burst[i]
        print(nom[i], "fin =", fin[i], "| séjour =", sejour, "| attente =", attente)


# ==========================================
# PARTIE 2 : ORDONNANCEMENT (CPU)
# ==========================================

def fcfs(nom, arrivee, burst, pages_proc):
    n = len(nom)
    fin = [0] * n
    etape = [0] * n              # mémorise où en est chaque processus dans ses pages
    chaine_memoire = []          # va enregistrer toutes les pages demandées dans l'ordre du CPU
    t = 0

    for i in range(n):
        if t < arrivee[i]:       # si le CPU est libre avant son arrivée, il attend
            t = arrivee[i]
        # le processus s'exécute jusqu'au bout et demande ses pages
        ajouter_acces(i, burst[i], nom, pages_proc, etape, chaine_memoire)
        t = t + burst[i]
        fin[i] = t

    afficher_resultats_cpu(nom, arrivee, burst, fin)
    return chaine_memoire        # on renvoie la liste des pages pour la partie mémoire


def sjf_sans_pre(nom, arrivee, burst, pages_proc):
    n = len(nom)
    fin = [0] * n
    fait = [False] * n
    etape = [0] * n
    chaine_memoire = []
    t = 0
    termines = 0

    while termines < n:
        # 1. Chercher le processus arrivé, pas fini, avec le plus petit burst
        choisi = -1
        for i in range(n):
            if arrivee[i] <= t and fait[i] == False:
                if choisi == -1 or burst[i] < burst[choisi]:
                    choisi = i

        # 2. Personne de prêt : le CPU attend
        if choisi == -1:
            t = t + 1
            continue

        # 3. Exécution complète + enregistrement des pages demandées
        ajouter_acces(choisi, burst[choisi], nom, pages_proc, etape, chaine_memoire)
        t = t + burst[choisi]
        fin[choisi] = t
        fait[choisi] = True
        termines = termines + 1

    afficher_resultats_cpu(nom, arrivee, burst, fin)
    return chaine_memoire


def sjf_avec_pre(nom, arrivee, burst, pages_proc):
    n = len(nom)
    restant = list(burst)
    fin = [0] * n
    etape = [0] * n
    chaine_memoire = []
    t = 0
    termines = 0

    while termines < n:
        # 1. Chercher le processus arrivé, pas fini, avec le plus petit temps restant
        choisi = -1
        for i in range(n):
            if arrivee[i] <= t and restant[i] > 0:
                if choisi == -1 or restant[i] < restant[choisi]:
                    choisi = i

        # 2. Personne de prêt : le CPU attend
        if choisi == -1:
            t = t + 1
            continue

        # 3. Exécution pendant 1 unité + 1 accès mémoire
        ajouter_acces(choisi, 1, nom, pages_proc, etape, chaine_memoire)
        t = t + 1
        restant[choisi] = restant[choisi] - 1

        # 4. S'il a fini, on note sa fin
        if restant[choisi] == 0:
            fin[choisi] = t
            termines = termines + 1

    afficher_resultats_cpu(nom, arrivee, burst, fin)
    return chaine_memoire


def priority_sans_pre(nom, arrivee, burst, priorite, pages_proc):
    n = len(nom)
    fin = [0] * n
    fait = [False] * n
    etape = [0] * n
    chaine_memoire = []
    t = 0

    while False in fait:
        # 1. Chercher le processus arrivé, pas fini, avec la meilleure priorité (plus petit chiffre)
        choisi = -1
        for i in range(n):
            if arrivee[i] <= t and fait[i] == False:
                if choisi == -1 or priorite[i] < priorite[choisi]:
                    choisi = i

        # 2. Personne de prêt : le CPU attend
        if choisi == -1:
            t = t + 1
            continue

        # 3. Exécution complète + enregistrement des pages
        ajouter_acces(choisi, burst[choisi], nom, pages_proc, etape, chaine_memoire)
        t = t + burst[choisi]
        fin[choisi] = t
        fait[choisi] = True

    afficher_resultats_cpu(nom, arrivee, burst, fin)
    return chaine_memoire


def priority_avec_pre(nom, arrivee, burst, priorite, pages_proc):
    n = len(nom)
    restant = list(burst)
    fin = [0] * n
    etape = [0] * n
    chaine_memoire = []
    t = 0
    termines = 0

    while termines < n:
        # 1. Chercher la meilleure priorité parmi les processus prêts
        choisi = -1
        for i in range(n):
            if arrivee[i] <= t and restant[i] > 0:
                if choisi == -1 or priorite[i] < priorite[choisi]:
                    choisi = i

        # 2. Personne de prêt : le CPU attend
        if choisi == -1:
            t = t + 1
            continue

        # 3. Exécution pendant 1 unité + 1 accès mémoire
        ajouter_acces(choisi, 1, nom, pages_proc, etape, chaine_memoire)
        t = t + 1
        restant[choisi] = restant[choisi] - 1

        # 4. S'il a fini, on note sa fin
        if restant[choisi] == 0:
            fin[choisi] = t
            termines = termines + 1

    afficher_resultats_cpu(nom, arrivee, burst, fin)
    return chaine_memoire


def round_robin(nom, arrivee, burst, quantum, pages_proc):
    n = len(nom)
    restant = list(burst)
    fin = [0] * n
    etape = [0] * n
    chaine_memoire = []
    t = 0
    termines = 0
    file = []                    # file d'attente des processus prêts
    ajoute = [False] * n         # pour ne pas mettre un processus deux fois dans la file

    while termines < n:
        # 1. Ajouter dans la file ceux qui viennent d'arriver
        for i in range(n):
            if arrivee[i] <= t and ajoute[i] == False:
                file.append(i)
                ajoute[i] = True

        # 2. Si la file est vide, le CPU attend
        if len(file) == 0:
            t = t + 1
            continue

        # 3. On sort le premier de la file et on l'exécute pendant le quantum (ou moins)
        choisi = file.pop(0)
        duree = min(quantum, restant[choisi])
        ajouter_acces(choisi, duree, nom, pages_proc, etape, chaine_memoire)
        t = t + duree
        restant[choisi] = restant[choisi] - duree

        # 4. On ajoute les nouveaux arrivés pendant ce temps
        for i in range(n):
            if arrivee[i] <= t and ajoute[i] == False:
                file.append(i)
                ajoute[i] = True

        # 5. S'il n'a pas fini, il retourne à la fin de la file
        if restant[choisi] > 0:
            file.append(choisi)
        else:
            fin[choisi] = t
            termines = termines + 1

    afficher_resultats_cpu(nom, arrivee, burst, fin)
    return chaine_memoire


# ==========================================
# PARTIE 3 : GESTION DE LA MÉMOIRE (RAM)
# ==========================================

def fifo(chaine, nb_cadres):
    print("\n--- Résultats Mémoire (FIFO) ---")
    ram = []                     # de la plus ancienne (gauche) à la plus récente (droite)
    defauts = 0

    for i in range(len(chaine)):
        page = chaine[i]

        if page in ram:                         # hit : déjà en RAM
            print("Page", page, "-> hit      ", ram)
        elif len(ram) < nb_cadres:              # défaut, mais il reste de la place
            defauts = defauts + 1
            ram.append(page)
            print("Page", page, "-> défaut   ", ram)
        else:                                   # défaut, RAM pleine : on vire la plus ancienne (gauche)
            defauts = defauts + 1
            victime = ram.pop(0)
            ram.append(page)
            print("Page", page, "-> défaut   ", ram, "| victime :", victime)

    print("Total :", defauts, "défauts de page")


def lru(chaine, nb_cadres):
    print("\n--- Résultats Mémoire (LRU) ---")
    ram = []                     # la moins récemment utilisée reste à gauche
    defauts = 0

    for i in range(len(chaine)):
        page = chaine[i]

        if page in ram:                         # hit : on la déplace tout à droite (la plus récente)
            ram.remove(page)
            ram.append(page)
            print("Page", page, "-> hit      ", ram)
        elif len(ram) < nb_cadres:              # défaut, mais il reste de la place
            defauts = defauts + 1
            ram.append(page)
            print("Page", page, "-> défaut   ", ram)
        else:                                   # défaut, RAM pleine : on vire la moins récente (gauche)
            defauts = defauts + 1
            victime = ram.pop(0)
            ram.append(page)
            print("Page", page, "-> défaut   ", ram, "| victime :", victime)

    print("Total :", defauts, "défauts de page")


def optimal(chaine, nb_cadres):
    print("\n--- Résultats Mémoire (Optimal) ---")
    ram = []
    defauts = 0

    for i in range(len(chaine)):
        page = chaine[i]

        if page in ram:                         # hit : rien à faire
            print("Page", page, "-> hit      ", ram)
        elif len(ram) < nb_cadres:              # défaut, mais il reste de la place
            defauts = defauts + 1
            ram.append(page)
            print("Page", page, "-> défaut   ", ram)
        else:                                   # défaut, RAM pleine : on vire celle redemandée le plus tard
            defauts = defauts + 1
            plus_loin = -1
            pos = 0

            for j in range(len(ram)):
                prochaine = len(chaine)         # len(chaine) = jamais redemandée
                for k in range(i + 1, len(chaine)):
                    if chaine[k] == ram[j] and prochaine == len(chaine):
                        prochaine = k           # première fois qu'on la revoit dans le futur

                if prochaine > plus_loin:
                    plus_loin = prochaine
                    pos = j

            victime = ram.pop(pos)
            ram.append(page)
            print("Page", page, "-> défaut   ", ram, "| victime :", victime)

    print("Total :", defauts, "défauts de page")


# ==========================================
# PARTIE 4 : INTERFACE UTILISATEUR
# ==========================================

def saisir_processus(besoin_priorite):
    nom = []
    arrivee = []
    burst = []
    priorite = []
    pages_proc = []              # liste qui contient les pages de chaque processus

    n = int(input("\nCombien de processus veux-tu créer ? "))

    for i in range(n):
        print("\n--- Processus", i + 1, "---")
        nom.append(input("Nom du processus (ex: P1) : "))
        arrivee.append(int(input("Temps d'arrivée : ")))
        burst.append(int(input("Temps d'exécution (burst) : ")))

        if besoin_priorite:
            priorite.append(int(input("Priorité (plus petit = plus prioritaire) : ")))

        # L'utilisateur entre les pages que ce processus va utiliser
        pages = input("Pages utilisées par ce processus (séparées par espace, ex: 0 1 2) : ").split()
        if len(pages) == 0:      # sécurité si l'utilisateur appuie juste sur Entrée
            pages = ["0"]
        pages_proc.append(pages)

    return nom, arrivee, burst, priorite, pages_proc


# Boucle principale du programme
while True:
    print("\n====================================")
    print("   SIMULATEUR OS (CPU + MÉMOIRE)")
    print("====================================")
    print("1. Lancer une simulation")
    print("0. Quitter")

    choix = input("Ton choix : ")

    if choix == "0":
        print("Au revoir !")
        break

    if choix != "1":
        print("Choix invalide.")
        continue

    # 1. Choix de l'ordonnancement
    print("\n--- Choisis le type d'ordonnancement ---")
    print("1. FCFS (entre les processus dans l'ordre d'arrivée)")
    print("2. SJF sans préemption")
    print("3. SJF avec préemption")
    print("4. Priorité sans préemption")
    print("5. Priorité avec préemption")
    print("6. Round Robin")
    choix_cpu = input("Ton choix : ")

    if choix_cpu not in ["1", "2", "3", "4", "5", "6"]:
        print("Choix d'ordonnancement invalide.")
        continue

    # 2. Choix de la mémoire
    print("\n--- Choisis le type de mémoire ---")
    print("1. FIFO")
    print("2. LRU")
    print("3. Optimal")
    choix_mem = input("Ton choix : ")

    if choix_mem not in ["1", "2", "3"]:
        print("Choix de mémoire invalide.")
        continue

    nb_cadres = int(input("Nombre de cadres (places) en RAM : "))

    # 3. L'utilisateur crée ses propres processus
    besoin_priorite = (choix_cpu == "4" or choix_cpu == "5")
    nom, arrivee, burst, priorite, pages_proc = saisir_processus(besoin_priorite)

    # 4. On lance l'ordonnancement (il affiche les temps CPU et renvoie les pages demandées)
    if choix_cpu == "1":
        chaine_memoire = fcfs(nom, arrivee, burst, pages_proc)
    elif choix_cpu == "2":
        chaine_memoire = sjf_sans_pre(nom, arrivee, burst, pages_proc)
    elif choix_cpu == "3":
        chaine_memoire = sjf_avec_pre(nom, arrivee, burst, pages_proc)
    elif choix_cpu == "4":
        chaine_memoire = priority_sans_pre(nom, arrivee, burst, priorite, pages_proc)
    elif choix_cpu == "5":
        chaine_memoire = priority_avec_pre(nom, arrivee, burst, priorite, pages_proc)
    elif choix_cpu == "6":
        quantum = int(input("Valeur du quantum : "))
        chaine_memoire = round_robin(nom, arrivee, burst, quantum, pages_proc)

    # On montre clairement le lien entre les deux : l'ordre exact des pages demandées par le CPU
    print("\nPages demandées dans l'ordre d'exécution du CPU :")
    print(chaine_memoire)

    # 5. On lance la mémoire avec les pages produites par l'ordonnanceur
    if choix_mem == "1":
        fifo(chaine_memoire, nb_cadres)
    elif choix_mem == "2":
        lru(chaine_memoire, nb_cadres)
    elif choix_mem == "3":
        optimal(chaine_memoire, nb_cadres)

    input("\nAppuie sur Entrée pour revenir au menu...")
