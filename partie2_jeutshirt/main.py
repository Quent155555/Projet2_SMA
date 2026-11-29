from personne import *
from Jeu import *
import sys

def main() :
    nb = 98
    politique = 1
    if len(sys.argv) > 1 :
        nb = int(sys.argv[1])
        if nb < 2 :
            print("Le nombre de joueur doit être supérieur à 2")
            print("Usage : ", sys.argv[0], "<nombre joueur> <politique> <seed>")
            return -1
        nb = nb - 2
    if len(sys.argv) > 2 :
        politique = int(sys.argv[2])
    if len(sys.argv) > 3:
        seed = int(sys.argv[3])
    else:
        seed = random.randrange(2**32)
    


    R.seed(seed)

    j1 = Personne("Zero Two", R, politique)
    j2 = Personne("Quentin", R, politique)

    joueurs = [j1,j2]
    for i in range(nb):
        j = Personne(i, R, politique)
        joueurs.append(j)

    jeu = Jeu(joueurs, politique, R)
    print(len(joueurs))
    jeu.jeu_teeshirt()
    return 0

if __name__ == "__main__":
    main()