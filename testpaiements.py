import unittest

from paiements import (CarteBancaire, Crypto, PayPal, Paiement,
                       luhn_valide, traiter_paiements)


class TestPaiements(unittest.TestCase):
    def test_classe_abstraite(self):
        with self.assertRaises(TypeError):
            Paiement(10)

    def test_carte_message(self):
        msg = CarteBancaire(49.99, "4111111111111111", "123").payer()
        self.assertIn("49.99", msg)
        self.assertIn("carte bancaire", msg)

    def test_carte_ne_revele_pas_cvv_ni_numero_complet(self):
        msg = CarteBancaire(10, "4111111111111111", "123").payer()
        self.assertNotIn("4111111111111111", msg)
        self.assertNotIn("123", msg.replace("1111", ""))
        self.assertIn("1111", msg)

    def test_paypal_message(self):
        msg = PayPal(25, "ali@mail.com", "tok").payer()
        self.assertIn("25.00", msg)
        self.assertIn("PayPal", msg)

    def test_crypto_message(self):
        msg = Crypto(0.5, "1A1zP1eP5QGefi2DMPTf", "btc").payer()
        self.assertIn("0.50", msg)
        self.assertIn("BTC", msg)

    def test_montant_invalide(self):
        for montant in (0, -5):
            with self.assertRaises(ValueError):
                PayPal(montant, "ali@mail.com", "tok")

    def test_luhn(self):
        self.assertTrue(luhn_valide("4111111111111111"))
        self.assertFalse(luhn_valide("4111111111111112"))
        self.assertFalse(luhn_valide("abcd"))

    def test_carte_invalide(self):
        with self.assertRaises(ValueError):
            CarteBancaire(10, "4111111111111112", "123")
        with self.assertRaises(ValueError):
            CarteBancaire(10, "4111111111111111", "12")

    def test_email_invalide(self):
        with self.assertRaises(ValueError):
            PayPal(10, "pas-un-email", "tok")

    def test_reseau_invalide(self):
        with self.assertRaises(ValueError):
            Crypto(10, "wallet12345", "DOGE")

    def test_traiter_paiements_collection_mixte(self):
        liste = [
            CarteBancaire(10, "4111111111111111", "123"),
            PayPal(20, "ali@mail.com", "tok"),
            Crypto(30, "wallet12345", "ETH"),
        ]
        messages = traiter_paiements(liste)
        self.assertEqual(len(messages), 3)


if __name__ == "__main__":
    unittest.main()