from personne import *
from Jeu import *
import sys

def main() :
    if len(sys.argv) > 1:
        seed = int(sys.argv[1])
    else:
        seed = random.randrange(2**32)

    R.seed(seed)

    j1 = Personne("Zero Two", R)
    j2 = Personne("Quentin", R)

    joueurs = [j1,j2]
    for i in range(998):
        j = Personne(i, R)
        joueurs.append(j)

    jeu = Jeu(joueurs, R)
    print(len(joueurs))
    jeu.jeu_teeshirt()

if __name__ == "__main__":
    main()