
import csv

from bibliotheque.livre import Livre
from bibliotheque.catalogue import Bibliotheque
from bibliotheque.export import exporter_csv


def test_exporter_csv_avec_livres(tmp_path):
    catalogue = Bibliotheque()
    catalogue.ajouter(Livre("123", "Python", "Ali"))
    catalogue.ajouter(Livre("456", "Java", "Sara"))

    fichier = tmp_path / "livres.csv"

    exporter_csv(catalogue, fichier)

    with open(fichier, newline="", encoding="utf-8") as f:
        lignes = list(csv.reader(f))

    assert lignes[0] == ["isbn", "titre", "auteur", "disponible"]
    assert lignes[1] == ["123", "Python", "Ali", "True"]
    assert lignes[2] == ["456", "Java", "Sara", "True"]


def test_exporter_csv_sans_livres(tmp_path):
    catalogue = Bibliotheque()
    fichier = tmp_path / "vide.csv"

    exporter_csv(catalogue, fichier)

    with open(fichier, newline="", encoding="utf-8") as f:
        lignes = list(csv.reader(f))

    assert lignes == [["isbn", "titre", "auteur", "disponible"]]
