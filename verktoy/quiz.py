"""Flervalg / hva-blir-det-spørsmål. Svarene på type/value/output beregnes ved å kjøre Python."""
import io, contextlib, json

Q = []
TYPES = ["int", "float", "bool", "str", "list", "tuple", "NoneType", "ERROR"]

def _typename(setup, expr):
    ns = {}
    exec(setup, ns)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            v = eval(expr, ns)
    except Exception:
        return "ERROR"
    return type(v).__name__

def _value(setup, expr):
    ns = {}
    exec(setup, ns)
    try:
        v = eval(expr, ns)
    except Exception:
        return "ERROR"
    return str(v)

def _output(code):
    buf = io.StringIO()
    ns = {}
    try:
        with contextlib.redirect_stdout(buf):
            exec(code, ns)
    except Exception as e:
        buf.write(("" if buf.getvalue().endswith("\n") or not buf.getvalue() else "\n") + type(e).__name__)
    return buf.getvalue().strip()

def qtype(exam, topic, setup, exprs, opts=None, expl=None):
    opts = opts or ["int", "float", "bool", "str", "list", "ERROR"]
    for e in exprs:
        a = _typename(setup, e)
        assert a in opts, (e, a)
        Q.append(dict(exam=exam, topic=topic, kind="mc", prompt="Hvilken datatype får uttrykket? (ERROR hvis det gir feil)",
                      code=(setup + "\n\n" if setup else "") + ">>> " + e, options=opts, answer=[opts.index(a)],
                      expl=(expl or {}).get(e, ""), verify=f"type({e})"))

def qvalue(exam, topic, setup, exprs, expl=None):
    for e in exprs:
        a = _value(setup, e)
        Q.append(dict(exam=exam, topic=topic, kind="text", prompt="Hva skriver <code>print(...)</code> ut for uttrykket? Skriv ERROR hvis det gir feil.",
                      code=(setup + "\n\n" if setup else "") + f"print({e})", answer=a, expl=(expl or {}).get(e, "")))

def qout(exam, topic, code, options, prompt="Hva skrives ut når koden kjøres?", expl=""):
    a = _output(code)
    norm = [o.strip() for o in options]
    assert a in norm, (code, a, options)
    Q.append(dict(exam=exam, topic=topic, kind="mc", prompt=prompt, code=code, options=options, answer=[norm.index(a)], expl=expl, pre=True))

def qtext(exam, topic, code, prompt="Hva skrives ut når koden kjøres? (Flere linjer: skriv dem på hver sin linje)", expl=""):
    Q.append(dict(exam=exam, topic=topic, kind="text", prompt=prompt, code=code, answer=_output(code), expl=expl, multiline=True))

def qmc(exam, topic, prompt, options, answer, expl="", code=None):
    Q.append(dict(exam=exam, topic=topic, kind="mc", prompt=prompt, options=options, answer=answer, expl=expl, code=code, multi=len(answer) > 1 or None))

def qexact(exam, topic, items, expl=None):
    opts = ["Heltall", "Eksakt flyttall", "Ikke eksakt flyttall", "ERROR"]
    for e, a in items:
        # kontroll: Heltall/ERROR sjekkes automatisk
        try:
            v = eval(e)
            assert (a == "Heltall") == isinstance(v, int), e
        except OverflowError:
            assert a == "ERROR", e
        Q.append(dict(exam=exam, topic=topic, kind="mc", prompt="Hvordan lagres verdien av uttrykket i Python?", code=">>> " + e,
                      options=opts, answer=[opts.index(a)], expl=(expl or {}).get(e, "")))

# ---------------- H25
qtype("H25", "datatyper", 's = "snart"\nt = [1, 2, "JUL"]\nN = None', ["2 ** 2.0", "9 // 3", "2 * t + [t]", "1 % 0", "t + s", "s[t[0]]", "s[t[2]]", "True + 1", "not 1"],
      expl={"2 * t + [t]": "2*t er en liste med 6 elementer, og + [t] legger til hele t som ett element. Resultatet er en liste.",
            "1 % 0": "Modulo med 0 gir ZeroDivisionError.", "t + s": "Kan ikke legge sammen liste og streng (TypeError).",
            "s[t[0]]": "t[0] er 1, så s[1] er 'n' – en streng.", "s[t[2]]": "t[2] er 'JUL', og strenger kan ikke indekseres med strenger (TypeError).",
            "True + 1": "True oppfører seg som 1 i regning, så svaret er int 2.", "not 1": "not gir alltid bool (False)."})
