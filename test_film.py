import unittest
from dataclasses import FrozenInstanceError
from film import Film, favoris_vers_json, favoris_depuis_json


class TestFilm(unittest.TestCase):
    def setUp(self):
        self.film1 = Film("Matrix", "Wachowski", 1999, 8.7)
        self.film2 = Film("Inception", "Christopher Nolan", 2010, 8.8)
        self.film3 = Film("Avatar", "James Cameron", 2009, 7.9)

    def test_immuabilite(self):
        # Verifie que frozen=True empeche la modification
        with self.assertRaises(FrozenInstanceError):
            self.film1.note = 9.5

    def test_est_classique(self):
        self.assertTrue(self.film1.est_classique())
        self.assertFalse(self.film2.est_classique())

    def test_serialisation_json(self):
        chaine = self.film1.to_json()
        film_charge = Film.from_json(chaine)
        self.assertEqual(film_charge, self.film1)

    def test_comparaison_et_tri(self):
        # Ordre croissant par note
        self.assertTrue(self.film3 < self.film1 < self.film2)
        trie = sorted([self.film2, self.film3, self.film1])
        self.assertEqual(trie, [self.film3, self.film1, self.film2])

    def test_favoris_json(self):
        favoris = [self.film1, self.film2]
        json_favoris = favoris_vers_json(favoris)
        charges = favoris_depuis_json(json_favoris)
        self.assertEqual(charges, favoris)

    def test_cas_limites_valeurs_invalides(self):
        # Titre vide ou nul
        with self.assertRaises(ValueError):
            Film("", "Nolan", 2010, 8.0)
        with self.assertRaises(ValueError):
            Film(None, "Nolan", 2010, 8.0)

        # Realisateur vide
        with self.assertRaises(ValueError):
            Film("Test", "   ", 2010, 8.0)

        # Types invalides
        with self.assertRaises(TypeError):
            Film("Test", "Nolan", "2010", 8.0)
        with self.assertRaises(TypeError):
            Film("Test", "Nolan", 2010, "huit")

        # Note hors intervalle [0, 10]
        with self.assertRaises(ValueError):
            Film("Test", "Nolan", 2010, -1.0)
        with self.assertRaises(ValueError):
            Film("Test", "Nolan", 2010, 11.0)


if __name__ == "__main__":
    unittest.main()