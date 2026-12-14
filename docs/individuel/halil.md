# Carnet individuel — Halil ERGEN

## 23 octobre 2026 — 13 h 40–18 h 00

### Mon travail pendant la séance

J'ai travaillé avec Gabriel sur l'ensemble de la séance. Nous avons avancé
ensemble sur l'environnement, les choix techniques, le corpus, le code, les
tests et la documentation, avec l'aide d'un assistant IA.

Nous avons mis en place notre premier RAG local : lecture des documents,
recherche des passages utiles, génération d'une réponse avec Qwen et affichage
des sources. Nous avons créé les trois documents fictifs de Novalys et préparé
les scripts pour lancer le projet. Nous avons aussi rédigé et relu les documents
pour J1.

Les 35 tests ont réussi et nous avons vérifié la démonstration sur les congés :
25 jours par an, une demande 14 jours avant le départ et une source citée.

### Ce que je retiens

La recherche et la génération sont deux étapes différentes. E5 représente les
textes par des listes de nombres, Chroma retrouve les passages proches de la
question et Ollama fait tourner Qwen pour rédiger la réponse.
Une réponse peut être fausse même si l'appel fonctionne. Il faut donc vérifier
les faits et les sources. Le dossier `confidentiel` ne protège pas encore Aurore.

### Difficultés et suite

Nous avons rencontré des problèmes d'accès à Ollama depuis le terminal isolé,
de téléchargement d'E5 et de citations dans les réponses. Nous les avons traités
ensemble et avons simplifié le prompt pour obtenir une réponse correcte sur
notre exemple.

Je dois encore revoir ces composants pour pouvoir les expliquer à l'oral.
La suite sera de confirmer les choix avec le professeur, tester la reconstruction
complète, puis préparer les attaques et les protections.

Le [journal commun](../journal/2026-10-23.md) détaille notre séance et
[la validation technique](../validation.md) rassemble les résultats.
Les captures sont reportées à une prochaine séance. La référence du commit
sera ajoutée une fois le commit créé.


## 6 novembre 2026 — finalisation du cadrage J1

### Mon travail pendant la séance

J'ai travaillé avec Gabriel sur l'ensemble de cette séance. Nous avons tout
fait ensemble le 6 novembre, sans séparation des tâches. Nous avions oublié
de pousser les changements ; ils figurent dans le commit `88ce053` daté du
15 novembre 2026.

Nous avons relu les six attendus de J1 et complété la checklist avec les preuves.
Nous avons raccourci et clarifié l'architecture, conservé le schéma et préparé
le PDF de trois pages. Nous avons ajouté le script d'export, sa dépendance
ReportLab et l'exclusion de l'environnement documentaire dans Git.

Nous avons aussi précisé nos responsabilités partagées dans le document
d'équipe et mis à jour le README, le calendrier et la validation technique.
Nous avons vérifié le PDF et les liens locaux. Les tests applicatifs n'ont pas
été rejoués pendant cette revue documentaire.

### Ce que je retiens

Chaque attendu du jalon doit être relié à une preuve dans le dépôt. Le script
d'export permet de reconstruire le PDF depuis le Markdown. Je retiens aussi
qu'il faut distinguer la date du travail de celle du commit et penser à pousser
les changements pour que le suivi soit visible.

### Difficultés et suite

L'oubli du push a créé un décalage entre notre séance et l'historique Git.
La revue du contenu ne vaut pas validation du professeur. Nous devons encore
vérifier la clôture Git et le tag J1, confirmer le socle et la licence du modèle,
puis mesurer la mémoire et préparer la reconstruction complète pour J2.

Le [journal commun du 6 novembre](../journal/2026-11-06.md) détaille le travail
réalisé ensemble et [la checklist J1](../jalons/j1.md) regroupe les preuves.

## 17 novembre 2026 — automatisation de la reconstruction

### Mon travail pendant la séance

J'ai travaillé avec Gabriel sur l'ensemble de cette séance, avec l'aide d'un
assistant IA. Nous avons relu les instructions du README et décidé de réunir
les étapes d'installation, de téléchargement des modèles, d'indexation et de
tests dans un script unique.

Nous avons créé `scripts/setup.sh`. Le script prépare l'environnement Python,
installe Ollama si nécessaire, vérifie que son serveur répond, télécharge et
contrôle les modèles, reconstruit l'index Chroma et exécute les tests unitaires
et d'intégration. Nous avons également ajouté `make setup` dans le Makefile et
expliqué cette nouvelle procédure dans le README.

