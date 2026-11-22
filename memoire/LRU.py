
chaine = [7, 0, 1, 2, 0, 3, 0, 4]   # chaîne de références
nb_cadres = 3

ram = []        # de la MOINS récemment utilisée (gauche) à la PLUS récente (droite)
defauts = 0

for i in range(len(chaine)):
    page = chaine[i]

    if page in ram:                         # hit : la page devient la plus récente
        ram.remove(page)
        ram.append(page)
        print("Page", page, "-> hit      ", ram)
    elif len(ram) < nb_cadres:              # défaut, mais il reste de la place
        defauts = defauts + 1
        ram.append(page)
        print("Page", page, "-> défaut   ", ram)
    else:                                   # défaut, RAM pleine : on retire celle de gauche
        defauts = defauts + 1
        victime = ram.pop(0)
        ram.append(page)
        print("Page", page, "-> défaut   ", ram, "victime :", victime)

print("Total :", defauts, "défauts")