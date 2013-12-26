# Info
Selv om pålogging til databasen begrenses til "localhost" i MySQL vil pålogging fra phpMyAdmin fremdeles godkjennes, dette fordi påloggingen vil skje på maskinen fra phpMyAdmin til MySQL. Dette er ikke alltid ønskelig oppførsel, og kan endres slik:

Dersom det er et ønske å begrense tilgang til login på phpmyadmin for gitte brukere, enten fra en, flere eller alle IP-adresser er dette mulig.
Det brukes nå på databasebrukerene:

    - hybrida_dev
    - www-data

Dette er brukere som har mye databasetilgang, og det er ikke utenkelig at disse passordene kan dukke opp et sted i kildekoden.

# How-To
Åpne filen:

    /etc/phpmyadmin/config.inc.php

Finn feltet:

    /* Authentication type */

Fyll ut dataverdiarrayaet

    $cfg['Servers'][$i]['AllowDeny']['rules'] = array(
	'deny www-data from all',
	'allow www-data from localhost',
	'deny hybrida_dev from all',
	'allow hybrida_dev from localhost',
    );

Med enten:

    'deny *brukernavn* from *ip-adresse*',  -> IP-adressen kan gis på formatet 10.10.10.0/24

eller:

    'deny *brukernavn* from all',
    'allow *brukernavn* from localhost',  -> *brukernavn* kan nå kun logge inn på phpmyadmin fra 127.0.0.1

Til slutt må man  [[ starte Apache på nytt | server/ninja/apache_restart ]] .
