
# BrzaKorpa – plan obrade podataka

Kompanija BrzaKorpa svakog dana dobija fajlove sa podacima o dostavama. Pored njih, povremeno dobija i fajlove sa podacima o zonama dostave i kurirskim službama.

Podaci će se obrađivati kroz tri sloja: Bronze, Silver i Gold.

Svaki sloj ima svoju ulogu. U prvom čuvamo podatke onako kako smo ih dobili, u drugom ih sređujemo, a u trećem pravimo tabele koje ćemo koristiti za analizu i izveštaje.

Tok obrade:
Fajlovi → Bronze → Silver → Gold → Izveštaji

## 1. Bronze sloj
U ovom sloju čuvamo sve podatke koje dobijemo, bez menjanja njihovog sadržaja. Na taj način uvek imamo originalne podatke ako kasnije bude potrebno da nešto proverimo ili ponovimo obradu.

Podaci dolaze iz nekoliko fajlova:

| Podaci | Format | Bronze tabela |
|---|---|---|
| Dnevne dostave | CSV | `raw.dostave` |
| Zone dostave | JSON | `raw.zone_dostave` |
| Dodatne zone | CSV | `raw.zone_dostave_dodatak` |
| Kurirske službe | JSON | `raw.kurirske_sluzbe` |

Svi fajlovi se nalaze u folderu `workspace.raw.fajlovi`. Za njihovo učitavanje koristimo `read_files`.

Dnevne fajlove sa dostavama spajamo u jednu tabelu, dok ostale fajlove učitavamo odvojeno.

Dodajemo i dve nove kolone:

- `izvorni_fajl` – pokazuje iz kog fajla je podatak preuzet.
- `datum_ucitavanja` – pokazuje kada je podatak učitan.

U ovom sloju ne brišemo duplikate i ne menjamo pogrešne vrednosti. Na primer, cena dostave ostaje tekst jer se u nekim fajlovima decimalni brojevi zapisuju sa zarezom umesto sa tačkom.

## 2. Silver sloj 

U ovom sloju sređujemo podatke kako bi mogli pravilno da se koriste u daljoj analizi.

Kod tabele sa dostavama planirano je da:

- uklonimo kolone koje smo dodali prilikom učitavanja, jer nam više nisu potrebne;
- uklonimo duplirane redove;
- uklonimo dostave koje imaju nula paketa;
- uklonimo dostave sa negativnom cenom;
- proverimo udaljenost i uklonimo vrednosti koje nisu realne (nula, negativne vrednosti ili udaljenosti veće od 100);
- uklonimo dostave kod kojih je vreme predaje pre vremena preuzimanja.

Pored toga, radićemo i nekoliko izmena:

- Cenu dostave pretvaramo iz teksta u broj, tako što decimalni zarez menjamo tačkom.
- Dodajemo kolonu `trajanje_min`, koja pokazuje koliko je minuta prošlo od preuzimanja do predaje dostave.
- Vrednosti koje nedostaju ostavljamo prazne, umesto da ih popunjavamo proizvoljnim podacima.

Sređujemo i podatke o zonama i kurirskim službama.

Podatke o zonama iz dva fajla spajamo u jednu tabelu `refined.zone_dostave`. Pošto kolone nisu istim redosledom u oba fajla, povezujemo ih prema nazivima kolona.

Podaci o kurirskim službama čuvaju se u tabeli `refined.kurirske_sluzbe`. Tu se nalaze ID službe, njen naziv i vreme koje je obećano za dostavu.

## 3. Gold sloj 

U ovom sloju pravimo tabele koje će nam pomoći da lakše pratimo poslovanje kompanije. Podaci su već sređeni i grupisani, tako da ne moramo svaki put da obrađujemo sve pojedinačne dostave.

Planirane su dve tabele.

### 3.1. Dostave po danu i regionu

Naziv tabele: `gold.dostave_po_danu_regionu`

Ova tabela prikazuje koliko je dostava obavljeno svakog dana u određenom regionu.

Sadrži:

- dan;
- region;
- broj dostava;
- ukupnu vrednost porudžbina;
- ukupnu cenu dostava;
- prosečno trajanje dostave.

Pomoću nje možemo da vidimo koji regioni imaju najviše dostava, koliko iznose ukupne vrednosti porudžbina i koliko dostave prosečno traju.

Takođe možemo da primetimo ako je nekog dana broj dostava bio neuobičajeno mali ili veliki.

Jedan red u tabeli predstavlja jedan dan u jednom regionu.

### 3.2. Kašnjenja po kurirskoj službi

Naziv tabele: `modeled.kasnjenja_po_sluzbi`

Ova tabela služi za praćenje kašnjenja kurirskih službi.

Sadrži:

- dan;
- region;
- naziv kurirske službe;
- ukupan broj dostava;
- broj dostava koje su kasnile.

Dostavu računamo kao zakasnelu ako je trajala duže od vremena koje je kurirska služba obećala.

Ako naiđemo na kurirsku službu koja ne postoji u našem spisku, nećemo izbaciti tu dostavu, već ćemo je označiti kao `Unknown`.

Procenat kašnjenja računamo naknadno, tako što broj zakasnelih dostava podelimo ukupnim brojem dostava.

Ova tabela nam pomaže da vidimo koja kurirska služba najviše kasni i u kojim regionima ima najviše problema.

Jedan red predstavlja jednu kurirsku službu u jednom regionu za određeni dan.

## 4. Zašto smo izabrali ovakav način grupisanja podataka?

Za prvu Gold tabelu izabrali smo grupisanje po danu i regionu jer želimo da pratimo broj dostava i vrednost porudžbina za svaki dan i svaki region posebno.

Broj dostava i ukupne vrednosti možemo sabirati za više dana ili regiona. Kod prosečnog trajanja dostave moramo da vodimo računa da se prosek ponovo izračuna na osnovu ukupnog broja dostava, a ne da samo računamo prosek već izračunatih proseka.

Za drugu tabelu dodali smo i kurirsku službu kao dodatni kriterijum. Tako možemo da uporedimo rad različitih službi i vidimo koja od njih češće kasni.

U ovoj tabeli čuvamo broj svih dostava i broj zakasnelih dostava, a procenat računamo kada nam je potreban. To je važno jer tako možemo pravilno da izračunamo procenat kašnjenja za više dana ili regiona.

Ove dve Gold tabele mogu da se povežu preko dana i regiona, pa možemo zajedno da posmatramo ukupan broj dostava i broj kašnjenja.

U Silver sloju čuvamo podatke o svakoj dostavi posebno, dok su u Gold sloju podaci grupisani. Zbog toga je Gold sloj jednostavniji za korišćenje kada pravimo izveštaje.

## 5. Redosled obrade

Obrada podataka odvijaće se sledećim redom:

1. **Bronze:** Učitavamo sve fajlove i čuvamo originalne podatke.
2. **Silver:** Sređujemo podatke, uklanjamo duplikate i neispravne redove i pravimo potrebne izmene.
3. **Gold:** Pravimo dve tabele koje ćemo koristiti za analizu dostava i kašnjenja.
4. **Provera:** Proveravamo poslednji učitani fajl. Ako ima više od 3000 redova, potrebno je da se pojavi upozorenje.

Na ovaj način podaci prolaze kroz nekoliko koraka dok ne dobijemo sređene tabele koje možemo da koristimo za praćenje dostava, kurirskih službi i poslovanja kompanije BrzaKorpa.
