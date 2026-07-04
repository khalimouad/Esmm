# ESMM — Site web institutionnel

Site vitrine de l'**École Supérieure des Métiers de Marrakech** (ESMM), réalisé d'après le
cahier des charges « Conception, design et développement du site web institutionnel »
(juillet 2026) et le catalogue des formations bilingue FR/AR.

## Caractéristiques

- **100 % statique** — HTML/CSS/JS sans build ni dépendance : déployable sur n'importe quel
  hébergement (Vercel, Netlify, GitHub Pages, Apache/Nginx…).
- **Mobile-first & responsive** — validé aux formats 375 px (mobile), 768 px (tablette)
  et 1440 px (desktop).
- **Bilingue FR / AR avec RTL complet** — bascule de langue dans l'en-tête ; l'arabe
  inverse toute la mise en page (`dir="rtl"`), le choix est mémorisé (localStorage).
- **Charte graphique du cahier des charges** — Marine `#0D2B3E`, Ambre `#E8A13A` et les
  4 couleurs de filière (Santé `#C0392B`, Laboratoire `#0E9594`, Tourisme `#C8821A`,
  Digital `#5B51D8`), iconographie SVG personnalisée (pas de bibliothèque générique).
- **Formulaire de pré-inscription multi-étapes** (Admissions) : identité → formation →
  documents (upload CIN, relevé de notes, photo — 5 Mo max), validation par étape,
  barre de progression, consentement loi 09-08, numéro de dossier généré à l'envoi.
- Quiz d'orientation « Quelle filière me correspond ? », compteurs animés, FAQ et
  programmes par semestre en accordéon, bouton WhatsApp flottant, newsletter,
  bandeau cookies (loi 09-08), carte Google Maps, données structurées Schema.org.

## Structure

```
index.html               Accueil (hero, filières, chiffres clés, international, témoignages, actus)
ecole.html               L'École (mission, pédagogie, vie étudiante, partenariats)
filieres/
  sante.html             Soins Infirmiers (Technicien + Technicien Spécialisé)
  laboratoire.html       Analyses Biomédicales
  tourisme.html          Accueil, Tourisme & Réception
  digital.html           Digital & Intelligence Artificielle
international.html       Stratégie 3 piliers, Allemagne / Canada, certifications
admissions.html          Conditions, processus, frais, FAQ + formulaire de pré-inscription
contact.html             Formulaire, coordonnées, réseaux sociaux, carte
mentions-legales.html    Mentions légales, confidentialité 09-08, cookies
assets/
  css/style.css          Design system complet (variables, RTL, composants)
  js/main.js             Interactions (nav, langue, formulaire multi-étapes, quiz…)
  brochure-esmm.pdf      Brochure bilingue des formations (téléchargeable)
tools/build_filieres.py  Générateur des 4 pages filières (données bilingues centralisées)
```

## Lancer en local

```bash
python3 -m http.server 8000
# puis ouvrir http://localhost:8000
```

## Brancher le formulaire sur un vrai backend

Le formulaire fonctionne en démonstration côté client. Pour recevoir réellement les
candidatures, ouvrir `assets/js/main.js` et renseigner :

```js
var FORM_ENDPOINT = "https://formspree.io/f/XXXX"; // ou Brevo, API sur-mesure…
```

Le formulaire enverra alors un `POST multipart/form-data` (champs + fichiers + numéro
de dossier) vers cet endpoint. L'accusé de réception e-mail automatique se configure
côté service (Formspree/Brevo) ou via votre backend.

## À personnaliser avant mise en production

- Numéro WhatsApp (`https://wa.me/212600000000`) et e-mail `contact@esmm.ma`.
- Montants des frais de scolarité (valeurs indicatives dans `admissions.html`).
- Adresse exacte + iframe Google Maps (`contact.html`), liens réseaux sociaux.
- Raison sociale / RC / ICE dans `mentions-legales.html`.
- Photos : le site utilise des photos libres de droits (licence Unsplash, `assets/img/`,
  format WebP) en attendant la séance photo sur site prévue au cahier des charges —
  remplacer les fichiers en conservant les mêmes noms suffit.

## Modifier les programmes des filières

Les 4 pages filières sont générées : modifier les données bilingues dans
`tools/build_filieres.py` puis relancer :

```bash
python3 tools/build_filieres.py
```
