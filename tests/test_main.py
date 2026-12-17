
from bibliotheque.main import main


def test_main_affiche_les_informations(capsys):
    main()

    sortie = capsys.readouterr().out

    assert "3 livres au catalogue" in sortie
    assert "Le Petit Prince" in sortie
    assert "Albert Camus" in sortie
    assert "Recherche" in sortie
    assert "La Peste" in sortie
