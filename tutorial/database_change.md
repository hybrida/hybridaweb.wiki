For å legge til ny funksjonalitet må man som oftest endre på databasen. For at alle skal kunne bruke samme databaseskjema og ha rask tilgang på siste versjon har vi lagt noen databasefiler inn i versjonskontroll.

= Structure

**Structure.sql** inneholder sql-kode får å lage alle tabellene.

= Data

**data.sql** inneholder sql-kode for å putte innhold inn i tabellene


= Hvordan oppdatere databasen

Det beste er om du først gjør endringen lokalt. Du endrer din egen database, endrer egen php-kode og sjekker at alt fungerer.

Etter at dette er gjort går du inn på http://hybrida.no/phpmyadmin og gjør de samme databaseendringene som du gjorde lokalt på hybrida_dev slik at databaseskjemaet er korrekt/nytt på hybrida_dev.

* Gå tilbake til forsiden på phpmyadmin.
* Klikk **Export** fra hovedmenyen
* I venstre marg, velg **hybrida_dev** som database og **SQL** som eksport-metode.
* I høyre del velg

  [ ] Comments
  [ ] Enclose export in transaction
  [*] Disable foreign key checks
  ...
  [*] Structure
  ...
  [ ] Data

* I nederste del velg **Save as file** og lagre filen som **www/db/structure.sql**
* Deretter, i høyre del, velg

  [ ] Structure
  ...
  [*] Data

* I nederste del velg **Save as file** og lagre filen som **www/db/data.sql**


Den siste filen (data.sql) inneholder en feil. Rediger filen og fjern den linjen som lager en ny database

  CREATE DATABASE...

Når denne linjen er fjernet har du oppdatert databasefilene!!

For å sjekke at alt gikk greit, gå til http://localhost/dev/update for å oppdatere databasen din.

Hvis internettsiden fungerer bra etter dette, og hvis koden din, og alle enhetstester, fortsatt kjører kan du committe endringene du har gjort.