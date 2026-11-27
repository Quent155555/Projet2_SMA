import random
R = random.Random(9876543210)

class Personne :
    def __init__(self, nom):
        self.nom = nom
        self.couleur = None
        self.score = {"Rouge" : 0, "Bleu" : 0}

    def choix_couleur(self) :
        if self.score["Rouge"] > self.score["Bleu"] :
            self.couleur = "Rouge"
        elif self.score["Rouge"] < self.score["Bleu"] :
            self.couleur = "Bleu"
        else :
            piece = R.randint(0,1)
            if piece == 1 :
                self.couleur = "Rouge"
            else :
                self.couleur = "Bleu"
