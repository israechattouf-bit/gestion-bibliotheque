
import json

from bibliotheque.catalogue import Bibliotheque
from bibliotheque.livre import Livre
from bibliotheque.persistance import sauvegarder_json, charger_json


def test_sauvegarder_json(tmp_path):
    catalogue = Bibliotheque()
    livre = Livre("123", "Python", "Ali")
    livre.emprunter()
    catalogue.ajouter(livre)

    fichier = tmp_path / "catalogue.json"

    sauvegarder_json(catalogue, fichier)

    with open(fichier, encoding="utf-8") as f:
        donnees = json.load(f)

    assert len(donnees) == 1
    assert donnees[0]["isbn"] == "123"
    assert donnees[0]["titre"] == "Python"
    assert donnees[0]["auteur"] == "Ali"
    assert donnees[0]["disponible"] is False


def test_charger_json(tmp_path):
    fichier = tmp_path / "catalogue.json"

    donnees = [
        {
            "isbn": "123",
            "titre": "Python",
            "auteur": "Ali",
            "disponible": False
        },
        {
            "isbn": "456",
            "titre": "Java",
            "auteur": "Sara",
            "disponible": True
        }
    ]

    with open(fichier, "w", encoding="utf-8") as f:
        json.dump(donnees, f)

    catalogue = charger_json(fichier)

    assert len(catalogue) == 2
    assert catalogue.rechercher_par_isbn("123").disponible is False
    assert catalogue.rechercher_par_isbn("456").disponible is True


def test_sauvegarder_et_charger_catalogue_vide(tmp_path):
    catalogue = Bibliotheque()
    fichier = tmp_path / "vide.json"

    sauvegarder_json(catalogue, fichier)
    catalogue_charge = charger_json(fichier)

    assert len(catalogue_charge) == 0
