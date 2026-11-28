import random
R = random.Random()

class Personne :
    def __init__(self, nom, R):
        self.nom = nom
        self.couleur = None
        self.score = {"Rouge" : 0, "Bleu" : 0}
        self.R = R

    def choix_couleur(self) :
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
