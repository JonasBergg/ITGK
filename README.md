# TDT4110 eksamensøving

Interaktiv øvingsside for TDT4110 Informasjonsteknologi grunnkurs (ITGK) ved NTNU.

- **Øvingsarena**: 52 programmeringsoppgaver fra eksamenene H23, K24, H24, H25, K25 og S26, med automatiske tester, hint og løsningsforslag.
- **Kodearena**: en fri Python-editor (numpy og matplotlib virker, plott vises under koden, og `input()` leses fra stdin-feltet).
- **Flervalg**: 116 spørsmål av typen «hvilken datatype», «hva skrives ut» og tallrepresentasjon. Alle svarene er sjekket ved å kjøre koden.
- **Teori**: alle de 14 temaene i pensumlista, med eksempler du kan kjøre.
- **Eksamen**: ta et helt sett på tid (4 timer) og få en poengsum.
- **Jukselapp**: oversikt over de vanligste funksjonene.

Python kjører i nettleseren med [Pyodide](https://pyodide.org). Siden trenger ingen server og ingen byggesteg. Fremdriften lagres i `localStorage` i nettleseren.

## Publisere på GitHub Pages

1. Lag et nytt repo på GitHub, for eksempel `tdt4110-eksamensoving`.
2. Last opp **innholdet** i denne mappen (`index.html`, `app.js`, `data.js`, `style.css`, `.nojekyll` og eventuelt `verktoy/`) til roten av repoet.
   Med git:
   ```bash
   git init
   git add .
   git commit -m "TDT4110 eksamensøving"
   git branch -M main
   git remote add origin https://github.com/<brukernavn>/tdt4110-eksamensoving.git
   git push -u origin main
   ```
3. Gå til **Settings → Pages**, velg **Deploy from a branch**, branch `main` og mappe `/ (root)`, og trykk **Save**.
4. Etter et minutt ligger siden på `https://<brukernavn>.github.io/tdt4110-eksamensoving/`.

Vil du teste lokalt, kan du kjøre `python3 -m http.server` i mappen og åpne http://localhost:8000.

## Legge til eller endre oppgaver

Innholdet ligger i `verktoy/`:

- `tasks.py`: kodeoppgavene. Hver oppgave har beskrivelse, startkode, løsning og tester.
- `quiz.py`: flervalgsspørsmålene. Svarene regnes ut ved å kjøre Python.
- `theory.py`: teorisidene og jukselappen.
- `runner.py`: testmotoren som kjøres i nettleseren.

Etter endringer:

```bash
cd verktoy
python3 validate.py              # sjekker at alle løsningene består sine egne tester (krever numpy og matplotlib)
python3 build_data.py ..         # skriver en ny data.js i mappen over
```

En test ser slik ut:

```python
dict(call="factors(60)", expect="[(2,2),(3,1),(5,1)]")        # sammenlign returverdi
dict(call="print_table(data, 8)", stdout="Navn | ...")        # sammenlign utskrift
dict(inputs=["10", "0", "/"], call="kalkulator()", check="'null' in out")  # gi input(), sjekk med uttrykk
dict(call="forenklet(121, 80)", raises="ValueError")           # forvent unntak
```
