# Sette opp en ny virtual host
En virtual host gir mulighet for å vise flere nettsteder fra toppurler. Et eksempel på et slikt toppurl er http://localhost. Et eksempel på noe som ikke er en toppurl er http://localhost/test. Etter at man har installert apache, f.eks gjennom wamp, har man kun **en** virtuell host, og denne er http://localhost.

Mange nettsider, deriblant hybridaweb, krever at siden vises på ett toppdomene. Det vil si at hvis hybridaweb ligger under urlen http://localhost/hybrida, vil ikke alt fungere. den må ligge på f.eks http://hybrida.no, http://hyb.local/ og lignende.

I dette eksempelet skal vi lage en ny toppurl som skal peke til en nettside som er lagret lokalt på vår pc. Det er antatt at denne nye nettsiden ligger på plass /var/www/nytt-nettsted. Vi vil at denne nettsiden skal vises på http://nytt-nettsted.com. På din pc må denne adressene naturligvis byttes ut.

## Legge til ny nettadresse i hosts
Først må vi si at den nye urlen tilhører vår pc. For eksempel når vi går inn på http://google.com kobles pcen vår opp mot en server i USA. For å fortelle at en url skal peke til vår egen pc må vi endre på en fil som heter hosts.

På linux ligger denne filen på ///etc/hosts//.

Åpne en terminal og skriv

    sudo nano /etc/hosts

Legg så til linjen

    127.0.0.1  nytt-nettsted.com

Denne linjen sier at urlen nytt-nettsted.com skal være et alias for 127.0.0.1. IPadressen 127.0.0.1 er ipadressen til din pc.

Lagre filen ved å trykke **CTRL+x** og følg instruksjonene

Hvis du nå går inn på nettsiden http://nytt-nettsted.com så skjer det antagelig noe. Nettsiden som vises kommer i alle fall fra **din** pc!

## Legge til ny virtualhost i apache
Nå må vi fortelle apache at http://nytt-nettsted.com skal hentes fra /var/www/nytt-nettsted

### Virtualhost på arch linux (webkomOS)
Åpne en terminal og skriv

    sudo nano /etc/httpd/conf/extra/httpd-vhosts.conf

Skriv inn følgende helt nederst.

    <VirtualHost *:80>
        DocumentRoot "/var/www/nytt-nettsted"
        ServerName nytt-nettsted.com
    </VirtualHost>

lagre filen

Restart apache ved kjøre denne kommandoen

    sudo systemctl restart httpd

Da skal alt være oppe og kjøre


### Virtualhost på ubuntu (eller debian eller linux mint)
Åpne en terminal og skriv

    cd /etc/apache2/sites-available
    sudo nano nytt-nettsted

Skriv inn følgende info:

    <VirtualHost *:80>
        DocumentRoot "/var/www/nytt-nettsted"
        ServerName nytt-nettsted.com
    </VirtualHost>


Lagre filen

Nå har vi laget en ny fil. Nå må vi få apache til å lese av denne filen under oppstart. Det gjør vi ved å symlinke filen fra sites-enabled

    cd /etc/apache/sites-enabled
    sudo ln -sv ../sites-available/nytt-nettsted

Nå skal det bare være å restarte apache, så skal alt være oppe og går.

    sudo service apache2 restart


## Feilkilder
Hvis du fortsatt ser

> It works!
> This is the default web page for this server.
> The web server software is running but no content has been added, yet.

sjekk om nettleseren ikke er litt for aktiv med caching. Chrome/Chromium: ctrl+r for å reloade //alt//.