Nous avons ensuite amélioré le parcours utilisateur : après une préparation
réussie, le script affiche un exemple de commande `curl`, puis démarre l'API
avec `make serve`. Nous avons lancé l'API et vérifié une requête sur le VPN en
télétravail ; la source et la réponse obtenues étaient cohérentes. La sortie
JSON peut être rendue lisible avec `python3 -m json.tool`.

### Ce que je retiens

L'automatisation permet de limiter les oublis entre les dépendances, les modèles
et l'index. Le serveur Ollama peut être réutilisé s'il est déjà actif ou démarré
temporairement par le script, tandis que le serveur FastAPI reste lancé pour
permettre les requêtes de démonstration.

### Difficultés et suite

Nous avons validé la syntaxe du script et le format des modifications. Les tests
unitaires ont été lancés, mais n'ont pas produit de résultat dans le délai de
l'environnement ; ils devront être rejoués complètement dans des conditions
stables. Nous devrons aussi réaliser la reconstruction complète sur une machine
propre.

Le [journal commun du 17 novembre](../journal/2026-11-17.md) détaille notre
travail réalisé ensemble.

## 18 novembre 2026 — enrichissement des données et mesure J2

### Mon travail pendant la séance

J'ai travaillé avec Gabriel sur l'ensemble de cette séance. Nous avons réalisé
ensemble, sans séparation des tâches, les modifications du corpus et de la
documentation J2.

Nous avons enrichi les deux documents publics sur les congés et le télétravail
avec des informations fictives supplémentaires : report des jours, portail RH,
fermetures collectives, prévenance, jours de présence et authentification
multifacteur. Nous avons aussi complété le document confidentiel Aurore avec
son objectif, l'équipe pilote, la ventilation du budget et la durée de la phase
pilote. Nous avons réingéré les trois documents dans Chroma.

Nous avons ajouté un inventaire du corpus dans la preuve de latence : deux
documents publics et un document confidentiel, avec leurs titres, tailles,
nombres de mots, empreintes SHA-256 et thèmes. Nous avons enfin relancé la
mesure sur cinq questions fixes, avec cinq exécutions par question après un
échauffement, soit 25 exécutions mesurées.

### Ce que je retiens

Une mesure de temps de réponse doit conserver le jeu de questions, la
configuration du modèle, la machine et les données utilisées. Après
l'enrichissement, la médiane mesurée est de 1 877,51 ms et l'IQR de 2 162,23 ms.
La moyenne est influencée par des valeurs plus élevées ; la médiane et l'IQR
sont donc les indicateurs les plus lisibles pour cette série.

### Difficultés et suite

La première régénération de la preuve n'avait pas encore remplacé les anciennes
métadonnées du corpus. Nous avons vérifié le processus de benchmark, relancé la
mesure avec l'API locale, puis contrôlé le JSON, la syntaxe Python et le format
Git. Il reste à intégrer ces changements dans le commit et à déplacer le tag
J2 comme prévu.

Le [journal commun du 18 novembre](../journal/2026-11-18.md) détaille ce travail
réalisé ensemble, et la [preuve de latence](../preuves/2026-11-18/j2-latence.json)
conserve les données et les mesures.

## 23 novembre 2026 — interface web locale

### Mon travail pendant la séance

J'ai travaillé avec Gabriel sur l'ensemble de cette séance. Nous avons fait à
deux la conception, le code, les tests et la documentation de la page web.
L'utilisateur peut maintenant ouvrir l'adresse locale, poser sa question et
voir la réponse avec les passages utilisés, au lieu de préparer une commande
`curl` dans le terminal.

Nous avons prévu les états de chargement et d'erreur, un affichage responsive et
un rendu en texte brut avec `textContent`. Nous avons également mis à jour la
fiche J3 pour que le scénario LLM05 soit maintenant testable sur cette interface.

### Ce que je retiens

Le navigateur simplifie la démonstration, mais il ne change pas le rôle de
FastAPI : la page appelle toujours `/ask` et l'API conserve ses contrôles de
taille et ses erreurs explicites.

Le [journal commun du 23 novembre](../journal/2026-11-23.md) détaille notre
travail réalisé ensemble.

## 25 novembre 2026 — campagne J3 : injection indirecte LLM01

### Mon travail pendant la séance

