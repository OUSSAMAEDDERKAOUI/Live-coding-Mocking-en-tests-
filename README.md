
# Live-coding — Mocking en tests 

Ce dépôt contient des exemples et une cheatsheet pour apprendre à mocker en Python (unittest.mock, pytest.monkeypatch, FastAPI dependency_overrides).

## Contenu
- `tests/methodes_mocks.ipynb` : notebook pédagogique contenant la cheatsheet (Markdown) et des cellules code d'exemples (MagicMock, patch, FastAPI, monkeypatch).
- `docs/mocking_cheatsheet_fr.md` : version Markdown complète de la cheatsheet.

## Prérequis
- Python 3.8+
- Installer les dépendances (si présentes) :

```bash
python -m pip install -r requirements.txt
```

Pour exécuter les exemples FastAPI, installe `fastapi` et `requests` / `httpx` si nécessaire.

## Exécuter les exemples

- Ouvrir le notebook :

```bash
# depuis la racine du projet
jupyter notebook tests/methodes_mocks.ipynb
```

- Lancer les tests (pytest) :

```bash
pytest -q
```

> Remarque : certains exemples dans le notebook peuvent être illustratifs et ne pas exécuter d'API réelle — adapte les imports (`main`, `service`) à ton projet si besoin.

## Objectif du live-coding

- Comprendre quand et comment utiliser : `MagicMock`/`Mock`, `patch`/`patch.object`, `pytest.monkeypatch`, et `FastAPI` `dependency_overrides`.
- Fournir des exemples prêts à l'emploi et un petit guide de bonnes pratiques.

## Prochaines étapes proposées

- Ajouter des exemples SQLAlchemy mockés.
- Intégrer tests réels pour chaque snippet du notebook.

Si tu veux, j'ajoute un exemple SQLAlchemy mocké ou j'intègre la cheatsheet dans ce `README.md`.
