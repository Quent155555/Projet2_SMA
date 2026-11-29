import random
R = random.Random()

class Personne :
    def __init__(self, nom, R, politique):
        self.nom = nom
        self.couleur = None
        self.score = {"Rouge" : 0, "Bleu" : 0}
        self.R = R
        self.historique = []#liste de liste qui contient [n][c] avec n manche et c couleur 0 : Rouge, 1: Bleu
        self.politique = politique

    def choix_couleur(self) :
        if self.politique <4 :
            if self.score["Rouge"] > self.score["Bleu"] :
                self.couleur = "Rouge"
            elif self.score["Rouge"] < self.score["Bleu"] :
                self.couleur = "Bleu"
            else :
                piece = self.R.randint(0,99)
                if piece < 50 :
                    self.couleur = "Rouge"
                else :
                    self.couleur = "Bleu"
        else :
            max_rouge = self.score["Rouge"]
            max_bleu = self.score["Bleu"]
            n = len(self.historique)
            for i in range(n) :
                max_rouge = max(max_rouge, self.historique[i]["Rouge"])
                max_bleu = max(max_bleu, self.historique[i]["Bleu"])
            self.couleur = "Rouge" if max_rouge > max_bleu else "Bleu"
            if max_rouge == max_bleu :
                piece = self.R.randint(0,99)
                if piece < 50 :
                    self.couleur = "Rouge"
                else :
                    self.couleur = "Bleu"

