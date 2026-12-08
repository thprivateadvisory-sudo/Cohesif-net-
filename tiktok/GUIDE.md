# 4 vidéos TikTok Cohesif Net : trouver de nouveaux clients

Format 1080×1920, environ 18 s chacune, aux couleurs de la marque (bleu marine et or). Faites à la main en Python et ffmpeg, sans générateur ni template IA.
Elles sont **muettes** : sur TikTok, ajoute un **son tendance** au moment de publier, ça aide la portée. Le texte reste hors des zones couvertes par l'interface (bas et droite).

Chaque vidéo vise **une seule cible** et a **un seul appel à l'action**. Un mot à commenter ou à envoyer en message privé permet de savoir quelle vidéo amène des clients.

---

## 1. `tiktok_1_canape.mp4` : particuliers, canapé et matelas
**Accroche :** « Ton canapé a l'air propre ? »
**Déroulé :** ce qu'il garde (sueur, poils, acariens) → l'aspirateur ne suffit pas → injection-extraction → **dès 69 €** → « Écris CANAPÉ en commentaire ».

**Légende :**
> On a nettoyé un canapé à Nancy cette semaine… l'eau qui sort ne ment pas 🤢 Canapé dès 69 €, matelas dès 59 €, chez toi. Commente CANAPÉ et on te rappelle avec un prix précis.

`#nancy #nettoyagecanape #nettoyage #meurtheetmoselle #lorraine #satisfying #canape #avantapres`

## 2. `tiktok_2_proprietaires.mp4` : propriétaires bailleurs et agences
**Accroche :** « Ton locataire part vendredi. Le nouveau arrive lundi. »
**Déroulé :** compte à rebours 72h → 48h → liste des pièces cochées → **179 à 589 €**, tarif dégressif pour les agences → « Envoie ÉTAT DES LIEUX en DM ».

**Légende :**
> Entre deux locataires, chaque jour vide te coûte de l'argent. On remet l'appart en état en 48h sur Nancy et la Meurthe-et-Moselle. Agences : convention avec tarif dégressif. DM « ÉTAT DES LIEUX ».

`#nancy #investissementlocatif #proprietaire #agenceimmobiliere #immobiliernancy #lmnp #nettoyage #lorraine`

## 3. `tiktok_3_bureaux.mp4` : bureaux, commerces, cabinets, restaurants
**Accroche :** « 8h00. Ton premier client entre. »
**Déroulé :** ce qu'il regarde (vitrine, poubelle, toilettes, sol) → « On passe le soir, tu arrives et c'est propre » → **dès 200 € HT/mois** → « Visite + devis gratuits sous 24h ».

**Légende :**
> Ton client ne voit pas tes efforts, il voit ta vitrine. Nettoyage de bureaux et commerces le soir à Nancy, contrat écrit, RC pro. Dès 200 € HT/mois. Visite gratuite : lien en bio.

`#nancy #entrepreneur #commercant #nettoyagebureaux #pme #lorraine #restaurant #cabinetmedical`

## 4. `tiktok_4_abonnement.mp4` : abonnement résidentiel
**Accroche :** « Combien de samedis tu as perdus à nettoyer cette année ? »
**Déroulé :** compteur jusqu'à 52 → « Et si quelqu'un s'en occupait tous les mois ? » → 3 forfaits (99 / 189 / 349 €) → « Commente SAMEDI ».

**Légende :**
> 52 samedis par an. Tu préfères les passer à frotter ou avec tes proches ? Abonnement ménage pro à Nancy dès 99 €/mois (canapé, matelas, vitres). Commente SAMEDI.

`#nancy #menage #organisation #maison #nettoyage #lorraine #astucemaison #weekend`

---

## Publier
- **Rythme :** une vidéo tous les 2 jours. Teste les 4, puis refais celle qui a reçu le plus de commentaires ou de messages, pas forcément celle qui a eu le plus de vues.
- **Heures :** 12h-13h ou 18h-20h.
- **Lieu :** ajoute « Nancy » comme lieu sur chaque post. TikTok la montrera alors aux gens du coin.
- **Commentaires :** réponds à chaque commentaire **en vidéo**. C'est gratuit et c'est ce qui crée la confiance.
- **Bio :** « Nettoyage pro Nancy & 54 · devis 24h » + lien vers cohesifnet.fr.

## Ce qui marchera encore mieux : ta propre vidéo
Ces 4 vidéos lancent le compte. Sur TikTok, ce qui fait venir des clients pour le ménage, ce sont les **vraies images avant/après**. À filmer avec ton téléphone, à la verticale, pendant tes interventions :

1. **Le bac d'eau sale** : filme l'eau qui sort du canapé ou du matelas en gros plan, 5 secondes. C'est la vidéo qui marche le mieux dans ce métier.
2. **Une bande propre** : passe la machine une seule fois sur un tapis ou un siège sale et filme la ligne propre au milieu.
3. **Avant/après d'un appartement** : même angle, même endroit, avant puis après (cuisine, salle de bain). Garde le téléphone au même endroit entre les deux prises.
4. **Face caméra, 15 s** : « Je suis [prénom], je nettoie des canapés à Nancy, voilà ce que je trouve dedans. »

Tu peux ensuite reprendre les écrans « prix » et « contact » de ces vidéos et les coller à la fin de tes vraies images.

Pour changer un texte ou un prix, modifie `make_videos.py` puis lance `python3 tiktok/make_videos.py`.
