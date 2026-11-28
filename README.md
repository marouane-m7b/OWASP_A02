# Atelier OWASP A02:2025 — Security Misconfiguration

## Organisation
- `security-a02/` : application Spring Boot (à créer).
- `evidence/` : réponses HTTP et observations réellement obtenues.
- `rapport/figures/` : captures réelles retenues pour le rapport.
- `rapport/` : source LaTeX et rapport PDF (à créer progressivement).
- `template/rapport_owasp_a01_reference.tex` : référence de mise en forme du rapport A01.

## Progression
- [x] Structure du travail préparée
- [x] Java 21, Maven et projet Spring Boot
- [x] Endpoints hello et error-demo (HTTP 200 et 500 vérifiés ; captures enregistrées)
- [x] Messages d’erreur avant/après correction
- [x] Actuator avant/après correction
- [x] Analyse initiale des en-têtes HTTP
- [x] CORS permissif puis restreint
- [x] Installation de Spring Security et observation du comportement par défaut
- [x] Configuration des accès et comparaison des en-têtes
- [x] Vérification finale et mini-audit
- [x] Rapport PDF final (20 pages, 21 captures réelles)

## Méthode
Les expériences restantes ont été réalisées à la demande de l’étudiant ; les captures ont été reçues et le rapport final a été généré.
Annoncer les captures nécessaires avant chaque manipulation concernée.
Conserver les captures fournies par l’étudiant et les résultats réels.
Ne jamais présenter un résultat attendu comme un résultat observé.
L’application doit écouter uniquement sur 127.0.0.1.

## Exécution et captures
```sh
./scripts/lab.sh secure
./scripts/screens.sh 04
# Puis captures 05 à 12, une commande par image.
./scripts/lab.sh stop
```
Voir `rapport/CAPTURES.md` pour la liste détaillée.
Le profil secure est aussi activé par défaut avec `cd security-a02 && ./mvnw spring-boot:run`.
Les profils vulnérables sont réservés au laboratoire local.

## Vérification
40 réponses HTTP réelles enregistrées dans `evidence/tests/` :
- vulnerable : erreurs détaillées, Actuator exposé, CORS ouvert, avant installation de Security ;
- corrected : erreurs masquées, santé seule, CORS restreint, avant installation de Security ;
- security-default : comportement par défaut après installation de Security ;
- secure : configuration finale.
`python3 scripts/verify.py` contrôle les résultats archivés.
`python3 scripts/collect-evidence.py NOM_ETAPE` collecte les réponses de l’instance courante.

## Choix de configuration
Le contrôleur Security autorise les dispatchs ERROR internes pour conserver HTTP 500
sur l’erreur de démonstration sans divulguer de détails. Les autres URL sont refusées.
Le compte de connexion généré par défaut est désactivé dans le profil secure.
CSP et HSTS ne sont pas configurés ; le laboratoire sert une API REST locale en HTTP.

## Rapport
`rapport/rapport_owasp_a02.pdf` : rapport de 20 pages avec les 21 captures réelles.
`rapport/rapport_owasp_a02.tex` : source LaTeX reprenant la mise en forme du rapport A01.
Recompiler avec `./rapport/compile.sh` (Tectonic requis).
