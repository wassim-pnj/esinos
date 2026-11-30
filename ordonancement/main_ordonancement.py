# Échange la case i et la case i+1 d'une liste
def echanger(liste, i):
    temp = liste[i]
    liste[i] = liste[i + 1]
    liste[i + 1] = temp


# Trie les processus par temps d'arrivée. Tri à bulles.
def trier_arrivee(nom, arrivee, burst):
    n = len(nom)
    for a in range(n - 1):
        for i in range(n - 1 - a):
            if arrivee[i] > arrivee[i + 1]:
                # on échange le processus i et i+1 dans les 3 listes
                echanger(nom, i)
                echanger(arrivee, i)
                echanger(burst, i)


# Trie les processus par priorité. Tri à bulles.
def trier_priorite(nom, arrivee, burst, priorite):
    n = len(nom)
    for a in range(n - 1):
        for i in range(n - 1 - a):
            if priorite[i] > priorite[i + 1]:
                # on échange le processus i et i+1 dans TOUTES les listes
                echanger(nom, i)
                echanger(arrivee, i)
                echanger(burst, i)
                echanger(priorite, i)


# Affiche fin, séjour, attente de chaque processus, puis les moyennes
def afficher(nom, arrivee, burst, fin):
    n = len(nom)
    total_sejour = 0
    total_attente = 0
    for i in range(n):
        sejour = fin[i] - arrivee[i]
        attente = sejour - burst[i]
        total_sejour = total_sejour + sejour
        total_attente = total_attente + attente
        print(nom[i], ": fin =", fin[i], ", séjour =", sejour, ", attente =", attente)
    print("Séjour moyen :", total_sejour / n)
    print("Attente moyenne :", total_attente / n)


# Affiche le diagramme de Gantt
# g_nom = qui a eu le CPU, g_debut = quand il a commencé, t_fin = quand tout est fini
def gantt(g_nom, g_debut, t_fin):
    ligne_nom = ""           # ligne du haut : les noms
    ligne_temps = ""         # ligne du bas : les temps
    for i in range(len(g_nom)):
        # une case = "| " + le nom + " "
        ligne_nom = ligne_nom + "| " + g_nom[i] + " "
        # largeur de la case : 2 + taille du nom + 1
        largeur = len(g_nom[i]) + 3
        # on écrit le temps, puis des espaces pour rester sous le "|"
        ligne_temps = ligne_temps + str(g_debut[i]) + " " * (largeur - len(str(g_debut[i])))
    ligne_nom = ligne_nom + "|"              # on ferme la dernière case
    ligne_temps = ligne_temps + str(t_fin)   # temps de fin sous le dernier "|"
    print("Diagramme de Gantt :")
    print(ligne_nom)
    print(ligne_temps)



# ---------- 1. FCFS : premier arrivé, premier servi ----------
def fcfs(nom, arrivee, burst):
    n = len(nom)
    fin = [0] * n
    g_nom = []               # pour le Gantt : qui a eu le CPU
    g_debut = []             # pour le Gantt : à quel moment
    t = 0
    for i in range(n):
        # Si le CPU est libre avant son arrivée, il attend
        if t < arrivee[i]:
            g_nom.append("--")           # "--" = CPU libre
            g_debut.append(t)
            t = arrivee[i]
        # Il s'exécute jusqu'au bout
        g_nom.append(nom[i])             # on note qui passe et quand
        g_debut.append(t)
        t = t + burst[i]
        fin[i] = t
    afficher(nom, arrivee, burst, fin)
    gantt(g_nom, g_debut, t)  # affiche le Gantt


def sjf_sans(nom, arrivee, burst):
    n = len(nom)
    fin = [0] * n
    g_nom = []               # pour le Gantt : qui a eu le CPU
    g_debut = []             # pour le Gantt : à quel moment
    fait = [False] * n       # fait[i] = True si le processus i a terminé
    t = 0
    while False in fait:     # tant qu'il reste un processus pas fini
        # 1. Parmi les processus arrivés et pas finis, chercher le burst le plus petit
        choisi = -1          # -1 = personne choisi pour l'instant
        for i in range(n):
            if arrivee[i] <= t and fait[i] == False:
                if choisi == -1 or burst[i] < burst[choisi]:
                    choisi = i
        # 2. Personne de prêt : le CPU attend
        if choisi == -1:
            g_nom.append("--")           # "--" = CPU libre
            g_debut.append(t)
            t = t + 1
            continue
        # 3. Le processus choisi s'exécute jusqu'au bout
        g_nom.append(nom[choisi])        # on note qui passe et quand
        g_debut.append(t)
        t = t + burst[choisi]
        fin[choisi] = t
        fait[choisi] = True
    afficher(nom, arrivee, burst, fin)
    gantt(g_nom, g_debut, t)  # affiche le Gantt


