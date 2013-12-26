For å legge til ny funksjonalitet må man som oftest endre på databasen. For at alle skal kunne bruke samme databaseskjema og ha rask tilgang på siste versjon har vi lagt noen databasefiler inn i versjonskontroll.

# Structure
**Structure.sql** inneholder sql-kode får å lage alle tabellene.

# Data
**data.sql** inneholder sql-kode for å putte innhold inn i tabellene


# Hvordan oppdatere databasen
Endre disse to filene. Når dere pusher en commit med databaseendringer til serveren vil databasen på serveren bli oppdatert automatisk.

For å oppdatere egen database, gå inn på [http://hyb.local/dev/update] eller skriv inn

    yiic update

i terminalen
