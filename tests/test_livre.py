
import pytest

from bibliotheque.livre import Livre


def test_livre_est_disponible_par_defaut():
    livre = Livre("123", "Python", "Ali")
    assert livre.disponible is True


def test_emprunter_rend_le_livre_indisponible():
    livre = Livre("123", "Python", "Ali")
    livre.emprunter()
    assert livre.disponible is False


def test_emprunter_deux_fois_declenche_erreur():
    livre = Livre("123", "Python", "Ali")
    livre.emprunter()

    with pytest.raises(ValueError):
        livre.emprunter()


def test_rendre_rend_le_livre_disponible():
    livre = Livre("123", "Python", "Ali")
    livre.emprunter()
    livre.rendre()
    assert livre.disponible is True


def test_affichage_livre_disponible():
    livre = Livre("123", "Python", "Ali")
    assert str(livre) == "[+] Python par Ali (ISBN 123)"


def test_affichage_livre_emprunte():
    livre = Livre("123", "Python", "Ali")
    livre.emprunter()
    assert str(livre) == "[-] Python par Ali (ISBN 123)"
