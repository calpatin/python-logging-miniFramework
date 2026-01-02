# Mini API Framework Tests – JSONPlaceholder

Mini framework de testare API scris in Python + pytest + requests, cu logging in fisier.

## 1. Pregatirea mediului (Windows)

In radacina proiectului executa urmatoarea comanda:
python -m venv .venv

Activeaza mediul virtual:
.\.venv\Scripts\Activate.ps1

Instaleaza dependintele:
pip install -r requirements.txt

## 2. Rularea testelor
Pentru a rula toate testele, din radacina proiectului executa urmatoarea comanda: 
pytest

Pentru a rula doar testele pentru /users:
pytest -m users

Rularea doar a testelor pentru /posts:
pytest -m posts

Generarea unui raport HTM (ruleaza toate testele si genereaza raport):
pytest --html=raport_api.html

Raportul raport_api.html va aparea in radacina proiectului.

## 3. Logging
Logurile se scriu in: 
logs/tests_api.log

Logurile includ:
 - inceputul si sfarsitul sesiunii de testare,
 - fiecare request trimis (metoda + URL),
 - status code si durata raspunsului.

