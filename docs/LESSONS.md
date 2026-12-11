# Leçons de Kraken Paper

Ce que la simulation et les recherches nous apprennent, entrée par entrée, la plus récente en haut. Chaque leçon dit d'où elle vient, ce qui est prouvé ou non, et ce qu'on en fait. Ce fichier est affiché dans la section « Leçons » du dashboard (rendu markdown simple, HTML échappé).

Format d'une entrée : date (Paris), titre, source, constat, conclusion, suite.

---

## Leçon du 03/12 : un achat en attente hérite du stop de la position

- **Source** : cycle du 03/12 à 11h09. Le filet BTC O0061 à 55 000 (stop prévu 50 000) a été acheté à 10h35 et fusionné dans le groupe BTC O0072, qui a gardé son stop 52 800 ; à 10h50 ce stop a vendu toute la position BTC à 52 713 (−172,7 USDC).
- **Constat** : le 01/12, le stop du groupe BTC avait été relevé de 50 000 à 52 800 sans revoir le filet 55 000. La règle « aucun stop au-dessus d'un achat en attente » était respectée, mais l'achat n'avait plus que 4 % de marge avant le stop : on a acheté juste avant de tout vendre.
- **Règle** : quand une crypto a déjà une position, tout achat en attente prend le stop de cette position. Il doit donc être placé au moins à la distance prévue pour son propre stop au-dessus du stop de la position ; sinon on abaisse le stop de la position ou on annule l'achat. Relever un stop oblige à revoir dans la même décision les achats en attente sur la même crypto.
- **Suite** : décision `2026-12-03-11h15` (un seul ordre BTC à 52 700 avec stop 49 000, pas de groupe existant).

---

## Leçon du 02/12 : trop de paliers de krach lointains, trop peu investi

- **Source** : bilan du 02/12 à 22h10 (22 % du portefeuille investi) et remarque de Cyril, qui veut être plus gourmand et laisse la décision à Grok Bot.
- **Constat** : presque tous les paliers moyen terme étaient à plus de 5 % du cours (BTC 55 000, ETH 1 430 / 1 500, SOL 57 / 65,5, XRP 0,78 / 0,88) ; ils s'exécutent rarement, donc on apprend peu. Leurs stops bas empêchent aussi tout achat proche avec un stop serré (règle du 17/11), et le signal court terme était trop strict.
- **Règle** : viser environ 40 % investis ou engagés dans des achats à moins de 5 % du cours, avec un seul filet de krach financé par la réserve, des paliers posés sur les planchers récents (7 et 30 jours), des stops sous ces planchers, un gain/risque net d'au moins 1,5 (idéalement 2) et une perte maximale tous stops touchés sous 8 % du portefeuille.
- **Suite** : décision `2026-12-02-22h40` (≈ 41 % engagés, perte maximale ≈ 4 %) ; pas de nouveau trade court terme avant l'emploi américain du jeudi 04/12 à 14h30, puis court terme rouvert avec un signal moins strict.

---

## 17/11/2026 · Gérer les ordres globalement par crypto

- **Source** : journal du 17/11, le stop du trade court BTC O0020 a vendu à 63 636 à 16h45, puis le palier moyen terme O0015 a racheté à 63 400 à 16h50 (deux fois des frais, perte 8,3 USDC). Remarque de Cyril.
- **Constat** : les poches court terme et moyen terme étaient gérées ordre par ordre ; pour le marché il n'y a qu'une seule exposition au BTC. Le reste d'O0014 avait aussi un stop à 63 051 au-dessus du palier O0017 à 62 600.
- **Conclusion** : avant chaque décision, revoir ensemble tous les ordres et positions d'une même crypto, toutes poches confondues. Aucun stop au-dessus d'un achat en attente sur la même crypto, une seule logique de stop par position, aucun couple d'ordres qui ferait vendre puis racheter.
- **Suite** : décision `2026-11-17-17h50`, sorties BTC unifiées (stop 61 200, TP 70 000 / 75 000) ; règle ajoutée aux sessions de gestion et aux réveils.

## 15/11/2026 · Verdict de l'étude des plateaux (close)

- **Source** : PR #42, backtest sur bougies Kraken 2020–2026.
- **Constat** : acheter sur un plateau seul a une espérance nette de frais négative, environ −1,3 à −1,6 % par trade.
- **Conclusion** : un plateau n'est pas un signal d'achat à lui seul. Il faut un plancher solide, au moins deux marqueurs de rebond et une confirmation (pic de volume ou clôture au-dessus de la MA20).
- **Suite** : étude close sur décision de Cyril (15/11), pas de recherche supplémentaire ni de changement du moteur.