qexact("H25", "tall", [("1//10", "Heltall"), ("4/2", "Eksakt flyttall"), ("0.3333333", "Ikke eksakt flyttall"), ("10**1000", "Heltall"), ("(1/2)**1000", "Eksakt flyttall"), ("10.0**1000", "ERROR")],
       expl={"4/2": "/ gir alltid float. 2.0 kan representeres eksakt.", "0.3333333": "Desimaltall som ikke er en sum av toerpotenser kan ikke lagres eksakt.",
             "10**1000": "Python-heltall har ubegrenset størrelse.", "(1/2)**1000": "2^-1000 er en toerpotens og ligger innenfor området til 64-bits flyttall (ned til ca. 1e-308, og enda lavere som subnormale tall), så den lagres eksakt.",
             "10.0**1000": "Resultatet er større enn største flyttall (~1.8e308), og ** med float gir OverflowError."})
qmc("H25", "numpy", "Hva inneholder <code>arr[1:3, 2:]</code>?", ["ERROR", "23, 24, 33, 34", "23, 24, 25, 33, 34, 35", "22, 23, 24, 32, 33, 34"], [2],
    code="arr = np.array([[11,12,13,14,15],\n                [21,22,23,24,25],\n                [31,32,33,34,35],\n                [41,42,43,44,45],\n                [51,52,53,54,55]])", expl="Rad 1 og 2 (3 er ikke med), kolonne 2 og ut.")
qmc("H25", "numpy", "Hva inneholder <code>arr[:, 2]</code>?", ["14, 24", "14, 24, 34, 44, 54", "ERROR", "13, 23, 33, 43, 53"], [3], code="# arr som over: rad i har tallene i1 … i5")
qmc("H25", "numpy", "Hva inneholder <code>arr[3:, 1:3]</code>?", ["ERROR", "43, 44, 53, 54", "43, 53", "42, 43, 52, 53"], [3], code="# arr som over")
qmc("H25", "numpy", "Hva gjør koden?", ["Kolonnene 12,22,… og 13,23,… bytter innhold", "Kolonne 12,22,… blir lik 13,23,…; den andre er uendret", "Kolonne 13,23,… blir lik 12,22,…; den andre er uendret", "ERROR"], [0],
    code="temp = arr[:,1].copy()\narr[:,1] = arr[:,2]\narr[:,2] = temp", expl="Fordi temp er en kopi, bytter kolonnene plass. Uten .copy() ville temp vært et view, og begge kolonnene endt opp med 13,23,…")
qout("H25", "unntak", """def do_stuff(s):
    try:
        x = 10 / float(s)
    except ZeroDivisionError:
        return float('inf')
    except ValueError:
        print('ValueError')
        return -1
    else:
        return x * 10
    finally:
        print('Done.')

print(do_stuff('a'))""", ["ValueError\nDone.\n-1", "Done.\n-1", "ValueError\n-1", "ERROR"], expl="except-blokken skriver ValueError og returnerer -1, men finally kjøres alltid før funksjonen faktisk returnerer.")

# ---------------- S26
qtype("S26", "datatyper", 'a = "julenisse"\nb = [10, 3.0, "13"]', ["a[3]", "b[1] * 2", "a + b[2]", "b[0] / 5", "b[0] // b[1]", "len(a) > 5", "a[b[0]]", "b + [a]", "b[2] * b[0]"],
      opts=["int", "float", "bool", "str", "list", "ERROR"])
