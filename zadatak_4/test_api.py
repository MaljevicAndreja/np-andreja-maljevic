import pytest
from fastapi.testclient import TestClient

from zadatak_4.main import app

klijent = TestClient(app)


def test_health():
    odgovor = klijent.get("/health")
    assert odgovor.status_code == 200
    assert odgovor.json() == {"status": "ok"}


@pytest.mark.parametrize(
    "noci, cijena, popust, ocekivano",
    [
        (3, 80, 0, 240),
        (3, 80, 0.1, 216),
        (1, 100, 0, 100),
        (30, 100, 0, 3000),
        (5, 100, 1, 0),
        (2, 100, 0.5, 100),
    ],
)
def test_ispravna_cijena(noci, cijena, popust, ocekivano):
    odgovor = klijent.post(
        "/cijena",
        json={
            "noci": noci,
            "cijena_noci": cijena,
            "popust": popust,
        },
    )
    assert odgovor.status_code == 200
    assert odgovor.json()["iznos"] == pytest.approx(ocekivano)


@pytest.mark.parametrize(
    "noci, cijena, popust",
    [
        (0, 80, 0),
        (31, 80, 0),
        (3, -80, 0),
        (3, 0, 0),
        (3, 80, -0.1),
        (3, 80, 1.5),
    ],
)
def test_neispravan_unos(noci, cijena, popust):
    odgovor = klijent.post(
        "/cijena",
        json={
            "noci": noci,
            "cijena_noci": cijena,
            "popust": popust,
        },
    )
    assert odgovor.status_code == 422


def test_nedostaje_cijena():
    odgovor = klijent.post("/cijena", json={"noci": 3})
    assert odgovor.status_code == 422


def test_podrazumijevani_popust():
    odgovor = klijent.post(
        "/cijena",
        json={"noci": 3, "cijena_noci": 80},
    )
    assert odgovor.status_code == 200
    assert odgovor.json()["iznos"] == 240
