
= Generelt =

Det skal brukes samme konvensjoner som i Yii-rammeverket og i java.

**Funksjoner, variabler**

* camelCase med liten forbokstav

**Klasser**

* CamelCase med stor forbokstav

== Views ==

Views skal ha gode navn som alt annet.
//MEN// hvis viewet kun brukes i forbindelse med //renderPartial// skal filnavnet starte med en underscore.
F.eks

  _menu.php

== Type og ID ==


Hvis en funksjon tar inn både type og id skal type de forekomme slike: type, id 

**Korrekt**

  function insert($type, $id, $content) {
      // some code
  }

**Feil**

  counterexample
  function insert($id, $type, $content) {
      // some code
  }

== Metoder ==

=== Navn på tester ===


Alle test-metoder skal være på formen: 

  function test_metode_scenario_forventning()

Forventning kan sløyfes hvis dette er trivielt
