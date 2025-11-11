class Employe:
    def __init__(self, nom, salaire_base):
        self.nom = nom
        self.salaire_base = salaire_base

    def salaire_total(self):
        return self.salaire_base

    def __str__(self):
        return f"{self.nom} gagne {self.salaire_total()} €"


class Manager(Employe):
    def __init__(self, nom, salaire_base, prime):
        super().__init__(nom, salaire_base)
        self.prime = prime

    def salaire_total(self):
        return self.salaire_base + self.prime

    def __str__(self):
        return f"{self.nom} gagne {self.salaire_total()} €"


class Developpeur(Employe):
    def __init__(self, nom, salaire_base, technologie):
        super().__init__(nom, salaire_base)
        self.technologie = technologie

    def salaire_total(self):
        bonus = 500 if self.technologie == 'Python' else 300
        return self.salaire_base + bonus

    def __str__(self):
        return f"{self.nom} gagne {self.salaire_total()} €"


class Stagiaire(Employe):
    def __init__(self, nom, salaire_base):
        super().__init__(nom, salaire_base)

    def salaire_total(self):
        return self.salaire_base

    def __str__(self):
        return f"{self.nom} (stagiaire) gagne {self.salaire_total()} €"


def afficher_salaires(employes):
    for e in employes:
        print(e)


if __name__ == '__main__':
    e = Employe("Alice", 2000)
    m = Manager("Bob", 2500, 800)
    d = Developpeur("Charlie", 2200, "Python")
    s = Stagiaire("Dina", 1200)

    afficher_salaires([e, m, d, s])
