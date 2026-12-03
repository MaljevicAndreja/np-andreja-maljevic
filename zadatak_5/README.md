# Zadatak 5 – Optimizacija i skaliranje

## Opis zadatka

Za ovaj zadatak odabrala sam Monte Carlo simulaciju za približno izračunavanje broja π, koju smo prethodno obrađivali na vježbama.

Cilj zadatka je pronalaženje uskog grla u programu, optimizacija postojećeg koda i skaliranje na veći skup podataka pomoću Dask biblioteke, uz očuvanje tačnosti rezultata.

## Korišćene tehnologije

- Python 3.13.3
- NumPy
- Numba
- Dask
- Matplotlib
- Pytest
- timeit i cProfile

Mjerenja su izvršena lokalno na MacBook Air M1 računaru.

## 1. Profilisanje

Za početno mjerenje korišćen je timeit, dok je za pronalaženje uskog grla korišćen cProfile.

Za milion tačaka dobijeni su sljedeći rezultati:

- Prosječno vrijeme izvršavanja: 0.2576 s
- Vrijeme izvršavanja profilisane funkcije: 0.269 s
- Procijenjena vrijednost π: 3.142436

Profilisanje je pokazalo da se gotovo cjelokupno vrijeme izvršavanja troši unutar funkcije `monte_carlo_python`, koja koristi običnu Python petlju za obradu podataka.

## 2. Optimizacija

Implementirane su tri verzije algoritma:

- Python – početna implementacija pomoću petlje.
- NumPy – vektorizovana obrada podataka.
- Numba – kompajliranje numeričke funkcije pomoću dekoratora `@njit`.

Sve tri verzije koriste iste ulazne podatke, generisane pomoću fiksnog seed-a, kako bi rezultati mogli pravilno da se uporede.

Prvi poziv Numba funkcije nije uključen u mjerenje zbog vremena potrebnog za kompajliranje.

### Rezultati za 1.000.000 tačaka

| Metoda | Vrijeme (s) | Rezultat π | Ubrzanje |
|---|---:|---:|---:|
| Python | 0.231846 | 3.142436 | 1.00x |
| NumPy | 0.002762 | 3.142436 | 83.93x |
| Numba | 0.000876 | 3.142436 | 264.79x |

![Grafik ubrzanja](ubrzanje.png)

Najbolje rezultate ostvarila je Numba, koja je približno 265 puta brža od početne implementacije. Obje optimizovane verzije premašile su zahtijevano ubrzanje od najmanje pet puta.

## 3. Skaliranje pomoću Dask-a

Za skaliranje je broj tačaka povećan na 10 miliona. Podaci su podijeljeni na djelove od po 500.000 tačaka.

Korišćen je lokalni Dask scheduler sa jednom, dvije i četiri radne niti.

### Rezultati za 10.000.000 tačaka

| Metoda | Vrijeme (s) | Ubrzanje u odnosu na Python |
|---|---:|---:|
| Python | 2.499160 | 1.00x |
| NumPy | 0.028174 | 88.71x |
| Dask – 1 radnik | 0.086492 | 28.89x |
| Dask – 2 radnika | 0.016574 | 150.78x |
| Dask – 4 radnika | 0.016399 | 152.40x |

Dobijena vrijednost π iznosi 3.141304.

![Dask skaliranje](dask_skaliranje.png)

Najveća razlika u vremenu izvršavanja primijećena je pri prelasku sa jednog na dva radnika. Povećanje broja radnika sa dva na četiri nije dovelo do značajnog dodatnog ubrzanja.

Na rezultate mogu uticati početni troškovi izvršavanja, keširanje, raspoloživi hardverski resursi i način raspodjele zadataka. Zbog toga izmjereno ubrzanje nije moguće pripisati isključivo paralelizaciji.

## 4. Testiranje

Pomoću biblioteke Pytest izvršeno je pet testova kojima se provjerava:

- ispravnost Python implementacije;
- ispravnost NumPy implementacije;
- ispravnost Numba implementacije;
- jednakost rezultata različitih implementacija;
- preciznost Monte Carlo simulacije.

Rezultat testiranja:

`5 passed in 0.86s`

Dodatno je u skripti za skaliranje provjerena jednakost rezultata Dask i NumPy implementacije.

## 5. Pokretanje projekta

Komande se izvršavaju iz glavnog direktorijuma repozitorijuma.

Instalacija biblioteka:

`python -m pip install -r zadatak_5/requirements.txt`

Profilisanje:

`python -m zadatak_5.profilisanje`

Mjerenje performansi:

`python -m zadatak_5.benchmark`

Dask skaliranje:

`python -m zadatak_5.skaliranje`

Generisanje grafikona:

`python -m zadatak_5.grafik`

Pokretanje testova:

`python -m pytest zadatak_5 -v`

Grafikoni prikazuju sačuvane rezultate mjerenja izvršenih na mom računaru. Ponovljena mjerenja mogu dati drugačije vrijednosti.

## 6. Zaključak

Kroz ovaj zadatak sam uočila koliko izbor načina implementacije može uticati na performanse programa, čak i kada se koristi isti algoritam.

NumPy omogućava jednostavnu optimizaciju zamjenom Python petlji vektorskim operacijama, dok Numba dodatno ubrzava izvršavanje kompajliranjem numeričkog koda.

Dask omogućava podjelu većeg skupa podataka na manje djelove i njihovu paralelnu obradu. Međutim, rezultati pokazuju da povećanje broja radnika ne mora uvijek dovesti do proporcionalnog ubrzanja, što je povezano i sa ograničenjima opisanim Amdahlovim zakonom.

Zahtjev zadatka za ubrzanje od najmanje pet puta je ispunjen, uz očuvanje tačnosti rezultata.

## 7. Korišćenje AI asistenta

ChatGPT je korišćen kao podrška pri strukturiranju projekta, implementaciji pojedinih funkcionalnosti i objašnjenju rezultata. Sva mjerenja i testiranja izvršila sam lokalno na svom računaru.

