## [Unreleased] — Moteur 0.2.3 : heure 5 min expirée (fix/expired-m5-hour, 08/12/2026)
- Correctif : une paire laissée sans ordre pendant plus de ~60 h gardait des curseurs `last_candle` / `last_m5` périmés ; au premier nouvel ordre, le moteur tentait de rejouer la période vide, butait sur une heure 5 min expirée et partiellement traitée (« repli 1h interdit ») et ne traitait plus aucune bougie de la paire (ETH depuis le 08/12 03h12).
- Sans ordre actif, rien ne peut s'exécuter : le moteur saute la période (événement `execution_gap_skipped`, `no_active_order`) et reprend à l'heure d'activation du premier ordre.
- Heure expirée et partiellement traitée avec un ordre actif : reste de l'heure sauté, **sans repli 1 h et sans fill inventé** (ADR-35), événement `execution_gap` (`needs_review`) et avertissement ; la paire n'est plus bloquée.
- Aucune règle de trading modifiée. `state/` et `decisions/` non touchés. VERSION du dash inchangée (0.4.0). Tests : `tests/test_engine_v023_expired_hour.py`.

## [Moteur 0.2.2] — compartiments medium / short (24/11/2026)
- Positions : l'agrégat par paire (qty, avg_cost, fees_paid, base) est conservé ; ajout de `by_compartment` pour le PRU et les frais de chaque poche. Migration : agrégat fait foi. Écart positif en medium (PRU recalculé). Écart négatif retiré de medium puis short. `compartment_resync` émis comme événement de cycle et relayé au webhook.
- Ordres et trades : champ `compartment` (medium par défaut). Groupe de sorties unique par paire et par compartiment. Un achat short ne fusionne jamais dans le groupe medium. Une vente medium ne touche pas la quantité short. `update_exits` mémorise et conserve le compartiment.
- Point mort après TP1 et réarmement utilisent le PRU du compartiment et uniquement les achats en attente du même compartiment.
- TP bloqués dans la même bougie 5 min que l'achat d'origine ; le stop reste actif. Achats traités avant les sorties dans une bougie.
- Warning non bloquant `cross_compartment_conflict` quand un stop short est au-dessus d'un achat medium en attente. Webhook porte `compartment` et relaie le warning dédoublonné entre cycles. Événement quand un conflit disparaît.

## [0.4.0] — dashboard (24/11/2026)
- #79 : niveaux PAPER, stops et TP hérités, prévisualisation des achats, point mort suspendu.
- #80 limitée à stopRisk, risque global et perte sur 7 jours ; vigilance 6 %, alerte 8 %, avertissements sur les stops et le point mort.
- Compartiments et allocation 40/25/35 reportés à 0.2.2 ; aucun changement moteur propre au dashboard.

## [Moteur 0.2.1] — moteur (24/11/2026)
- #76 : actions GitHub compatibles Node 24, recette sur branches integration/**.
- #75 : point mort net différé si achat sous PRU, réarmement lorsque les conditions sont réunies.
- #77 : fusion des achats dans le groupe de sorties existant, audit des protections et replis.
- #78 : alertes BTC/ETH 5 %, autres 7 %, délai 6 h par paire, nouvelle session réinitialisant le délai, double seuil prioritaire ; webhook versionné avec alertes et avertissements après push réussi.
- Compartiments reportés au moteur 0.2.2 ; dashboard 0.4.0 séparé.

### Revue Grok Bot — correctifs PR #73 (18/11/2026)
- Une panne OHLC 5 min conserve les curseurs et interdit le repli horaire.
- Repli 1 h seulement sur donnees 5 min hors retention (~60 h), jamais pour
  une heure deja partiellement traitee en 5 min.
- Bandeau Dash/Moteur permanent en navigation/mobile; palier frais PAPER
  actualise depuis les trades du portefeuille meme sans execution recente.
- Ajout de tests API, curseurs, intervalle incomplet, versions et mobile.

## [0.3.7] — préparation préprod (18/11/2026)
- Moteur PAPER 0.2.0 versionné séparément; affichage du moteur dans le dashboard.
- Exécution en bougies 5 min clôturées; activation à la 5 min suivante; repli horaire journalisé.
- Limites avec dépassement de 0,05 %, stops à glissement dynamique selon volatilité et volume.
- Paliers de frais Kraken Pro selon volume glissant 30 jours du portefeuille.
- Compatibilité de l'historique sans recalcul, migration de l'en-tête equity.csv par moteur seulement.
- Tests de non-régression historiques et nouveaux cas, documentation ADR-35.

## [Unreleased] — v0.3.6.2 (contrôle de publication)
- Le workflow de publication contrôlée accepte `X.Y.Z` et `X.Y.Z.W` (notamment `0.3.6.2`) ; ses validations SHA, VERSION et tests restent en place.
- Le build Git Netlify de la production est systématiquement ignoré ; les préproductions/previews restent automatisées et le déploiement CLI contrôlé demeure la voie de publication.
- Tests du filtre Netlify ; ADR-34 et procédures de livraison mises à jour. Aucun changement du moteur PAPER, des décisions, de l'état ou de l'UX existante.
- Feature uniquement : aucune promotion préprod/prod sans GO de Cyril.

## [Unreleased] — correctif v0.3.6.1 (fix/v0.3.6.1-chart-pair-scale)
- Graphique Terminal : en passant d'une paire à l'autre (ex. BTC → XRP), l'échelle de prix restait sur la plage de la paire précédente (63 000–71 000) et les bougies XRP sortaient du cadre. Au changement de paire ou de TF, les lignes d'ordres, stops, objectifs et PRU de l'ancienne paire sont retirées avant de charger les bougies, et l'échelle repart en automatique. Les niveaux tracés sont filtrés sur la paire affichée, l'échelle est recalculée quand ils changent, et « Recentrer » remet aussi l'échelle de prix en automatique. Test `tests/site/chart-pair-scale.test.js`. Aucun changement de moteur, d'état ni de décisions.

## [Unreleased] — UX v0.3.6 (feature, non fusionnée)
- Correctif du sélecteur 5m/15m/30m/1h/4h/1j : suppression du fond animé calculé sur six colonnes égales, sélection fixée au bouton actif avec focus clavier et débordement mobile maîtrisé. Aucun changement des intervalles ou des bougies.

