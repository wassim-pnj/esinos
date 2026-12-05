# ESINOS

Un petit simulateur de système d'exploitation en Python, fait pour le projet de système d'exploitation.
Il y a deux parties : l'ordonnancement du CPU et la gestion de la mémoire.

## Ce que ça fait

Ordonnancement :

- FCFS
- SJF sans et avec préemption
- Priority sans et avec préemption
- Round Robin

Pour chaque algo, le programme affiche la fin, le séjour et l'attente de chaque processus, les moyennes, et le diagramme de Gantt.

Mémoire :

- FIFO, LRU et Optimal pour le remplacement de pages
- une option qui compare les trois sur les mêmes adresses
- la TLB avec le calcul de l'EAT

On voit la RAM à chaque accès, le nombre de défauts de page, et la traduction de chaque adresse logique en adresse physique.

## Lancer le programme

Il faut juste Python 3. Rien à installer.

```
cd code
python esinos.py
```

Ensuite on suit le menu : 1 pour l'ordonnancement, 2 pour la mémoire, 0 pour quitter.
Le programme demande les processus (nom, arrivée, burst, et priorité ou quantum si besoin) ou les adresses, puis il affiche les résultats.

Les valeurs saisies doivent être des nombres entiers, sauf les noms des processus.

## Exemple

SJF avec préemption, 4 processus :

```
P1 : fin = 10 , séjour = 10 , attente = 5
P2 : fin = 4 , séjour = 3 , attente = 0
P3 : fin = 18 , séjour = 16 , attente = 8
P4 : fin = 6 , séjour = 3 , attente = 1
Séjour moyen : 8.0
Attente moyenne : 3.5
Diagramme de Gantt :
| P1 | P2 | P4 | P1 | P3 |
0    1    4    6    10   18
```

## Fichiers

- `code/esinos.py` : tout le code
- `rapport.pdf` : le rapport (intro, approche, difficultés, explication du code)
- `README.md` : ce fichier

## Réglages

En haut de la partie mémoire, il y a quelques valeurs fixes : pages de 100, TLB de 2 pages, 100 ns pour un accès mémoire et 10 ns pour la TLB.
On peut les changer directement dans le code.
