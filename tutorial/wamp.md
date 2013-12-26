= Installering =

* Last ned WAMP fra [[http://www.wampserver.com/en| denne linken ]]. 
* Følg installasjons-instruksene. Pass på at windows-brannmuren tillater apache. 
* Skru av skype, da skype kan føre til at WAMP ikke fungerer. Skype kan trolig startes etter at wamp har startet. 
* Start opp WAMP
* Gå inn på [[http://localhost]] og se at det finnes en server der. 
* Standard installasjonsmappe for wamp er C:/wamp. Hvis wamp er installert her finnes det nå en '''www'''-mappe i C:/wamp/www. Dette er den webmappen. Det som ligger i denne mappen blir synlig på [[http://localhost/]]. Det er her du senere skal legge kildekoden til nettsiden.

= Instillinger

== PHP

* Venstreklikk på WAMP-notifikasjonen i nedre høyre hørne. 
* Velg PHP --> php.ini

=== short_open_tag

* søk etter short_open_tag og søk deg frem til du finner en linje som ikke starter på semikolon. 
* Istedenfor off, skriv on 

Med andre ord: 

  short_open_tag = On

=== openssl

let deg frem til en linje som ligner på

**;extension=php_openssl.dll**

* Fjern semicolon foran linjen.

* Lagre filen og gå ut av notepad.

== Apache

* Venstreklikk på WAMP-notifikasjon-ikonet 
* Velg Apache -> http.conf 
* Søk deg frem til mod_rewrite. (#LoadModule rewrite_module modules/mod_rewrite.so) 
* Fjern #-tag foran linjen. (LoadModule rewrite_module modules/mod_rewrite.so) 

Restart WAMP ved å klikke på WAMP-notifikasjones-ikonet og velg restart
