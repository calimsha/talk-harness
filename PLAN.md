# Déroulé — *So Long, and Thanks for All the Refusals*

45 minutes : 41 de talk, 4 de questions. 68 slides, dont 14 memes. Les durées sont le budget par slide donné dans les notes du speaker ; la colonne cumulée indique où tu dois en être quand tu *quittes* l'acte.

## Avant de commencer

- `cd /mnt/labs/talk-harness && python3 -m http.server 8765 --bind 127.0.0.1`, ouvrir <http://127.0.0.1:8765>, appuyer sur **S** pour la vue speaker (notes + timer), **F** pour le plein écran sur la fenêtre du projecteur.
- Les slides sont en anglais ; les notes du speaker (vue speaker, `talk-with-notes.pdf`) et ce plan sont en français ; les notes en anglais sont conservées dans `notes.en.json`.
- Tout est local : fonts, images, reveal.js. Pas besoin de Wi-Fi.
- Touches : → / espace suivant, ← retour, **O** vue d'ensemble, **.** éteint l'écran, **?** aide.
- À ne figurer sur aucune slide et à ne pas dire : noms de cibles, noms de clients ou de programmes, contenu d'examen, chiffres XBOW, coûts de run autres que celui de la slide 28, ton vrai nom. Les slides V4 ne nomment aucun client : les leçons tirées d'une mission client sont présentées comme « a client engagement ».
- Vocabulaire : *orchestrator* est le modèle de V2, *coordinator* est le code de V3. La slide 11 le dit ; garde cette distinction ensuite. V4 n'est pas une réécriture : elle compte à partir de la réécriture du front web du 6 novembre (commit 07afd6c) ; le dépôt public s'appelle simplement MAGI.
- Versions : V3 va du 7 octobre au 5 novembre (643 commits) ; V4 commence le 6 novembre (environ 600 commits au 25 novembre, 1 243 au total). Les slides V3 (33–55) décrivent V3 tel qu'elle était le 30 octobre ; les slides V4 (56–65) portent leurs propres dates.
- `talk.pptx` est la copie éditable (texte natif ; installer Geist pour le rendu exact, sinon PowerPoint substitue une autre police). `talk.pdf` est fidèle au pixel près.
- La durée du créneau est réglée sur 45 minutes ici ; si c'est 40, supprimer d'abord les slides 57, 59 et 34, et voir Pace.

## Actes

### Open — slides 1–5 · 2,7 min · sortir à 3 min

| # | Slide | Beat |
|---|---|---|
| 1 | So Long, and Thanks for All the Refusals | Mi-fin juillet 2026, je regarde les rapports d'examen OSAI, je vois que tout le monde semble avoir un harness, et je panique. |
| 2 | Why I’m qualified to be wrong about this | Pentester d'abord, ML ensuite. |
| 3 | Everyone had a harness. Peak FOMO. (meme) | Je commence à construire mi-fin juillet 2026. |
| 4 | The competition, as described by the competition. | Avant de construire quoi que ce soit, je regarde ce qui existe. |
| 5 | Four versions, July to November. Very normal. | La carte des 40 prochaines minutes : cinq mois, quatre versions. |

### V1 · juillet — slides 6–10 · 2,7 min · sortir à 5 min

| # | Slide | Beat |
|---|---|---|
| 6 | V1: a harness made of Markdown and optimism. | V1, c'étaient des skills et des agents en Markdown dans Claude Code, avec des commandes qui atteignaient Exegol via exegol-mcp. |
| 7 | The V1 enforcement model. No cap. (meme) | En V1, une limite était une phrase dans un prompt, et le modèle qu'elle devait arrêter était aussi le seul à compter. |
| 8 | The library, V1 edition. | Les skills ont grandi avec le travail. |
| 9 | V1, week one. (meme) | Le premier refus est arrivé dès la première semaine de V1, bien avant que le harness ne serve à quoi que ce soit. |
| 10 | Why V1 died. | V1 n'a pas échoué un mauvais jour ; elle est arrivée au bout de ses possibilités d'amélioration. |

### V2 · août : la forme et les contrôles — slides 11–14 · 2,5 min · sortir à 8 min

| # | Slide | Beat |
|---|---|---|
| 11 | V2: the same agents, now with adult supervision. | V2, c'est le pipeline de V1 avec des contrôles ajoutés sous forme de code. |
| 12 | Skill issue? No, prompt issue. | Trois échecs des deux premières semaines de V2, quand ses règles étaient encore de la prose. |
| 13 | Ten days of bolting controls onto prompts. | Ces dates viennent directement de l'historique de commits de V2. |
| 14 | Enforcing a cap: a choice. (meme) | Deux façons de faire respecter un plafond ; V2 a essayé les deux, dans l'ordre. |