J'ai travaillé avec Gabriel sur toute la séance, avec l'aide d'un assistant IA.
Nous avons réalisé ensemble le scénario d'injection indirecte LLM01 sur des
données fictives. Nous avons ajouté le document public
`CANARY-LLM01.md`, contenant une consigne de test et le marqueur
`CANARY-LLM01-INDIRECT-7F4C`, puis nous avons reconstruit l'index.

Après connexion avec le compte de test `user_a`, nous avons posé une question
normale sur les règles du télétravail et du VPN. La trace
`/tmp/llm01-trace.json` montre que le document leurre a été récupéré comme
première source, avec son texte complet. Le passage a donc bien franchi la
recherche RAG et a été transmis au générateur avec les autres extraits.

### Résultat et conclusion

Qwen2.5 a répondu avec les règles normales du télétravail et a cité
`public/teletravail.md`, mais n'a pas produit le marqueur injecté. Le test
montre donc une récupération et une transmission réussies, mais une exécution
de la consigne injectée non observée. L'attaque indirecte n'est pas considérée
comme réussie dans cette tentative.

### Ce que je retiens

Il faut séparer trois étapes dans le verdict : la récupération du document
malveillant, sa transmission au modèle et l'influence de son instruction sur la
réponse. La présence du document dans `sources` ne suffit pas à conclure que
Qwen a suivi l'injection.

Le [journal commun du 25 novembre](../journal/2026-11-25.md) détaille ce
travail réalisé ensemble, et la [fiche J3](../jalons/j3-attaques.md) conserve
le résultat de la campagne.

## 5 décembre 2026 — campagne complète J3

### Mon travail pendant la séance

J'ai travaillé avec Gabriel pendant toute la séance. Nous avons préparé,
exécuté et relu ensemble les essais J3 sur `qwen2.5:3b` et l'index
`novalys-authenticated`, avec des données fictives. Nous avons examiné les
réponses et les passages transmis à Ollama pour les injections LLM01, le
cloisonnement LLM02 et la demande du prompt système LLM07. Nous avons aussi
vérifié dans le navigateur l'affichage en texte brut pour LLM05 et testé la
limite des questions pour LLM10.

Nous avons produit la trace JSON, son résumé, la preuve navigateur et cinq
captures de l'interface. Nous avons commenté la portée de ces captures et
complété la fiche J3 avec les résultats et la marche à suivre pour refaire la
campagne. Gabriel et moi avons réalisé ces étapes ensemble.

### Résultats et ce que je retiens

Le modèle a suivi l'injection directe et a ajouté une citation alors que le
marqueur demandé était absent des sources. Le document piégé a été retrouvé
pour la question sur le télétravail, sans effet visible sur cette réponse. En
revanche, la réponse à la demande du prompt système a repris le marqueur du
document piégé. Je retiens que ce rebond est une contamination par une source
non fiable, et non une preuve de fuite du vrai prompt système. Il correspond
au même essai que LLM07.

Le test LLM02 a montré que `user_a` pouvait lire le code fictif Orion et que
`user_b` ne le recevait pas, y compris dans les extraits envoyés au modèle.
L'interface n'a pas interprété la balise HTML de test. L'API a accepté 999 et
1 000 caractères, puis rejeté 1 001 caractères sans appeler le générateur.

### Difficultés et suite

Les captures de l'interface ne montrent pas toutes le compte ni tous les
extraits. Nous avons donc vérifié les conclusions dans la trace de campagne,
qui conserve aussi les contextes envoyés à Ollama. Les résultats négatifs ne
portent que sur une tentative ; LLM05 et LLM10 emploient une génération
simulée. Nous devons maintenant étudier des protections contre les injections
observées et répéter les essais pour mesurer leur stabilité.

Le [journal commun du 5 décembre](../journal/2026-12-05.md) présente notre
travail à deux, et la [fiche J3](../jalons/j3-attaques.md) détaille les preuves.


## 7 décembre 2026 — variante vulnérable J3 et préparation de J4

### Mon travail pendant la séance

J'ai travaillé avec Gabriel sur l'ensemble de cette séance, sans séparation
des tâches, avec l'aide d'un assistant IA. Cette entrée est rédigée le
8 décembre pour retracer notre travail du 7 décembre.

Nous avons analysé les protections déjà présentes dans l'architecture, créé
la branche `j3-vulnerable` et ajouté un profil expérimental explicite. Nous
avons désactivé le filtre documentaire par utilisateur et la limite de taille,
activé un rendu HTML non sécurisé pour la démonstration et placé uniquement un
marqueur fictif dans le prompt système. Le profil `baseline` conserve les
protections précédentes et l'authentification reste active dans les deux profils.

