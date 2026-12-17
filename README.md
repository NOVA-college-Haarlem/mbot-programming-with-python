# mBot aansturen met Python

## Updaten firmware

1. Download "mBlock PC version" vanaf https://mblock.cc/pages/downloads
2. Verbind de mBot via de bijgeleverde usb-kabel met je laptop
3. Zet de mBot aan
4. In mBlock: Klik op Connect om te verbinden via de usb-kabel
5. In mBlock: Update de firmware (geel vakje linksonder)

## Eerste testrit 

1. Clone deze repository.
2. Installeer de Python-dependencies in een virtuele omgeving:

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

## What's next

1. Verander de instructies in `main.py`.