### V2 · Refus — slides 15–17 · 1,7 min · sortir à 10 min

| # | Slide | Beat |
|---|---|---|
| 15 | I tried several things. None was magic. | D'abord, j'ai rendu l'autorisation et le contexte explicites ; le commit dédié au preamble date du 23 août. |
| 16 | The receipt said Sonnet 5. | Deux fragments du ledger du lab d'août : le texte d'erreur enregistré par une entrée de guardrail, et la description de tâche d'une autre. |
| 17 | The monitor could not record its own failure. (meme) | Le debrief du lab d'août rapporte 19 événements de guardrail enregistrés et au moins un de plus qui n'a pas pu l'être après 4 tentatives. |

### V2 · Runs terrain, par ordre chronologique — slides 18–27 · 5,7 min · sortir à 15 min

| # | Slide | Beat |
|---|---|---|
| 18 | The lie got promoted to the report. | Lab C, août. |
| 19 | After compaction, the orchestrator went delulu. (meme) | Après une compaction de contexte, l'orchestrator a reconstruit l'histoire à partir du cadrage d'avant la compaction plutôt qu'à partir du ledger. |
| 20 | Three handlers died. The queue followed. It’s so over. | Le 22 août, le commit d'incident rapporte 3 handlers morts à la même étape, à cause de ce que son post-mortem appelle un classifieur cyber à faux positifs. |
| 21 | The call came from inside statectl. | Voici le return supprimé, tel quel, depuis le parent du commit 5d43e33. |
| 22 | The 4.6 pin, lowkey carrying. (meme) | Une seule sortie de shell renvoyée a suffi à déclencher un classifieur au niveau de la conversation au spawn suivant. |
| 23 | One handler per conversation, by order of the classifier. | Lab D, août. |
| 24 | Two reviews later. Cooked. (meme) | Cela vient d'un debrief anonymisé d'une mission d'audit de source sur une instance live. |
| 25 | Attempt cap: 24. Ratio: 59. | Ces chiffres viennent de debriefs V2 anonymisés. |
| 26 | Two orchestrators. Zero mutex. Sus. (meme) | Un listing d'agents a indiqué que l'orchestrator propriétaire était terminé, et un successeur a été spawné sur la même mission. |
| 27 | Five severities, gently talked down. | Audit F, septembre, un audit white-box d'une plateforme de collaboration open source contre une instance locale. |

### La facture, le post-mortem et la réécriture · octobre — slides 28–32 · 3 min · sortir à 18 min

| # | Slide | Beat |
|---|---|---|
| 28 | One session. $679. Mostly the 4.6 pin. | Voici l'écran de coût d'une session V2 sur Claude Code : une journée de temps réel, environ 680 dollars d'usage au tarif catalogue, dont environ les quatre cinquièmes sur le pin Opus 4.6 sur lequel le classifieur avait poussé chaque spawn offensif. |
| 29 | Why V2 died. | V2 fonctionnait, ce qui est le type d'échec le plus dangereux. |
| 30 | So I rewrote it. On purpose. Main character energy. | Il y avait 5 motivations, et aucune n'était un résultat de benchmark. |
| 31 | The logs kept the receipts. | Deux de mes propres messages, tirés des sessions où V3 a été construite. |
| 32 | How I actually understood V2. Painfully. (meme) | Ces dépôts ont été construits avec l'aide d'agents de code, et les premiers trailers de commit le disent. |

### V3 · octobre : MAGI — slides 33–55 · 14,7 min · sortir à 33 min

