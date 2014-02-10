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

# Oppdatere serveren

Nå må du gå til den mappen der nettsiden ligger. Per 10. feb 2014 ligger denne i **/var/www/hybrida-prod**. For å gå til denne mappen skriver du inn

    cd