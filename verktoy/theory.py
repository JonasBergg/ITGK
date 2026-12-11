# Teori per pensumtema. "kan" = punktene fra pensumlista. Eksemplene kjøres i validering.
TOPICS = [
dict(id="uttrykk", nr=1, title="Uttrykk og operatorer", refs="F uke 34, 36 · Ø1, Ø2",
kan=["Forskjell på navn, beskyttede ord, verdier og operatorer", "Aritmetiske operatorer + - * / // % **", "Sammenligning > >= < <= == != is, in / not in, and / or / not", "Operatorpresedens og parenteser"],
html="""<p><b>Aritmetikk:</b> <code>/</code> gir <i>alltid</i> float. <code>//</code> er heltallsdivisjon som runder <i>nedover</i> (mot −∞), og <code>%</code> gir resten. For heltall gjelder alltid <code>a == (a // b) * b + a % b</code>.</p>
<p><b>Presedens</b> (høyest først): <code>**</code> → fortegn <code>-x</code> → <code>* / // %</code> → <code>+ -</code> → sammenligninger (<code>&lt; == in is</code> …) → <code>not</code> → <code>and</code> → <code>or</code>. Merk at <code>**</code> er høyreassosiativ: <code>2**3**2 == 2**9</code>, og at <code>-2**2 == -4</code>.</p>
<p><b>Kjedede sammenligninger:</b> <code>1 &lt; x &lt; 5</code> betyr <code>1 &lt; x and x &lt; 5</code>.</p>
<p><b><code>and</code>/<code>or</code> returnerer en av operandene</b>, ikke nødvendigvis True/False: <code>2 or 3</code> gir <code>2</code>, <code>0 or 3</code> gir <code>3</code>, <code>2 and 3</code> gir <code>3</code>. De er «late»: andre operand evalueres bare ved behov.</p>
<p><code>==</code> sammenligner verdi, <code>is</code> sjekker om det er <i>samme objekt</i>. Bruk <code>is</code> bare mot <code>None</code>.</p>""",
examples=[("Divisjon og rest", "print(7 / 2, 7 // 2, 7 % 2)\nprint(-7 // 2, -7 % 2)   # runder mot -uendelig\nprint(2 ** 3 ** 2, -2 ** 2)"),
          ("and / or / kjedede sammenligninger", "print(2 or 3, 0 or 3, 2 and 3, 0 and 3)\nx = 4\nprint(1 < x < 5, 1 < 4 > 5)\nprint(True + True, 'ni' in 'mini', 'ni' in ['mini'])")]),

dict(id="variabler", nr=2, title="Variabler og tilordning", refs="F uke 34, 37, 39 · Ø1",
kan=["Tilordning med =", "Sammensatt tilordning += -= *= /= //= %=", "Når to navn peker på samme objekt vs. ulike objekter (sjekk med id())"],
html="""<p>En variabel er et <b>navn som peker på et objekt</b>. <code>b = a</code> kopierer ikke objektet – nå peker begge navnene på det samme. Det merkes bare når objektet er <i>muterbart</i> (liste, dict, set, numpy-array).</p>
<p><code>x += 1</code> på et heltall lager et nytt objekt. <code>L += [4]</code> på en liste endrer lista <i>på stedet</i> (samme som <code>L.extend([4])</code>), mens <code>L = L + [4]</code> lager en ny liste.</p>
<p>Flere tilordninger samtidig: <code>a, b = b, a</code> bytter verdier. Utpakking: <code>navn, alder = ("Ada", 36)</code>.</p>""",
examples=[("Samme objekt eller ikke?", "a = [1, 2, 3]\nb = a\nc = a[:]\nb.append(4)\nprint(a, c)\nprint(id(a) == id(b), a is c)"),
          ("+= på liste vs. = +", "L = [1]\nM = L\nL += [2]      # endrer samme liste\nprint(M)\nL = L + [3]   # ny liste\nprint(M, L)")]),

dict(id="datatyper", nr=3, title="Datatyper", refs="F uke 34, 35, 39 · Ø1, Ø6",
kan=["int, float, bool, str", "True, False, None, inf", "Sammensatte typer: tuple, list, numpy.array, set, dict", "type() og konvertering med int(), float(), str(), bool(), tuple(), list(), set(), np.array()", "Muterbare vs. immuterbare typer", "copy() og deepcopy()"],
html="""<table class="tbl"><tr><th>Type</th><th>Eksempel</th><th>Muterbar?</th></tr>
<tr><td>int</td><td><code>42</code></td><td>nei</td></tr><tr><td>float</td><td><code>3.14, float('inf')</code></td><td>nei</td></tr>
<tr><td>bool</td><td><code>True, False</code></td><td>nei</td></tr><tr><td>str</td><td><code>'hei'</code></td><td>nei</td></tr>
<tr><td>tuple</td><td><code>(1, 'a')</code></td><td>nei</td></tr><tr><td>list</td><td><code>[1, 'a']</code></td><td><b>ja</b></td></tr>
<tr><td>set</td><td><code>{1, 2}</code></td><td><b>ja</b></td></tr><tr><td>dict</td><td><code>{'a': 1}</code></td><td><b>ja</b></td></tr>
<tr><td>np.ndarray</td><td><code>np.array([1, 2])</code></td><td><b>ja</b></td></tr><tr><td>NoneType</td><td><code>None</code></td><td>–</td></tr></table>
<p><b>Typiske eksamensfeller:</b> <code>int("3.5")</code> gir ValueError (bruk <code>int(float("3.5"))</code>). <code>bool("False")</code> er <code>True</code> (alle ikke-tomme strenger er sanne). <code>True + 1 == 2</code>. <code>"ab" * 2 == "abab"</code>, men <code>"ab" + 2</code> gir TypeError. <code>{}</code> er en tom <i>dict</i>, tom mengde skrives <code>set()</code>.</p>
<p><b>copy vs. deepcopy:</b> <code>L.copy()</code>, <code>L[:]</code> og <code>list(L)</code> lager en <i>grunn</i> kopi – indre lister deles fortsatt. <code>copy.deepcopy(L)</code> kopierer alt.</p>""",
examples=[("Typer og konvertering", "print(type(3 / 1), type(7 // 2), type('3' * 2))\nprint(int('42') + 1, float('2.5'), str(3.0), bool(''), bool('False'))\nprint(int(3.99), round(3.5), round(2.5))   # round runder til partall ved .5"),
          ("Grunn vs. dyp kopi", "import copy\nA = [[1, 2], [3, 4]]\nB = A.copy()\nC = copy.deepcopy(A)\nA[0][0] = 99\nprint(B)\nprint(C)")]),

dict(id="tall", nr=4, title="Tallrepresentasjon og avrundingsfeil", refs="F uke 35 · Ø1, Ø2",
kan=["Hvorfor avrundingsfeil ikke kan unngås i flyttall", "float.as_integer_ratio()", "Feller: addisjon av tall med svært ulik størrelse, subtraksjon av nesten like tall", "Overflyt og underflyt, og hvordan regnerekkefølgen påvirker dem"],
html="""<p><b>Heltall</b> i Python har ubegrenset størrelse og er alltid eksakte. <b>Flyttall</b> er 64-bits (IEEE 754): ca. 15–17 signifikante sifre, største verdi ca. <code>1.8e308</code>, minste positive ca. <code>5e-324</code>.</p>
<p>Et tall kan lagres <b>eksakt</b> som flyttall bare hvis det kan skrives som <code>heltall / 2^k</code> (og ikke har for mange signifikante bits). 0.5, 0.75, 3/1024 og 2.0**100 er eksakte. 0.1, 1/3 og 3.1415 er det ikke.</p>
<p><b>Overflyt:</b> <code>10.0**400</code> gir OverflowError, mens <code>1e308 * 10</code> gir <code>inf</code>. <b>Underflyt:</b> <code>1e-200 * 1e-200</code> blir <code>0.0</code>. Rekkefølgen betyr noe: <code>(a * b) / c</code> kan overflyte der <code>a * (b / c)</code> går fint.</p>
<p><b>Kansellering:</b> Når du trekker fra to nesten like tall, forsvinner de sikre sifrene. Eksempel: numerisk derivasjon <code>(f(x+h) - f(x)) / h</code> blir <i>dårligere</i> når h blir veldig liten, og når <code>x + h == x</code> blir den 0.</p>
<p><b>Sammenlign aldri flyttall med ==</b>; bruk <code>abs(a - b) &lt; 1e-9</code> eller <code>math.isclose</code>.</p>""",
examples=[("Avrundingsfeil", "print(0.1 + 0.2, 0.1 + 0.2 == 0.3)\nprint((0.1).as_integer_ratio())\nprint((0.75).as_integer_ratio())\nprint(1e16 + 1 - 1e16)"),
          ("Overflyt og underflyt", "import math\nprint(1e308 * 10, 1e-200 * 1e-200)\nprint(10**400 // 10**399)   # heltall: ingen overflyt\ntry:\n    print(10.0 ** 400)\nexcept OverflowError as e:\n    print('OverflowError:', e)"),
          ("Numerisk derivasjon", "def f(x):\n    return x ** 2\nx = 1.0\nfor k in range(1, 18, 2):\n    h = 10.0 ** -k\n    print(f'h=1e-{k:<2}  {(f(x + h) - f(x)) / h:.10f}')")]),

dict(id="if", nr=5, title="if-setninger", refs="F uke 36 · Ø2",
kan=["if, if-else, if-elif-…-else", "Nøstede if-setninger"],
html="""<p>I en <code>if–elif–else</code>-kjede kjøres <b>bare den første</b> grenen som er sann. To separate <code>if</code>-er sjekkes begge.</p>
<p>Verdier som regnes som <i>usanne</i>: <code>False, None, 0, 0.0, '', [], {}, set()</code>. Alt annet er sant, så <code>if liste:</code> betyr «hvis lista ikke er tom».</p>
<p>Betinget uttrykk på én linje: <code>x = 'partall' if n % 2 == 0 else 'oddetall'</code>.</p>""",
examples=[("elif vs. flere if", "x = 15\nif x > 10:\n    print('A')\nelif x > 5:\n    print('B')   # hoppes over\nif x % 5 == 0:\n    print('C')\nprint('partall' if x % 2 == 0 else 'oddetall')")]),

dict(id="lokker", nr=6, title="Løkker", refs="F uke 37 · Ø3",
kan=["while-løkker", "for-løkker", "Iterering per element", "Iterering på indeks med len() og range()", "break", "Nøstede løkker"],
html="""<p><code>range(start, stopp, steg)</code> går til, men <b>ikke med</b>, stopp. <code>range(5, 0, -1)</code> gir 5, 4, 3, 2, 1.</p>
<p>Bruk <code>for x in L</code> når du bare trenger elementene, <code>for i in range(len(L))</code> når du trenger indeksen (f.eks. for å endre <code>L[i]</code> eller se på naboen <code>L[i+1]</code>), og <code>for i, x in enumerate(L)</code> når du trenger begge.</p>
<p><code>break</code> avslutter den <b>innerste</b> løkka. <code>continue</code> hopper til neste runde. <code>while</code> brukes når du ikke vet hvor mange runder du trenger (f.eks. «spør til input er gyldig»).</p>
<p><b>Ikke slett fra en liste mens du går forover gjennom den</b> – gå baklengs eller bygg en ny liste.</p>
<p>Omskriving <code>while</code> → <code>for</code>: <code>i = 0; while i &lt; n: …; i += 2</code> er det samme som <code>for i in range(0, n, 2): …</code></p>""",
examples=[("range, enumerate og zip", "L = ['a', 'b', 'c']\nfor i in range(len(L)):\n    print(i, L[i])\nfor i, x in enumerate(L):\n    print(i, x)\nfor x, y in zip(L, [10, 20, 30]):\n    print(x, y)"),
          ("while og break", "n = 27\nsteg = 0\nwhile n != 1:\n    n = n // 2 if n % 2 == 0 else 3 * n + 1\n    steg += 1\nprint('Collatz-steg:', steg)\nfor i in range(2, 100):\n    if 91 % i == 0:\n        print('Minste faktor i 91:', i)\n        break"),
          ("Nøstede løkker", "for i in range(1, 4):\n    for j in range(1, 4):\n        print(f'{i*j:3}', end='')\n    print()")]),

dict(id="funksjoner", nr=7, title="Funksjoner, moduler og programstruktur", refs="F uke 34, 38, 43–45 · Ø4, Ø7",
kan=["Definere og kalle funksjoner", "Argumenter, parametre og returverdi", "Nøkkelordparametre og defaultverdier", "Lokale og globale variabler, skop", "Strukturere program med funksjoner", "Docstrings vs. kommentarer", "Importere moduler, hvorfor from … import * er ugunstig, lage egne moduler", "Enhetstesting med assert", "Funksjoner som tar inn andre funksjoner"],
html="""<p><b>return vs. print:</b> <code>return</code> gir verdien tilbake til den som kalte funksjonen. <code>print</code> bare viser den. En funksjon uten <code>return</code> returnerer <code>None</code>.</p>
<p><b>Skop:</b> En variabel som tilordnes inne i en funksjon er <i>lokal</i>, med mindre den er deklarert <code>global</code>. Du kan <i>lese</i> globale variabler uten <code>global</code>, men ikke tilordne dem. Men: en funksjon kan <i>endre innholdet</i> i en liste som sendes inn (muterbar), og det synes utenfor.</p>
<p><b>Defaultverdier</b> evalueres én gang. Bruk aldri <code>def f(L=[])</code> – bruk <code>L=None</code> og lag lista inne i funksjonen.</p>
<p><b>Funksjoner er objekter:</b> de kan sendes som parametre (<code>sorted(L, key=len)</code>, <code>mac(key, msg, hash)</code>), lagres i variabler og lister, og lages med <code>lambda x: x * 2</code>.</p>
<p><b>Moduler:</b> <code>import math</code> → <code>math.sqrt</code>. <code>import numpy as np</code> gir et alias. <code>from math import *</code> dumper alle navn inn i ditt navnerom og kan overskrive dine egne. En fil <code>verktoy.py</code> i samme mappe kan importeres med <code>import verktoy</code>. Kode under <code>if __name__ == "__main__":</code> kjøres bare når fila kjøres direkte.</p>""",
examples=[("Skop og global", "teller = 0\ndef øk():\n    global teller\n    teller += 1\ndef lokal():\n    teller = 100   # ny lokal variabel\n    return teller\nøk(); øk()\nprint(lokal(), teller)"),
          ("Default, nøkkelord og docstring", "def hilsen(navn, hilsen='Hei', utrop=True):\n    \"\"\"Returnerer en hilsen til navn.\"\"\"\n    return f'{hilsen}, {navn}' + ('!' if utrop else '.')\nprint(hilsen('Ada'))\nprint(hilsen('Bob', utrop=False, hilsen='Hallo'))\nhelp(hilsen)"),
          ("Funksjoner som parametre og assert", "def bruk_to_ganger(f, x):\n    return f(f(x))\nassert bruk_to_ganger(lambda x: x + 3, 1) == 7\nprint(sorted(['kiwi', 'eple', 'banan'], key=len))\nprint(bruk_to_ganger(str.upper, 'hei'))\nprint('Alle tester OK')")]),

dict(id="sekvenser", nr=8, title="Sekvenser: strenger, tupler og lister", refs="F uke 34, 39, 40 · Ø5, Ø6",
kan=["Konkatenering + og repetering *", "Indeksering og slicing", "len, min, max, count, index", "Strenger: fnutter, f-strenger med formatering, strip/split/join/upper/lower/replace/isdigit, \\n og \\t", "Lister: append, insert, remove, pop, sort, reverse, del", "Todimensjonale lister og tupler"],
html="""<p><b>Slicing</b> <code>s[start:stopp:steg]</code> – stopp er ikke med. <code>s[::-1]</code> reverserer. Slicing gir aldri IndexError, men indeksering utenfor gjør det.</p>
<p><b>Strenger og tupler er immuterbare</b>: <code>s[0] = 'X'</code> gir TypeError. Strengmetoder returnerer <i>nye</i> strenger: <code>s.upper()</code> endrer ikke <code>s</code>.</p>
<p><b>Listemetoder endrer lista og returnerer None:</b> <code>L = L.sort()</code> er en klassisk feil. <code>sorted(L)</code> returnerer en ny sortert liste. <code>L.pop()</code> returnerer elementet den fjerner, <code>L.remove(x)</code> fjerner første forekomst av verdien x, <code>del L[i]</code> fjerner på indeks.</p>
<p><b>f-strenger:</b> <code>f"{x:8.2f}"</code> (bredde 8, 2 desimaler), <code>f"{n:>5}"</code> høyrejuster, <code>f"{n:&lt;5}"</code> venstrejuster, <code>f"{n:^5}"</code> midtstill, <code>f"{n:05d}"</code> fyll med nuller, <code>f"{p:.1%}"</code> prosent.</p>
<p><b>2D-lister:</b> <code>[[0] * 3 for _ in range(2)]</code> – <i>ikke</i> <code>[[0] * 3] * 2</code>, som gir to referanser til samme rad. Indekser med <code>A[rad][kol]</code>.</p>""",
examples=[("Slicing", "s = 'programmering'\nprint(s[3:7], s[-3:], s[::4], s[::-1])\nprint(s.count('r'), s.index('g'), s.find('x'))"),
          ("Strengmetoder", "linje = '  Ada;36;Oslo \\n'\nfelt = linje.strip().split(';')\nprint(felt)\nprint('-'.join(felt).upper())\nprint('a-b-c'.replace('-', ''), '123'.isdigit(), '12.5'.isdigit())"),
          ("f-strenger", "for navn, poeng in [('Ada', 9.5), ('Bjørnar', 12.25)]:\n    print(f'{navn:<10}|{poeng:>8.2f}|')\nprint(f'{7:03d} {0.256:.1%} {\"midt\":^10}|')"),
          ("Listemetoder", "L = [3, 1, 4, 1, 5]\nL.append(9); L.insert(0, 2); L.remove(1)\nsiste = L.pop()\nprint(L, siste)\nprint(L.sort(), L)\ndel L[0]\nprint(L, sorted(L, reverse=True))"),
          ("2D-liste", "brett = [['*'] * 3 for _ in range(2)]\nbrett[0][1] = 'X'\nfor rad in brett:\n    print(' '.join(rad))\nfeil = [['*'] * 3] * 2\nfeil[0][1] = 'X'\nprint(feil)")]),

dict(id="numpy", nr=9, title="NumPy", refs="F uke 35, 37, 39, 40, 42 · Ø4, Ø5, Ø8",
kan=["import numpy as np", "pi, e, sqrt, sin, cos, round, abs, log, exp", "array, arange, linspace, zeros", "dtype og astype", "resize og transpose", "Indeksering og slicing i 1D og 2D", "Regneoperasjoner på hele array (vektorisering/broadcasting) vs. løkker", "fromstring, loadtxt, savetxt", "np.random: rand, randint, random, choice, shuffle"],
html="""<p><b>Lage array:</b> <code>np.arange(0, 1, 0.25)</code> (steg, stopp ikke med), <code>np.linspace(0, 1, 5)</code> (antall punkter, stopp <i>er</i> med), <code>np.zeros((2, 3))</code> (float), <code>np.array([[1, 2], [3, 4]])</code>.</p>
<p><b>2D-indeksering:</b> <code>A[rad, kol]</code>, <code>A[1:3, 2:]</code>, <code>A[:, 0]</code> (kolonne 0), <code>A.shape</code> gir <code>(rader, kolonner)</code>. Boolsk maske: <code>A[A &gt; 3]</code>, <code>A[A == -1] = 0</code>.</p>
<p><b>Slicing gir et view</b>, ikke en kopi! Endringer i en slice endrer originalen. Bruk <code>.copy()</code> når du skal ta vare på verdier (f.eks. ved bytte av kolonner).</p>
<p><b>Vektorisering:</b> <code>2 * x + 1</code>, <code>np.sin(x)</code>, <code>x ** 2</code> virker elementvis på hele arrayet. Mange operasjoner tar <code>axis</code>: <code>np.sum(A, axis=0)</code> summerer kolonnene, <code>axis=1</code> radene. Andre nyttige: <code>mean, std, max, min, argmax, argmin, vstack, round</code>.</p>
<p><b>Datatype:</b> Et array har én dtype. <code>np.array([1, 2.5])</code> blir float64. <code>a.astype(int)</code> konverterer (avkutter). Tilordner du 2.7 inn i et int-array, blir det 2.</p>
<p><b>Fil:</b> <code>np.loadtxt('fil.txt')</code> leser tall separert med mellomrom (<code>delimiter=','</code>, <code>skiprows=1</code>), <code>np.savetxt('fil.txt', A, fmt='%.2f')</code> skriver.</p>""",
examples=[("Lage og regne", "import numpy as np\nx = np.linspace(0, np.pi, 5)\nprint(np.round(np.sin(x), 3))\na = np.arange(6).reshape(2, 3)\nprint(a)\nprint(a.T)\nprint(a * 10 + 1)\nprint(a.sum(axis=0), a.sum(axis=1), a.mean())"),
          ("Slicing og masker", "import numpy as np\nA = np.array([[11, 12, 13], [21, 22, 23], [31, 32, 33]])\nprint(A[1:, :2])\nprint(A[:, 1])\nprint(A[A % 2 == 0])\nB = A[0]\nB[0] = 0         # view: endrer A også!\nprint(A[0])"),
          ("dtype og random", "import numpy as np\na = np.zeros(3, dtype=int)\na[0] = 2.7\nprint(a, a.dtype)\nb = np.array([1.9, -1.9]).astype(int)\nprint(b)\nrng = np.random\nprint(rng.randint(1, 7, size=5))\nL = np.arange(5); rng.shuffle(L); print(L, rng.choice(['R', 'G', 'B']))"),
          ("loadtxt og savetxt", "import numpy as np\nopen('data.txt', 'w').write('1 2 3\\n4 5 6\\n')\nD = np.loadtxt('data.txt')\nD = np.vstack([D, D.sum(axis=0)])\nnp.savetxt('data.txt', D, fmt='%.1f')\nprint(open('data.txt').read())")]),

dict(id="matplotlib", nr=10, title="Matplotlib", refs="F uke 34, 37 · Ø1, Ø4, Ø5, Ø8",
kan=["import matplotlib.pyplot as plt", "Enkle plott av funksjonsgrafer", "Mer avanserte plott (søylediagram, kakediagram) med dokumentasjon tilgjengelig"],
html="""<p>Grunnoppskrift: lag x-verdier med <code>np.linspace</code>, regn ut y, <code>plt.plot(x, y, label='...')</code>, og avslutt med <code>plt.legend()</code>, <code>plt.title()</code>, <code>plt.xlabel()</code>, <code>plt.ylabel()</code>, <code>plt.grid()</code>, <code>plt.show()</code>.</p>
<p><b>Formatstreng:</b> <code>'ro'</code> = røde prikker, <code>'b--'</code> = blå stiplet, <code>'g-'</code> = grønn linje. Eller <code>color='red', marker='o', linestyle=''</code>.</p>
<p><b>Flere delplott:</b> <code>fig, axs = plt.subplots(2)</code> → <code>axs[0].plot(...)</code>, <code>axs[1].plot(...)</code>, <code>fig.suptitle('...')</code>. Med ett plott: <code>fig, ax = plt.subplots()</code> og <code>ax.set_title</code>, <code>ax.set_xlabel</code>.</p>
<p><b>Andre typer:</b> <code>plt.bar(x, høyder)</code>, <code>plt.pie(verdier, labels=navn)</code>, <code>plt.scatter(x, y)</code>, <code>plt.fill_between(x, y)</code>, <code>plt.text(x, y, 'tekst')</code>.</p>""",
examples=[("Funksjonsgrafer med legend", "import numpy as np\nimport matplotlib.pyplot as plt\nx = np.linspace(-4, 4, 100)\nplt.plot(x, np.sin(x), label='sin(x)')\nplt.plot(x, 0.2 * x**2 - 1, 'r--', label='0.2x² - 1')\nplt.plot([-2, 0, 2], [0, 0, 0], 'ko', label='punkter')\nplt.title('Eksempel'); plt.xlabel('x'); plt.ylabel('y')\nplt.legend(); plt.grid(True)\nplt.show()"),
          ("Delplott, søyle og kake", "import matplotlib.pyplot as plt\nfig, axs = plt.subplots(1, 2, figsize=(9, 3.5))\naxs[0].bar(['Jan', 'Feb', 'Mar'], [45, 50, 60], color='steelblue')\naxs[0].set_title('Snødybde (cm)')\naxs[1].pie([5, 3, 2], labels=['Rock', 'Jazz', 'Pop'], autopct='%1.0f%%')\nfig.suptitle('To plott i én figur')\nplt.show()")]),

dict(id="hashede", nr=11, title="Mengder og dictionaries", refs="F uke 41 · Ø7",
kan=["Fordeler og ulemper vs. lister", "set(), union, intersection, difference, issubset, issuperset, add, remove", "dict(), get, keys, values, copy"],
html="""<p><b>Mengde (set):</b> uordnet, ingen duplikater, svært raskt oppslag med <code>in</code>. Elementene må være immuterbare (tall, strenger, tupler). Operatorer: <code>A | B</code> union, <code>A &amp; B</code> snitt, <code>A - B</code> differanse, <code>A &lt;= B</code> delmengde. <code>remove(x)</code> gir KeyError hvis x mangler, <code>discard(x)</code> gjør ikke det. <code>difference_update</code> endrer mengden på stedet.</p>
<p><b>Dictionary:</b> nøkkel → verdi. Nøkler må være immuterbare og unike. <code>d[k]</code> gir KeyError hvis nøkkelen mangler, <code>d.get(k, standard)</code> gjør ikke det. <code>for k in d</code> går over nøklene; <code>for k, v in d.items()</code> over parene. <code>del d[k]</code> eller <code>d.pop(k)</code> fjerner.</p>
<p><b>Tellemønster:</b> <code>d[x] = d.get(x, 0) + 1</code>. <b>Grupperingsmønster:</b> <code>if k not in d: d[k] = []</code> og så <code>d[k].append(v)</code>.</p>
<p><b>Ulemper:</b> mengder har ingen rekkefølge/indeksering; både mengder og dict bruker mer minne enn lister.</p>""",
examples=[("Mengdeoperasjoner", "A = {'gnu', 'løve', 'panda'}\nB = {'løve', 'wombat'}\nprint(sorted(A & B), sorted(A | B), sorted(A - B))\nprint({'løve'}.issubset(A), A.issuperset(B))\nA.discard('ulv'); A.add('ulv')\nprint(len(A), 'ulv' in A)"),
          ("Telling og gruppering med dict", "ord = 'den som ler sist ler best den'.split()\nantall = {}\nfor o in ord:\n    antall[o] = antall.get(o, 0) + 1\nprint(antall)\netter_lengde = {}\nfor o in set(ord):\n    etter_lengde.setdefault(len(o), []).append(o)\nfor k in sorted(etter_lengde):\n    print(k, sorted(etter_lengde[k]))")]),

dict(id="unntak", nr=12, title="Unntaksbehandling", refs="F uke 34, 40, 42 · Ø7",
kan=["try – except – else – finally", "Vise feilmelding ved unntak", "Vanlige feiltyper"],
html="""<pre class="plain">try:
    # kode som kan feile
except ValueError:
    # kjøres ved ValueError
except (ZeroDivisionError, TypeError) as e:
    print("Feil:", e)
else:
    # kjøres bare hvis INGEN unntak
finally:
    # kjøres ALLTID (også etter return)</pre>
<p><b>Vanlige feiltyper:</b> <code>ValueError</code> (<code>int("abc")</code>), <code>TypeError</code> (<code>"a" + 1</code>), <code>ZeroDivisionError</code>, <code>IndexError</code> (<code>L[10]</code>), <code>KeyError</code> (<code>d['mangler']</code>), <code>NameError</code> (udefinert navn), <code>FileNotFoundError</code>, <code>AttributeError</code>, <code>OverflowError</code>.</p>
<p><b>Utløs selv:</b> <code>raise ValueError("Ugyldig verdi")</code>. Fang så spesifikke unntak som mulig – en tom <code>except:</code> skjuler også skrivefeil i koden din.</p>
<p><b>Mønster for gyldig input:</b> <code>while True: try: return int(input(...)) except ValueError: print("Prøv igjen")</code></p>""",
examples=[("Rekkefølge try/except/else/finally", "def test(s):\n    try:\n        x = 10 / int(s)\n    except ValueError:\n        print('  ValueError')\n    except ZeroDivisionError as e:\n        print('  ZeroDivisionError:', e)\n    else:\n        print('  OK, x =', x)\n    finally:\n        print('  ferdig')\nfor s in ['5', '0', 'tre']:\n    print(s); test(s)"),
          ("raise", "def kvadratrot(x):\n    if x < 0:\n        raise ValueError('x kan ikke være negativ')\n    return x ** 0.5\ntry:\n    kvadratrot(-4)\nexcept ValueError as e:\n    print('Fanget:', e)")]),

dict(id="io", nr=13, title="Input og output", refs="F uke 34, 40, 42 · Ø1, Ø4, Ø7, Ø8",
kan=["input() og print()", "numpy.loadtxt() og numpy.savetxt()", "Tekstfiler: open(), lukking, with", "read(), readline(), readlines(), for linje in fil", "write(), writelines()"],
html="""<p><code>input()</code> returnerer <b>alltid en streng</b> – konverter med <code>int()</code>/<code>float()</code>. <code>print(a, b, sep='-', end='')</code> styrer skilletegn og linjeslutt.</p>
<p><b>Modus:</b> <code>'r'</code> lese (standard), <code>'w'</code> skrive (sletter innholdet!), <code>'a'</code> legge til. Bruk <code>with open(navn, 'r', encoding='utf-8') as f:</code> – da lukkes fila automatisk.</p>
<p><b>Lesing:</b> <code>f.read()</code> hele fila som én streng, <code>f.readline()</code> én linje (inkl. <code>\\n</code>), <code>f.readlines()</code> liste av linjer, <code>for linje in f:</code> linje for linje. Husk <code>.strip()</code> for å fjerne <code>\\n</code>, og <code>.split(';')</code> for å dele opp.</p>
<p><b>Skriving:</b> <code>f.write(tekst)</code> skriver ingen linjeskift selv – legg til <code>'\\n'</code>. <code>f.writelines(liste)</code> skriver alle strengene etter hverandre.</p>
<p><b>Filstier:</b> relative stier går fra mappen programmet kjøres i: <code>'data/fil.txt'</code>, <code>'./data/fil.txt'</code>. <code>'../'</code> går én mappe opp, en sti som starter med <code>/</code> er absolutt.</p>""",
examples=[("Skrive og lese fil", "with open('resultater.txt', 'w') as f:\n    f.write('Navn;Poeng\\n')\n    f.writelines(['Ada;9\\n', 'Bob;7\\n'])\nwith open('resultater.txt') as f:\n    overskrift = f.readline()\n    for linje in f:\n        navn, poeng = linje.strip().split(';')\n        print(f'{navn:5} {int(poeng):3}')"),
          ("input (skriv to linjer i stdin-feltet)", "navn = input('Navn: ')\nalder = int(input('Alder: '))\nprint(f'Hei {navn}, om 10 år er du {alder + 10}.')")]),

dict(id="tidtaking", nr=14, title="Enkel tidtaking av kode", refs="F uke 37, 41, 43 · Ø7",
kan=["timeit.timeit()", "time.perf_counter()"],
html="""<p><code>time.perf_counter()</code> gir et tidspunkt i sekunder med høy oppløsning. Ta tiden før og etter og trekk fra. <code>timeit.timeit(funksjon, number=1000)</code> kjører noe mange ganger og returnerer totaltiden.</p>
<p>Typiske funn: oppslag med <code>in</code> i en mengde/dict er mye raskere enn i en liste; vektoriserte numpy-operasjoner er mye raskere enn Python-løkker over arrayet.</p>""",
examples=[("Liste vs. mengde", "import time\nL = list(range(200_000)); S = set(L)\nt0 = time.perf_counter()\nfor _ in range(200): 199_999 in L\nt1 = time.perf_counter()\nfor _ in range(200): 199_999 in S\nt2 = time.perf_counter()\nprint(f'liste: {t1-t0:.4f} s, mengde: {t2-t1:.6f} s')"),
          ("timeit: løkke vs. numpy", "import timeit\nimport numpy as np\nx = np.arange(100_000)\ndef med_lokke():\n    return sum(v * v for v in x)\ndef med_numpy():\n    return np.sum(x * x)\nprint('løkke:', timeit.timeit(med_lokke, number=3))\nprint('numpy:', timeit.timeit(med_numpy, number=3))")]),
]