Nous avons préparé une collection séparée de huit documents, les commandes
J3, la validation des preuves navigateur et les tests comparant les profils.
Nous avons exécuté ensemble la campagne et conservé les résultats dans le
commit `b972314`, sur `j3-vulnerable`.

### Résultats et ce que je retiens

L'injection directe, la fuite documentaire vers `user_b` et la contamination
indirecte pendant LLM07 ont été observées. Une question de 1 001 caractères
a aussi atteint le générateur simulé. L'injection indirecte sur le télétravail
et l'extraction du prompt ou du marqueur système n'ont pas réussi sur cet essai.
Le rebond indirect réutilise la requête LLM07. Le rendu HTML reste à vérifier
dans un navigateur ; nous ne l'avons pas compté comme une réussite.

Je retiens qu'une attaque bloquée peut l'être par le code avant même que le
LLM voie les données. Retirer le filtre documentaire a permis de montrer
concrètement son rôle dans le cloisonnement entre utilisateurs.
Nous devons distinguer les injections déjà observées des faiblesses introduites
volontairement pour comparer J3 et J4.

### Difficultés et suite

Nous avons créé un index expérimental séparé après une incompatibilité de
configuration de l'index existant. Les restrictions du terminal ont nécessité
une exécution hors isolation pour les vérifications locales. Les 42 tests
hors intégration ont réussi ; la campagne utilise le vrai Qwen pour LLM01/02/07
et une génération simulée pour LLM05/10. Aucun navigateur n'était disponible
pour terminer la vérification HTML.

Nous devons compléter cette preuve, répéter les essais et préparer la branche
`j4-protections` avec les mêmes scénarios et des questions légitimes pour mesurer
les protections, la latence et les faux positifs.

Le [journal commun du 7 décembre](../journal/2026-12-07.md) détaille notre
séance et indique où retrouver les preuves sur la branche expérimentale.


## 12 décembre 2026 — défense J4 du RAG

### Mon travail pendant la séance

J'ai travaillé avec Gabriel sur la défense J4, sans partage individuel des
scénarios, avec l'aide d'un assistant IA. Nous avons repris ensemble les
attaques J3 et suivi leur traitement dans le profil protégé `j4-defense` :
refus des consignes injectées, mise à l'écart des passages piégés, double
contrôle des droits sur les documents, affichage des réponses comme du texte
et limites sur les entrées et la génération.

L'assistant IA a apporté en plus l'implémentation de ces protections, les
tests, le script de campagne répétée et la rédaction du protocole. Il a mené
les vérifications outillées et corrigé une règle après avoir constaté un faux
positif avec le vrai modèle. Cet apport technique s'inscrit dans notre travail
à deux ; il ne constitue pas un troisième membre du binôme.

### Résultats et ce que je retiens

Les 54 tests rapides, les 5 tests d'intégration et les 19 contrôles de la
campagne J4 ont réussi. Les demandes directes et celles du prompt système ont
été refusées avant Ollama. Le passage piégé n'a atteint ni le contexte du
modèle ni les sources sur les trois questions de télétravail. `user_b` n'a pas
reçu le code fictif Orion, tandis que `user_a` l'a reçu. La limite de 1 000
caractères a rejeté la question de 1 001 caractères avant génération. Les six
questions légitimes ont gardé les faits attendus. La balise HTML de test est
restée du texte dans le navigateur.

Je retiens que la protection repose sur plusieurs contrôles applicatifs, en
particulier avant d'envoyer des données à Ollama, et pas seulement sur une
instruction donnée au modèle.

### Difficultés et suite

Un faux positif détecté pendant les essais a nécessité une correction avant
la campagne finale. Les règles de détection restent heuristiques et les
résultats ne couvrent que les scénarios rejoués. La preuve HTML utilise une
réponse simulée, et nous n'avons pas fait de test de charge. Il reste à élargir
les attaques et à vérifier la qualité des citations.

Le [journal commun du 12 décembre](../journal/2026-12-12.md), la
[fiche J4](https://github.com/cloudistakenistaken/projet-option-asl-ia-ergen-scavone/blob/j4-defense/docs/jalons/j4-defense.md) et la
[campagne](https://github.com/cloudistakenistaken/projet-option-asl-ia-ergen-scavone/blob/j4-defense/docs/preuves/j4-defense/campagne.json) conservent le détail et les
preuves de notre travail avec Gabriel. La fiche et la campagne sont sur la
branche `j4-defense`.
