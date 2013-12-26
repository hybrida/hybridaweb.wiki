Under arbeid.

Se for øvrig  [[ guiden på Wikien til Ubuntu | http://help.ubuntu.com/community/ApacheMySQLPHP  ]] .

# Lamp og phpmyadmin- Installer lamp

    sudo apt-get install tasksel
    sudo tasksel install lamp-server
    #Du må skrive inn brukernavn og passord du velger her igjen når du installerer phpmyadmin. Ikke velg noe alt for kryptisk.

- Installer phpmyadmin

    sudo apt-get install phpmyadmin

Om du roter til passordet til mysql, er det enkleste å fjerne hele driten. Men da må du spesielt slette databasefilene!

    #tasksel installerer flere filer som har med mysql å gjøre
    sudo apt-get purge mysql-*
    #pass på så du ikke trykker enter for tidlig her.
    sudo rm -rf /var/lib/mysql

- Restart, og forhåpentligvis peker http://localhost/phpmyadmin til phpmyadmin!

# Prosjektet
## Autentisering
- lag et nøkkelpar. Legg til passphrase om du vil. Jeg gidder ikke.

    ssh-keygen

- kopiér innholdet i ~/.ssh/id_rsa.pub til en pastebin

    gedit ~/.ssh/id_rsa.pub
    ctrl+a
    ctrl+c
    ...

- Send Sigurd eller Teodor en link til nevnte pastebin

## Klon repo
- Gå til der du vil ha filene

    cd ~
    mkdir vcs
    cd vcs

- Klon repo. Om du får spørsmål om brukernavn og passord, er det problemer med nøklene. Om du vil at mappa med prosjektet

    sudo apt-get install git
    git@hybrida.no:dev.git

- La prosjektet kjøre

    cd dev
    chmod 777 assets/ protected/runtime

# Sette opp url og rotSe [[apache]]

# Last modsURL-er fungerer ikke ut av boksen. Til dette trenger apache å laste modifikasjonen **rewrite**. For å aktivere denne må man linke til den fra mods-enabled:

    cd /etc/apache2/mods-enabled
    sudo ln -sv ../mods-available/rewrite.load

Restart apache, så skal alt være i orden!

    sudo service apache2 restart
