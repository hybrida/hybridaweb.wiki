Hvordan fikse nettsiden
=======================

Diverse server config
---------------------

Jeg har lagt til tormod, kevin og sighol i www-data-gruppa. 

    usermod -a -G www-data  {kevin,sighol,tormod,ivar}

Det samme kan gjøres ved å legge de til i */etc/group*

Deretter kjørte jeg 

    sudo chown :www-data -R /var/www/html

for å endre rettigheter i mappen.

PHP.ini
-------

### Finn php.ini ###

Åpne index.php-filen.

Skriv

    phpinfo();
    return;

Da får du masse nyttig informasjon når du ser på nettsiden. Deriblant hvor php
.ini-filen ligger! Den burde ligge under */etc/php* eller */etc/apache2* eller
*/etc/httpd*.

Rediger denne filen.

Skru på display_errors. Sett fra *Off* til *On*.
Skru på short_open_tag. Sett fra *Off* til *On*.

restart apache
   
    service apache2 restart

Routing
-------

Vi må tillate allowOverride (eller noe) i apache-configen.

Endrer på filen: */etc/apache2/sites-enabled/000-default.conf*

Du må legge til 

    <Directory /var/www/html>
         AllowOverride all
    </Directory>

innenfor *<VirtualHost>*-taggen.

Enable PHP extensions
---------------------

Installer php5-curl.

    sudo apt-get install php5-curl

Dette lager en fil i /etc/php5/mods-available som heter *curl.ini*.

Gå til /etc/php5/apache2/conf.d

Kjør

    sudo ln -sv ../../mods-available/curl.ini


Deretter kjør

    sudo service apache2 restart

for å restarter apache2. Nå skal curl-extensionen være lagt til.


Fjerne Debugging
----------------

Gå inn i *protected/config/main.php*.
Bytte fra *DEFINED(‘YII_DEBUG’, true)* til *DEFINED(‘YII_DEBUG’, false)*.

Minimisere CSS
--------------

Om du har vært på forsiden nå, så ser den sikkert ganske stygg ut. Ingen CSS er lastet inn. Problemet er at vi ikke har laget noen minimisert css-fil. Den minimiserte CSS-filen gjør at brukeren kun trenger å laster ned en fil for å hente stilsettingen for hele siden.

    cd css
    cat *.css > min.css

Da skal alt bli mye penere.
Husk at du må minimisere css hver gang en css-endring er gjort. Hadde man vært lur hadde man laget en git-hook for det slik at det skjedde for hver git checkout.




Sette opp Login
---------------

**Jeg endte opp med å endre på koden på nettsiden. Det var enklere og kanskje noe mer robust. Jeg tror fremgangsmåten nedenfor også ville fungert, men det er litt mer stress.**

Det første jeg gjør er at jeg tester hva som skjer når jeg logger inn på hybrida.no. Etter login ser jeg at jeg blir redirectet til login.hybrida.no. Denne siden er bestemt av innsidalogin. hybrida.no videresender til innsidaloing.riktig.url/?target=hybridaweb. Det vi har funnet ut av nå er at target=hybridaweb videresender til login.hybrida.no. Oppgaven blir nå å sette opp slik at login.hybrida.no godtar login fra innsida.

Akkurat nå gjør ikke login.hybrida.no noe. Dette er fordi det kun er en VirtualHost som er satt opp i apache. login.hybrida.no sender derfor til samme sted som hybrida.no. URLen er (noe forkortet)

    http://login.hybrida.no/?data=authdom…

Siden *login.hybrida.no* peker samme sted som hybrida.no, får vi dermed forsiden en gang til.

Sette opp VirtualHost
Gå inn i følgende mappe: */etc/apache2/sites-available*. Denne mappen inneholder alle virtualhosts. For å aktivere en virtualhost lager vi en soft-link fra en fil i denne mappen til */etc/apache2/sites-enabled*. Etter å ha restartet apache skal den ny virtualhosten være aktivert.

La oss først starte med å kopiere en fungerende VirtualHost.

    cp 000-default.conf 000-login.conf

Neste steg er å redigere den nye conf-filen:

   vim 000-login.conf

Den nye konfigurasjonen skal peke til login.hybrida.no. Vi legger til følgende linje etter “DocumentRoot”. 

    ServerName login.hybrida.no
