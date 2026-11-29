
# Affiche le diagramme de Gantt
# g_nom   = la liste des processus dans l'ordre où ils ont eu le CPU ("--" = CPU libre)
# g_debut = le temps où chacun a commencé
# t_fin   = le temps où tout est fini
def gantt(g_nom, g_debut, t_fin):
    ligne_nom = ""
    ligne_temps = ""
    for i in range(len(g_nom)):
        ligne_nom = ligne_nom + "| " + g_nom[i] + " "
        # la case fait : "| " (2) + le nom + " " (1)
        largeur = len(g_nom[i]) + 3
        # on écrit le temps de début, puis des espaces pour rester aligné sous le "|"
        ligne_temps = ligne_temps + str(g_debut[i]) + " " * (largeur - len(str(g_debut[i])))
    ligne_nom = ligne_nom + "|"
    ligne_temps = ligne_temps + str(t_fin)

    print("Diagramme de Gantt :")
    print(ligne_nom)
    print(ligne_temps)
