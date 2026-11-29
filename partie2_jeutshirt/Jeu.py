import random
import math
R = random.Random()


class Rencontre :
    def __init__(self, id, joueur1, joueur2) :
        self.id = id
        self.p1 = joueur1
        self.p2 = joueur2

    def jouer_rencontre(self, politique):
        #Politique du score si mm couleur alors le score de cette couleur augmente, sinon le score de la couleur diminue
        if politique == 1 :
            if self.p1.couleur == self.p2.couleur :
                self.p1.score[self.p1.couleur] += 10
                self.p2.score[self.p2.couleur] += 10
            else :
                self.p1.score[self.p1.couleur] -= 12
                self.p2.score[self.p2.couleur] -= 12
            print("Rencontre id : ", self.id ,", couleurs : joueur ", self.p1.nom, " : ", self.p1.couleur, " et joueur ", self.p2.nom, " : ", self.p2.couleur)
       
        #Politique de la majorité simple, on augmente le score de la couleur de l'adversaire 
        elif politique == 0: 
            self.p1.score[self.p2.couleur] += 1
            self.p2.score[self.p1.couleur] += 1
            print("Rencontre id : ", self.id ,", couleurs : joueur ", self.p1.nom, " : ", self.p1.couleur, " et joueur ", self.p2.nom, " : ", self.p2.couleur)

        #Politique Communication sur succès
        elif politique == 2 :
            #MM couleur donc les scores augmentent
            if self.p1.couleur == self.p2.couleur:
                couleur = self.p1.couleur
                self.p1.score[couleur] += 1
                self.p2.score[couleur] += 1
                score1 = self.p1.score[couleur]
                score2 = self.p2.score[couleur]
                self.p1.score[couleur] = score1 + score2
                self.p2.score[couleur] = score1 + score2
                if self.p1.couleur == "Rouge" :
                    score1bis = self.p1.score["Bleu"]
                    score2bis = self.p2.score["Bleu"]
                    self.p1.score["Bleu"] = score1bis + score2bis
                    self.p2.score["Bleu"] = score1bis + score2bis
                else :
                    score1bis = self.p1.score["Rouge"]
                    score2bis = self.p2.score["Rouge"]
                    self.p1.score["Rouge"] = score1bis + score2bis
                    self.p2.score["Rouge"] = score1bis + score2bis
            print("Rencontre id : ", self.id ,", couleurs : joueur ", self.p1.nom, " : ", self.p1.couleur, " et joueur ", self.p2.nom, " : ", self.p2.couleur)

        #Politique Communication sur succès+ punition
        elif politique == 3 :
            #MM couleur donc les scores augmentent
            if self.p1.couleur == self.p2.couleur:
                couleur = self.p1.couleur
                self.p1.score[couleur] += 1
                self.p2.score[couleur] += 1
                score1 = self.p1.score[couleur]
                score2 = self.p2.score[couleur]
                self.p1.score[couleur] = score1 + score2
                self.p2.score[couleur] = score1 + score2
                if self.p1.couleur == "Rouge" :
                    score1bis = self.p1.score["Bleu"]
                    score2bis = self.p2.score["Bleu"]
                    self.p1.score["Bleu"] = score1bis + score2bis
                    self.p2.score["Bleu"] = score1bis + score2bis
                else :
                    score1bis = self.p1.score["Rouge"]
                    score2bis = self.p2.score["Rouge"]
                    self.p1.score["Rouge"] = score1bis + score2bis
                    self.p2.score["Rouge"] = score1bis + score2bis
            else :
                self.p1.score[self.p1.couleur] -= 1
                self.p2.score[self.p2.couleur] -= 1
            print("Rencontre id : ", self.id ,", couleurs : joueur ", self.p1.nom, " : ", self.p1.couleur, " et joueur ", self.p2.nom, " : ", self.p2.couleur)

        elif politique == 4 :
            self.p1.score[self.p2.couleur] += 1
            self.p2.score[self.p1.couleur] += 1
            self.p1.historique.append(self.p2.score.copy())
            self.p2.historique.append(self.p1.score.copy())
            print("Rencontre id : ", self.id ,", couleurs : joueur ", self.p1.nom, " : ", self.p1.couleur, " et joueur ", self.p2.nom, " : ", self.p2.couleur)


        elif politique == 5 :
            if self.p1.couleur == self.p2.couleur:
                couleur = self.p1.couleur
                self.p1.score[self.p2.couleur] += 1
                self.p2.score[self.p1.couleur] += 1
                score1 = self.p1.score[couleur]
                score2 = self.p2.score[couleur]
                self.p1.score[couleur] = score1 + score2
                self.p2.score[couleur] = score1 + score2
                self.p1.historique.append(self.p2.score.copy())
                self.p2.historique.append(self.p1.score.copy())
            print("Rencontre id : ", self.id ,", couleurs : joueur ", self.p1.nom, " : ", self.p1.couleur, " et joueur ", self.p2.nom, " : ", self.p2.couleur)

        elif politique == 6 :
            if self.p1.couleur == self.p2.couleur :
                couleur = self.p1.couleur
                if self.p1.couleur_prefere == couleur :
                    self.p1.score[couleur] += 3
                else :
                    self.p1.score[couleur] += 2
                if self.p2.couleur_prefere == couleur :
                    self.p2.score[couleur] += 3
                else :
                    self.p2.score[couleur] += 2
            self.p1.historique.append(self.p2.score.copy())
            self.p2.historique.append(self.p1.score.copy())
            print("Rencontre id : ", self.id ,", couleurs : joueur ", self.p1.nom, " : ", self.p1.couleur, " et joueur ", self.p2.nom, " : ", self.p2.couleur)

       # Politique 7 : Addition des historiques sur succès
        elif politique == 7:
            if self.p1.couleur == self.p2.couleur:

                for couleur in ["Rouge", "Bleu"]:
                    score1 = sum(h[couleur] for h in self.p1.historique)
                    score2 = sum(h[couleur] for h in self.p2.historique)

                    total = score1 + score2

                    self.p1.score[couleur] = total
                    self.p2.score[couleur] = total

            self.p1.historique.append(self.p2.score.copy())
            self.p2.historique.append(self.p1.score.copy())

            print("Rencontre id :", self.id,
                ", couleurs : joueur", self.p1.nom, ":", self.p1.couleur,
                "et joueur", self.p2.nom, ":", self.p2.couleur)


        elif politique == 8 :
            if self.p1.couleur == self.p2.couleur :
                self.p1.score[self.p1.couleur] += 10
                self.p2.score[self.p2.couleur] += 10
            else :
                self.p1.score[self.p1.couleur] -= 12
                self.p2.score[self.p2.couleur] -= 12
            self.p1.historique.append(self.p2.score.copy())
            self.p2.historique.append(self.p1.score.copy())
            print("Rencontre id : ", self.id ,", couleurs : joueur ", self.p1.nom, " : ", self.p1.couleur, " et joueur ", self.p2.nom, " : ", self.p2.couleur)




