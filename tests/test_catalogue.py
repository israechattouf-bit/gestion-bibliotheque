
from bibliotheque.livre import Livre
from bibliotheque.catalogue import Bibliotheque


def creer_catalogue():
    catalogue = Bibliotheque()
    catalogue.ajouter(Livre("1", "Python", "Ali"))
    catalogue.ajouter(Livre("2", "Java", "Sara"))
    catalogue.ajouter(Livre("3", "Angular", "Ali"))
    return catalogue


def test_ajouter_livre():
    catalogue = Bibliotheque()
    catalogue.ajouter(Livre("1", "Python", "Ali"))
    assert len(catalogue) == 1


def test_rechercher_par_isbn():
    catalogue = creer_catalogue()
    livre = catalogue.rechercher_par_isbn("2")
    assert livre.titre == "Java"


def test_rechercher_isbn_inexistant():
    catalogue = creer_catalogue()
    assert catalogue.rechercher_par_isbn("99") is None


def test_rechercher_par_auteur():
    catalogue = creer_catalogue()
    resultats = catalogue.rechercher_par_auteur("ali")
    assert len(resultats) == 2


def test_nombre_disponibles():
    catalogue = creer_catalogue()
    catalogue.rechercher_par_isbn("1").emprunter()
    assert catalogue.nombre_disponibles() == 2


def test_trier_par_titre():
    catalogue = creer_catalogue()
    titres = [l.titre for l in catalogue.trier_par_titre()]
    assert titres == ["Angular", "Java", "Python"]


def test_supprimer_livre():
    catalogue = creer_catalogue()
    assert catalogue.supprimer("2") is True
    assert len(catalogue) == 2


def test_supprimer_livre_inexistant():
    catalogue = creer_catalogue()
    assert catalogue.supprimer("99") is False


def test_rechercher_par_titre():
    catalogue = creer_catalogue()
    resultats = catalogue.rechercher_par_titre("py")
    assert len(resultats) == 1
    assert resultats[0].titre == "Python"


def test_propriete_livres_retourne_copie():
    catalogue = creer_catalogue()
    livres = catalogue.livres
    livres.clear()
    assert len(catalogue) == 3