qvalue("K25", "uttrykk", "", ["(1 + 2) * 4 - 2**3", "6/2*3", "0 == -0.0", "3 < 4 or 1 > 1", "False or 2 - 2 == 8 % 4", "True or False == False", "1 + 2 == (2 or 3)", "1 < 4 > 5", "'ni' in 'who says \"ni\" '", "'ni' in ['mini', 'mana', 'nights who say \"ni\" ']"],
       expl={"6/2*3": "/ og * har lik presedens og evalueres fra venstre: (6/2)*3 = 9.0", "1 + 2 == (2 or 3)": "(2 or 3) gir 2 (første 'sanne' verdi), og 3 == 2 er False.",
             "1 < 4 > 5": "Kjedet sammenligning: 1 < 4 and 4 > 5 → False", "'ni' in ['mini', 'mana', 'nights who say \"ni\" ']": "in på en liste sjekker om et helt element er lik 'ni' – ikke delstrenger.",
             "True or False == False": "== binder sterkere enn or, men True or … er uansett True."})
qexact("K25", "tall", [("10**1000 / 1", "ERROR"), ("3.1415 * 1000", "Ikke eksakt flyttall"), ("10 / 3", "Ikke eksakt flyttall"), ("123 / 2**20", "Eksakt flyttall"), ("2 + 1//10", "Heltall"), ("314 * 10**2", "Heltall")],
       expl={"10**1000 / 1": "Heltallet er for stort til å konverteres til float (OverflowError).", "123 / 2**20": "Heltall delt på en toerpotens kan lagres eksakt."})
qtype("K25", "datatyper", 'b = "Python 3"\nn = 3\nL = [1, b, n, b]', ["b[-1] * 2", "print('Hello')", "b + L", "L == L[:]", "3/1", "7 // 2", "L*2", "L[n]", "2.0 * 5"],
      opts=["int", "float", "bool", "str", "list", "NoneType", "ERROR"], expl={"print('Hello')": "print returnerer None.", "L[n]": "L[3] er b, altså en streng."})
qout("K25", "funksjoner", """def a(b):
    c = b.split('/')[1]
    d = str(int(c) + 1)
    e = b.replace(c, d, 1)
    return e

f = 'ITGK/2024/Uke34.pdf'
print(a(f))""", ["ITGK/2025/Uke34.pdf", "ITGK/2024/Uke35.pdf", "ITGK/2025/Uke35.pdf", "2025"])
qmc("K25", "sekvenser", "Koden har tre feil. Hvilken av disse er <b>ikke</b> en av feilene?",
    ["Har glemt range(len(...)) rundt runde", "Bruker == i stedet for =", "Variabelen total-kg bruker bindestrek", "f-strengen mangler f"], [0],
    code="runde = [['Benkpress', 5, 5, 60], ['Curl', 5, 4, 12]]\nfor row in runde:\n    øvelse, sett, reps, kg == row\n    total-kg = sett * reps * kg\n    print('{øvelse:10} {total_kg:4}')",
    expl="for row in runde itererer direkte over elementene – det er helt riktig.")
qmc("K25", "io", "Programmet ligger i mappen som også inneholder mappen <code>fakturaer</code>. Hvilke filstier gir en fil i <code>fakturaer</code>?",
    ["f'fakturaer/faktura-{navn}.txt'", "f'./fakturaer/faktura-{navn}.txt'", "'fakturaer/faktura-' + navn + '.txt'", "'fakturaer/faktura-{navn}.txt'", "f'/fakturaer/faktura-{navn}.txt'", "f'../fakturaer/faktura-{navn}.txt'"],
    [0, 1, 2], expl="Uten f foran blir {navn} stående bokstavelig. En sti som starter med / er absolutt (rot av filsystemet), og ../ går en mappe opp.")

# ---------------- H23
qmc("H23", "funksjoner", "Hva er sant om <code>import math</code> (linje 1) og <code>from math import *</code> (linje 2)?",
    ["Linje 1 gir tilgang via math.navn, linje 2 importerer alle navn rett inn i ditt navnerom", "Linje 1 og 2 er ekvivalente", "Programmet krasjer når math importeres to ganger", "math er innebygd og trenger ikke importeres"], [0],
    expl="from … import * fyller navnerommet ditt og kan skjule egne variabler med samme navn – derfor er det ofte ugunstig.")
qmc("H23", "lokker", "Hva er sant om <code>pass</code>?", ["Den utløser et unntak", "Den avslutter en løkke eller funksjon", "Den hopper over resten av iterasjonen", "Den brukes som plassholder når ingenting skal gjøres"], [3],
    expl="continue hopper over resten av iterasjonen, break avslutter løkka. pass gjør ingenting.")
