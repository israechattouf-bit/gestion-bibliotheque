
.DEFAULT_GOAL := help

PYTHON = python
VENV = .venv
VPYTHON = $(VENV)/bin/python
SEUIL ?= 80

.PHONY: help bonjour venv install test cov coverage check run clean all

help:
	@echo "Commandes disponibles :"
	@echo "  make venv      - Creer l'environnement virtuel"
	@echo "  make install   - Installer les dependances"
	@echo "  make test      - Executer les tests"
	@echo "  make cov       - Afficher la couverture"
	@echo "  make check     - Verifier le seuil de couverture"
	@echo "  make run       - Lancer l'application"
	@echo "  make clean     - Nettoyer les fichiers generes"
	@echo "  make all       - Installer et verifier le projet"

bonjour:
	@echo "Bonjour ! Make fonctionne correctement."

venv: $(VPYTHON)

$(VPYTHON):
	$(PYTHON) -m venv $(VENV)

install: venv
	$(VPYTHON) -m pip install -r requirements-dev.txt

test: install
	$(VPYTHON) -m pytest

cov: install
	$(VPYTHON) -m pytest --cov=bibliotheque --cov-report=term-missing

coverage: cov

check: install
	$(VPYTHON) -m pytest --cov=bibliotheque --cov-branch --cov-fail-under=$(SEUIL)

run: install
	$(VPYTHON) -m bibliotheque.main

all: install check

clean:
	$(PYTHON) -c "import shutil; shutil.rmtree('.pytest_cache', ignore_errors=True)"
