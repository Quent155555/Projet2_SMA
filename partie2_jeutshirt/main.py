from personne import *
from Jeu import *
R = random.Random(9876543210)

j1 = Personne("Zero Two")
j2 = Personne("Quentin")

joueurs = [j1,j2]
for i in range(998):
    j = Personne(i)
    joueurs.append(j)

jeu = Jeu(joueurs)
print(len(joueurs))
jeu.jeu_teeshirt()