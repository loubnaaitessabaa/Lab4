# Lab4 : Polymorphisme en Python

Travaux pratiques de programmation orientée objet en Python consacrés au **polymorphisme** : interfaces communes, classes abstraites, substitution dynamique et *duck typing*.

Ce dépôt contient trois exercices :

1. **Animaux** : interface commune et duck typing.
2. **Formes géométriques** : classe abstraite et collection hétérogène.
3. **Moyens de paiement** : polymorphisme appliqué à un cas réaliste, avec validations et tests unitaires.

## Prérequis

- Python 3.8 ou supérieur
- Aucune dépendance externe (bibliothèque standard uniquement)

## Installation et exécution

```bash
git clone https://github.com/loubnaaitessabaa/Lab4.git
cd Lab4
python nom_du_fichier.py
```

Pour lancer les tests unitaires :

```bash
python -m unittest -v
```

---

## Exercice 1 : Animaux

### Objectif

Explorer le polymorphisme à travers une interface commune et la substitution dynamique : plusieurs classes partagent la même méthode et sont utilisées de façon interchangeable.

### Diagramme UML

```
             +------------------+
             |   Animal         |
             +------------------+
             | + parler()       |
             +------------------+
                    ^    ^
                    |    |
        +-----------+    +-----------+
        |                            |
+----------------+         +----------------+
|     Chien      |         |     Chat       |
+----------------+         +----------------+
| + parler()     |         | + parler()     |
+----------------+         +----------------+
```

### Exemple d'utilisation

```python
animaux = [Chien(), Chat(), Vache(), Robot()]

for a in animaux:
    faire_parler(a)
```

Résultat :

```
Ouaf !
Miaou !
Meuh !
Bip boup !
```

### Extensions réalisées

- Classe `Vache` qui répond « Meuh ! ».
- Collection mixte d'animaux traitée sans connaître leur type.
- Duck typing avec une classe `Robot` qui n'hérite pas de `Animal` mais possède une méthode `parler()`.

---

## Exercice 2 : Formes géométriques

### Objectif

Créer une hiérarchie de formes capables de calculer leur aire via une interface commune, avec une classe abstraite, plusieurs spécialisations et une collection hétérogène.

### Diagramme UML

```
             +------------------+
             |    Forme (ABC)   |
             +------------------+
             | + aire()         |
             | + __str__()      |
             +------------------+
                    ^   ^   ^
                    |   |   |
       +------------+   |   +-----------+
       |                |               |
+--------------+  +--------------+  +--------------+
|   Cercle     |  | Rectangle    |  |  Triangle    |
+--------------+  +--------------+  +--------------+
| - rayon      |  | - largeur    |  | - base       |
|              |  | - hauteur    |  | - hauteur    |
| + aire()     |  | + aire()     |  | + aire()     |
+--------------+  +--------------+  +--------------+
```

### Exemple d'utilisation

```python
formes = [Cercle(3), Rectangle(4, 5), Triangle(6, 2), Carre(3)]

for f in formes:
    print(f)
```

Résultat :

```
Cercle – aire : 28.27
Rectangle – aire : 20.00
Triangle – aire : 6.00
Carre – aire : 9.00
```

### Extensions réalisées

- Classe `Carre` dérivée de `Rectangle`.
- Mixin `ColorMixin` pour gérer une couleur et l'affichage colorisé.
- Tests unitaires (`unittest`) vérifiant les aires et le caractère abstrait de `Forme`.

### Points pédagogiques

- **Abstraction** : `Forme()` ne peut pas être instanciée directement (`TypeError`).
- **Substitution** : `Cercle`, `Rectangle` et `Triangle` sont traités comme des `Forme`.
- **Mixin** : l'ordre des classes parentes (`ColorMixin` avant `Cercle`) détermine l'ordre de résolution des méthodes (MRO).

---

## Exercice 3 : Moyens de paiement

### Objectif

Concevoir une interface commune à plusieurs modes de paiement : un même appel `payer()` déclenche le comportement approprié selon la sous-classe.

### Diagramme UML

```
           +--------------------+
           |    Paiement (ABC)  |
           +--------------------+
           | # montant: float   |
           +--------------------+
           | + payer()          |
           +--------------------+
                  ^       ^    ^
                  |       |    |
     +------------+       |    +-------------+
     |                    |                  |
+--------------+   +--------------+    +----------------+
| CarteBancaire|   |    PayPal    |    |    Crypto      |
+--------------+   +--------------+    +----------------+
| # numero     |   | # email      |    | # wallet_id    |
| # cvv        |   | # token      |    | # reseau       |
+--------------+   +--------------+    +----------------+
```

### Contraintes respectées

- Aucun `isinstance` dans `traiter_paiements` : le polymorphisme choisit la bonne méthode.
- Attributs protégés (préfixe `_`), `montant` exposé en lecture seule par une propriété.
- Validations :
  - montant strictement positif
  - numéro de carte vérifié par l'algorithme de Luhn, CVV de 3 ou 4 chiffres
  - adresse e-mail valide et token non vide pour PayPal
  - réseau crypto parmi `BTC`, `ETH`, `USDT`, `LTC`
- Le CVV n'est jamais affiché et le numéro de carte est masqué.

### Exemple d'utilisation

```python
paiements = [
    CarteBancaire(49.99, "4111 1111 1111 1111", "123"),
    PayPal(25.00, "ali@mail.com", "tok_abc123"),
    Crypto(0.50, "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa", "btc"),
]

traiter_paiements(paiements)
```

Résultat :

```
Paiement de 49.99 € par carte bancaire (**** **** **** 1111) effectué.
Paiement de 25.00 € via PayPal (ali@mail.com) effectué.
Paiement de 0.50 € en crypto sur BTC (portefeuille 1A1zP1...) effectué.
```

### Tests unitaires

Le fichier `test_paiements.py` contient 11 tests : classe abstraite, contenu des messages (montant et type de paiement), confidentialité du CVV, validations (Luhn, e-mail, réseau, montant) et traitement d'une collection mixte.

---

## Structure du dépôt

```
Lab4/
├── README.md
├── animaux.py            # Exercice 1
├── formes.py             # Exercice 2
├── paiements.py          # Exercice 3
└── test_paiements.py     # Tests de l'exercice 3
```

Adapter les noms de fichiers à ceux présents dans le dépôt.

## Concepts abordés

- Interface commune et redéfinition de méthodes
- Classes abstraites (`ABC`, `@abstractmethod`)
- Substitution et collections hétérogènes
- Duck typing
- Mixins et ordre de résolution des méthodes
- Validation des données et tests unitaires

## Auteure

loubnaaitessabaa : https://github.com/loubnaaitessabaa

## Licence

Projet distribué sous licence MIT.