- Barre supérieure Marchés densifiée : paire/cours live, unités de temps et actions sur une même zone, paires en ruban horizontal, outils bougies regroupés, OHLC et MA20/MA50/RSI sur deux lignes lisibles. Maintien des identifiants de streaming et des interactions ; responsive et tests d'intégration ajoutés.

- Analyse du marché compactée : six indicateurs resserrés, réglette visuelle maintenue, tableau de niveaux PAPER à quatre colonnes avec accès à chaque ordre, suppression de la liste de niveaux redondante, trois événements de paire par défaut. Données et conditions de protection conservées, hauteurs limitées pendant les mises à jour.

- Marché : indicateurs déplacés sous le chandelier, réglette des niveaux PAPER avec distances au cours et protections conditionnelles, quatre événements récents par paire strictement issus du journal. Espace autrefois vide valorisé, colonne de droite allégée, aucune interprétation stratégique ni mutation du moteur.

- Stabilisation du panneau Focus : cartes d'ordres de hauteur uniforme, descriptions sur deux lignes (texte intégral accessible), spread absolu et % sur lignes réservées, carnet à dix lignes de hauteur fixe, état de chargement sur deux lignes maximum. Réduction des sauts de mise en page pendant les rafraîchissements, sans modifier les prix ni l'exécution PAPER.

- Navigation ramenée à **deux vues** : Terminal unifié (synthèse, marchés, positions, ordres, performance, scanner) et Activité & Bot. Barre rapide interne, raccourcis mobiles, liens historiques préservés. ADR-33 remplace la disposition initiale à cinq vues de l'ADR-31.
- Grok : support des heartbeats `type=heartbeat` /`actions=[]` /`note` /`timestamp` avec décalage. Le moteur les ignore avant toute modification des décisions ou de l'état PAPER ; aucune logique d'exécution financière modifiée. ADR-32.
- Le prochain passage Grok est estimé à **+5 h depuis le dernier fichier valide**, heartbeat compris, avec relecture conditionnelle toutes les cinq minutes même sans décision et sans faux retard affiché.
- Historique des heartbeats regroupé discrètement dans Activité, tests Python/Node de l'absence d'ordre et du calcul horaire, documentation mise à jour.
- Toujours sur `feature/v0.3.6` / PR #66, sans fusion en préprod ni prod ; fichiers `state/`, `decisions/` et `main` inchangés.

## [Unreleased] — UX v0.3.5 (feature)
- Carnet spot Kraken public : instantanés bid/ask (10 niveaux), spread absolu et relatif, timestamp et repli honnête si données absentes ; aucun ordre passé.
- Focus enrichi : tendances 4 h et 1 j, RSI 14, ATR, variation 24 h et force vs BTC issus du scanner existant, niveaux PAPER cliquables avec étiquettes conditionnelles pour achats en attente.
- Performance : bornes réelles de la période, P&L brut observé et écart de rendement vs BTC lorsque les deux références sont disponibles.
- Audit : chronologie repliable des décisions, ordres et exécutions réellement présentes, liens vers détails quand disponibles, sans inférence d'identifiants.
- Finitions desktop/mobile, contraste, états indisponibles, mouvement réduit, tests Node et ADR-30. Aucun changement moteur/stratégie/state/decisions. Aucune fusion ni déploiement production.

- Feature UX v0.3.4 enrichie : mode Focus marché plein écran avec panneau contextuel alimenté par l'état réel, lecture OHLC au survol préservée lors du streaming, sélection directe des paires depuis positions et ordres, micrographe d'equity 24 h / 7 j sans interpolation des trous, navigation inférieure mobile et focus clavier. Tests Node ciblés ; aucune modification PAPER/moteur/state/decisions.
- Refonte visuelle de la feature v0.3.4 : nouvelle hiérarchie éditoriale, cockpit capital/risque, présentation du marché, graphique et outils, tableaux densifiés, sidebar cohérente et ergonomie mobile ; CSS additif et repères de sections HTML sans changer les IDs ni les calculs.
- Contrôles à réponse immédiate, mouvement sobre et réductible selon les préférences ; aucun prix, chandelier, ordre ou alerte animé artificiellement. Preview feature uniquement.
## [Unreleased] — UX v0.3.4
- Design System léger : couche CSS additive, métriques tabulaires, navigation et contrôles plus cohérents, focus clavier, cibles mobiles et prise en charge renforcée du mouvement réduit. Voir ADR-29. Aucun moteur ni donnée modifiés.

## [Unreleased] — test manuel webhook Cursor (PR #62)
- Workflow GitHub Actions manuel isolé : POST `{"type":"test_connection"}` avec authentification Bearer, journalisation du seul code HTTP, aucun moteur ni changement de données. En attente de validation CI et d'intégration préprod ; aucun test envoyé ni déploiement main.

## [Unreleased] — PR #60 intégrée en préproduction
- Revue Grok Bot appliquée : notification après commit/push réussi sur `main`, statuts sans secret et tests dédiés.
- PR #60 fusionnée dans `preprod` (commit `da19b2631a4a5db92dd56bb2011d44fff90eed2f`) ; CI verte, 55 tests Python.
- Build Netlify préprod annulé automatiquement pour absence de changement de contenu statique ; aucun déploiement de production.

## [Unreleased] — webhook Grok Bot après commit/push
- La notification Grok Bot est déplacée après l'étape « Commit de l'etat » : le webhook ne réveille Grok Bot qu'une fois le push de l'état réussi (ou si aucun changement d'état n'était à pousser).
- Le script affiche un statut sans secret : « webhook envoyé », « aucune exécution » ou « échec d'envoi ». Une erreur de notification ne bloque pas le cycle.
- Tests dédiés couvrant les trois statuts, l'envoi groupé et l'absence de requête quand aucun fill n'est présent. Aucun changement moteur, trading, `state/` ou `decisions/`.

## [Unreleased] — webhook Grok Bot après cycle
- Le workflow `engine.yml` mémorise l'offset du journal avant le cycle puis lance `scripts/notify_grokbot.py` après le moteur.
- Si de nouveaux événements `fill` ont été ajoutés, un seul POST JSON regroupe les trades du cycle (`id`, `order`, `pair`, `side`, `price`, `reason`) et l'heure du cycle.
- Authentification par les secrets GitHub `GROKBOT_WEBHOOK_URL` et `GROKBOT_WEBHOOK_KEY` ; aucune valeur sensible n'est journalisée. Aucun envoi sans exécution ; toute erreur réseau est absorbée.
- Test dédié : `tests/test_grokbot_webhook.py`. Aucun changement de logique de trading, de `state/` ou de `decisions/`.

