Git er et versjonskontroll-system som webkom bruker for å holde styr på koden.
Dette systemet gjør det enkelt for mange folk å arbeide med det samme prosjektet
uten at det oppstår konflikter.

Installasjon
============

Windows
-------

Installer SourceTree fra [[http://www.sourcetreeapp.com/]]

Linux
-----

Bruke pakkebehandleren til å installere git. Er du usikker på hvordan dette
gjøres, søk på internett etter hvordan man installerer programmer for din linux-
distribusjon. Dette er vanligvis veldig enkelt.

Mac
---

Installer SourceTree fra [[http://www.sourcetreeapp.com/]]


Instillinger
============

Åpne en terminal. I SourceTree er det en knapp der det står Terminal. Trykk på
denne. På linux åpner man en terminal på vanlig måte

Der har jeg skrevet inn haketegn slik som <Ditt Navn>, skal du ikke ta med
haketegnene når du skriver inn kommandoene. Eksempelvis kan **<Ditt Navn>**
byttes ut med **Ola Nordmann**. Hermetegn (" og ') skal være med.

Brukernavn og epost
-------------------


Skriv inn

      git config --global user.name "<Ditt Ekte Navn>"
      git config --global user.email "<brukernavn@stud.ntnu.no>"


Farger i terminalen
-------------------

      git config --global color.ui true


Pager
-----

Dette gjør at man lettere kan scrolle når man ser på lange differ. For å gå ut
av skrolleprogrammet skriver du **q** i terminalen.

Hvis du bruker Windows må du bytte ut **less -FSRX** med **more**

      git config --global core.pager "less -FSRX"



Merge-verktøy
--------------

Dette er verktøyet som man bruker når man merger endringer. La oss si at både
Kari og Ola har endret samme fil. Da er man nødt til å flette sammen de to
endringene. Det er dette som kalles merging.

      git config --global merge.tool kdiff3

I bruk
======

Det er veldig lurt å investere litt tid i å lære seg å bruke git. Webkom kjører
av og til kurs i git og [[yii]] slik at man kommer igang. Ellers finnes det
masse bra informasjon på internett. To gode sider er

* [[http://try.github.io]]
* [[http://git-scm.com/book]]

Den første linken anbefales på det sterkeste.