class Manche :
    def __init__(self, id, joueurs, R):
        self.id = id
        self.joueurs = joueurs[:]
        self.R = R

    def jouer_manche(self, id_rencontre, politique):
        index = id_rencontre + 1
        n = len(self.joueurs)
        print("################# Manche n° ", self.id,  "#################")
        while n != 0 and n != 1:
            nb_j1 = self.R.randint(0, n-1)
            #print(nb_j1)
            joueur1 = self.joueurs.pop(nb_j1)

            nb_j2 = self.R.randint(0, n-2)
            #print(nb_j2)
            joueur2 = self.joueurs.pop(nb_j2)

            n = len(self.joueurs)

            joueur1.choix_couleur()
            joueur2.choix_couleur()

            vs = Rencontre(index, joueur1, joueur2)
            vs.jouer_rencontre(politique)

            index = index + 1

class Jeu :
    def __init__(self, joueurs, politique, R):
        self.joueurs = joueurs[:]
        self.finit = False
        self.id_rencontre = 0
        self.R = R
        self.politique = politique
    
    def fin_jeu(self) :
        n = len(self.joueurs)
        for i in range(0, n-1, 1) :
            if self.joueurs[i].couleur != self.joueurs[i+1].couleur :
                return False
        return True

    def jeu_teeshirt(self) :
        indice = 0
        n = len(self.joueurs)
        while not self.finit :
            manche_i = Manche(indice, self.joueurs, self.R)
            manche_i.jouer_manche(self.id_rencontre, self.politique)
            indice = indice + 1
            self.id_rencontre += math.floor(n/2)
            if self.fin_jeu() == True :
                self.finit = True
                print("Le jeu est finit, la couleur est : ", self.joueurs[0].couleur ,"en ", indice, " manches, nbjoueurs = ", n)
            if indice > 999 :
                self.finit = True
                print("Nombre de tour max atteint, pas de gagnant")
