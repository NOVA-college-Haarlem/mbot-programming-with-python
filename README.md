# mBot aansturen met Python

## Updaten firmware

1. Download "mBlock PC version" vanaf https://mblock.cc/pages/downloads
2. Verbind de mBot via de bijgeleverde usb-kabel met je laptop
3. Zet de mBot aan
4. In mBlock: Klik op Connect om te verbinden via de usb-kabel
5. In mBlock: Update de firmware (geel vakje linksonder)

## Eerste testrit 

1. Maak via GitHub een eigen kopie van dit template:
   - Klik op **Use this template**.
   - Kies **Create a new repository**.
   - Kies een naam voor jouw repository en maak hem aan.
2. Clone jouw eigen repository in plaats van deze template-repository:

```bash
git clone <URL-van-jouw-nieuwe-repository>
cd <naam-van-jouw-repository>
code .
```

3. Installeer de Python-dependencies in een virtuele omgeving:

### Windows

```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### OSX / Linux

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run vanuit VS Code:

`python main.py`

De mBot zou nu een stukje gereden moeten hebben.

## Troubleshooting


Zodra de venv is aangemaakt en geactiveerd, staat er (.venv) links voor de regel in hun terminal. Als je in VS Code op de Play-knop (▶) rechtsboven klikt om `main.py` te starten, let er dan op dat rechtsonder in de blauwe balk van VS Code ook .venv als Python-interpreter geselecteerd staat (anders gebruikt VS Code alsnog de globale Python zonder bleak).

## What's next

1. Sensoren (Input — de mBot "voelt" of "ziet" iets)

Dit gebruik je om data op te halen voor hun variabelen en if-else beslissingen:
- Ultrasone afstandssensor (voorop, "de oogjes"): Meet de afstand tot een object in centimeters (3 tot 400 cm).
- Lijnvolgsensor (onderop de voorkant): Twee infraroodsensoren naast elkaar die meten of de ondergrond zwart of wit is.
- Lichtsensor (op het groene moederbord): Meet de lichtsterkte in de ruimte (een getal tussen 0 en 1023).
- Drukknop (op het groene moederbord): Een klein fysiek knopje om te meten of hij ingedrukt is (True of False).
- Infrarood (IR) ontvanger (op het groene moederbord): Ontvangt signalen van de meegeleverde kleine afstandsbediening (bijv. pijltjestoetsen of cijfers 1 t/m 9).

2. Actuatoren (Output — de mBot "doet" iets)

Dit gebruik je om actie te ondernemen na een beslissing in hun code:
- Twee gelijkstroommotoren (links en rechts): Sturen de wielen onafhankelijk aan (vooruit, achteruit, bochten maken en op de plek draaien).
- Twee RGB LED-lampjes (op het groene moederbord): Kunnen apart van elkaar elke kleur weergeven door Rood, Groen en Blauw te mengen (waarden 0–255).
- Piëzo-zoemer / Buzzer (op het groene moederbord): Speelt piepjes en muzieknoten af op een gekozen toonhoogte (Hz) en duur.
- Infrarood (IR) zender (op het groene moederbord): Kan zelf IR-signalen uitzenden (bijvoorbeeld om een andere mBot een signaal te sturen).