## 14/11/2026 · Triple stop BTC, ETH, SOL dans la même purge

- **Source** : journal du 14/11, stops touchés entre 21h50 et 22h15 (total −145 USDC, −2,2 %, contre −7,1 % pour le BTC conservé).
- **Constat** : les trois positions étaient un seul pari crypto corrélé ; les achats limites ont été posés dans un marché qui chutait, sans confirmation de rebond ; un stop BTC a été resserré pendant la baisse.
- **Conclusion** : traiter BTC, ETH, SOL et les altcoins comme un seul risque et limiter l'exposition totale ; ne pas acheter un marché qui chute sans marqueurs de rebond ; ne jamais resserrer un stop en pleine baisse ; placer les stops sous les vrais planchers, pas juste sous le cours.
- **Suite** : règles appliquées dans les sessions de gestion (plan à trois poches du 15/11).

## 14/11/2026 · Repli de 2-3 % sous les plus bas en marché survendu

- **Source** : recherche GPT du 14/11, demandée après la note de la décision `2026-11-13-23h55` (« en marché survendu, un repli supplémentaire de 2-3 % sous les plus bas récents se produit-il avant un rebond ? »).
- **Constat** : aucune étude publiée ne montre de façon solide qu'un repli de 2-3 % sous les plus bas récents se produit régulièrement avant un rebond en crypto. Pas de preuve, ni pour ni contre.
- **RSI < 30** : c'est un modulateur d'exécution (acheter plus progressivement, plus bas, plus petit), **pas un détecteur de creux**. Un marché peut rester survendu longtemps.
- **Conclusion** : fractionner les entrées (plusieurs ordres limites étagés plutôt qu'un seul niveau), avec stop et objectif sur chaque morceau.
- **Suite** : backtest à faire sur l'historique Kraken (bougies 4 h et 1 j) avant d'en faire une règle.


## Leçon du 28/11 : revoir la pertinence de chaque ordre à chaque session

- **Constat** : des paliers SOL (60) et XRP (0,82) posés le 20/11 sont restés 8 jours sans réévaluation, loin du cours, dont un sous 1,5 de gain/risque net (XRP 0,82 vers 0,95 ≈ 1,20).
- **Règle** : à chaque session, tout ordre de plus de 3 jours ou à plus de 10 % du cours est réévalué sur les supports et résistances du moment (recalé, gardé avec justification, ou annulé) ; tout ordre sous 1,5 de gain/risque est corrigé ou annulé dans la même session.
## Leçon du 04/12 : krach de nuit et garde-fou des 8 %

- **Constat** : entre 23h35 et 00h05, BTC est passé de 48 000 à 43 000 et ETH de 1 500 à 1 323. Le palier ETH 1 490 s'est exécuté et a hérité du stop 1 350, posé pratiquement sur le plus bas du jour (1 350,01) : la cassure suivante a emporté toute la position ETH moyen terme (0,83 ETH), plus SOL (stop 59), le court terme ETH (stop 1 468) et le filet BTC (stop 43 500).
- **Règle** : un stop doit être nettement sous le plancher (pas pile dessus), et quand le marché enchaîne des vagues de baisse sans signal de rebond, ne pas laisser un palier proche grossir une position dont le stop est serré. Le garde-fou des 8 % sur 7 jours a été atteint : plus de nouveau trade avant le point avec Cyril.

## 05/12/2026 00h15 – Pause après garde-fou
Cyril a délégué le choix : pause, aucun nouvel ordre jusqu'au lundi 07/12 inclus. Ensuite, reprise seulement s'il y a un vrai plancher et une confirmation (clôture journalière au-dessus d'un niveau repris), avec de petits paliers loin sous le cours et des stops nettement sous les planchers.
\n## 11/12/2026 – Fin du test du signal court terme assoupli\nUne semaine de test (depuis le 04/12) : deux trades exécutés (ETH 04/12, XRP 10/12), deux stops touchés, -22,9 USDC. En marché baissier, un plancher avec un seul marqueur de rebond se fait traverser. Retour au signal complet : plancher + deux marqueurs de rebond + confirmation (clôture au-dessus de la MA20 ou pic de volume), 250 USDC par trade maximum tant que la tendance reste baissière.\n