= Sette opp server

Det første som må gjøres er å installere en server lokalt på din egen PC. For windows er det lettest å installere WAMP (Windows Apache Mysql Php). WAMP er en samling med programmer som er nok for å sette opp en server.

Den inneholder ''apache'' som er selve webserveren. Dette er trolig verdens mest populære webserver. Webserveren har ansvar for å ta imot forespørsler (f.eks at du ønsker å se innholdet på en internettside) og finner ut hvordan den skal få tak i svaret.

Mysql er en relasjonsdatabase som inneholder dataene (som nyheter, brukere o.s.v.)

Php er det programmeringsspråket som vi bruker.

For windows står forklaringen på installasjon her: [[tutorial/wamp | Wamp-tutorial]].

= Sikre autorisering mellom server og din arbeidspc

For å sikre autorisering mellom serveren der koden ligger og din pc bruker vi konseptet med privat og offentlig nøkkel. Man bruker et program til å lage en privat og en offentlig nøkkel. Den private nøkkelen skal være hemmmelig, mens den offentlige nøkkelen skal være tilgjengelig for alle. Konseptet er at den offentlige og den private nøkkelen er inverser av hverandre. Man kan kryptere en melding med en nøkkel for så å dekryptere med den andre nøkkelen.

== Autorisering på windows

* For å lage nøkkelparet bruker vi puttygen [[ http://www.chiark.greenend.org.uk/~sgtatham/putty/download.html | Last ned herfra]].
* Start programmet. Velg generer nytt nøkkelpar og lagre de hver for seg på et sikkert sted som f.eks i en mappe "ssh" i brukermappen din. f.eks pubkey.txt og privkey.txt
* Du er nå ferdig med å lage nøkkel og trenger da ikke lenger puttygen-programmet lenger.
* Last deretter ned pageant fra [[ http://www.chiark.greenend.org.uk/~sgtatham/putty/download.html | samme adresse]].
* pageant er et program som lar andre programmer hente nøklene.
* start pageant. Den starter ''stille'' så du må gå ned i notifikasjonshjørnet og klikke på ikonet.
* Velg add new key og velg deretter den private nøkkelen
* Gå inn på [[ http://pastebin.com ]], sleng inn din offentlige nøkkel, publiser og send linken til ''sighol@gmail.com''
* Når Vevssjef har lagt den offentlige nøkkelen inn i systemet er du klar for å gå til neste steg.


= Hente koden på prosjektet

Det antaes at du installerte wamp i C:\wamp

* Slett alt innhold i C:\wamp\www
* Start opp tortoiseHG.
* Velg Fil->Clone Repository
* Skriv inn: '''SOURCE: ''' ''ssh://hg@appletini.ivt.ntn.no/yii'' og '''DESTINATION:''' ''C:\wamp\www''
* Trykk clone


Hvis du bruker unix må du i tillegg gi apache-brukeren skrive-rettigheter i mappene ''protected/runtime'' og ''assets''.

F.eks

  lang=bash
  chmod 777 assets/ protected/runtime


= Sette opp databasen

* Gå inn på [[http://localhost/phpmyadmin http://localhost/phpmyadmin ]] ELLER klikk på WAMP-notifkasjonsikonet og velg localhost og deretter phpmyadmin 
* Trykk på ''importer'' (evt. mer &gt; importer) 
* Velg filen ''db.sql'' som ligger i ''db'' i www-mappen og trykk kjør. 
* Etter dette må du importere filen ''grant.sql'' fra samme mappe. 

Databasen skal nå være satt opp. Hvis det senere skulle komme noen databaseendringer, gå inn på [[ http://localhost/dev/update]] for å oppdatere.
