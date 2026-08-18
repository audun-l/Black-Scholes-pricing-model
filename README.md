# Black-Scholes Pricing Model

Dette prosjektet er en interaktiv Streamlit-app for prising av europeiske opsjoner ved hjelp av Black-Scholes-modellen.

Appen lar deg beregne priser for både call- og put-opsjoner basert på blant annet aksjekurs, strike, volatilitet, risikofri rente og tid til forfall. I tillegg kan du se de viktigste «greekene» og undersøke hvordan opsjonsprisen påvirkes når ulike parametere endres.

## Funksjoner

* Beregning av call- og put-priser
* Beregning av Delta, Gamma, Vega, Theta og Rho
* Heatmaps for å se hvordan opsjonsprisen varierer med spotpris og volatilitet
* Enkelt grensesnitt laget med Streamlit
* Tester skrevet med pytest
* Automatiske tester gjennom GitHub Actions

## Kom i gang lokalt

Klone repositoryet og gå inn i prosjektmappen:

```bash
git clone https://github.com/audun-l/Black-Scholes-pricing-model.git
cd Black-Scholes-pricing-model
```

Installer nødvendige pakker:

```bash
pip install -r requirements.txt
```

Start Streamlit-appen:

```bash
streamlit run app.py
```

Appen åpnes deretter lokalt i nettleseren: https://audun-l-black-scholes-pricing-model.streamlit.app/.

## Kjøre tester

Testene kan kjøres med pytest:

```bash
pytest tests/ -v
```

GitHub Actions kjører også testene automatisk når ny kode pushes til repositoryet.

## Streamlit

Appen er deployet med Streamlit Community Cloud og kan åpnes direkte i nettleseren.

## Prosjektstruktur

```text
Black-Scholes-pricing-model/
├── app.py                  # Streamlit-applikasjonen
├── black_scholes.py        # Beregninger og Black-Scholes-modellen
├── requirements.txt        # Python-avhengigheter
├── tests/
│   └── test_black_scholes.py
├── .github/
│   └── workflows/
│       └── tests.yml       # Automatiske tester med GitHub Actions
├── .gitignore
└── README.md
```

## Matematikk

Black-Scholes-modellen brukes til å beregne teoretisk verdi på europeiske call- og put-opsjoner.

For en europeisk call-opsjon er prisen:

$$
C = S N(d_1) - K e^{-rt} N(d_2)
$$

For en europeisk put-opsjon:

$$
P = K e^{-rt} N(-d_2) - S N(-d_1)
$$

der

$$
d_1 =
\frac{
\ln\left(\frac{S}{K}\right)
+
\left(r + \frac{\sigma^2}{2}\right)t
}{
\sigma\sqrt{t}
}
$$

og

$$
d_2 = d_1 - \sigma\sqrt{t}
$$

Parameterne er:

* $S$ = dagens pris på det underliggende aktivet
* $K$ = strike-pris
* $r$ = risikofri rente
* $t$ = tid til forfall, målt i år
* $\sigma$ = volatilitet
* $N(x)$ = kumulativ fordelingsfunksjon for standard normalfordelingen

Modellen forutsetter blant annet konstant volatilitet og risikofri rente, og at opsjonen er europeisk, altså at den kun kan utøves ved forfall.

