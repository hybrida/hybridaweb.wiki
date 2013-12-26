Sommeren 2013 krasjet den ene disken på appletini. Har derfor gjort litt for å få hybrida.no til å fungere på b52-siden.

Dette er det som må gjøres for å fjerne alt Sigurd-hack for å få det til:


= /etc/apache2/sites-available

Slett default. bytt navn på default.before-sommer-c.... tilbake til default
restart


= database

slett brukeren www-data-temp
slett databasen hybrida