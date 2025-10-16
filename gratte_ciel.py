#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
alor il faut faire que les chiffre exemple 4 est en face de lui 1 a 4

alor il faut des immeubles genre une liste [1,2,3,4]

ok je vais faire 2 liste qui font se comparer genre liste 1 et 2 qui ce qui regarde les chiffres entre eux
comme ça je vais dire quil y à rien dans cette case et comme ça il rajoute le chiffre le plus normal

ou alor, je fais chaque case a la main


liste1 [1,4,2,3]
liste2 [2,1,3,4]
liste3 [3,2,4,1]
liste4 [4,3,1,2]


si le chiffre de la colonne est 1 le chiffre le plus grand sera 4 mais seulement si le chiffre en face est 4
si cest 2 sois il peux voir 1 2 3 4

ok re

"""
"""
listetop1 [0] voix tous les [0] de chaque liste
puis il compare le premier chiffre si le chiffre est > a nivG alor can_see +1
listetop1 [1] voix tous les [1] de chaque liste
listetop1 [2] voix tous les [2] de chaque liste
listetop1 [3] voix tous les [3] de chaque liste

"""

# liste1= [1,4,2,3]
# liste2= [2,1,3,4]
# liste3= [3,2,4,1]
# liste4= [4,3,1,2]


# listes=[liste1,liste2,liste3,liste4]




import random

def _gratte_ciel():



    def calculate_visibility(line):
        max_seen = 0
        count = 0
        for val in line:
            if val > max_seen:
                max_seen = val
                count += 1
        return count

    def get_column(grid, index):
        return [row[index] for row in grid]
        

    number = int(input("quel le forma de tableaux 4 ou 8: "))

    listes = []

    # liste1= [1,4,2,3]
    # liste2= [2,1,3,4]
    # liste3= [3,2,4,1]
    # liste4= [4,3,1,2]


    # listes=[liste1,liste2,liste3,liste4]

    valeurs = list(range(1, number + 1))  
    random.shuffle(valeurs) 
    listes = [valeurs[i:] + valeurs[:i] for i in range(number)]
    # listes.append(valeurs) 
    print(listes)
   

    

    liste_top= []
    liste_bot= []
    liste_r= []
    liste_l=[]



    for col in range(number):
        niv__gratte_ciel:int = 0
        max_s:int = 0
        can_see:int= 0

        for b in listes:

            for i in b:

                    if i == b[col] and i> niv__gratte_ciel:
                            can_see +=1
                            niv__gratte_ciel = i
                            max_s = can_see

        liste_top.append(max_s)


    for col in range(number):
        niv__gratte_ciel:int = 0
        max_s:int = 0
        can_see:int= 0

        for b in reversed(listes):

            for i in b:

                    if i == b[col] and i> niv__gratte_ciel:
                        can_see +=1
                        niv__gratte_ciel = i
                        max_s = can_see


                        

        liste_bot.append(max_s)


    for b in listes:
            niv__gratte_ciel:int = 0
            max_s:int = 0
            can_see:int= 0

            for i in b:
                
                        if i> niv__gratte_ciel:
                            can_see +=1
                            niv__gratte_ciel = i
                            max_s = can_see

            liste_l.append(max_s)


    for b in listes:
            niv__gratte_ciel:int = 0
            max_s:int = 0
            can_see:int= 0

            for i in reversed(b):
                
                        if i> niv__gratte_ciel:
                            can_see +=1
                            niv__gratte_ciel = i
                            max_s = can_see

            liste_r.append(max_s)


    print(f" list top {liste_top}")
    print(f" list L {liste_l}")
    print(f" list bot {liste_bot}")
    print(f" list R {liste_r}")

    return liste_top,liste_r,liste_bot,liste_l
      


      



from itertools import permutations

def resoudre_grille(liste_top, liste_r, liste_bot, liste_l):
    top = liste_top
    right = liste_r
    bottom = liste_bot
    left = liste_l
    N = len(top)

    def count_visible(line):
        max_seen = 0
        count = 0
        for v in line:
            if v > max_seen:
                max_seen = v
                count += 1
        return count

    nums = range(1, N + 1)
    all_rows = list(permutations(nums))

    # Filtrage initial par contraintes gauche/droite (ligne complète)
    def row_ok(row, i):
        if left[i] and count_visible(row) != left[i]:
            return False
        if right[i] and count_visible(row[::-1]) != right[i]:
            return False
        return True

    row_opts = [ [r for r in all_rows if row_ok(r, i)] for i in range(N) ]

    sol = [None] * N
    used_cols = [set() for _ in range(N)]

    def backtrack(i):
        if i == N:
            # Vérifie top/bottom une fois toutes les lignes posées
            for c in range(N):
                col = [sol[r][c] for r in range(N)]
                if top[c] and count_visible(col) != top[c]:
                    return False
                if bottom[c] and count_visible(col[::-1]) != bottom[c]:
                    return False
            return True

        for row in row_opts[i]:
            # unicité colonne partielle
            if any(v in used_cols[c] for c, v in enumerate(row)):
                continue

            # prune partielle côté top (optionnel mais efficace)
            ok = True
            if any(top):
                for c, v in enumerate(row):
                    # visibilité partielle en construisant le préfixe de colonne
                    max_seen = 0
                    visible = 0
                    # on simule la colonne jusqu'à la ligne i
                    for r in range(i):
                        val = sol[r][c]
                        if val > max_seen:
                            max_seen = val
                            visible += 1
                    # ajoute la case courante
                        if v > max_seen:
                            visible += 1
                            max_seen = v
                        if top[c] and visible > top[c]:
                            ok = False
                            break
            if not ok:
                continue

            # place
            sol[i] = row
            for c, v in enumerate(row):
                used_cols[c].add(v)

            if backtrack(i + 1):
                return True

            # retire
            for c, v in enumerate(row):
                used_cols[c].remove(v)
            sol[i] = None

        return False

    return [list(r) for r in sol] if backtrack(0) else None







if __name__ == '__main__':
    liste_top, liste_r, liste_bot, liste_l = _gratte_ciel()
    N = len(liste_top)
    solution = resoudre_grille(liste_top, liste_r, liste_bot, liste_l)

    if solution:
        for row in solution:
            print(row)
    else:
        print("Aucune solution trouvée.")