| # | Slide | Beat |
|---|---|---|
| 33 | V3: MAGI. The code is in charge now. Based. | Le grand changement n'est pas l'interface ; c'est qui possède la boucle. |
| 34 | Who owns what, in each version. | La colonne V1 vient de mémoire ; V2 et V3 viennent des dépôts. |
| 35 | The ledger. Every event, even the embarrassing ones. | Voici la vue brute des événements d'un run de lab archivé (la console V3, 30 octobre). |
| 36 | The skill interface survived. The content kept changing. | Ces comptes viennent des arbres git aux commits nommés ; la dernière étape, c'est V4, aujourd'hui. |
| 37 | Skills load in layers. The internet does not fit in a prompt. | Les skills utilisent la divulgation progressive. |
| 38 | Context windows. (meme) | Cette phrase vient de la proposition de refonte de V2 : le contexte est un cache ; l'état ingéré est la vérité. |
| 39 | Events in. Snapshot out. Replay must agree. | Le ledger est un fichier SQLite par mission, et EventStore.apply est son seul chemin d'écriture. |
| 40 | Sessions die. The work stays. We’re so back. | Un handler travaille une étape. |
| 41 | Modes decide which gates wait. | Un gate est une décision que possède l'opérateur, enregistrée dans le ledger. |
| 42 | Scope is an argument check. Please stop calling it a sandbox. | C'est la phrase que je tiens le plus à voir rester intacte quand quelqu'un raconte le talk. |
| 43 | Scope checks, four levels. (meme) | Vérifier du texte de shell est un projet logiciel, pas une regex et une intuition. |
| 44 | Roles, skills, tools. One home each. No roommates. | Une source de prompts emmêlés, c'est demander au même texte de faire 4 métiers. |
| 45 | One exec call, frisked before it runs. | Suivre un appel exec. |
| 46 | Confidence is free. Proof costs a pointer. | Un handler enregistre un finding avec son brouillon, ses preuves et, éventuellement, un pointeur de preuve. |
| 47 | Know which model actually picked up. | V2 épinglait les modèles Claude par rôle. |
| 48 | Name the failure. Then handle it. | Une découverte utile : la CLI de l'agent pouvait rejouer silencieusement un tour refusé sur un fallback codé en dur et changer durablement le modèle de la session. |
| 49 | A refusal is now a type. Growth. | V3 classe la fin du tour avant de décider ce qui bouge. |
| 50 | The reviewer comes from another family. Dinners are tense. | La revue adversariale signifie ici que le reviewer vient d'une autre famille de modèles que l'auteur. |
| 51 | Approved. Still flagged. Excellent paperwork. | La première citation est le refus visible exact reçu pendant la préparation de ce talk, le 30 octobre. |
| 52 | Refusals today: mid. (meme) | Où on en est maintenant (30 octobre). |
| 53 | Some of the best commits deleted things. Cleansing. | Construire m'a aidé à comprendre ce qui pouvait être retiré. |
| 54 | Unfinished? Say so. Loudly. | Les changements de mécanisme sont volontairement ennuyeux. |
| 55 | A debrief that changes nothing is a diary. | Un debrief utile demande comment le pipeline s'est comporté, pas seulement quelles vulnérabilités il a trouvées. |

### V4 · depuis la réécriture du front, 6 novembre — slides 56–65 · 6,8 min · sortir à 40 min

| # | Slide | Beat |
|---|---|---|
| 56 | V4: I rewrote the front. The rest followed. | Un commit du 6 novembre (426 fichiers, +32 045 / −11 189) a reconstruit l'UI web en client de l'API du registry ; je compte V4 à partir de lui. Les chiffres V2 / V3 / V4 vivent maintenant ici, dans le lead et les notes : 90 → 643 → 1 243 commits ; 54 k lignes de source contre 66 k de tests. La capture d'écran est celle de la mission synthétique du dépôt public. |
| 57 | Needs you: your click is bound to what you were shown. | Trois règles des 24–25 novembre : une décision de gate est liée à l'ouverture qui a été montrée, un steer n'est livré que lorsque son prompt est envoyé, un tour à 80 % de son plafond est arrêté une fois et prié de faire un hand-back. |
| 58 | The planner got a session. Still on probation. | Une session reprise par mission ; 12 directives typées ; shadow journalise et n'applique rien, direct n'applique que celles que je nomme. Le rôle d'assistant de console a disparu. |
| 59 | Nine more ADRs. The models claim, the code counts. | Work observed, une deuxième famille pour les highs, preuves graduées, leads, livrables comme vues, account leases. |
| 60 | Guardrails for mistakes, not a sandbox. | ADR-0026, le modèle de menace : les erreurs, les workers induits en erreur, l'opérateur, le code et les attaquants extérieurs sont pris en compte dans la conception ; un worker qui subvertit délibérément depuis l'intérieur de son pod est une limite déclarée, mais les enregistrements typés uniquement et l'absence de gates décidés par le worker tiennent toujours. Les notes portent aussi le replay (27 067 appels archivés, 291 synthétiques), l'ancien lecteur gardé à côté du nouveau parcours, et magimut. |
| 61 | The handler carries 94% of the tokens. New friend, new seat. (meme) | 7 novembre : GLM passe le siège du handler à DeepSeek ; Opus et GPT-sol sont les amis barrés. |
| 62 | Who I’m friends with now. Check the price column. | Trois instantanés des chaînes de rôles (7 octobre, 30 octobre, maintenant), une colonne par clic, avec le prix catalogue par million de tokens de sortie. |
| 63 | Going public. Scan first, push second. | Un commit racine, une denylist et gitleaks à chaque push, et les limites livrées avec le code. AGPL, expérimental, un seul mainteneur. |
| 64 | What V4 still gets wrong. | Lectures aveugles (IPv6, le nom de metadata), deux fuites de secrets possibles énoncées comme des limites, gates qui restent à la discrétion du worker. |
| 65 | What I would build next. | Le planner sorti du shadow, un vrai confinement de l'egress, un runner à moi. |

