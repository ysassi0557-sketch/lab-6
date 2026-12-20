from dataclasses import dataclass, asdict, replace
import json


@dataclass(frozen=True, slots=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    def to_json(self):
        # Convertit l'objet en chaine JSON
        return json.dumps(asdict(self), ensure_ascii=False)

    def promo(self, prix_reduit):
        # Retourne un nouveau Livre avec le prix modifie (sans toucher a l'original)
        return replace(self, prix=float(prix_reduit))

    @classmethod
    def from_json(cls, chaine_json):
        # Reconstitue un objet Livre a partir d'une chaine JSON
        donnees = json.loads(chaine_json)
        return cls(**donnees)

    def __lt__(self, autre):
        # Permet de comparer deux livres selon leur prix (ordre croissant)
        if not isinstance(autre, Livre):
            return NotImplemented
        return self.prix < autre.prix


if __name__ == "__main__":
    # Creation d'un livre et serialisation JSON
    livre1 = Livre("1984", "George Orwell", 1949, 9.90)
    chaine = livre1.to_json()
    print("JSON :", chaine)

    # Extension 1 : promotion (objet immuable, un nouveau livre est retourne)
    livre_promo = livre1.promo(6.50)
    print("Original :", livre1)
    print("Promo    :", livre_promo)

    # Extension 2 : chargement depuis JSON
    livre_charge = Livre.from_json(chaine)
    print("Charge   :", livre_charge)

    # Extension 3 : comparaison et tri par prix croissant
    livre2 = Livre("Dune", "Frank Herbert", 1965, 14.50)
    livres = [livre2, livre1, livre_promo]
    print("\nTri par prix croissant :")
    for l in sorted(livres):
        print(f" - {l.titre} : {l.prix:.2f} EUR")