Mercurial er et versjons-håndterings-verktøy som webkom bruker får å holde styr på koden.
Dette systemet gjør det enkelt for mange folk å arbeide med det samme prosjektet uten at det oppstår konflikter


# Installasjon
## TortoiseHg [ Windows | Linux ]
 [[ Last ned herfra  | http://tortoisehg.bitbucket.org/  ]]

 [[ Manual / Tutorial  | http://tortoisehg.bitbucket.org/manual/1.1/quick.html  ]]

### Legg inn brukernavn
* Start **TortoiseHG**
* Trykk på **File** -> **Settings** for å åpne instillingsvinduet
* I listen til venstre, trykk på **Commit**. På den høyre delen av vinduet skal det nå stå et **brukernavn**-felt
* I brukernavn-feltet, skriv navnet ditt etterfulgt av mailen din slik:

    Sigurd Holsen <sighol@gmail.com>

Bruk samme epost som dere har registrert på proj.hybrida.no. Hvis du er ny høsten 2012 er dette studmailadressen

* Trykk på OK

## SourceTree [ Mac ]
 [[ Last ned herfra | http://www.sourcetreeapp.com/  ]]

Oversikt kan sees på linken under:
[[http://www.youtube.com/watch?v=lDUOvLE8T4o]]

### Legg inn brukernavn
* Åpne terminalen
* kjør kommandoen: ** nano ~/.hgrc**
* Skriv inn følgende tekst

    [ui]
    username = Sigurd Holsen <sigurhol@stud.ntnu.no>

Bruk samme epost som dere har registrert på proj.hybrida.no. Hvis du er ny høsten 2012 er dette studmailadressen

* Trykk på **CTRL-x** -> Skriv inn **y** og trykk **Enter** -> Trykk **Enter**

## Innstaller mercurial i kommandoprompten/terminalen
Det er anbefalt å ha installert SourcTree eller TortoiseHG fra før av.

På windows, åpne kommandoprompten,
På mac, åpne terminalen

Skriv inn **hg help** og trykk på **Enter**

Hvis du får opp hjelpetekst for mercurial, så er alt fint, hvis du ikke får opp noe hjelpetekst, Gå inn på [[ http://mercurial.selenic.com/ ]] og installer mercurial.
Dette er egentlig kun for at du skal kunne bruke mercurial i terminalen, men dette er utrolig kjekt og anbefales av vevsjef!

#Lær Mercurial
Det er sterkt anbefalt å gå gjennom de første sidene i den første mercurial-tutorialen.
Denne tutorialen går gjennom mercurial i sin reneste form med kommandoer og fungerer både på windows og på mac.

men det er enklest å følge med samtidig som man bruker et gui.

*  [[ God oppstart-tutorial | http://hginit.com/ ]]
*  [[ Svært grundig gjennomgang | http://hgbook.red-bean.com/read/ ]]

# Kort oppsumering
* **Repo:** kildebrønn, repository
* **Clone:** Hente et repo fra en destinasjon til din maskin
* **Update:** Oppdater arbeidsområde til valgte revisjon. Brukes f.eks for å oppdatere til siste revisjon etter å ha gjort en **pull**.
* **Commit:** Lager en revisjon basert på nåværende arbeidsområde
* **Merge:** Fletter sammen to revisjoner. Brukes når repo har mer enn ett ''hode''
* **Push:** Flytter alle revisjoner fra lokalt repo til hovedrepoet.
* **Pull:** Flytter alle revisjoner fra hovedrepoet til lokalt repo.
