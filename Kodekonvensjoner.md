# Hvorfor dette er viktig
Det har blitt stadig vanligere å bruker et IDE for å formatere koden.
Hvis man bruker et IDE til å formatere og folk bruker forskjellig konvensjoner (innstillingene for formatering er forskjellig) vil man ende opp med å endre deler av koden som ikke gjelder det man holder på med. Når man så committer og pusher i versjonshåndteringssystemet( mercurial i vårt tilfelle) vil det stå at man har endret på linjer som man egentlig ikke har rørt. Dette skaper tull.

Det vil også gi et mer helhetlig bilde av koden om alle følger de samme standardene slik at alle kjenner seg igjen i koden. Koden er i utvikling og det er ikke sikkert det er du som vil gjøre neste endring til kildefilen. Derfor er det viktig at koden er **så lesbar og lett forståelig som mulig**.

Alle disse retningslinjene er hentet fra boka  [[ Clean Code | http://www.amazon.com/Clean-Code-Handbook-Software-Craftsmanship/dp/0132350882  ]]

# Gode variabelnavn
Det er veldig viktig å ha gode variabelnavn. Gode variabelnavn skal være beskrivende.

F.eks

      $s = 1000; // Sier ikke så mye
      $speedInMetersPerSecond = 1000; // Dette sier oss mye mer.


# Kommentarer
Kommentarer bør unngåes. Etterhvert som kode utvikler seg hender det ofte at kommentarer som hører til koden ikke utvikler seg like kjapt. De blir stående igjen med informasjon som ikke er riktig og kan gjøre stor skade. Det er også ofte man flytter rundt på kode og mister noen kommentarer i samme slengen. I all hovedsak: man kan ikke stole på kommentarer.

Hvis man støter på en kommentar man tror er missplassert eller som fører til mer forvirring enn til forståelse, bør kommentaren fjernes. Om man har gjort en feil kan man alltid hente tilbake kommentarer via source control (mercurial).

#  Småfunksjoner
Funksjoner skal være små.
Med små menes ca. 10 linjer og mindre, men dette kommer litt ann på.
Hvis en funksjon blir for stor bør den deles opp i flere små.

Ved å dele opp store funksjoner til mange små vil man **sette navn på ting**.
Dette vil gjøre det mye lettere for andre å forstå hva som har blitt gjort.

## Posisjonering av funksjoner: fra topp til bunn
Kode, som all annen tekst, leses fra topp til bunn. Da er det også naturlig at koden er slik skrevet at dette blir mulig. Funksjoner skal derfor være nærmest mulig der de først blir kalt. Det skal også stå slik at det er naturlig å lese nedover for å se hva som skjer.

F.eks

      public function play()  {
          $this->init();
          $movie = $this->getCurrentVideo();
          $this->runCommand("vlc" . $movie);
      }

      private function init() {
          // bla bla
      }

      public function getCurrentVideo() {
          return $this->currentVideo;
      }

      private function runCommand($command) {
          // Do magic
      }

# Blanke linjer
Det skal være ''en'' blank linje, og bare ''en'', før følgende elementer:

* Ny klasse
* Ny funksjon

Hvis det medfører økt lesbarhet kan man også skille variabelgrupper med en blank linje

Eks:

      class MyClass {

          public $var1;
          public $var2;
          private $var3;

          public function __construct() {
              $this->doThis();
              $this->doThat();
              $this->doThen();
          }

          private function doThis() {
              foreach ($ar as $key => $val) {
                  $this->doSomething();
              }
          }

          public function blaBla($var1, $var2 = null) {
              $this->var1 = $var1;
              if ($var2 != null) {
                  $this->var2 = $var2;
              }
          }

      }

# Brackets
Bracets skal alltid være på slutten av linjen:

**Korrekt**

      if (true) {
          // some code
      }

**Feil**

      counterexample
      if (true)
      {
          //some code
      }


#Avslutting av php-tags
PHP-tags skal aldri avsluttes for rene php-filer.
Dette er for eksempel slikt som kontrollere, komponenter og modeller.
Det som kan skje hvis avslutter php-tags er at white space kan lure seg inn på slutten.
Det som da skjer er at det lurer seg inn white space forand <html> taggen på siden.
Skjer dette vil man ikke kunne endre session-variabler eller sende ting i header sånn som en redirect
