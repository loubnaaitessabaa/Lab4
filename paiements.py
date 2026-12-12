from abc import ABC, abstractmethod
import re


class Paiement(ABC):
    """Interface commune à tous les moyens de paiement."""

    def __init__(self, montant: float):
        if montant <= 0:
            raise ValueError("Le montant doit être strictement positif.")
        self._montant = float(montant)  # attribut protégé

    @property
    def montant(self) -> float:
        return self._montant

    @abstractmethod
    def payer(self) -> str:
        """Effectue le paiement et retourne une chaîne de confirmation."""


def luhn_valide(numero: str) -> bool:
    """Vérifie un numéro de carte avec l'algorithme de Luhn."""
    if not numero.isdigit() or not 13 <= len(numero) <= 19:
        return False
    total = 0
    for i, chiffre in enumerate(reversed(numero)):
        n = int(chiffre)
        if i % 2 == 1:
            n *= 2
            if n > 9:
                n -= 9
        total += n
    return total % 10 == 0


class CarteBancaire(Paiement):
    def __init__(self, montant: float, numero: str, cvv: str):
        super().__init__(montant)
        numero = numero.replace(" ", "")
        if not luhn_valide(numero):
            raise ValueError("Numéro de carte invalide (échec de la vérification de Luhn).")
        if not (cvv.isdigit() and len(cvv) in (3, 4)):
            raise ValueError("Le CVV doit contenir 3 ou 4 chiffres.")
        self._numero = numero
        self._cvv = cvv

    def _numero_masque(self) -> str:
        return f"**** **** **** {self._numero[-4:]}"

    def payer(self) -> str:
        # Le CVV n'est jamais affiché ni retourné.
        return (f"Paiement de {self._montant:.2f} € par carte bancaire "
                f"({self._numero_masque()}) effectué.")


class PayPal(Paiement):
    _EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

    def __init__(self, montant: float, email: str, token: str):
        super().__init__(montant)
        if not self._EMAIL.match(email):
            raise ValueError("Adresse e-mail invalide.")
        if not token:
            raise ValueError("Le token d'API est obligatoire.")
        self._email = email
        self._token = token

    def payer(self) -> str:
        return f"Paiement de {self._montant:.2f} € via PayPal ({self._email}) effectué."


class Crypto(Paiement):
    RESEAUX = {"BTC", "ETH", "USDT", "LTC"}

    def __init__(self, montant: float, wallet_id: str, reseau: str):
        super().__init__(montant)
        reseau = reseau.upper()
        if reseau not in self.RESEAUX:
            raise ValueError(f"Réseau non supporté : {reseau}.")
        if len(wallet_id) < 8:
            raise ValueError("Identifiant de portefeuille trop court.")
        self._wallet_id = wallet_id
        self._reseau = reseau

    def payer(self) -> str:
        return (f"Paiement de {self._montant:.2f} € en crypto sur {self._reseau} "
                f"(portefeuille {self._wallet_id[:6]}...) effectué.")


def traiter_paiements(paiements) -> list:
    """Appelle payer() sur chaque paiement, sans aucun test de type."""
    confirmations = []
    for p in paiements:
        message = p.payer()
        print(message)
        confirmations.append(message)
    return confirmations


if __name__ == "__main__":
    paiements = [
        CarteBancaire(49.99, "4111 1111 1111 1111", "123"),
        PayPal(25.00, "ali@mail.com", "tok_abc123"),
        Crypto(0.50, "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa", "btc"),
        CarteBancaire(120.00, "5500005555555559", "4567"),
        PayPal(9.90, "sara@mail.com", "tok_xyz789"),
        Crypto(75.25, "0x742d35Cc6634C0532925a3b8", "ETH"),
    ]

    traiter_paiements(paiements)