## [0.3.3] — préproduction uniquement
- Refonte cockpit consolidée : grille responsive pilotée par la largeur réelle de la zone, typographie financière agrandie, benchmark/allocation/risque réorganisés ; textes de diagnostic masqués proprement avec une classe accessible `sr-only`.
- Feedback live local rétabli sur les seules valeurs effectivement modifiées (cours, positions, allocation, risque), durée 720 ms, sans flash de carte ni animation des prix.
- Cockpit v3 : sous-titres explicatifs masqués sans perte des informations accessibles, benchmark/frais séparés pour éviter les chevauchements, risque condensé, activité compacte ; flash des seules valeurs modifiées porté à 600 ms.
- Vue générale : seconde composition du cockpit, suppression des doublons allocation/risque, panneaux à hauteur naturelle, correction des débordements et densité homogène ; compteur de trades limité aux sorties réellement clôturées.
- Vue générale : cockpit financier haute densité, P&L réalisé/latent, performances 24 h/7 j, drawdown, frais relatifs, allocation en USDC et %, risques actifs/conditionnels en USDC et % ; aucun changement des règles PAPER.
- Flux Kraken WebSocket v2 : ticker de la paire sélectionnée et bougie OHLC en formation, mises à jour sans réinitialiser le graphique ; repli REST conservé. Moteur PAPER inchangé.
- Marchés : le cours de la paire sélectionnée est actualisé lors de chaque mise à jour d'état/prix.
- Marchés : les TP et stops d'un achat limite non exécuté sont masqués par défaut ; aperçu gris conditionnel au survol/toucher de la ligne d'achat.
- Les sorties actives des positions et des ordres de vente restent inchangées ; tests fonctionnels dédiés.
- Aucun changement de moteur, de stratégie ou de données PAPER.

## [0.3.2] — candidat de publication (non publié en production)
- ADR-28 : circuit de publication à GO unique, sans deuxième approbation GitHub ; contrôle de branche et SHA à vérifier avant activation.
- `VERSION` passe à `0.3.2` ; le build Netlify est désormais déclenché aussi lors d'un changement de version.
- Revue Grok Bot favorable à la préproduction pour PR #54 ; recette préprod validée par Cyril le 15/11/2026.
- Préparation v0.3.2 (préproduction uniquement)
- Synchronisation sélective des procédures et fichiers de publication de `main` vers `preprod`, sans `state/` ni `decisions/`.
- Chandelier : le stop réellement remonté au niveau d'entrée après TP1 est explicitement libellé ; aucune anticipation ni changement du niveau exécuté.
- Bandeau de sorties différées : conservation du nouveau stop, des objectifs TP et du stop historique actif, avec tests de non-régression.
- RUNBOOK : procédure de publication humaine et résolution du verrou Netlify « Auto Publishing Locked » ; HANDOFF et ADR réconciliés.
- Aucun changement moteur, stratégie, frais ou décision PAPER. PR vers `preprod`, revue Grok Bot avant fusion ; aucun déploiement production autorisé.

## [0.3.1] - 2026-11-14 (publié en production)
- Publication groupée des fonctionnalités développées en v0.3.0 et des finitions v0.3.1.
- Moteur PAPER : objectifs de vente fractionnés TP1/TP2, stop sur le reliquat, break-even après TP1, action `update_exits` et validation des stops obligatoires.
- Interface : cours live de la paire sélectionnée, visibilité des sorties différées, nouveau stop, fractions des TP et journal des ordres enrichi.
- Tests de compatibilité des ordres historiques, du stop et des TP ; 51 tests Python, 84 tests site et 6 tests functions sur le candidat isolé.
- ADR-26 et ADR-27 ; recette utilisateur de préproduction validée. **Publié après validation de Cyril.** Publication contrôlée par GitHub (ADR-27).

## [Unreleased]
- Correctif du flash global : pseudo-élément ancré sur chaque valeur (`position: relative; isolation: isolate`) et feedback appliqué seulement aux chiffres réellement modifiés, sans réinitialiser les classes d'animation des panneaux.
- Rafraîchissement live isolé : les ticks Kraken mettent à jour uniquement les valeurs financières, les cellules de prix et les zones dépendantes ; les tableaux complets, commandes de navigation, décisions et journal ne sont plus reconstruits à chaque tick. Feedback visuel adouci à 360 ms, sans interpolation des cours. — Retour au dashboard de production en préproduction
- Restaurer `site/index.html`, `site/style.css`, `site/markets.js`, `site/navigation.js`, `site/chart-preferences.js` et `site/data-validators.js` depuis `main` ; retirer `site/workspace-tabs.js` absent de la production.
- Préparation sur `fix/restore-prod-ui-preprod` uniquement ; pas de modification de `state/`, `decisions/`, du moteur ou de `main`.
- Validation des tests et recette visuelle requises avant fusion dans `preprod` ; ADR-25.

## [Unreleased] — v0.3.1 Nocturne Signal (préproduction)
- Identité graphique graphite et jade, monogramme K/, surfaces plates, graphiques harmonisés, navigation desktop sans doublon.
- Version de préproduction `VERSION=0.3.1`, source du bandeau de build Netlify (`version.json`). Voir ADR-21.
- Aucun changement de calcul, d'ordres, de stratégie ou de données PAPER.

## [Unreleased] — v0.3.0 UX (proposition)
- Navigation du dashboard en quatre rubriques, synthèse mobile plus compacte et conservation des données en direct. Voir ADR-20 et PR #37.

## v0.2.2 — lot d'intégration UX (PR #28–#35)
- Référentiels modern-web-guidance et kraken-motion-ux, checklist UX.
- Navigation mobile : fermeture et restitution du focus, tests unitaires.
- Chandelier : aide textuelle, préférences normalisées, tests de régression et commandes plus lisibles.
- Ordres et scanner : meilleure hiérarchie des états visuels ; cibles tactiles et focus renforcés.
- Les changements concernent uniquement la présentation du dashboard ; aucun moteur, état ou décision modifié.
- Validation : `node --test tests/site/*.test.js`, `python -m unittest -v`, contrôle CI et recette sur Safari iPhone / desktop, sans mouvement imposé.
- Intégration de remplacement des PR #28–#35 : ne pas les fusionner à nouveau. Aucun déploiement de production autorisé.

