Konvensjoner er viktig! Uten konvensjoner blir alt spesialtilfeller, det blir vanskelig å holde oversikt og det er lett for feil å dukke opp. Denne siden inneholder de konvensjonene vi har for CSS (cascading style sheets).

# Generell Navngivning
Hovedregelen er at navnene skal være i  [[ camelCase | http://msdn.microsoft.com/en-us/library/x2dbyw72(v=vs.71).aspx ]] .
Noen CSS-klasser / CSS-IDer har en prefiks foran seg, som 'layout-' og 'g-'. Dette er lov og blir diskutert lenger ned i artikkelen.

# Organisering av CSS-filer
Alle CSS-filer ligger i style-mappen som ligger i [[rotmappen]]. Noen [[moduler]] har egne CSS-filer som ligger andre steder (les: [[bk-modulen]]), men disse lastes kun på sidene som finnes under modulen og har ingenting å si for det generelle designet.

CSS-filene skal deles opp i separate filer for å gjøre det lettere å drive team-arbeid og vedlikehold. Filene navngis etter følgende regler:

* **global.css**: Denne filen inneholder globale CSS-stiler som blir brukt flere steder
*- Modulære elementer som knapper

* **layout.css**: Denne filen inneholder CSS-stiler som brukes av layout-filer
*- Layouten er felles for //alle// sider

* **KontrollerID.css**:  [[ KontrollerID | kontroller ]]  refererer her til en kontroller-id. Dette betyr at hver kontroller kan ha sin egen CSS-fil som har samme navn som dens id. For eksempel:

*- newsfeed.css //CSS-fil for NewsfeedController//
*- news.css //CSS-fil for NewsController//
*- profile.css  //CSS-fil for ProfileController//

* **widget-WidgetClass.css**: WidgetClass referer her til klassenavnet til en [[widget]] som trenger CSS-stilsetting. For eksempel

*- widget-comment.css
*- widget-accessField.css

* **FeatureName.css**: Noen kjernefeatures fortjener deres egen CSS-fil. For eksempel:

*- jquery.css
*- forms.css

# Navngivning av CSS-klasser
Generelt så burde man heller bruke CSS-klasser enn å bruke IDer for å stilsette HTML-elementer. Dette er fordi to elementer med samme ID ikke kan eksistere to ganger på samme HTML-side.

Hvis det derimot er helt sikkert at elementet bare eksisterer en gang, burde man bruke IDer.

Navnkonvensjonene er som følger:

* CSS-klasser som er ment brukt på flere sider (for eksempel alle klasser i global.css)
skal prefikses med 'g-'. For eksempel:

*-  g-button: Brukes på alle hovedknapper
*-  g-barTitle: Brukes for overskrifter i høyremenyen. Eksempel:


    .g-barTitle {
        ...
    }


* Hvert  [[ action | kontroller ]] -view må ha en rot-kontainer som omslutter hele innholdet. Rot-kontaineren må ha et klassenavn som samkjører med view-stien.
Eg. Newskontrolleren har flere undersider: news/view og news/edit. For å kunne skille stilsettingen mellom disse to sidene har altså hver av dem en rotkontainer. news/view har rotkontaineren newsView, mens news/edit har rotkontaineren newsEdit.

view.php


    <div class="newsView">

    <h1><?=$news->title?></h1>
    <div class="author"><?=$news->author->fullName ?></div>

    <?=$news->content ?>
    ...

    </div>

edit.php


    <div class="editView">
    <h1>Rediger: <?=$news->title ?>
    ...
    </div>

La oss si at begge disse sidene ønsker å ha forskjellig overskrifts-farge (Dette skal de ikke ha! men for eksempelets skyld), hvordan kan man da gjøre det?
Jo, fordi begge har en rotkontainer så kan vi bruke CSS-seleksjon til å skille dem!

news.css


    .newsView h1 {
        color: blue;
    }

    .newsView .author {
        ...
    }
    ...
    .newsEdit h1 {
        color:red;
    }
    ...

Altså: ** Skriv rotkontaineren først foran ALLE CSS-regler!! **

Dette gjør at vi ikke får noen konflikter og kan navngi CSS-klassene akkurat slik vi ønsker. Legg merke til at jeg brukte klassen //author// som klasse i news/view. Overalt i koden er det DIV-elementer som inneholder informasjon om skribenten. Vi ønsker at denne DIVen simpelthen skal hete //author//. På grunn av systemet med rotkontainere så kan vi kalle alle skribent-DIVene våre for //author// fordi de ikke vil komme i konflikt med hverandre!

For kontroller-rotkontainer er navngivningen enkel. første ord er kontrollerID med liten forbokstav, andre ord er actionID med stor forbokstav.

For widgets er navngivning widget-widgetID, der widgetID er IDen til widgeten. Liten forbokstav.

## Klassenavn for layout-klasser
Alle layout-klasser er prefikset med 'layout-'. Dette sikrer at det ikke blir noen konflikter med andre CSS-klasser. Vi kan ha en CSS-klasse som heter layout-content uten at denne kommer i konflikt med en annen CSS-klasse som heter content.

Det spesielle med layout-CSS-kode er at de ikke trenger en rotkontainer slik det er beskrevet over, siden layouten allerede er prefikset med 'layout-' og vi er sikre på å unngå navnekollisjon.
