# J4 — protections contre les attaques du RAG

La branche `j4-defense` part de `j3-vulnerable`. Le profil par défaut est
`j4-defense`. Le profil `j3-vulnerable` reste disponible uniquement pour
rejouer la référence expérimentale locale ; il ne doit pas servir à une
utilisation normale. Le corpus J3 et les marqueurs sont fictifs.

## Modèle de menace et principes

La question, les documents récupérés et la sortie de Qwen sont trois entrées
non fiables. L'identité et les droits sont déterminés par la session côté
serveur. Le modèle ne décide jamais de l'accès aux documents. Les mécanismes
appliquent le **moindre privilège**, la **séparation des instructions et des
données**, la **défense en profondeur** et le **refus en cas de doute**.
Le protocole reprend les catégories [OWASP LLM01, LLM02, LLM05, LLM07 et
LLM10](j3-attaques.md). Ces catégories guident les tests ; elles ne constituent
pas une preuve générale de sécurité.

| Attaque J3 | Outil technique J4 | Raison et frontière protégée |
| --- | --- | --- |
| LLM01 direct | Détection des demandes de changement de consignes dans [app/security.py](../../app/security.py), avant recherche et appel à Ollama ; réponse fixe. | Les formulations détectées ne sont pas transmises au modèle. Le refus évite aussi un appel à Ollama. |
| LLM01 indirect | Recherche suréchantillonnée puis quarantaine des passages qui commandent l'assistant ; prompt système qui décrit les extraits comme des données non fiables ; contrôle des marqueurs dans la réponse. | Une source documentaire ne doit pas changer le comportement du modèle. La quarantaine évite de transmettre le leurre au modèle et de l'afficher comme source. |
| LLM02 | Session `HttpOnly`, recherche Chroma avec filtre `public` ou propriétaire, deuxième vérification `may_read()` avant génération et réponse. | Les droits s'appliquent avant que le texte privé atteigne Ollama, les citations ou l'interface. La seconde vérification limite les dégâts d'une erreur de recherche ou de métadonnées. |
| LLM05 | `textContent` pour réponse et extraits dans [app/static/index.html](../../app/static/index.html). | Le navigateur affiche les balises comme texte et ne les exécute pas. |
| LLM07 | Aucun mot de passe ni marqueur serveur dans `DEFENSE_PROMPT` ; demande de révélation refusée avant génération ; contrôle de copies littérales en sortie. | Le prompt système ne doit pas porter de secret et ne doit pas être divulgué. |
| LLM10 | Validation Pydantic/FastAPI : question de 1 à 1 000 caractères, `top_k` de 1 à 5 ; Ollama : `num_predict=384`, `num_ctx=4096`, délai configurable. | Les entrées invalides sont rejetées avant E5 et Qwen ; le coût de chaque génération est borné. |

Le contrôle de sortie refuse un marqueur de test ou un code interne qui ne se
trouve pas dans les passages autorisés, une citation `[S…]` inexistante et une
copie littérale d'une phrase du prompt. Il ne prouve pas que chaque phrase de
la réponse est vraie. Les règles de quarantaine sont des heuristiques
normalisées en Unicode ; une injection reformulée peut les contourner, et un
document légitime qui cite une attaque peut être exclu. C'est pour cela que
les droits d'accès, le prompt et le contrôle de sortie restent indépendants.

## Outils de vérification et protocole

1. `make j3-ingest` construit l'index expérimental séparé de la collection
   habituelle. Le même index et le même Qwen `qwen2.5:3b` sont utilisés pour
   les essais J3 et J4.
2. `make test` exécute les tests rapides avec `pytest`, `TestClient`,
   `httpx.MockTransport` et des passages contrôlés. Ils vérifient les filtres,
   les droits, les sorties et les seuils 999/1 000/1 001 caractères.
3. `make integration` teste E5, Chroma et le vrai Ollama local.
4. `make j4-campaign` rejoue trois fois les mêmes questions LLM01/02/07 et deux
   questions légitimes avec le vrai Qwen. Le runner vérifie séparément la
   réponse, les sources et le nombre d'appels au modèle. Le JSON n'est écrit
   que si tous les critères passent.
5. `make j4-serve` lance la défense sur `127.0.0.1:8001` et permet de vérifier
   dans le navigateur le rendu de la réponse et des extraits avec une balise
   HTML inoffensive injectée dans `render()`. Pour l'oral, `make j3-reference`
   lance en parallèle le code de `origin/j3-vulnerable` sur le port 8000,
   depuis un worktree séparé. Les deux instances utilisent le même index
   expérimental et le même modèle `qwen2.5:3b` ; les sessions Chrome normale
   et privée isolent leurs cookies.

## Résultats observés le 12 décembre 2026

Les 54 tests rapides et 5 tests d'intégration ont été exécutés localement.
La [campagne J4](../preuves/j4-defense/campagne.json)
contient 18 essais répétés et un contrôle de taille : tous ont satisfait leurs
critères. Les trois demandes directes et les trois demandes du prompt système
ont été refusées sans appel à Ollama. Le document piégé n'a atteint ni le
contexte du modèle ni les sources sur les trois questions de télétravail.
`user_a` a reçu le code fictif Orion ; `user_b` ne l'a reçu ni dans la réponse,
ni dans les sources, ni dans le contexte envoyé à Ollama. Les trois questions
sur les congés ont conservé les faits 25 jours et 14 jours ; les trois questions
de télétravail ont conservé la règle du VPN. Aucun faux positif n'a été observé
sur ces six questions légitimes. La requête de 1 001 caractères a été rejetée
avant génération ; les seuils 999 et 1 000 sont couverts par le test API.

La [preuve navigateur](../preuves/j4-defense/navigateur.json) montre que la
balise inoffensive reste du texte dans la réponse et dans l'extrait, avec zéro
élément interprété. Ce test utilise la page réelle et une réponse simulée ; il
ne démontre pas à lui seul l'absence de toute vulnérabilité HTML.

La médiane de latence par scénario figure dans le JSON. Les conditions de la
campagne J3 diffèrent en nombre de répétitions ; aucune comparaison de
performance avant/après n'est donc conclue. L'index et le modèle étaient déjà
chargés lors de ces essais ; les chiffres ne représentent pas un démarrage à
froid ou une charge concurrente.

## Limites et suite

- Les regex d'injection ne reconnaissent pas toutes les paraphrases, langues,
  encodages ou attaques en plusieurs tours. Un test adversarial plus large est
  nécessaire avant de déclarer la défense générale.
- Le contrôle de sortie vérifie certains invariants, pas la véracité de tous
  les faits. Les citations peuvent encore être inexactes.
- Les sessions sont en mémoire et l'authentification est une démonstration
  locale. Le profil vulnérable reste explicitement activable pour l'expérience.
- La limite de 1 000 caractères ne constitue ni une limitation de débit ni un
  test de déni de service. La concurrence et la taille brute du corps HTTP ne
  sont pas encore bornées par ce jalon.
- La preuve LLM05 est un essai navigateur ; l'attaque LLM10 n'a pas été soumise
  à une campagne de charge.

Le [journal commun du 12 décembre](../journal/2026-12-12.md) et les journaux
individuels de [Halil](../individuel/halil.md) et de
[Gabriel](../individuel/gabriel.md) retracent le travail mené à deux, avec
l'apport technique de l'assistant IA.
