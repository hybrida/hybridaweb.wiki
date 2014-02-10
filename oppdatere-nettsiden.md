# Logge inn på serveren

Først må du gå inn på serveren via ssh. Dette gjøres via ssh-kommandoen. Åpne en terminal og skriv
 
    ssh <brukernavn>@hybrida.no

Bytt ut <brukernavn> med ditt brukernavn.

# Logge inn med git-brukeren

Deretter må du logge inn som **git**-brukeren på serveren. Dette har med filrettigheter å gjøre, hvis du er logget inn som <brukernavn> og lager en ny fil, så vil ikke **git**-brukeren ha lov til å endre den filen. For å komme rundt denne begrensningen sier vi at alle endringer i www-mappa på serveren skal gjøres som git-brukeren. For å logge inn som git-brukeren skriv:

    sudo -u git zsh

Nå er du logget inn som git-brukeren. For å logge ut av denne, kan du skrive

    exit

eller trykke en CTRL-d

# Oppdatere databasen

Dette er noe man må tenke på. Det kan hende at noen har endret på databasen sin lokalt. Hvis du da oppdaterer server-filene, altså de filene som ligger i **/var/www/hybrida-prod**, så kan det hende du får en konflikt ved at databasen ikke er //synket// med server-filene.

Hvis du vet at dette kommer til å skje, må du være forberedt på å også endre databasen slik at blir //synket// igjen.

# Oppdatere serveren

Nå må du gå til den mappen der nettsiden ligger. Per 10. feb 2014 ligger denne i **/var/www/hybrida-prod**. For å gå til denne mappen skriver du inn

    cd /var/www/hybrida-prod

Nå er du inne i mappen. For å dobbeltsjekke kan du skrive inn

    pwd

Denne kommandoen burde returne den mappen du er i.

## Sjekk at alt er som det skal

Skriv inn

    git status

Hvis denne kommandoen sier at det er mange modifiserte filer kan det hende at dette må taes hånd om først.

For å oppdatere, skriv:

    prod-update

Dette scriptet ligger i **/home/git/bin/**. Det dette skriptet gjør er å puller fra master-branchen her på github, og så oppdatere css-en.