qmc("H23", "unntak", "Hvilke utsagn om try/except er riktige?", ["Kode som kan utløse unntak plasseres i try-blokken", "Et unntak som ikke håndteres, avslutter programmet", "finally kjøres bare hvis det har vært et unntak", "En try kan ha flere except-blokker for ulike unntak"], [0, 1, 3],
    expl="finally kjøres alltid, uansett om det var unntak eller ikke.")
qmc("H23", "sekvenser", "Hvilke uttrykk reverserer strengen <code>xmas = 'God jul'</code> til <code>'luj doG'</code>?", ["xmas.reverse_words()", "''.join(reversed(xmas))", "xmas[::-1]", "' '.join(xmas.split()[::-1])"], [1, 2],
    expl="Det siste alternativet snur rekkefølgen på ordene ('jul God'), ikke tegnene.")
qmc("H23", "funksjoner", "Hva er fordeler med funksjoner?", ["Gjør koden raskere", "Lettere å lese og vedlikeholde", "Forenkler testing og debugging", "Modularitet, parametrisering og gjenbruk"], [1, 2, 3])
qout("H23", "funksjoner", """x = 10
def f():
    x = 20
    print(x)
f()
print(x)""", ["10\n20", "10\n10", "20\n10", "20\n20"], expl="x = 20 inne i f lager en lokal variabel. Den globale x er fortsatt 10.")
qout("H23", "sekvenser", """L = [1, 2, 3, 4, 5]
print([x**2 for x in L if x % 2 == 1])""", ["[1, 9, 25]", "[4, 16]", "[1, 4, 9, 16]", "[1, 4, 9, 16, 25]"])

# ---------------- K24
qtype("K24", "datatyper", "n = 2\nx = 3.0\ns = 'Python'\nt = [1, 2, 'tre']", ["n * x", "s * n", "s + t[2]", "t[n] * n", "n ** 2", "s[n:]", "t + s", "x // n", "n == x - 1", "t[1:]"],
      opts=["int", "float", "bool", "str", "list", "ERROR"])
qexact("K24", "tall", [("0.5", "Eksakt flyttall"), ("0.1", "Ikke eksakt flyttall"), ("2**100", "Heltall"), ("2.0**100", "Eksakt flyttall"), ("1/3", "Ikke eksakt flyttall"), ("0.75 + 0.125", "Eksakt flyttall")])
qtext("K24", "funksjoner", """a = 1
def f(a):
    a = a + 1
    print(a)
    return a
def g():
    global a
    a = 10
f(a)
print(a)
g()
print(f(a))""", expl="f får en kopi av verdien i parameteren a. Bare g endrer den globale a (med global).")

# ---------------- Egne (fra forelesningene)
qout("F uke 39", "variabler", """a = [1, 2, 3]
b = a
b.append(4)
c = a[:]
c.append(5)
print(a)""", ["[1, 2, 3]", "[1, 2, 3, 4]", "[1, 2, 3, 4, 5]", "[1, 2, 3, 5]"], expl="b = a gir to navn på samme liste. a[:] lager en ny (grunn) kopi.")
qout("F uke 39", "datatyper", """import copy
a = [[1, 2], [3, 4]]
b = a.copy()
c = copy.deepcopy(a)
a[0][0] = 99
print(b[0][0], c[0][0])""", ["99 1", "1 1", "99 99", "1 99"], expl="copy() er en grunn kopi: de indre listene deles. deepcopy() kopierer også de indre listene.")
qout("F uke 39", "sekvenser", """rader = [[0] * 3] * 2
rader[0][0] = 7
print(rader)""", ["[[7, 0, 0], [7, 0, 0]]", "[[7, 0, 0], [0, 0, 0]]", "[[7, 7, 7], [0, 0, 0]]", "ERROR"], expl="* 2 lager to referanser til samme indre liste. Bruk [[0]*3 for _ in range(2)].")
qout("F uke 37", "lokker", """s = 0
for i in range(1, 10, 3):
    s += i
print(s)""", ["12", "15", "22", "45"], expl="range(1, 10, 3) gir 1, 4, 7.")
qout("F uke 37", "lokker", """n = 0
while n < 100:
    n = n * 2 + 1
print(n)""", ["63", "127", "100", "255"])
qout("F uke 37", "lokker", """for i in range(3):
    for j in range(3):
        if j == i:
            break
        print(i, j)""", ["1 0\n2 0\n2 1", "0 0\n1 1\n2 2", "1 0\n2 0", "0 1\n0 2\n1 2"], expl="break avslutter bare den innerste løkka.")
