from dataclasses import dataclass, asdict
import json


@dataclass(frozen=True, slots=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float

    def __post_init__(self):
        # Validation des types et des valeurs nulles/vides
        if not isinstance(self.titre, str) or not self.titre.strip():
            raise ValueError("Le titre doit etre une chaine non vide.")
        if not isinstance(self.realisateur, str) or not self.realisateur.strip():
            raise ValueError("Le realisateur doit etre une chaine non vide.")
        if not isinstance(self.annee, int) or isinstance(self.annee, bool):
            raise TypeError("L'annee doit etre un entier.")
        if not isinstance(self.note, (int, float)) or isinstance(self.note, bool):
            raise TypeError("La note doit etre un nombre.")
        if not (0.0 <= self.note <= 10.0):
            raise ValueError("La note doit etre comprise entre 0 et 10.")

    def to_json(self):
        # Renvoie la representation JSON complete du film
        return json.dumps(asdict(self), ensure_ascii=False)

    def est_classique(self):
        # Retourne True si le film est sorti avant l'an 2000
        return self.annee < 2000

    def __lt__(self, autre):
        # Extension 1 : comparaison par note croissante (ordre naturel)
        if not isinstance(autre, Film):
            return NotImplemented
        return self.note < autre.note

    @classmethod
    def from_json(cls, chaine_json):
        # Extension 2 : creation d'un Film a partir d'une chaine JSON
        donnees = json.loads(chaine_json)
        return cls(**donnees)


def favoris_vers_json(liste_films):
    # Extension 3 : serialise une liste de films favoris en JSON
    return json.dumps([asdict(f) for f in liste_films], ensure_ascii=False)


def favoris_depuis_json(chaine_json):
    # Extension 3 : reconstitue une liste de films favoris depuis JSON
    donnees = json.loads(chaine_json)
    return [Film(**item) for item in donnees]