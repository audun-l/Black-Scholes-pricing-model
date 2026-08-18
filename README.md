# Black-Scholes Pricing Model

Interaktiv Streamlit-app for prising av europeiske opsjoner med
Black-Scholes-modellen. Beregner call- og put-priser, viser grekere
(Delta, Gamma, Vega, Theta, Rho), og visualiserer prissensitivitet
med interaktive heatmaps over spotpris og volatilitet.

## Funksjoner

- Live beregning av call/put-priser basert på brukerdefinerte parametere
- Grekere: Delta, Gamma, Vega, Theta, Rho
- Interaktive heatmaps som viser hvordan opsjonsprisen endres med spotpris og volatilitet
- Testet med pytest, kjørt automatisk via GitHub Actions

## Kom i gang lokalt

```bash
git clone <ditt-repo-url>
cd blackscholes
pip install -r requirements.txt
streamlit run app.py
```

Appen åpnes på `http://localhost:8501`.

## Kjøre tester

```bash
pytest tests/ -v
```

## Deploy gratis på Streamlit Community Cloud

1. Push koden til et offentlig GitHub-repo
2. Gå til [share.streamlit.io](https://share.streamlit.io) og logg inn med GitHub
3. Velg repoet, sett `app.py` som hovedfil, og klikk Deploy
4. Appen blir liggende på `dittnavn.streamlit.app`, gratis for offentlige apper

## Prosjektstruktur

```
blackscholes/
├── app.py                  # Streamlit UI
├── black_scholes.py        # Kjernelogikk for prising (ingen UI-avhengighet)
├── requirements.txt
├── tests/
│   └── test_black_scholes.py
└── .github/workflows/
    └── tests.yml           # CI: kjører testene på hver push/PR
```

## Matematikk

Black-Scholes-formelen for en europeisk call-opsjon:

C = S·N(d1) − K·e^(−r·t)·N(d2)

der:

d1 = [ln(S/K) + (r + σ²/2)·t] / (σ·√t)
d2 = d1 − σ·√t

- S = spotpris, K = strike, r = risikofri rente, t = tid til forfall (år), σ = volatilitet
- N(x) = kumulativ fordelingsfunksjon for normalfordelingen
