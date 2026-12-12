from abc import ABC, abstractmethod
import math
import unittest


class Forme(ABC):
    @abstractmethod
    def aire(self):
        pass

    def __str__(self):
        return f"{self.__class__.__name__} – aire : {self.aire():.2f}"


class Cercle(Forme):
    def __init__(self, rayon):
        self.rayon = rayon

    def aire(self):
        return math.pi * self.rayon ** 2


class Rectangle(Forme):
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self):
        return self.largeur * self.hauteur


class Triangle(Forme):
    def __init__(self, base, hauteur):
        self.base = base
        self.hauteur = hauteur

    def aire(self):
        return 0.5 * self.base * self.hauteur


# Extension 1: Carre
class Carre(Rectangle):
    def __init__(self, cote):
        super().__init__(cote, cote)  # largeur == hauteur == cote


# Extension 2: mixin de couleur
class ColorMixin:
    CODES = {"rouge": "\033[31m", "vert": "\033[32m", "bleu": "\033[34m"}
    RESET = "\033[0m"

    def __init__(self, *args, couleur="noir", **kwargs):
        super().__init__(*args, **kwargs)
        self.couleur = couleur

    def __str__(self):
        texte = super().__str__()
        code = self.CODES.get(self.couleur)
        return f"{code}{texte}{self.RESET}" if code else texte


class CercleColore(ColorMixin, Cercle):
    pass


class RectangleColore(ColorMixin, Rectangle):
    pass


# Extension 3: tests unitaires
class TestFormes(unittest.TestCase):
    def test_cercle(self):
        self.assertAlmostEqual(Cercle(3).aire(), math.pi * 9)

    def test_rectangle(self):
        self.assertEqual(Rectangle(4, 5).aire(), 20)

    def test_triangle(self):
        self.assertEqual(Triangle(6, 2).aire(), 6)

    def test_carre(self):
        self.assertEqual(Carre(3).aire(), 9)

    def test_forme_abstraite(self):
        with self.assertRaises(TypeError):
            Forme()

    def test_str(self):
        self.assertEqual(str(Rectangle(4, 5)), "Rectangle – aire : 20.00")


if __name__ == "__main__":
    formes = [
        Cercle(3),
        Rectangle(4, 5),
        Triangle(6, 2),
        Carre(3),
        CercleColore(2, couleur="rouge"),
    ]

    for f in formes:
        print(f)

    print()
    unittest.main(argv=["x"], exit=False)