CHEAT = r"""
<section><h3>Innebygd</h3><table class="tbl">
<tr><td><code>len(x)</code></td><td>antall elementer i str, list, tuple, dict, set</td></tr>
<tr><td><code>int(x) float(x) str(x) bool(x)</code></td><td>konverter</td></tr>
<tr><td><code>range(start, stopp, steg)</code></td><td>stopp er ikke med</td></tr>
<tr><td><code>min(L) max(L) sum(L) sorted(L, key=, reverse=)</code></td><td></td></tr>
<tr><td><code>round(x, n) abs(x)</code></td><td>round(2.5) == 2 (runder til partall)</td></tr>
<tr><td><code>enumerate(L) zip(A, B)</code></td><td>(indeks, element) / parvis</td></tr>
<tr><td><code>chr(97) == 'a', ord('a') == 97</code></td><td>tegnkoder</td></tr>
<tr><td><code>type(x) id(x) isinstance(x, int)</code></td><td></td></tr>
<tr><td><code>f'{x:8.2f} {n:>5} {s:&lt;10} {n:05d} {p:.1%}'</code></td><td>f-strenger: bredde, desimaler, justering</td></tr>
<tr><td><code>// % **</code></td><td>heltallsdivisjon (ned), rest, potens</td></tr></table></section>
<section><h3>Strenger</h3><table class="tbl">
<tr><td><code>s.strip() s.split(sep) sep.join(L)</code></td><td>fjern whitespace, del opp, slå sammen</td></tr>
<tr><td><code>s.upper() s.lower() s.replace(gml, ny)</code></td><td>returnerer ny streng</td></tr>
<tr><td><code>s.isdigit() s.isalpha() s.isalnum()</code></td><td></td></tr>
<tr><td><code>s.find(t)</code> / <code>s.index(t)</code></td><td>-1 / ValueError hvis ikke funnet</td></tr>
<tr><td><code>s.count(t) s.startswith(t) s.endswith(t)</code></td><td></td></tr>
<tr><td><code>s.ljust(n) s.rjust(n) s.center(n)</code></td><td>justering</td></tr>
<tr><td><code>s[::-1]</code></td><td>reversert</td></tr></table></section>
<section><h3>Lister</h3><table class="tbl">
<tr><td><code>L.append(x) L.insert(i, x) L.extend(M)</code></td><td>endrer L, returnerer None</td></tr>
<tr><td><code>L.pop() L.pop(i)</code></td><td>fjerner og returnerer</td></tr>
<tr><td><code>L.remove(x) del L[i]</code></td><td>fjern verdi / indeks</td></tr>
<tr><td><code>L.sort() L.reverse()</code></td><td>på stedet (returnerer None)</td></tr>
<tr><td><code>L.index(x) L.count(x) x in L</code></td><td></td></tr>
<tr><td><code>L.copy() L[:] copy.deepcopy(L)</code></td><td>grunn / dyp kopi</td></tr>
<tr><td><code>[f(x) for x in L if betingelse]</code></td><td>list comprehension</td></tr></table></section>
<section><h3>Mengder</h3><table class="tbl">
<tr><td><code>set() S.add(x) S.remove(x) S.discard(x)</code></td><td>remove gir KeyError hvis x mangler</td></tr>
<tr><td><code>A | B, A.union(B)</code></td><td>union</td></tr>
<tr><td><code>A &amp; B, A.intersection(B)</code></td><td>snitt</td></tr>
<tr><td><code>A - B, A.difference(B)</code></td><td>differanse</td></tr>
<tr><td><code>A.issubset(B) A.issuperset(B)</code></td><td>delmengde / overmengde</td></tr>
<tr><td><code>A.difference_update(B)</code></td><td>fjerner B fra A på stedet</td></tr></table></section>
<section><h3>Dictionaries</h3><table class="tbl">
<tr><td><code>d[k] = v, d[k], del d[k]</code></td><td>KeyError hvis k mangler</td></tr>
<tr><td><code>d.get(k, standard)</code></td><td>ingen feil</td></tr>
<tr><td><code>d.keys() d.values() d.items()</code></td><td>for k, v in d.items()</td></tr>
<tr><td><code>d.pop(k) d.copy() k in d</code></td><td></td></tr></table></section>
<section><h3>Filer og unntak</h3><table class="tbl">
<tr><td><code>with open(navn, 'r'|'w'|'a') as f:</code></td><td>lukkes automatisk</td></tr>
<tr><td><code>f.read() f.readline() f.readlines() for linje in f</code></td><td></td></tr>
<tr><td><code>f.write(s) f.writelines(L)</code></td><td>husk '\n'</td></tr>
<tr><td><code>try / except Feil as e / else / finally</code></td><td>else: ingen feil, finally: alltid</td></tr>
<tr><td><code>raise ValueError('melding')</code></td><td>utløs unntak</td></tr></table></section>
<section><h3>random og math</h3><table class="tbl">
<tr><td><code>random.randint(a, b)</code></td><td>heltall, a og b inkludert</td></tr>
<tr><td><code>random.random() random.uniform(a, b)</code></td><td>flyttall</td></tr>
<tr><td><code>random.choice(L) random.shuffle(L) random.sample(L, k)</code></td><td></td></tr>
<tr><td><code>math.sqrt math.pi math.e math.inf math.floor math.ceil math.isclose</code></td><td></td></tr></table></section>
<section><h3>NumPy</h3><table class="tbl">
<tr><td><code>np.array(L) np.zeros((r, k)) np.ones(n)</code></td><td></td></tr>
<tr><td><code>np.arange(start, stopp, steg)</code></td><td>stopp ikke med</td></tr>
<tr><td><code>np.linspace(start, stopp, antall)</code></td><td>stopp med</td></tr>
<tr><td><code>A.shape A.dtype A.astype(int) A.reshape(r, k) A.T</code></td><td></td></tr>
<tr><td><code>A[r, k] A[1:3, :] A[:, 0] A[A &gt; 0]</code></td><td>slicing gir view!</td></tr>
<tr><td><code>np.sum(A, axis=0) np.mean np.std np.max np.argmax</code></td><td>axis=0: kolonner, axis=1: rader</td></tr>
<tr><td><code>np.sin np.cos np.sqrt np.exp np.log np.abs np.round</code></td><td>elementvis</td></tr>
<tr><td><code>np.vstack([A, B])</code></td><td>stable rader</td></tr>
<tr><td><code>np.loadtxt(fil, delimiter=, skiprows=) np.savetxt(fil, A, fmt='%.2f')</code></td><td></td></tr>
<tr><td><code>np.random.randint(a, b, size) np.random.rand(n) np.random.choice(L)</code></td><td>randint: b er ikke med!</td></tr></table></section>
<section><h3>Matplotlib</h3><table class="tbl">
<tr><td><code>import matplotlib.pyplot as plt</code></td><td></td></tr>
<tr><td><code>plt.plot(x, y, 'r--', label='...')</code></td><td>linje/punkter</td></tr>
<tr><td><code>plt.bar(x, h) plt.pie(v, labels=) plt.scatter(x, y)</code></td><td></td></tr>
<tr><td><code>plt.title xlabel ylabel legend grid show</code></td><td></td></tr>
<tr><td><code>fig, axs = plt.subplots(2)</code></td><td>axs[0].plot(...), fig.suptitle(...)</td></tr>
<tr><td><code>plt.fill_between(x, y) plt.text(x, y, s)</code></td><td></td></tr></table></section>
"""
