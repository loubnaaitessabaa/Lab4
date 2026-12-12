class Animal:
    def parler(self):
        raise NotImplementedError("Cette méthode doit être redéfinie")


class Chien(Animal):
    def parler(self):
        return "Ouaf !"


class Chat(Animal):
    def parler(self):
        return "Miaou !"


class Vache(Animal):
    def parler(self):
        return "Meuh !"


class Robot:
    """Machi Animal, walakin 3ndo parler(): duck typing."""
    def parler(self):
        return "Bip boup !"


def faire_parler(entite):
    print(entite.parler())


if __name__ == "__main__":
    # Exemple de base
    animaux = [Chien(), Chat(), Chien()]
    for a in animaux:
        faire_parler(a)

    print()

    # Collection mixte: ma-n3erfouch l-type dyal koll element
    groupe = [Chien(), Chat(), Vache(), Robot()]
    for e in groupe:
        faire_parler(e)

    print()

    # Animal l-3am ma-ykhdemch
    try:
        faire_parler(Animal())
    except NotImplementedError as err:
        print("Erreur:", err)