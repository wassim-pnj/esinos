# Optimal : on retire la page qui sera redemandée le plus tard (ou jamais)

chaine = [7, 0, 1, 2, 0, 3, 0, 4]   # chaîne de références
nb_cadres = 3

ram = []        # de la plus ancienne (gauche) à la plus récente (droite)
defauts = 0

for i in range(len(chaine)):
    page = chaine[i]

    if page in ram:                         # hit : rien à faire
        print("Page", page, "-> hit      ", ram)
    elif len(ram) < nb_cadres:              # défaut, mais il reste de la place
        defauts = defauts + 1
        ram.append(page)
        print("Page", page, "-> défaut   ", ram)
    else:                                   # défaut, RAM pleine : il faut choisir la victime
        defauts = defauts + 1
        plus_loin = -1                      # la prochaine utilisation la plus lointaine trouvée
        pos = 0                             # position (dans ram) de la victime

        for j in range(len(ram)):
            # Quand ram[j] sera-t-elle redemandée ? (len(chaine) = jamais)
            prochaine = len(chaine)
            for k in range(i + 1, len(chaine)):
                if chaine[k] == ram[j] and prochaine == len(chaine):
                    prochaine = k           # première fois qu'on la revoit

            if prochaine > plus_loin:       # plus lointaine que les précédentes
                plus_loin = prochaine
                pos = j

        victime = ram.pop(pos)
        ram.append(page)
        print("Page", page, "-> défaut   ", ram, "victime :", victime)

print("Total :", defauts, "défauts")