# Changelog

- Correction complémentaire mobile : neutralisation des anciennes largeurs minimales tablette (620 px Positions, 760 px Marqueurs) sous 680 px, avec sélecteurs plus spécifiques.

- Correctif UX mobile : les fiches des tableaux sont contraintes à la largeur du panneau, évitant le débordement constaté sur iPhone dans Positions.

## UX mobile — refonte groupée v0.2.1 (préproduction)
- Les quatre tableaux denses (ordres, positions, trades et marqueurs) deviennent des fiches compactes sous 680 px, sans dégrader les tableaux desktop.
- Les ordres affichent en priorité crypto, sens, montant et distance ; prix, stop, objectif et risque restent accessibles par « Détails ».
- Filtres, indicateurs, graphiques, journal et espaces tactiles adaptés aux petits écrans. Aucune modification du moteur PAPER.

## Intégration dashboard v0.2.1 — cohérence de sélection
- Correction du chandelier lorsque la paire sélectionnée disparaît après une actualisation du portefeuille : retour au BTC et chargement effectif de ses bougies.
- Tests d'intégration des dépendances JS, de la publication atomique des données, des contrôles du graphique et du scanner.

## Scanner — suivi des données et récupération automatique (préproduction v0.2.1)
- Progression fondée sur les cryptos réellement analysées, plutôt que le nombre de lignes déjà affichées.
- Message distinct pour les cryptos dont les données sont indisponibles ; fin de l'indicateur de chargement à la fin de la vague.
- Nouvelle position ou nouvel ordre sur une paire non suivie : mise à jour immédiate du scanner, sans attendre trois minutes.

## Préproduction v0.2.1 — scanner de marchés optimisé
- Suppression des rafales de lectures concurrentes lors des actualisations : un seul scanner actif, une demande de reprise regroupée.
- BTC calculé en premier, puis au plus deux actifs simultanément ; rendu des marqueurs groupé par quatre résultats pour limiter les reflows.
- Tests de non-régression du scanner ; aucun changement de stratégie ou de moteur.

## Préproduction v0.2.1 — session de graphique et rafraîchissement explicite
- Mémorisation dans l'onglet des choix de crypto, timeframe et 60/120/240 bougies, avec valeurs validées et repli si la paire n'est plus disponible.
- Bouton Actualiser pour relire les chandeliers Kraken et heure de dernière lecture réussie.
- Tests des préférences, des échecs de stockage et de la barre d'outils ; ADR-20.

## Préproduction v0.2.1 — fiabilité du chandelier
- Les réponses OHLC tardives ne peuvent plus écraser la paire ou l'unité de temps actuellement sélectionnée.
- Validation stricte des bougies Kraken avant leur mise en cache : horodatage, prix, volumes et chronologie.
- Conservation du dernier graphique valide en cas d'erreur réseau ou de données.
- Tests de non-régression et ADR-19.

## Préproduction v0.2.1 — garde-fous des données publiques
- Validation stricte des historiques equity.csv et journal.jsonl : pas de suppression silencieuse d'événements corrompus.
- Prix Kraken non positifs ou non numériques rejetés, statut partiel explicite et repli sur les prix du cycle moteur.
- Tests exécutables et ADR-18.

## Stabilisation des historiques longs (préproduction, v0.2.1)
- Rendu SVG plafonné selon la largeur, extrema et données manquantes préservés ; aucun cycle modifié.
- Tests de charge sur 100 000 points et ADR-17.


> Stabilisation du rafraîchissement UX v0.2.1 : une seule lecture d'état à la fois, validation et publication groupée portefeuille/equity/journal, nouvelle tentative après snapshot invalide, réponses de prix hors ordre ignorées, journal/trades/courbe reconstruits uniquement lors d'un nouveau snapshot (pas toutes les 15 s). Aucun changement du moteur PAPER.

> Explorateur d'historique UX v0.2.1 : courbe 24 h, 7 j, 30 j, 90 j, 6 mois (180 j), 1 an (365 j), tout; journal 40/100/250/tous les événements disponibles, avec indication explicite de la profondeur chargée et des filtres sur les entrées visibles. Aucun événement ni point de courbe inventé, lecture seule.

> Itération de stabilisation UX v0.2.1 : déconnexion temporaire et reconnexion garantie du MutationObserver pendant le tri DOM (sans masquer les nouvelles données), étiquette du chandelier fondée sur le nombre réel de bougies chargées, tests de non-régression et maintien de la navigation/du survol. Aucun changement de simulation.

> Durcissement UX v0.2.1 : correction du tri P&L négatif (signe moins typographique), protection contre la rétroaction MutationObserver lors des tris, accès direct Performance/Historique depuis la navigation, nom accessible du graphique portefeuille, tests d'intégration HTML/navigation/labels/scripts et non-régression du tri.

> Lot UX v0.2.1 performance et journal : périodes de courbe 24 h / 7 j / 30 j / tout (cycles réels uniquement), compteur de cycles, journal filtrable par texte et type d'événement, remise à zéro, tests Node et ergonomie mobile. Aucune modification moteur, stratégie ou données PAPER.

> Lot UX portefeuille v0.2.1 : tri des positions (valeur, P&L signé, nom), recherche crypto, recherche et filtre achat/vente dans l'historique des trades, compteurs et réinitialisation, affichage mobile. Opérations uniquement visuelles, aucun changement moteur, stratégie, état ou décisions.

> Lot graphique UX v0.2.1 : choix de fenêtre 60/120/240 bougies, recentrage manuel, lecture mobile améliorée, conservation du survol et de la vue pendant les rafraîchissements. Aucun changement de données, moteur ou stratégie.

> Correctif UX 0.2.1 : remise à zéro des filtres en un clic, message explicite sans résultat, tests Node automatisés sur les filtres d'ordres et de marché. Aucun changement moteur.

> Complément en validation : filtres de recherche et de tendance sur les marqueurs, filtres d'ordres par sens et crypto, améliorations mobiles du graphique et des tableaux. Filtres uniquement visuels, sans modification des données.
>
> Compléments UX 0.2.1 : navigation latérale rétractable publiée en préproduction (`0e744d8`) ; refonte de lisibilité des tableaux Positions et Ordres en préparation sur branche `feature/v0.2.1-readable-orders`. Aucun changement moteur ni de données.

