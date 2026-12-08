# Historique du moteur PAPER (independant du site)

## 0.2.3 — heure 5 min expirée (08/12/2026)
- Correctif de blocage : curseurs périmés d'une paire sans ordre (> ~60 h) ne bloquent plus un nouvel ordre. Période sans ordre actif sautée : `execution_gap_skipped`.
- Heure expirée partiellement traitée avec ordre actif : reste sauté, ni repli 1 h ni fill inventé, `execution_gap` + avertissement `needs_review`.
- Aucun changement des règles d'exécution (frais, limites, stops). Tests dans `tests/test_engine_v023_expired_hour.py`.

## 0.2.2 — compartiments medium / short (24/11/2026)
- Agrégat de position par paire conservé ; `by_compartment` pour qty, PRU et frais de chaque poche. Migration : agrégat fait foi. Écart positif en medium (PRU recalculé). Écart négatif retiré de medium puis short. `compartment_resync` émis comme événement de cycle et relayé au webhook. Conflits disparus signalés.
- Ordres, trades et webhooks portent `compartment`. Groupe de sorties unique par paire et compartiment. Achat short ne fusionne jamais dans medium. Vente medium ne vend pas la qty short. `update_exits` conserve le compartiment.
- Point mort après TP1 et réarmement sur le PRU du compartiment.
- TP interdits dans la même bougie 5 min que l'achat d'origine ; stop reste actif. Achats traités avant les sorties.
- `cross_compartment_conflict` dédoublonné entre cycles via `signaled_conflicts`. Webhook porte compartment ; la clé Authorization n'est plus écrasée.
- Tests hors réseau dans `tests/test_engine_v022_compartments.py`.

## 0.2.1 — candidat préproduction (24/11/2026)
- Point mort net conditionnel et réarmement (#75, ADR-36).
- Fusion des sorties et avertissements sur protection insuffisante (#77, ADR-42).
- Réveil sur variation, heartbeat via decisions/, remise à zéro du délai à chaque session, dérogation au double seuil, webhook versionné après push (#78, ADR-43).
- Aucun changement des compartiments : report à 0.2.2.


## 0.2.0 — en developpement (site 0.3.7)
- Traitement des bougies 5 minutes cloturees a chaque passage, sans attendre la fin d'heure.
- Repli explicite sur 1 h lorsque les 5 minutes manquent pour une heure cloturee : evenement execution_fallback.
- Activation des nouveaux ordres a la bougie 5 min suivante (horodatage d'ouverture, precision 5 min).
- Limites maker : marge de penetration parametree 0,05 % par defaut. Ce **n'est pas** une regle de Kraken ; aucune garantie de fill reel.
- Stop : declenchement au niveau, puis vente taker simulee au plus mauvais du seuil et de l'ouverture en cas de gap, avec glissement variable.
- Volume fictif des fills du portefeuille sur 30 jours glissants pour selection du palier maker/taker.
- Un groupe de sorties bracket reserve une fois la quantite pour son stop et ses objectifs, reduit la quantite restante apres TP, annule le reliquat lors d'un stop. Pas de vente a decouvert.
- Attribution `engine_version` aux nouveaux trades, evenements, portefeuille et lignes CSV.
- Aucune recomposition des trades passes, aucun recalcul de l'equity historique.

## 0.1.0 — historique jusqu'a v0.3.6.x du site
- Limites au simple contact (high/low), sans attente de depassement.
- Rejeu en 1 h cloturee ; 5 min seulement pour dater/departager.
- Stop taker avec glissement forfaitaire de 0,1 % ; frais forfaitaires 0,40/0,80 %.
- Ordres actifs a l'heure pleine suivante.
- Les evenements/trades anciens sans engine_version et les lignes equity sans version sont reputes issus du moteur 0.1.0 **a la lecture** ; aucun champ historique n'est reecrit.

## Reserve
Le numero 1.0.0 ne sera attribue qu'apres plusieurs semaines de comparaison et validation.
