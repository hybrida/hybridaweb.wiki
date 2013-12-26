Det tar mye tid å sette opp hele systemet på egen pc. Derfor har jeg laget en virtuell maskin som inneholder alt som skal til for å programmere i webkom. Om man skal designe så trenger man i tillegg kanskje diverse Adobe-programmer, og dette er ikke med.

= Installasjon

Last ned VirtualBox fra [[http://www.oracle.com/technetwork/server-storage/virtualbox/downloads/index.html]]

Installer VirtualBox.


Spør Sigurd


= Konfigurasjon

Det et bittelitt konfigurasjon som trengs før alt er på plass.

== Public og private key

Dette må til for å kunne koble deg til serveren vår. Grunnen til at alle må gjøre dette er for at jeg ikke ønsker at alle skal ha samme nøkler.

* Trykk på **Applications Menu** nederst til venstre for å åpne menyen.
* Trykk på **Terminal Emulator**.
* Skriv inn //webkom-keygen// og trykk **Enter**-tasten. Følg instruksjonene på skjermen.

== Brukernavn i mercurial

* Åpne terminalen igjen.
* Skriv inn 

  gedit ~/.hgrc

På andre linje står det noe om fornavn, etternavn og brukernavn. Erstatt dette med riktige verdier og fjern **#**-en som står fremst. **Eksempel:**

  username = Ola Nordmann <nordmann@stud.ntnu.no>

Lagre og lukk
