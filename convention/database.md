= Navn på tabeller skal skrives med underscore mellom hvert ord:

* quiz_event
* access_relations

= Navn på kolonnene i tabeller skal skrives med camelCase

* userId
* quizTeamId

= Fremmednøkler burde ha navn etter hvilken tabell den går til:

* userId går til user/id
* quizTeamId går til quiz_team/id

Før vi kan legge til en fremmednøkkel, må både kolonnen vi refererer fra og til være indeksert. Sånn gjøres det i phpMyAdmin:

# Legge til indekser på kolonnen i begge tabellene
 # Trykk **indeks** (eventuelt mer -> indeks) for valgt kolonne
# Legge til fremmednøkkel
 # Trykk **relasjonsvisning**
 # For kolonnen som skal referere til en annen, velg hviklen den skal referere til
 # Velg **ON DELETE RESTRICT** og **ON UPDATE RESTRICT**. Dette gjør at man får en advarsel dersom man prøver å fjerne en bruker når det fremdeles er data som refererer til brukeren