taille_page = 100                  # taille d'une page (et d'un cadre)
processus = ["P1", "P2", "P3"]     # processus d'exemple (plus tard : ceux de l'ordonnancement)


# Une page est notée "P1:2" = la page 2 du processus P1
# (P1 et P2 ont chacun leur page 0, il ne faut pas les confondre)


# ---------- 1. FIFO : on retire la page arrivée en premier ----------
def fifo(chaine, nb_cadres):
    ram = []             # ram[c] = la page rangée dans le cadre c
    ordre = []           # les pages dans l'ordre d'arrivée (la plus ancienne à gauche)
    cadres = []          # cadres[i] = le cadre utilisé pour le i-ème accès
    defauts = 0
    for i in range(len(chaine)):
        page = chaine[i]
        if page in ram:                          # hit : la page est déjà en RAM
            print("Page", page, "-> hit     ", ram)
        elif len(ram) < nb_cadres:               # défaut, mais il reste un cadre libre
            defauts = defauts + 1
            ram.append(page)                     # on la met dans le cadre libre
            ordre.append(page)
            print("Page", page, "-> défaut  ", ram)
        else:                                    # défaut, RAM pleine : on retire la plus ancienne
            defauts = defauts + 1
            victime = ordre.pop(0)               # la plus ancienne
            c = ram.index(victime)               # le cadre où elle était
            ram[c] = page                        # la nouvelle prend sa place
            ordre.append(page)
            print("Page", page, "-> défaut  ", ram, "victime :", victime)
        cadres.append(ram.index(page))           # on note le cadre de la page
    print("Total :", defauts, "défauts")
    return cadres


# ---------- 2. LRU : on retire la page utilisée il y a le plus longtemps ----------
def lru(chaine, nb_cadres):
    ram = []             # ram[c] = la page rangée dans le cadre c
    ordre = []           # de la MOINS récemment utilisée (gauche) à la PLUS récente (droite)
    cadres = []          # cadres[i] = le cadre utilisé pour le i-ème accès
    defauts = 0
    for i in range(len(chaine)):
        page = chaine[i]
        if page in ram:                          # hit : la page devient la plus récente
            ordre.remove(page)
            ordre.append(page)
            print("Page", page, "-> hit     ", ram)
        elif len(ram) < nb_cadres:               # défaut, mais il reste un cadre libre
            defauts = defauts + 1
            ram.append(page)
            ordre.append(page)
            print("Page", page, "-> défaut  ", ram)
        else:                                    # défaut, RAM pleine : on retire celle de gauche
            defauts = defauts + 1
            victime = ordre.pop(0)               # la moins récemment utilisée
            c = ram.index(victime)               # le cadre où elle était
            ram[c] = page                        # la nouvelle prend sa place
            ordre.append(page)
            print("Page", page, "-> défaut  ", ram, "victime :", victime)
        cadres.append(ram.index(page))           # on note le cadre de la page
    print("Total :", defauts, "défauts")
    return cadres


# ---------- 3. Optimal : on retire la page redemandée le plus tard (ou jamais) ----------
def optimal(chaine, nb_cadres):
    ram = []             # ram[c] = la page rangée dans le cadre c
    cadres = []          # cadres[i] = le cadre utilisé pour le i-ème accès
    defauts = 0
    for i in range(len(chaine)):
        page = chaine[i]
        if page in ram:                          # hit : rien à faire
            print("Page", page, "-> hit     ", ram)
        elif len(ram) < nb_cadres:               # défaut, mais il reste un cadre libre
            defauts = defauts + 1
            ram.append(page)
            print("Page", page, "-> défaut  ", ram)
        else:                                    # défaut, RAM pleine : il faut choisir la victime
            defauts = defauts + 1
            plus_loin = -1                       # la prochaine utilisation la plus lointaine trouvée
            c = 0                                # le cadre de la victime
            for j in range(len(ram)):
                # Quand ram[j] sera-t-elle redemandée ? (len(chaine) = jamais)
                prochaine = len(chaine)
                for k in range(i + 1, len(chaine)):
                    if chaine[k] == ram[j] and prochaine == len(chaine):
                        prochaine = k            # première fois qu'on la revoit
                if prochaine > plus_loin:        # plus lointaine que les précédentes
                    plus_loin = prochaine
                    c = j
            victime = ram[c]
            ram[c] = page                        # la nouvelle prend sa place
            print("Page", page, "-> défaut  ", ram, "victime :", victime)
        cadres.append(ram.index(page))           # on note le cadre de la page
    print("Total :", defauts, "défauts")
    return cadres


# Affiche la traduction de chaque adresse logique en adresse physique
def traduction(acc_proc, acc_adresse, cadres):
    print()
    print("Traduction des adresses :")
    for i in range(len(acc_adresse)):
        adresse = acc_adresse[i]
        page = adresse // taille_page            # numéro de page
        decalage = adresse % taille_page         # position dans la page
        physique = cadres[i] * taille_page + decalage   # cadre * taille + décalage
        print(acc_proc[i], ": adresse", adresse, "-> page", page, "décalage", decalage,
              "-> cadre", cadres[i], "-> adresse physique", physique)


# ---------- MENU ----------
choix = -1
while choix != 0:
    print()
    print("===== MÉMOIRE =====")
    print("1. FIFO")
    print("2. LRU")
    print("3. Optimal")
    print("0. Quitter")

    # On redemande tant que le choix n'est pas entre 0 et 3
    choix = int(input("Votre choix : "))
    while choix < 0 or choix > 3:
        print("Erreur : choisissez un nombre entre 0 et 3.")
        choix = int(input("Votre choix : "))

    if choix == 0:
        print("Au revoir.")
        continue

    # Nombre de cadres dans la RAM
    nb_cadres = int(input("Nombre de cadres dans la RAM : "))
    while nb_cadres < 1:
        print("Erreur : il faut au moins 1 cadre.")
        nb_cadres = int(input("Nombre de cadres dans la RAM : "))

    # Saisie des adresses logiques de chaque processus
    # (pour l'instant les accès se font processus par processus : P1, puis P2, puis P3)
    acc_proc = []        # acc_proc[i] = le processus qui fait le i-ème accès
    acc_adresse = []     # acc_adresse[i] = l'adresse logique du i-ème accès
    for p in range(len(processus)):
        nb = int(input("Nombre d'adresses pour " + processus[p] + " : "))
        for j in range(nb):
            adresse = int(input("  Adresse logique : "))
            while adresse < 0:
                print("  Erreur : l'adresse doit être positive.")
                adresse = int(input("  Adresse logique : "))
            acc_proc.append(processus[p])
            acc_adresse.append(adresse)

    if len(acc_adresse) == 0:
        print("Aucune adresse à traiter.")
        continue

    # On transforme chaque adresse en page, ex : P1 adresse 250 -> "P1:2"
    chaine = []
    for i in range(len(acc_adresse)):
        page = acc_adresse[i] // taille_page
        chaine.append(acc_proc[i] + ":" + str(page))

    # Lancement de l'algorithme choisi
    print()
    if choix == 1:
        cadres = fifo(chaine, nb_cadres)
    elif choix == 2:
        cadres = lru(chaine, nb_cadres)
    elif choix == 3:
        cadres = optimal(chaine, nb_cadres)

    # Traduction des adresses logiques en adresses physiques
    traduction(acc_proc, acc_adresse, cadres)
