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
- [ ] Messages d’erreur avant/après correction
- [ ] Actuator avant/après correction
- [ ] Analyse initiale des en-têtes HTTP
- [ ] CORS permissif puis restreint
- [ ] Installation de Spring Security et observation du comportement par défaut
- [ ] Configuration des accès et comparaison des en-têtes
- [ ] Vérification finale et mini-audit
- [ ] Rapport PDF final

## Méthode
Avancer une étape à la fois et attendre la demande de continuation.
Annoncer les captures nécessaires avant chaque manipulation concernée.
Conserver les captures fournies par l’étudiant et les résultats réels.
Ne jamais présenter un résultat attendu comme un résultat observé.
L’application doit écouter uniquement sur 127.0.0.1.
