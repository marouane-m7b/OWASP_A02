# Captures restantes

Captures 01, 02 et 03 déjà reçues et enregistrées.
Depuis `~/Desktop/Security/OWASP_A02`, exécuter une commande par capture.
Agrandir le terminal et ajuster la police pour garder les résultats lisibles.
Chaque commande exécute de vraies requêtes sur l’application locale ; les extraits
beans, mappings et stack trace sont explicitement signalés comme tels.

| N° | Commande | Fichier à fournir | Contenu |
|---|---|---|---|
| 04 | `./scripts/screens.sh 04` | `04-projet.png` | Arborescence et contrôleur |
| 05 | `./scripts/screens.sh 05` | `05-erreur-detaillee.png` | HTTP 500, exception, message, stack trace |
| 06 | `./scripts/screens.sh 06` | `06-actuator-expose.png` | Actuator, santé détaillée, composants et routes |
| 07 | `./scripts/screens.sh 07` | `07-headers-cors-avant.png` | En-têtes avant Security et origine externe acceptée avec * |
| 08 | `./scripts/screens.sh 08` | `08-security-defaut.png` | /api/hello protégé par Spring Security par défaut |
| 09 | `./scripts/screens.sh 09` | `09-erreur-corrigee.png` | HTTP 500 générique sans détails techniques |
| 10 | `./scripts/screens.sh 10` | `10-actuator-acces-corriges.png` | Santé seule accessible, diagnostics et URL inconnue refusés |
| 11 | `./scripts/screens.sh 11` | `11-headers-apres.png` | HTTP 200 hello avec en-têtes Spring Security |
| 12 | `./scripts/screens.sh 12` | `12-cors-restreint.png` | Origine localhost:5173 acceptée, example.org refusée |

Si la capture 06 ou 10 ne tient pas dans un écran, envoyer deux images avec les suffixes a et b.
Pour 04, une capture de l’IDE montrant l’arborescence et DemoController convient aussi.
Après la dernière capture, l’application reste dans le profil secure.
Envoyer les images au chat avec leur numéro. Elles seront insérées dans le rapport,
puis le PDF sera régénéré. Les captures manquantes ne sont jamais inventées.
