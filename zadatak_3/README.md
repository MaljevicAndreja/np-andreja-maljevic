
# Zadatak 3 - Mini okvir za ML eksperimente

**Student:** Andreja Maljević  
**Broj indeksa:** 26/006  
**Fakultet:** FIST, UDG

## Opis zadatka

U ovom zadatku napravila sam jednostavan program za
testiranje modela mašinskog učenja.

Koristila sam Iris dataset iz scikit-learn biblioteke.
Program omogućava izbor modela i metrike za evaluaciju.

## Projektni šabloni

U projektu sam koristila pet šablona:

- Factory - kreiranje različitih ML modela.
- Strategy - izbor metrike (accuracy ili F1).
- Observer - obavještenja tokom treniranja.
- Template Method - redosljed koraka eksperimenta.
- Decorator - mjerenje vremena izvršavanja.

## Pokretanje programa

Potrebno je instalirati biblioteke:

pip install scikit-learn pytest

Zatim pokrenuti:

python eksperiment.py

## Testiranje

Za provjeru programa koristila sam pytest.

Komanda:

python -m pytest -v test_eksperiment.py

Napravila sam 7 testova i svi su uspješno prošli.

## Dijagram klasa

Na dijagramu je prikazana osnovna struktura
programa i povezanost projektnih šablona.

```mermaid
classDiagram
    class OsnovniEksperiment {
        +pokreni()
        +ucitaj_podatke()
        +treniraj()
        +provjeri_model()
    }

    class IrisEksperiment {
        +naziv_modela
        +metrika
        +treniraj()
        +provjeri_model()
    }

    class PracenjeTreninga {
        +posmatraci
        +dodaj_posmatraca()
        +obavijesti()
    }

    class ModelFactory {
        <<function>>
        +napravi_model()
    }

    class Metrike {
        <<function>>
        +izracunaj_metriku()
    }

    class MjerenjeVremena {
        <<decorator>>
        +mjeri_vrijeme()
    }

    OsnovniEksperiment <|-- IrisEksperiment
    IrisEksperiment --> PracenjeTreninga : koristi
    IrisEksperiment ..> ModelFactory : kreira model
    IrisEksperiment ..> Metrike : racuna rezultat
    OsnovniEksperiment ..> MjerenjeVremena : mjeri vrijeme
```

## Dijagram klasa

Na dijagramu je prikazana osnovna struktura
programa i povezanost projektnih šablona.

```mermaid
classDiagram
    class OsnovniEksperiment {
        +pokreni()
        +ucitaj_podatke()
        +treniraj()
        +provjeri_model()
    }

    class IrisEksperiment {
        +naziv_modela
        +metrika
        +treniraj()
        +provjeri_model()
    }

    class PracenjeTreninga {
        +posmatraci
        +dodaj_posmatraca()
        +obavijesti()
    }

    class ModelFactory {
        <<function>>
        +napravi_model()
    }

    class Metrike {
        <<function>>
        +izracunaj_metriku()
    }

    class MjerenjeVremena {
        <<decorator>>
        +mjeri_vrijeme()
    }

    OsnovniEksperiment <|-- IrisEksperiment
    IrisEksperiment --> PracenjeTreninga : koristi
    IrisEksperiment ..> ModelFactory : kreira model
    IrisEksperiment ..> Metrike : racuna rezultat
    OsnovniEksperiment ..> MjerenjeVremena : mjeri vrijeme
```

## Koriscenje AI asistenta

Tokom izrade zadatka koristila sam ChatGPT
kao pomoc pri razumijevanju projektnih sablona
i pisanju pojedinih djelova koda.

Zadatak sam radila postepeno u VS Code-u.
Nakon svakog dijela pokretala sam program
u terminalu i provjeravala rezultate.

AI asistent mi je pomogao da rijesim problem sa instalacijom biblioteka u virtualnom okruzenju.

Na kraju sam pokrenula svih 7 testova
i provjerila da uspjesno prolaze.
