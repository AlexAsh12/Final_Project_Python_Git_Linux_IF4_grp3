# MarketPulse

Comparaison sur un an de Microsoft (`MSFT`) et Eli Lilly (`LLY`) avec le S&P 500 (`SP500`),
dans un dashboard Dash. Projet final Python / Git / Linux, ESILV A4, IF4, groupe 3.

> Projet en cours d'intégration : le lancement du dashboard sera documenté ici quand
> l'application sera mergée.

## Installation

Il faut Python 3.12 ou plus récent et un terminal Linux (Codespaces convient).

```bash
git clone https://github.com/AlexAsh12/Final_Project_Python_Git_Linux_IF4_grp3.git
cd Final_Project_Python_Git_Linux_IF4_grp3
bash scripts/setup.sh
source .venv/bin/activate
```

## Vérifications

```bash
ruff check .
ruff format --check .
pytest -q
```

## Documentation

- [Cahier des charges](docs/PROJECT_SCOPE.md)
- [Contrats d'interface](docs/CONTRACTS.md)

## Équipe

| Membre | Rôle |
|---|---|
| Alexandre ([@AlexAsh12](https://github.com/AlexAsh12)) | Lead du dépôt |
| Rémi ([@Remi2Vini](https://github.com/Remi2Vini)) | Données |
| Raphaël ([@wh1t3r0s3-12](https://github.com/wh1t3r0s3-12)) | Analytics |
| Thibaud ([@Lokaatme](https://github.com/Lokaatme)) | Dashboard et CI |
