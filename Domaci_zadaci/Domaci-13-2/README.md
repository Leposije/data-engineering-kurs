# BrzaKorpa: pregled šema (katalog workspace)

## raw
Sirovi podaci, kakvi su stigli iz izvora, bez ikakvih izmena.
Očekujem: tabelu dostave (svi dnevni CSV fajlovi spojeni, uz kolonu izvorni_fajl),
zone_dostave, zone_dostave_dodatak i kurirske_sluzbe kao zasebne tabele.
Tipovi kolona mogu biti pogrešni (npr. delivery_fee je tekst zbog decimalnog zareza),
a mogu postojati i duplikati, NULL vrednosti i neispravni redovi.

## refined
Očišćeni podaci sa ispravnim tipovima.
Očekujem: dostave bez duplikata i neispravnih redova (package_count = 0, negativna cena,
neispravno rastojanje, predaja pre preuzimanja), sa DOUBLE cenom i kolonom trajanje_min;
zone_dostave (sve zone u jednoj tabeli) i kurirske_sluzbe.

## modeled
Agregirani podaci spremni za izveštaje i analizu.
Očekujem: dostave_po_danu (broj dostava i ukupna vrednost po danu) i
kasnjenja (broj dostava i procenat kasnih po regionu i kurirskoj službi).