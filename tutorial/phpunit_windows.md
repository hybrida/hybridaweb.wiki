# Legg til PHP i PATH

Det første som må gjøres er å legge php til PATH-variablen. Dette er for å kunne bruke php-kommandoen i cmd.exe

Dette gjøres slik:

* Høreklikk på "Min Datamaskin" og vel "Properties"
* I margen til høyre, klikk på advanced system settings
* Nederst til venstre, klikk på Environment Variables
* I den nederste lista, gå ned til du finner PATH
* Dobbelklikk på denne linjen slik at du får opp to tekstfelt: Navn og verdi.
* Finn ut hvor du har installert php. Standard er i C:\wamp\bin\php\php5.3.13
* På slutten av linja i verdi-tekstfeltet, legg til en semikolon og skriv inn denne filstien.
* Klikk på OK og avslutt alle de andre åpne vinduene med OK.

Så skal vi teste at dette variabelen er lagt til. Åpne et nytt kommandovindu (cmd.exe)
Skriv inn **php --version**.
Den skal nå stå litt info om php-installasjonen.
Hvis du får beskjed om at kommandoen ikke finnes, snakk med @sighol.

# Installerer PEAR

Finn ut hvor du har installert wamp (Standard er C:\wamp). Fra nå av vil jeg kalle denne filstien for $WAMP.

Gå til http://pear.php.net/go-pear.phar. Lagre denne filen i $WAMP\bin\php\pear. Lag denne pear-mappen hvis den ikke finnes.

* Åpne et nytt kommandovindu i administrator-modus.
* Naviger frem til $WAMP\bin\php\pear ved å skrive **cd $WAMP\bin\php\pear**
* Skriv inn **dir** og trykk enter. Det burde nå være en liste der over alle filer i mappen, go-pear.phar burde være i denne listen.
* Skriv **php go-pear.phar**
* Trykk **ENTER** for å velge at du vil installere PEAR //system wide//.
* Skriv **12** og trykk **ENTER**
* Velg den mappen der hvor php er installert (Standard er $WAMP\bin\php\php5.3.13)
* Trykk **enter** tilslutt for å installere
* Når du får spørsmål om å endre php.ini, velg **Y** og trykk **ENTER**

Deretter må du legge til pear-filstilen som ENVIRONMENT VARIABLE. Akkurat som du gjorde i del 1 av denne guiden. Filstien du skal legge til er da $WAMP\bin\php\pear

Test på samme måte som du gjorde siste, ved å åpne et nytt kommandovindu og skriv inn **pear**. Det skal nå komme opp en lang liste med subkommandoer. Dette er bra

# Installer PHPUnit

Åpne et nytt kommandovindu i administrator modus.
Skriv inn disse kommandoene, en etter en og klikk **ENTER** etter hver av dem

* pear config-set auto_discover 1
* pear update-channels
* pear clear-cache // Om denne feiler, bare gå til neste punkt, ikke noe problem.
* pear install pear.phpunit.de/PHPUnit
* pear install pear.phpunit.de/DbUnit
* pear install --force pear.phpunit.de/PHPUnit_Selenium

PHPUnit er nå installert =)

# Legg PHPUnit til i Netbeans

* Lag et nytt prosjekt i netbeans (**PHP Application with existing sources**) og velg mappen **protected** som ligger i hybridaweb-mappa og klikk **Finish**
* Høyreklikk på det nye prosjektet og velg **Properties**
* I den første kategorien, velg Test Folder. Denne skal være ...protected/tests/unit
* Gå til PHPUnit-kategorien
* Velg **Use Bootstrap** og bruk .../protected/tests/bootstrap.php som filaddresse
* Velg **Use XML Configuration** og bruk .../protected/tests/phpunit.xml som filaddresse
* Gå ut av properties-vinduet ved å klikke på **OK**

* På hovedmenybaren klikk på **Tools** og velg **Options**
* Gå inn på PHP-fanen
* Gå inn på Unit Testing underfanen
* Skriv inn lokalisasjonen til phpunit.bat. Hos meg ligger den i C:\wamp\bin\php\pear\phpunit.bat
* Trykk **OK** for å lagre og gå ut.

# Test din PHPUnit-installasjon

* Åpne følgende fil i netbeans fra det prosjektet du nettop lagde: components/GateKeeper.php
* Bruk snarveien CTRL-F6