# On avance d'UNE unité à la fois et on choisit celui qui a le plus petit "restant"
def sjf_avec(nom, arrivee, burst):
    n = len(nom)
    restant = list(burst)    # copie : ce qu'il reste à exécuter
    fin = [0] * n
    g_nom = []               # pour le Gantt : qui a eu le CPU
    g_debut = []             # pour le Gantt : à quel moment
    t = 0
    termines = 0
    while termines < n:
        # 1. Parmi les processus arrivés et pas finis, chercher le plus petit "restant"
        choisi = -1
        for i in range(n):
            if arrivee[i] <= t and restant[i] > 0:
                if choisi == -1 or restant[i] < restant[choisi]:
                    choisi = i
        # 2. Personne de prêt : le CPU attend
        if choisi == -1:
            g_nom.append("--")           # "--" = CPU libre
            g_debut.append(t)
            t = t + 1
            continue
        # 3. Le processus choisi s'exécute UNE unité
        g_nom.append(nom[choisi])        # on note qui passe et quand
        g_debut.append(t)
        t = t + 1
        restant[choisi] = restant[choisi] - 1
        # 4. S'il a fini, on note sa fin
        if restant[choisi] == 0:
            fin[choisi] = t
            termines = termines + 1
    afficher(nom, arrivee, burst, fin)
    gantt(g_nom, g_debut, t)  # affiche le Gantt


# Plus le chiffre est petit, plus le processus est prioritaire
def priority_sans(nom, arrivee, burst, priorite):
    n = len(nom)
    fin = [0] * n
    g_nom = []               # pour le Gantt : qui a eu le CPU
    g_debut = []             # pour le Gantt : à quel moment
    fait = [False] * n       # fait[i] = True si le processus i a terminé
    t = 0
    while False in fait:     # tant qu'il reste un processus pas fini
        # 1. Parmi les processus arrivés et pas finis, chercher la meilleure priorité
        choisi = -1          # -1 = personne choisi pour l'instant
        for i in range(n):
            if arrivee[i] <= t and fait[i] == False:
                if choisi == -1 or priorite[i] < priorite[choisi]:
                    choisi = i
        # 2. Personne de prêt : le CPU attend
        if choisi == -1:
            g_nom.append("--")           # "--" = CPU libre
            g_debut.append(t)
            t = t + 1
            continue
        # 3. Le processus choisi s'exécute jusqu'au bout (pas de coupure)
        g_nom.append(nom[choisi])        # on note qui passe et quand
        g_debut.append(t)
        t = t + burst[choisi]
        fin[choisi] = t
        fait[choisi] = True
    afficher(nom, arrivee, burst, fin)
    gantt(g_nom, g_debut, t)  # affiche le Gantt


def priority_avec(nom, arrivee, burst, priorite):
    n = len(nom)
    restant = list(burst)    # ce qu'il reste à exécuter
    fin = [0] * n
    g_nom = []               # pour le Gantt : qui a eu le CPU
    g_debut = []             # pour le Gantt : à quel moment
    t = 0
    termines = 0
    while termines < n:
        # 1.parmi les processus arrivés et pas finis, chercher la meilleure priorité
        choisi = -1 #-1: aucun processus choisi
        for i in range(n):
            if arrivee[i] <= t and restant[i] > 0: #processus deja venu et pas encore fini
                if choisi == -1 or priorite[i] < priorite[choisi]: #soit y a aucun processus choisi, soit il a une priorité plus faible
                    choisi = i
        # 2.personne de prêt : le cpu attend
        if choisi == -1:
            g_nom.append("--")           # "--" = CPU libre
            g_debut.append(t)
            t = t + 1
            continue           # retoune au début de la boucle while
        # 3. on exécute le processus choisi pendant 1 unité de temps
        g_nom.append(nom[choisi])        # on note qui passe et quand
        g_debut.append(t)
        t = t + 1
        restant[choisi] = restant[choisi] - 1 # on soustrait 1 du burst restant
        # 4. S'il a fini, on note sa fin
        if restant[choisi] == 0:
            fin[choisi] = t
            termines = termines + 1
    afficher(nom, arrivee, burst, fin)
    gantt(g_nom, g_debut, t)  # affiche le Gantt