qout("F uke 40", "sekvenser", """s = "  Hei, Verden!  "
print(s.strip().lower().split(","))""", ["['hei', ' verden!']", "['hei', 'verden!']", "['Hei', ' Verden!']", "hei, verden!"])
qout("F uke 40", "sekvenser", """navn = "Ada"
pi = 3.14159
print(f"{navn:>5}|{pi:.2f}|{42:04d}")""", ["  Ada|3.14|0042", "Ada  |3.14|0042", "  Ada|3.141|42", "Ada|3.14|42"], expl=":>5 høyrejusterer i 5 tegn, :.2f gir 2 desimaler, :04d fyller med nuller til 4 sifre.")
qout("F uke 40", "sekvenser", """s = "programmering"
print(s[3:7], s[-3:], s[::4])""", ["gram ing preg", "gramm ing preg", "gram ing pgmn", "ogra ring preg"])
qout("F uke 41", "hashede", """d = {'a': 1, 'b': 2}
d['c'] = d.get('a', 0) + d.get('z', 10)
print(len(d), d['c'])""", ["3 11", "2 11", "3 1", "KeyError"])
qout("F uke 41", "hashede", """A = {1, 2, 3, 4}
B = {3, 4, 5}
print(A - B, A & B, len(A | B))""", ["{1, 2} {3, 4} 5", "{1, 2, 5} {3, 4} 5", "{1, 2} {3, 4} 7", "{5} {3, 4} 5"])
qmc("F uke 41", "hashede", "Hvilke av disse kan brukes som nøkler i en dictionary?", ["'tekst'", "(1, 2)", "[1, 2]", "{1, 2}", "3.5"], [0, 1, 4],
    expl="Nøkler må være hashbare (immuterbare). Lister og mengder kan endres og kan derfor ikke være nøkler.")
qout("U42", "unntak", """try:
    x = int("12a")
    print("A")
except ValueError:
    print("B")
else:
    print("C")
finally:
    print("D")""", ["B\nD", "A\nB\nD", "B\nC\nD", "A\nC\nD"])
