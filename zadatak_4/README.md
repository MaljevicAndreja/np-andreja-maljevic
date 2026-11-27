
# Mini projekat 3 – Testiran i obezbijeđen API

## Opis projekta

Projekat predstavlja REST API za obračun cijene hotelskih rezervacija, implementiran korišćenjem FastAPI frameworka.

API omogućava izračunavanje ukupne cijene rezervacije na osnovu broja noćenja, cijene noćenja i popusta.

## Endpointi

- POST /cijena – obračun ukupne cijene rezervacije.
- GET /health – provjera dostupnosti API-ja.

## Instalacija i pokretanje

Instalacija potrebnih biblioteka:

    python -m pip install -r zadatak_4/requirements.txt

Pokretanje aplikacije:

    python -m uvicorn zadatak_4.main:app --reload

Swagger dokumentacija dostupna je na adresi:

http://127.0.0.1:8000/docs

## Testiranje

Implementovano je 15 automatizovanih pytest testnih slučajeva koji obuhvataju:

- Ispravne ulazne podatke.
- Obračun cijene sa popustom i bez popusta.
- Granične vrijednosti.
- Negativne i nedozvoljene vrijednosti.
- Nedostajuće obavezne podatke.
- Provjeru dostupnosti API-ja.

Pokretanje testova:

    python -m pytest zadatak_4 -v

Rezultat: svih 15 testnih slučajeva uspješno je prošlo.

## Kvalitet koda

Za provjeru kvaliteta korišćeni su:

- Ruff – formatiranje i statička analiza koda.
- Mypy – provjera tipova u glavnom fajlu aplikacije.
- Pytest – automatizovano testiranje.

Sve navedene lokalne provjere uspješno su izvršene.

## Bezbjednosni rizici i mjere zaštite

### 1. Neispravni korisnički unosi

Neispravne vrijednosti mogu dovesti do pogrešnih rezultata.

Mjera zaštite: korišćenje Pydantic validacije kojom se ograničavaju broj noćenja, cijena i popust.

### 2. Ranjive zavisnosti

Zastarjele biblioteke mogu sadržati poznate bezbjednosne ranjivosti.

Mjera zaštite: korišćenje alata pip-audit, redovno ažuriranje biblioteka i definisanje njihovih verzija u requirements.txt fajlu.

### 3. Izlaganje osjetljivih podataka

Čuvanje lozinki i API ključeva u izvornom kodu može dovesti do njihovog neovlašćenog korišćenja.

Mjera zaštite: aplikacija ne koristi niti čuva osjetljive podatke ili API ključeve. Ukoliko budu potrebni, koristiće se varijable okruženja.

### 4. Neovlašćeni pristup

API bez autentikacije može biti dostupan neovlašćenim korisnicima.

Mjera zaštite: trenutna verzija je demonstracioni servis koji ne obrađuje privatne podatke. Prije produkcijske upotrebe potrebno je razmotriti autentikaciju i ograničavanje broja zahtjeva.

## Rezultati bezbjednosne analize

### Bandit

Analiza aplikativnog koda nije identifikovala bezbjednosne propuste. Testni fajl je izuzet zbog korišćenja assert naredbi.

### Pip-audit

Prilikom prve provjere prijavljeno je 12 nalaza ranjivosti u paketu pip verzije 25.0.1, uključujući ponovljene nalaze.

Problem je otklonjen ažuriranjem paketa pip na verziju 26.3.

Nakon ponovljene provjere dobijen je rezultat:

No known vulnerabilities found.

## Kontinuirana integracija (CI)

GitHub Actions workflow konfigurisan je za automatsko pokretanje provjera prilikom push i pull request događaja.

Workflow uključuje:

- Ruff
- Mypy
- Pytest
- Bandit
- Pip-audit

## Autor

Andreja Maljević

Univerzitet Donja Gorica – FIST

Predmet: Napredno programiranje