# Chacun a droit à "quantum" unités de CPU, puis retourne en fin de file
def round_robin(nom, arrivee, burst, quantum):
    n = len(nom)
    restant = list(burst)    # ce qu'il reste à exécuter
    fin = [0] * n
    g_nom = []               # pour le Gantt : qui a eu le CPU
    g_debut = []             # pour le Gantt : à quel moment
    t = 0
    file = []                # la file d'attente (numéros des processus)
    termines = 0
    p = -1                   # processus qui vient de s'exécuter (-1 = aucun)
    while termines < n:
        # 1. Ajouter dans la file ceux qui sont arrivés
        for i in range(n):
            if arrivee[i] <= t and restant[i] > 0 and i not in file and i != p:
                file.append(i)
        # 2. Si la file est vide, le CPU attend
        if len(file) == 0:
            g_nom.append("--")           # "--" = CPU libre
            g_debut.append(t)
            t = t + 1
            continue
        # 3. Prendre le premier de la file
        p = file.pop(0)
        # 4. Durée d'exécution : le quantum, ou moins s'il finit avant
        if restant[p] <= quantum:
            duree = restant[p]
        else:
            duree = quantum
        # 5. Le temps avance
        g_nom.append(nom[p])             # on note qui passe et quand
        g_debut.append(t)
        t = t + duree
        restant[p] = restant[p] - duree
        # 6. Ajouter les nouveaux arrivés (ils passent avant p)
        for i in range(n):
            if arrivee[i] <= t and restant[i] > 0 and i not in file and i != p:
                file.append(i)
        # 7. Pas fini : p retourne à la fin. Fini : on note sa fin.
        if restant[p] > 0:
            file.append(p)
        else:
            fin[p] = t
            termines = termines + 1
    afficher(nom, arrivee, burst, fin)
    gantt(g_nom, g_debut, t)  # affiche le Gantt


# ---------- MENU ----------
choix = -1
while choix != 0:
    print()
    print("===== ORDONNANCEMENT =====")
    print("1. FCFS")
    print("2. SJF sans préemption")
    print("3. SJF avec préemption")
    print("4. Priority sans préemption")
    print("5. Priority avec préemption")
    print("6. Round Robin")
    print("0. Quitter")

    # On redemande tant que le choix n'est pas entre 0 et 6
    choix = int(input("Votre choix : "))
    while choix < 0 or choix > 6:
        print("Erreur : choisissez un nombre entre 0 et 6.")
        choix = int(input("Votre choix : "))

    if choix == 0:
        print("Au revoir.")
        continue

    # Saisie des processus
    n = int(input("Nombre de processus : "))
    while n < 1:
        print("Erreur : il faut au moins 1 processus.")
        n = int(input("Nombre de processus : "))
    nom = []
    arrivee = []
    burst = []
    priorite = []
    for i in range(n):
        print("Processus " + str(i + 1))
        nom.append(input("  Nom : "))    # l'utilisateur choisit le nom
        arrivee.append(int(input("  Temps d'arrivée : ")))
        burst.append(int(input("  Burst : ")))
        if choix == 4 or choix == 5:
            priorite.append(int(input("  Priorité : ")))

    if choix == 6:
        quantum = int(input("Quantum : "))

    # Tri : par priorité pour Priority, par temps d'arrivée pour les autres
    if choix == 4 or choix == 5:
        trier_priorite(nom, arrivee, burst, priorite)
    else:
        trier_arrivee(nom, arrivee, burst)

    # Lancement de l'algorithme choisi
    if choix == 1:
        fcfs(nom, arrivee, burst)
    elif choix == 2:
        sjf_sans(nom, arrivee, burst)
    elif choix == 3:
        sjf_avec(nom, arrivee, burst)
    elif choix == 4:
        priority_sans(nom, arrivee, burst, priorite)
    elif choix == 5:
        priority_avec(nom, arrivee, burst, priorite)
    elif choix == 6:
        round_robin(nom, arrivee, burst, quantum)


