qout("U42", "unntak", """def f(x):
    try:
        return 10 / x
    except ZeroDivisionError:
        return -1
    finally:
        print("ferdig")
print(f(0))""", ["ferdig\n-1", "-1\nferdig", "-1", "ZeroDivisionError"])
qmc("U42", "io", "Hva er fordelen med <code>with open(...) as f:</code>?", ["Fila lukkes automatisk når blokka avsluttes, også ved unntak", "Fila leses raskere", "Fila opprettes alltid hvis den ikke finnes", "Man slipper å oppgi modus ('r'/'w')"], [0])
qmc("U42", "io", "Hva gjør <code>open('data.txt', 'w')</code> hvis fila allerede finnes?", ["Sletter innholdet og begynner fra start", "Legger til på slutten", "Gir FileExistsError", "Åpner fila bare for lesing"], [0], expl="'a' (append) legger til på slutten.")
qout("F uke 35", "tall", """print(0.1 + 0.2 == 0.3, abs(0.1 + 0.2 - 0.3) < 1e-9)""", ["False True", "True True", "False False", "True False"])
qout("F uke 35", "tall", """x = 1e16
print(x + 1 - x)""", ["0.0", "1.0", "1", "2.0"], expl="Ved 1e16 er avstanden mellom flyttall 2, så x + 1 rundes til x. Addisjon av tall med svært ulik størrelse gir avrundingsfeil.")
qmc("F uke 35", "tall", "Hva viser <code>(0.75).as_integer_ratio()</code>?", ["(3, 4)", "(75, 100)", "(0, 75)", "(6, 8)"], [0])
qmc("F uke 35", "tall", "Hvorfor kan ikke 0.1 lagres eksakt som flyttall?", ["Flyttall lagres i totallsystemet, og 1/10 har uendelig mange binære sifre", "Python runder alltid av til 15 desimaler", "0.1 er for lite tall", "Det er en feil i Python"], [0])
qout("F uke 38", "funksjoner", """def f(a, b=2, c=3):
    return a + b * c
print(f(1), f(1, c=10), f(c=1, a=2, b=5))""", ["7 21 7", "7 13 7", "9 21 7", "7 21 8"])
qout("F uke 38", "funksjoner", """def bruk(f, x):
    return f(f(x))
def dobbel(n):
    return 2 * n
print(bruk(dobbel, 3))""", ["12", "6", "9", "dobbel"], expl="Funksjoner er objekter og kan sendes inn som parametre.")
qmc("F uke 38", "funksjoner", "Hva returnerer en funksjon som ikke har noen return-setning?", ["None", "0", "Det siste uttrykket", "Den gir feil"], [0])
qmc("F uke 38", "funksjoner", "Hva er forskjellen på en docstring og en kommentar?", ["Docstringen er en streng rett under def og kan leses med help(); kommentarer (#) ignoreres", "Ingen forskjell", "Kommentarer vises med help()", "Docstringer kan bare stå i moduler"], [0])
qout("F uke 39", "numpy", """import numpy as np
a = np.arange(6).reshape(2, 3)
print(a * 2 + 1)""", ["[[ 1  3  5]\n [ 7  9 11]]", "[[0 1 2]\n [3 4 5]]", "[[ 1  2  3]\n [ 4  5  6]]", "ERROR"])
qout("F uke 39", "numpy", """import numpy as np
x = np.linspace(0, 1, 5)
print(x)""", ["[0.   0.25 0.5  0.75 1.  ]", "[0.  0.2 0.4 0.6 0.8]", "[0 1 2 3 4]", "[0.   0.2  0.4  0.6  0.8  1. ]"])
qout("F uke 39", "numpy", """import numpy as np
a = np.array([3, 8, 1, 9, 4])
print(a[a > 3], a.sum(), a.argmax())""", ["[8 9 4] 25 3", "[8 9] 25 3", "[8 9 4] 25 9", "[8 9 4] 24 3"])
qmc("F uke 39", "numpy", "Hva er <code>np.zeros((2, 3)).dtype</code>?", ["float64", "int64", "bool", "object"], [0])
qmc("F uke 37", "tidtaking", "Hvilken funksjon brukes typisk for å måle kjøretid mellom to punkter i koden?", ["time.perf_counter()", "time.sleep()", "timeit.sleep()", "random.random()"], [0])
qmc("F uke 41", "hashede", "Hvorfor er <code>x in S</code> mye raskere for en mengde enn for en liste med mange elementer?", ["Mengder bruker hashing og slår opp direkte; lister må sjekke element for element", "Mengder er sortert", "Lister lagres på disk", "Det er ikke raskere"], [0])
qmc("F uke 38", "funksjoner", "Hva gjør <code>assert f(2) == 4</code>?", ["Ingenting hvis uttrykket er sant; utløser AssertionError ellers", "Skriver ut True eller False", "Setter f(2) til 4", "Returnerer 4"], [0])
qout("F uke 36", "if", """x = 15
if x > 10:
    print("A")
elif x > 5:
    print("B")
if x % 5 == 0:
    print("C")
else:
    print("D")""", ["A\nC", "A\nB\nC", "A", "B\nC"])
qout("F uke 37", "variabler", """x = 5
y = x
x += 1
print(x, y)""", ["6 5", "6 6", "5 5", "5 6"], expl="Heltall er immuterbare. x += 1 lager et nytt objekt og lar x peke på det; y peker fortsatt på 5.")
qout("F uke 39", "variabler", """L = [1]
M = L
L += [2]
L = L + [3]
print(M)""", ["[1, 2]", "[1]", "[1, 2, 3]", "[1, 3]"], expl="L += [2] endrer lista på stedet (M ser endringen). L = L + [3] lager en ny liste, så M er uendret etter det.")
qmc("F uke 39", "variabler", "Hva skriver <code>print(a is b, a == b)</code> ut etter <code>a = [1, 2]</code> og <code>b = [1, 2]</code>?", ["False True", "True True", "False False", "True False"], [0], expl="To lister med likt innhold er like (==), men de er to forskjellige objekter (is gir False). id(a) != id(b).")
