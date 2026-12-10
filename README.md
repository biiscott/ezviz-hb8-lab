# EZVIZ HB8 Lab

Accéder plus simplement aux caméras **EZVIZ HB8 (`CS-HB8-R100-2C4WDL`)** sur téléphone, sans abonnement vidéo imposé.

**État : expérimental.** Le dépôt contient un protocole et un outil de mesure ; le direct HB8 reste à valider.

## Première étape

Tester Home Assistant avec [EZVIZ Cloud](https://github.com/bvis/ezviz-cloud-hass), en mode compte EZVIZ habituel, puis comparer le délai de première image à l'application EZVIZ. Cette piste dépend toujours du cloud EZVIZ ; elle ne garantit ni compatibilité HB8 ni gain de vitesse.

## Mesurer

Suivre le [protocole](docs/validation.md), puis remplir une copie de `examples/measurements.csv`.

```shell
python tools/summarize.py mesures.csv
python -m unittest discover -s tests -v
```

Python 3.11+, sans dépendance. Résultats : taux de réussite, médiane et p95 par application/scénario.

[Contribuer](CONTRIBUTING.md) · [Documentation EZVIZ / Home Assistant](https://www.home-assistant.io/integrations/ezviz/) · [Licence MIT](LICENSE)

Projet indépendant, non affilié à EZVIZ. Ne pas publier de secrets ni d'images privées.