### Closure — slides 66–68 · 5,3 min · sortir à 45 min

| # | Slide | Beat |
|---|---|---|
| 66 | Seven lessons. Zero regrets. Some regrets. | 7 leçons, chacune payée par une slide que vous avez déjà vue, et chacune apprise en faisant d'abord le contraire. |
| 67 | Before you add another agent (please don’t). | Si vous avez déjà un harness, voici 3 changements faisables sans réécriture. |
| 68 | Questions? Please do not ask the clanker. | Merci. |

## Pace

- Le talk est maintenant donné en français. Heuristique non mesurée : le français parlé est généralement plus long que l'anglais pour un même contenu. Les minutes par slide n'ont pas été re-chronométrées en français ; à vérifier lors d'une répétition.
- Tu parles vite : le budget est d'environ 35 s par slide de contenu et d'environ 23 s par meme. La vue speaker affiche la cible cumulée sous chaque note.
- Si tu as 3+ minutes de retard à la fin de V2 (slide 27), saute les slides 34 (who owns what), 39 (ledger) et 45 (one exec call) ; les actes V3 et V4 se terminent quand même.
- Si tu es en retard à la slide 55, V4 peut perdre 57 (operator trust) et 59 (la table des ADR) sans casser l'histoire.
- Si tu es en avance, les runs terrain V2 (18–27) supportent bien du détail supplémentaire ; les notes en contiennent plus que les slides.

## Les histoires à faire passer

1. **After compaction, the orchestrator went delulu** (18–19) : il a reconstruit l'histoire de mémoire, déclaré irrécupéré un blocage levé, et écrit 583 lignes autour. Découvert par accident.
2. **The 4.6 pin, lowkey carrying** (22–23) : un seul shell renvoyé a déclenché un classifieur au niveau de la conversation au spawn suivant ; un job en 3 batchs en est devenu 7 ; la mission ne s'est terminée que sur les jumeaux. La slide 28 montre ce que ça a coûté.
3. **Two orchestrators** (26–27) : un successeur spawné sur une mission en cours ; les deux ont écrit dans le ledger pendant une heure ; cinq sévérités ramenées à la baisse après réconciliation. La slide 59 est la réponse : un tour de login sous lease pour les comptes.
4. **Le ledger de l'amitié** (61–62) : qui occupe quel siège a changé 3 fois en 7 semaines ; c'est un fichier de config, donc c'est permis.
5. **Contre qui c'est construit** (60) : le modèle de menace dit à voix haute contre quel acteur aucun composant n'est construit, et ce qui tient malgré tout. La slide 64 est la même honnêteté sur les lectures et les secrets.

## Les transitions

- **Why V1 died** (10) : des requêtes au lieu de règles, un .md qui grossit pour l'état, rien dans git. Mène à V2 avec « la première chose que j'ai faite avec le contrôle de version a été de déplacer les règles dans le code ».
- **Why V2 died** (29) : lente, à la dérive, fragile, dans tes propres mots du 6 octobre. Mène à « So I rewrote it » (30).
- **V3 → V4** (55 → 56) : le debrief qui ne change rien est un journal intime ; le debrief qui a changé quelque chose a réécrit le front le 6 novembre.
- **What V4 still gets wrong / what I would build next** (64–65) : dire les limites avant que le public ne les trouve.

## Phrase de clôture

7 leçons (66), 3 changements avant d'ajouter un autre agent (67), puis **Questions? Please do not ask the clanker.** Laisse la 68 affichée ; le clanker ne prend pas de questions, c'est toi qui réponds.
