
Det er ønskelig å følge en //agile// arbeidsflyt. Det vil si at vi hele tiden utvikler nye og fullstendige //features// samtidig som at alt skal testes med enhetstester (unit testing).

= Features =

For at vi skal komme oss fremover har vi en task-basert arbeidsflyt.
Dette vil si at vi først bestemmer //hva// som skal gjøres.
Alt som skal gjøres føres opp på denne prosjektsiden som tasks.
Etter at man har satt opp alle oppgavene bestemmes prioriteringene og det blir bestemt hva som skal gjøres først og til hvilken frist og hvem som skal gjøre hva.
Deretter starter man på en oppgave og gjøre den helt ferdig.
Med helt ferdig vil si at den er fullstendig og grundig testet.

Det er meningen at man gjør all testing lokalt før man commiter og pusher til repositoriet.
Det er helt greit å pushe ting til repositoriet som ikke fungerer, men dette må da fikses ved en senere anledning.


= Testdreven utvikling=

//Testdreven utvikling er dessverre håpløst med php på windows, så bruker du windows kan du gi opp.//

Det er mange gode grunner til å drive med test dreven utvikling.
Ved å skrive tester for programmene vet man at det funker.
Hvis man også endrer programkoden i etterkant (noe som er vanlig) kan man kjøre alle testene igjen og få en forsikring på at man ikke har ødelagt noe.
Testene vil også bli en slags dokumentasjon på hva koden skal gjøre.


== Hvordan ==

* Bestem designet til det som skal utvikles.
* Skriv en test og pass på at den feiler.
* Skriv akkurat nok programkode til at testen kjører.
* Refaktorer til det ser bra ut samtidig som man passer på at alle testene kjører.

Generelt ved å bruke MVC- (Model, View, Controller) struktur lønner det seg å lage feite modeller og tynne kontrollere.
Det vil si mest mulig av logikken i modellene.
Dette lønners seg blant annet fordi det er ofte lettere å lage tester for modellene enn kontrollerne.

== Teste Databasekall ==

Det jeg pleier å gjøre (kan hende det er galt) er å skrive en kort kode for å lage legge inn i databasen, for deretter å kjøre annen kode for å sjekke om det har blitt lagt inn.
Dette gjør at det ikke går ann å teste skriving og lesing til databasen hver for seg, men har ikke funnet en annen måte.
Se testene for NewsEventForm som eksempler
