Det finnes nå to systemer for å sjekke tilganger, **Gatekeeper** og **rbac**.


# RBAC (Role based access controll)
RBAC tar hånd om hva en bruker har lov til å gjøre.
Hvis du har lov til å lage nyheter er det fordi du matcher en oppføring i rbac-systemet.

Dette har vi ikke laget selv og er beskrevet i lenkene nedenfor:
[[http://www.yiiframework.com/doc/guide/1.1/en/topics.auth]]
[[http://www.yiiframework.com/wiki/136/getting-to-understand-hierarchical-rbac-scheme/]]

# Gatekeeper
Dette dokumentet er basert på koden i rDa0063e9700c3e44858442e6169dbbfaa6b08bb1f

Gatekeeper sjekker om brukere har tilgang til forskjellige artikler og nyheter.
Om du ikke får meldt deg på en bedpress fordi du går et årstrinn for lavt er det Gatekeeper som gjør denne testen.

## API
### Boolean hasPostAccess($type, $id)
    // For å sjekke om du har lov til å se nyhet nr. 17
    Yii::app()->gatekeeper->hasPostAccess('news', 17);

    // for å sjekke om du har lov til å se artikkel nr. 62
    Yii::app()->gatekeeper->hasPostAccess('article', 62);


### Boolean hasGroupAccess($groupID)

    //For å sjekke om du har tilgang til webkom (tror jeg)
    Yii::app()->gatekeeper->hasGroupAccess(55);


## Detaljer
Tilganger til hver post lagres i databasen som en liste med tilgangsIDer. Denne listen ligger lagret i databasetabellen access_relations(id, access, type, super_id).
Type og id refererer til en post (f.eks 'news', 17). access er en tilgangsID, super_id kommer jeg tilbake til.


Disse IDene har forskjellig betydning utifra hvilket intervall de ligger i.

* 0-999: Generelt
* 1000-1999: Kjønn
* 2000-2999: Avgangsår
* 3000-3999: Spesialisering
* 4000-4999: Grupper

### Generelt
* 2: En bruker må være innlogget
* 3: En bruker må ha betalt medlemkontigenten (være fullverdig medlem)

### Kjønn
Dette er veldig merkelig, men vi har altså støtte for opptil 1000 forskjellige kjønn.

* 1001: MALE
* 1002: FEMALE

### Avgangsår
* 2015: Brukeren må ha avgangsår 2015

### Spesialisering
3000 + spesialiseringsID

* 3001: Brukeren må gå linjen Geomatikk (Geomatikk har spesialiseringsID 1)

### Grupper
4000 + gruppeID

* 4055: Må være medlem av webkom. Tidligere medlemmer gjelds ikke.

### Sammensetningene
Det er sammensetningene av disse IDene som er interessante. Mellom IDer fra samme intervall gjelder en **ELLER**-relasjon. Mellom IDer fra forskjellige intervaller er det en **OG**-relasjon.

**Eksempel**
('news', 17) har følgende tilgangsIDer: 2014, 2015, 3001, 4055, 4057
Dette betyr

    (2014 ELLER 2015) AND (3001) AND (4055 ELLER 4057)


#### super_id
Sålangt har løsningen to mangler. Den første er at man ikke kan ha OG-relasjoner innad i et intervall. Dette gir sjelden menining.
Den viktigste er at man ikke kan ha ELLER-relasjoner mellom to intervaller. Det er ikke mulig å spørre om 1.- 2. klassinger ELLER 3. - 5. klassinger geomatikk.

    ((2015 ELLER 2016)) ELLER ((2014 ELLER 2013 ELLER 2012) OG (3001))

Derfor finnes det noe som heter super_id. Dette er rett og slett for å kunne dele opp tilgangsIDer ytterligere. Uttrykket ovenfor kan lagres som

super_id: 0
2015, 2016
super_id: 1
2012, 2013, 2014, 3001