Toutes les évolutions notables de Kraken Paper sont notées ici.
Format : [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/), versions : [SemVer](https://semver.org/lang/fr/).
La version courante est dans le fichier `VERSION` ; chaque version publiée en prod a un tag git `vX.Y.Z`.

## [Unreleased]

### Correctifs prévus pour v0.2.2
- Rejeter dans le dashboard les cycles equity.csv à valeur négative ou vide (espaces seuls), ainsi que les benchmarks BTC négatifs ; conserver le dernier snapshot valide en cas d'erreur. Tests de non-régression ajoutés. Aucune modification du moteur ou des données PAPER.


### UX/UI — v0.2.1 (en préparation)
- Navigation compacte par ancres vers les zones du dashboard, accessible au clavier et sur mobile.
- Positions et ordres ouverts remontés immédiatement après le graphique principal.
- Graphique en bougies sur 1 h par défaut, largeur étendue sur grand écran et défilement réduit.
- Survol de bougie conservé lors des rafraîchissements de cours ; remis à zéro lors d'un changement de marché ou de période.
- Aucun changement de moteur, de stratégie, d'ordres ou de données PAPER.


### Déploiement (en préparation)
- Workflow GitHub Actions automatique après push/fusion sur `preprod` uniquement, réservé à l'alias Netlify `preprod`, avec secret GitHub d'environnement, vérification du commit publié et documentation ADR-16. Aucun déploiement de production. Le déclencheur manuel initial a été remplacé car GitHub exige sa présence sur la branche par défaut.


### Qualité (en préparation)
- Ajout du workflow `quality-gates` : tests Python et Node, vérification de syntaxe, garde-fous de livraison et exigence de mise à jour du CHANGELOG et du HANDOFF pour chaque PR.
- Procédure de reprise et d'activation des contrôles obligatoires documentée (ADR-15) : checks requis uniquement sur `preprod` ; `main` reste accessible aux écritures autorisées du moteur et de Grok Bot, sans PR ni checks obligatoires. Aucun changement du moteur ou des données de simulation.

## [0.2.0] - 2026-11-14

### Ajouté
- Fil « Décisions de Grok Bot » : une carte dépliable par décision (date de Paris, id, justification, actions résumées en français avec leur résultat : ordre créé ou refus et sa raison, notes), la plus récente en haut. Source : `decisions/` sur `main` via l'API GitHub (liste avec ETag, fichiers lus une seule fois par sha et gardés en cache local) ; repli sur le journal si l'API est limitée.
- Carte « Exposition » : part investie aux prix en direct, cash réservé par les achats en attente, cash libre, perte totale si tous les stops sont touchés (positions et achats en attente, frais compris, même calcul que le tableau des ordres), alerte si une position ou un achat n'a pas de stop.
- Carte « Prochains passages » : prochain cycle du moteur à la minute 9 (fonction Netlify, uniquement en production ; le cron GitHub à la minute 7 prend le relais si besoin), retard signalé si le dernier cycle a plus de 75 min, et prochaine session de gestion estimée (dernière décision + 5 h).
- « Performance par jour » : variation du portefeuille et de BTC conservé par jour de Paris (base : dernier cycle de la veille), avec texte et flèches en plus de la couleur ; fonctionne avec un seul jour de données.
- Alerte de proximité dans les ordres ouverts : badge « à 0,6 % du déclenchement (achat limite / stop / objectif) » sous 1 %, surlignage bref unique quand un ordre entre dans la zone, jamais de clignotement.
- Section « Leçons » : rendu de `docs/LESSONS.md` (markdown minimal, HTML échappé, liens http(s) seulement) ; première leçon sur le repli de 2-3 % en marché survendu.
- Cash comme sur Kraken : « cash total », « réservé dans les ordres » (achats en attente, frais maker compris) et « cash disponible » = total − réservé, dans l'en-tête des positions et la carte Exposition. La valeur totale du portefeuille ne change pas (le cash réservé y compte toujours). Le moteur réserve déjà ce cash à la pose d'un ordre (`available_cash`) : affichage seulement, moteur inchangé.
- `site/lib.js` (fonctions pures) et ses tests `tests/site/lib.test.js` ; `site/extras.js` pour les nouvelles sections.
- Fonction planifiée Netlify `engine-trigger` (minute 9 UTC) qui lance le workflow `engine.yml` sur `main` via `workflow_dispatch`. Le cron GitHub (minute 7 UTC) reste en secours. La fonction ne tourne que sur le déploiement de production publié ; le jeton `GITHUB_DISPATCH_TOKEN` (GitHub fine-grained, dépôt `kraken-paper` seulement, permission Actions lecture/écriture) est une variable d'environnement du site, scopes `builds` / `functions` / `runtime`, contextes production, branch-deploy, deploy-preview et dev, marquée secret, jamais dans le dépôt (le plan Netlify actuel refuse un scope limité à `functions` seulement). Si un cycle est déjà `in_progress` ou `queued`, elle ne relance pas. Le moteur est idempotent et le workflow a déjà un groupe de concurrence (`kraken-paper-engine`, `cancel-in-progress: false`).
- Tests de réservation du cash et des quantités (`tests/test_reservations.py`).

### Modifié
- Graphique : les textes des niveaux (« O0001 achat limite », « stop prévu », « objectif », « PRU ») sont posés sur la ligne pointillée à gauche du graphique ; l'échelle de droite ne garde que de petites étiquettes de prix. Marge à droite plus grande (12 bougies) : la dernière bougie ne touche plus l'échelle.
- Graphique : unités de temps 5 min, 15 min et 30 min en plus de 1 h, 4 h et 1 j (onglets défilants sur mobile). Cache court (1 min en 5 min, 2 min en 15 min, 3 min en 30 min) et rafraîchissement adapté à l'unité (au plus une requête toutes les 30 s pour le graphique ouvert). Le tableau des marqueurs garde ses unités (4 h et 1 j).
- Bouton « Ordres » sur le graphique pour masquer ou afficher toutes les lignes d'ordres, stops et objectifs (choix gardé dans le navigateur).
- La carte « Dernière décision » est remplacée par le fil des décisions.
- `scripts/deploy.sh` envoie aussi `netlify/functions/` quand le dossier est présent. `netlify.toml` déclare le répertoire des fonctions et le cron de `engine-trigger`.
- Datation des exécutions : quand une bougie 1 h déclenche un ordre, le moteur lit les bougies 5 min de cette heure et date le fill à l'ouverture de la première qui touche le niveau. Prix et frais inchangés. Si stop et objectif tombent dans la même heure, le premier touché en 5 min gagne ; le stop l'emporte seulement s'ils sont dans la même bougie 5 min. Repli (données 5 min absentes ou incomplètes, Kraken n'en garde que ~60 h) : même décision qu'avant sur la bougie 1 h, mais datée à l'ouverture et non plus à la fermeture. L'état déjà enregistré (T0001, T0002) n'est pas réécrit : le dash recolle le marqueur sur la première bougie affichée qui touche le prix dans l'heure précédant le ts.
- Étiquette PRU du graphique : P&L latent en % et en USDC (frais d'entrée inclus), vert ou rouge, mis à jour avec le prix en direct.

## [0.1.0] - 2026-11-14

Première version numérotée. Elle regroupe tout ce qui a été construit depuis le lancement le 13/11/2026.

### Ajouté
- Moteur PAPER (`engine/run.py`, bibliothèque standard uniquement) : rejeu des bougies 1 h clôturées, ordres limites en maker 0,40 %, ordres au marché et stops en taker 0,80 % avec 0,1 % de glissement, stop prioritaire sur l'objectif dans la même bougie, paires USDC ouvertes en France uniquement, référence « BTC conservé ».
- Cycle horaire GitHub Actions (minute 7) et à chaque push dans `decisions/`, notifications ntfy à chaque exécution.
- Tableau de bord statique (Netlify) : KPI, positions, ordres, trades, journal, courbe du portefeuille vs BTC conservé, dernière décision.
- Graphiques en bougies 1 h / 4 h / 1 j (TradingView Lightweight Charts 5.3.0) avec MA20, MA50, volume, RSI 14, niveaux d'ordres et exécutions.
- Tableau des marqueurs sur 14 paires USDC (tendance, RSI, ATR, force vs BTC), chargement progressif.
- Lecture de l'état via l'API GitHub (sha + If-None-Match), repli sur raw.githubusercontent.com.
- En-tête : version, badge d'environnement (PROD / PRÉPROD / FEATURE / LOCAL) et commit déployé (`site/version.json` écrit par `scripts/deploy.sh`).
- Ordres ouverts détaillés : montant engagé, distance au déclenchement, stop, objectif, perte max et gain visé nets de frais, ratio gain / risque, date de création, décision d'origine ; lignes dépliables sur mobile.
- Un seul site Netlify : prod en production, préprod et features en alias (`preprod--`, `feature-<nom>--`), badge d'environnement déduit de l'adresse ; script de déploiement, documentation de reprise (`docs/`), modèle de PR, tests du calcul des ordres (`tests/site/`).

### Sécurité
- L'état ne voyage jamais dans une release : contrôle CI `guard-state` (PR et branches hors `main`), `scripts/release.sh` qui refuse toute fusion touchant `state/` ou `decisions/`.

### Modifié
- Le workflow du moteur ne s'exécute que depuis `main` (garde-fou contre un lancement manuel depuis une autre branche).

- v0.3.0 PR d'intégration : quatre rubriques et synthèse mobile (code PR #37, ADR PR #38).


<!-- CONTENU CONSERVÉ DE MAIN AVANT PUBLICATION — À RÉCONCILIER -->
# Changelog

- Correction complémentaire mobile : neutralisation des anciennes largeurs minimales tablette (620 px Positions, 760 px Marqueurs) sous 680 px, avec sélecteurs plus spécifiques.

- Correctif UX mobile : les fiches des tableaux sont contraintes à la largeur du panneau, évitant le débordement constaté sur iPhone dans Positions.

## UX mobile — refonte groupée v0.2.1 (préproduction)
- Les quatre tableaux denses (ordres, positions, trades et marqueurs) deviennent des fiches compactes sous 680 px, sans dégrader les tableaux desktop.
- Les ordres affichent en priorité crypto, sens, montant et distance ; prix, stop, objectif et risque restent accessibles par « Détails ».
- Filtres, indicateurs, graphiques, journal et espaces tactiles adaptés aux petits écrans. Aucune modification du moteur PAPER.

## Intégration dashboard v0.2.1 — cohérence de sélection
- Correction du chandelier lorsque la paire sélectionnée disparaît après une actualisation du portefeuille : retour au BTC et chargement effectif de ses bougies.
- Tests d'intégration des dépendances JS, de la publication atomique des données, des contrôles du graphique et du scanner.

## Scanner — suivi des données et récupération automatique (préproduction v0.2.1)
- Progression fondée sur les cryptos réellement analysées, plutôt que le nombre de lignes déjà affichées.
- Message distinct pour les cryptos dont les données sont indisponibles ; fin de l'indicateur de chargement à la fin de la vague.
- Nouvelle position ou nouvel ordre sur une paire non suivie : mise à jour immédiate du scanner, sans attendre trois minutes.

## Préproduction v0.2.1 — scanner de marchés optimisé
- Suppression des rafales de lectures concurrentes lors des actualisations : un seul scanner actif, une demande de reprise regroupée.
- BTC calculé en premier, puis au plus deux actifs simultanément ; rendu des marqueurs groupé par quatre résultats pour limiter les reflows.
- Tests de non-régression du scanner ; aucun changement de stratégie ou de moteur.

## Préproduction v0.2.1 — session de graphique et rafraîchissement explicite
- Mémorisation dans l'onglet des choix de crypto, timeframe et 60/120/240 bougies, avec valeurs validées et repli si la paire n'est plus disponible.
- Bouton Actualiser pour relire les chandeliers Kraken et heure de dernière lecture réussie.
- Tests des préférences, des échecs de stockage et de la barre d'outils ; ADR-20.

## Préproduction v0.2.1 — fiabilité du chandelier
- Les réponses OHLC tardives ne peuvent plus écraser la paire ou l'unité de temps actuellement sélectionnée.
- Validation stricte des bougies Kraken avant leur mise en cache : horodatage, prix, volumes et chronologie.
- Conservation du dernier graphique valide en cas d'erreur réseau ou de données.
- Tests de non-régression et ADR-19.

## Préproduction v0.2.1 — garde-fous des données publiques
- Validation stricte des historiques equity.csv et journal.jsonl : pas de suppression silencieuse d'événements corrompus.
- Prix Kraken non positifs ou non numériques rejetés, statut partiel explicite et repli sur les prix du cycle moteur.
- Tests exécutables et ADR-18.

## Stabilisation des historiques longs (préproduction, v0.2.1)
- Rendu SVG plafonné selon la largeur, extrema et données manquantes préservés ; aucun cycle modifié.
- Tests de charge sur 100 000 points et ADR-17.


> Stabilisation du rafraîchissement UX v0.2.1 : une seule lecture d'état à la fois, validation et publication groupée portefeuille/equity/journal, nouvelle tentative après snapshot invalide, réponses de prix hors ordre ignorées, journal/trades/courbe reconstruits uniquement lors d'un nouveau snapshot (pas toutes les 15 s). Aucun changement du moteur PAPER.

> Explorateur d'historique UX v0.2.1 : courbe 24 h, 7 j, 30 j, 90 j, 6 mois (180 j), 1 an (365 j), tout; journal 40/100/250/tous les événements disponibles, avec indication explicite de la profondeur chargée et des filtres sur les entrées visibles. Aucun événement ni point de courbe inventé, lecture seule.

> Itération de stabilisation UX v0.2.1 : déconnexion temporaire et reconnexion garantie du MutationObserver pendant le tri DOM (sans masquer les nouvelles données), étiquette du chandelier fondée sur le nombre réel de bougies chargées, tests de non-régression et maintien de la navigation/du survol. Aucun changement de simulation.

> Durcissement UX v0.2.1 : correction du tri P&L négatif (signe moins typographique), protection contre la rétroaction MutationObserver lors des tris, accès direct Performance/Historique depuis la navigation, nom accessible du graphique portefeuille, tests d'intégration HTML/navigation/labels/scripts et non-régression du tri.

> Lot UX v0.2.1 performance et journal : périodes de courbe 24 h / 7 j / 30 j / tout (cycles réels uniquement), compteur de cycles, journal filtrable par texte et type d'événement, remise à zéro, tests Node et ergonomie mobile. Aucune modification moteur, stratégie ou données PAPER.

> Lot UX portefeuille v0.2.1 : tri des positions (valeur, P&L signé, nom), recherche crypto, recherche et filtre achat/vente dans l'historique des trades, compteurs et réinitialisation, affichage mobile. Opérations uniquement visuelles, aucun changement moteur, stratégie, état ou décisions.

> Lot graphique UX v0.2.1 : choix de fenêtre 60/120/240 bougies, recentrage manuel, lecture mobile améliorée, conservation du survol et de la vue pendant les rafraîchissements. Aucun changement de données, moteur ou stratégie.

> Correctif UX 0.2.1 : remise à zéro des filtres en un clic, message explicite sans résultat, tests Node automatisés sur les filtres d'ordres et de marché. Aucun changement moteur.

> Complément en validation : filtres de recherche et de tendance sur les marqueurs, filtres d'ordres par sens et crypto, améliorations mobiles du graphique et des tableaux. Filtres uniquement visuels, sans modification des données.
>
> Compléments UX 0.2.1 : navigation latérale rétractable publiée en préproduction (`0e744d8`) ; refonte de lisibilité des tableaux Positions et Ordres en préparation sur branche `feature/v0.2.1-readable-orders`. Aucun changement moteur ni de données.

Toutes les évolutions notables de Kraken Paper sont notées ici.
Format : [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/), versions : [SemVer](https://semver.org/lang/fr/).
La version courante est dans le fichier `VERSION` ; chaque version publiée en prod a un tag git `vX.Y.Z`.

## [Unreleased]

### UX/UI — v0.2.1 (en préparation)
- Navigation compacte par ancres vers les zones du dashboard, accessible au clavier et sur mobile.
- Positions et ordres ouverts remontés immédiatement après le graphique principal.
- Graphique en bougies sur 1 h par défaut, largeur étendue sur grand écran et défilement réduit.
- Survol de bougie conservé lors des rafraîchissements de cours ; remis à zéro lors d'un changement de marché ou de période.
- Aucun changement de moteur, de stratégie, d'ordres ou de données PAPER.


### Déploiement (en préparation)
- Workflow GitHub Actions automatique après push/fusion sur `preprod` uniquement, réservé à l'alias Netlify `preprod`, avec secret GitHub d'environnement, vérification du commit publié et documentation ADR-16. Aucun déploiement de production. Le déclencheur manuel initial a été remplacé car GitHub exige sa présence sur la branche par défaut.


### Qualité (en préparation)
- Ajout du workflow `quality-gates` : tests Python et Node, vérification de syntaxe, garde-fous de livraison et exigence de mise à jour du CHANGELOG et du HANDOFF pour chaque PR.
- Procédure de reprise et d'activation des contrôles obligatoires documentée (ADR-15) : checks requis uniquement sur `preprod` ; `main` reste accessible aux écritures autorisées du moteur et de Grok Bot, sans PR ni checks obligatoires. Aucun changement du moteur ou des données de simulation.

## [0.2.0] - 2026-11-14

### Ajouté
- Fil « Décisions de Grok Bot » : une carte dépliable par décision (date de Paris, id, justification, actions résumées en français avec leur résultat : ordre créé ou refus et sa raison, notes), la plus récente en haut. Source : `decisions/` sur `main` via l'API GitHub (liste avec ETag, fichiers lus une seule fois par sha et gardés en cache local) ; repli sur le journal si l'API est limitée.
- Carte « Exposition » : part investie aux prix en direct, cash réservé par les achats en attente, cash libre, perte totale si tous les stops sont touchés (positions et achats en attente, frais compris, même calcul que le tableau des ordres), alerte si une position ou un achat n'a pas de stop.
- Carte « Prochains passages » : prochain cycle du moteur à la minute 9 (fonction Netlify, uniquement en production ; le cron GitHub à la minute 7 prend le relais si besoin), retard signalé si le dernier cycle a plus de 75 min, et prochaine session de gestion estimée (dernière décision + 5 h).
- « Performance par jour » : variation du portefeuille et de BTC conservé par jour de Paris (base : dernier cycle de la veille), avec texte et flèches en plus de la couleur ; fonctionne avec un seul jour de données.
- Alerte de proximité dans les ordres ouverts : badge « à 0,6 % du déclenchement (achat limite / stop / objectif) » sous 1 %, surlignage bref unique quand un ordre entre dans la zone, jamais de clignotement.
- Section « Leçons » : rendu de `docs/LESSONS.md` (markdown minimal, HTML échappé, liens http(s) seulement) ; première leçon sur le repli de 2-3 % en marché survendu.
- Cash comme sur Kraken : « cash total », « réservé dans les ordres » (achats en attente, frais maker compris) et « cash disponible » = total − réservé, dans l'en-tête des positions et la carte Exposition. La valeur totale du portefeuille ne change pas (le cash réservé y compte toujours). Le moteur réserve déjà ce cash à la pose d'un ordre (`available_cash`) : affichage seulement, moteur inchangé.
- `site/lib.js` (fonctions pures) et ses tests `tests/site/lib.test.js` ; `site/extras.js` pour les nouvelles sections.
- Fonction planifiée Netlify `engine-trigger` (minute 9 UTC) qui lance le workflow `engine.yml` sur `main` via `workflow_dispatch`. Le cron GitHub (minute 7 UTC) reste en secours. La fonction ne tourne que sur le déploiement de production publié ; le jeton `GITHUB_DISPATCH_TOKEN` (GitHub fine-grained, dépôt `kraken-paper` seulement, permission Actions lecture/écriture) est une variable d'environnement du site, scopes `builds` / `functions` / `runtime`, contextes production, branch-deploy, deploy-preview et dev, marquée secret, jamais dans le dépôt (le plan Netlify actuel refuse un scope limité à `functions` seulement). Si un cycle est déjà `in_progress` ou `queued`, elle ne relance pas. Le moteur est idempotent et le workflow a déjà un groupe de concurrence (`kraken-paper-engine`, `cancel-in-progress: false`).
- Tests de réservation du cash et des quantités (`tests/test_reservations.py`).

### Modifié
- Graphique : les textes des niveaux (« O0001 achat limite », « stop prévu », « objectif », « PRU ») sont posés sur la ligne pointillée à gauche du graphique ; l'échelle de droite ne garde que de petites étiquettes de prix. Marge à droite plus grande (12 bougies) : la dernière bougie ne touche plus l'échelle.
- Graphique : unités de temps 5 min, 15 min et 30 min en plus de 1 h, 4 h et 1 j (onglets défilants sur mobile). Cache court (1 min en 5 min, 2 min en 15 min, 3 min en 30 min) et rafraîchissement adapté à l'unité (au plus une requête toutes les 30 s pour le graphique ouvert). Le tableau des marqueurs garde ses unités (4 h et 1 j).
- Bouton « Ordres » sur le graphique pour masquer ou afficher toutes les lignes d'ordres, stops et objectifs (choix gardé dans le navigateur).
- La carte « Dernière décision » est remplacée par le fil des décisions.
- `scripts/deploy.sh` envoie aussi `netlify/functions/` quand le dossier est présent. `netlify.toml` déclare le répertoire des fonctions et le cron de `engine-trigger`.
- Datation des exécutions : quand une bougie 1 h déclenche un ordre, le moteur lit les bougies 5 min de cette heure et date le fill à l'ouverture de la première qui touche le niveau. Prix et frais inchangés. Si stop et objectif tombent dans la même heure, le premier touché en 5 min gagne ; le stop l'emporte seulement s'ils sont dans la même bougie 5 min. Repli (données 5 min absentes ou incomplètes, Kraken n'en garde que ~60 h) : même décision qu'avant sur la bougie 1 h, mais datée à l'ouverture et non plus à la fermeture. L'état déjà enregistré (T0001, T0002) n'est pas réécrit : le dash recolle le marqueur sur la première bougie affichée qui touche le prix dans l'heure précédant le ts.
- Étiquette PRU du graphique : P&L latent en % et en USDC (frais d'entrée inclus), vert ou rouge, mis à jour avec le prix en direct.

## [0.1.0] - 2026-11-14

Première version numérotée. Elle regroupe tout ce qui a été construit depuis le lancement le 13/11/2026.

### Ajouté
- Moteur PAPER (`engine/run.py`, bibliothèque standard uniquement) : rejeu des bougies 1 h clôturées, ordres limites en maker 0,40 %, ordres au marché et stops en taker 0,80 % avec 0,1 % de glissement, stop prioritaire sur l'objectif dans la même bougie, paires USDC ouvertes en France uniquement, référence « BTC conservé ».
- Cycle horaire GitHub Actions (minute 7) et à chaque push dans `decisions/`, notifications ntfy à chaque exécution.
- Tableau de bord statique (Netlify) : KPI, positions, ordres, trades, journal, courbe du portefeuille vs BTC conservé, dernière décision.
- Graphiques en bougies 1 h / 4 h / 1 j (TradingView Lightweight Charts 5.3.0) avec MA20, MA50, volume, RSI 14, niveaux d'ordres et exécutions.
- Tableau des marqueurs sur 14 paires USDC (tendance, RSI, ATR, force vs BTC), chargement progressif.
- Lecture de l'état via l'API GitHub (sha + If-None-Match), repli sur raw.githubusercontent.com.
- En-tête : version, badge d'environnement (PROD / PRÉPROD / FEATURE / LOCAL) et commit déployé (`site/version.json` écrit par `scripts/deploy.sh`).
- Ordres ouverts détaillés : montant engagé, distance au déclenchement, stop, objectif, perte max et gain visé nets de frais, ratio gain / risque, date de création, décision d'origine ; lignes dépliables sur mobile.
- Un seul site Netlify : prod en production, préprod et features en alias (`preprod--`, `feature-<nom>--`), badge d'environnement déduit de l'adresse ; script de déploiement, documentation de reprise (`docs/`), modèle de PR, tests du calcul des ordres (`tests/site/`).

### Sécurité
- L'état ne voyage jamais dans une release : contrôle CI `guard-state` (PR et branches hors `main`), `scripts/release.sh` qui refuse toute fusion touchant `state/` ou `decisions/`.

### Modifié
- Le workflow du moteur ne s'exécute que depuis `main` (garde-fou contre un lancement manuel depuis une autre branche).


### Outillage de déploiement (sans changement de version)
- Ajout d'un workflow GitHub Actions de publication production sur demande explicite, avec tests, garde-fou SHA et vérification de la version Netlify. Aucun changement moteur, état ou décision.
