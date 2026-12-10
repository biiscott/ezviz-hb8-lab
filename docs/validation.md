# Tester une HB8

1. Noter le modèle, le firmware et les versions Home Assistant / intégration.
2. Configurer l'intégration EZVIZ, puis tester EZVIZ Cloud en mode compte habituel, sans offre développeur payante. Garder le chiffrement vidéo.
3. Vérifier le direct sur une caméra, puis sur les deux et sur téléphone.
4. Comparer EZVIZ et Home Assistant sur le même téléphone : 10 essais par application et scénario, ordre alterné.
5. Chronométrer du bouton de direct à la première image actualisée. Après 30 s, noter un échec. Séparer Wi-Fi/mobile et repos/réveil ; appliquer la même attente entre essais.
6. Vérifier l'arrêt du flux à la fermeture et la consommation sur plusieurs jours. Le solaire peut masquer la consommation.

CSV : `app,scenario,success,seconds`. Applications : `ezviz`, `home_assistant`. Succès : `true`/`false` ; durée vide en cas d'échec. Ne pas supprimer les échecs.

Les médianes/p95 concernent uniquement les essais réussis ; les comparer avec le taux de réussite. Décider ensuite des améliorations utiles et des contributions au projet existant.

**À faire :** installer Home Assistant, valider le flux HB8, mesurer. Aucun résultat matériel confirmé. Ne publier ni identifiant, adresse réseau, jeton, numéro de série, code caméra ni vidéo privée.
