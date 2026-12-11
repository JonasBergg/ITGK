# Kodeoppgaver hentet fra tidligere eksamener i TDT4110. Hver oppgave har løsning og tester.
T = []

def task(**kw):
    kw.setdefault("packages", [])
    kw.setdefault("hint", "")
    T.append(kw)

# ---------------------------------------------------------------- H25
task(id="h25-zoo", exam="H25", nr="6", title="Zoologi-ordbok", topics=["hashede", "funksjoner"], points=6,
desc="""<p>En dyreklubb lagrer hvilke eksotiske dyr hvert medlem har tatt selfie med, i en dictionary der nøkkelen er medlemsnavnet og verdien er en <b>mengde (set)</b> med dyr.</p>
<pre>zoo_club = {
    "Ada": {"gnu", "løve", "sjiraff"},
    "Bob": {"gnu", "løve", "panda"},
    "Eva": {"wombat", "panda", "sjiraff"},
}</pre>
<ul><li><code>felles_dyr(zoo_club, medlem_a, medlem_b)</code> returnerer mengden av dyr som begge medlemmene har selfie med. Eksempel: <code>felles_dyr(zoo_club, "Ada", "Bob")</code> → <code>{'gnu', 'løve'}</code></li>
<li><code>eksklusive_dyr(zoo_club, medlem)</code> returnerer mengden av dyr som <i>bare</i> dette medlemmet har. Eksempel: for <code>"Eva"</code> → <code>{'wombat'}</code></li></ul>
<p>På eksamen var dette en dra-og-slipp-oppgave med fragmentene <code>dyr, add, set(), discard, difference, medlem, union, intersection, mengde</code>.</p>
<p><b>Pass på:</b> <code>eksklusive_dyr</code> skal ikke endre mengden som ligger i <code>zoo_club</code>.</p>""",
starter="""def felles_dyr(zoo_club, medlem_a, medlem_b):
    pass


def eksklusive_dyr(zoo_club, medlem):
    pass
""",
solution="""def felles_dyr(zoo_club, medlem_a, medlem_b):
    return zoo_club[medlem_a].intersection(zoo_club[medlem_b])


def eksklusive_dyr(zoo_club, medlem):
    mengde = zoo_club[medlem].copy()   # copy, så vi ikke endrer originalen
    for person in zoo_club:
        if person != medlem:
            for dyr in zoo_club[person]:
                mengde.discard(dyr)
    return mengde
""",
hint="Mengder har metodene intersection(), difference() og discard(). discard() fjerner et element uten å gi feil hvis det mangler.",
tests=[
 dict(setup='zoo = {"Ada": {"gnu","løve","sjiraff"}, "Bob": {"gnu","løve","panda"}, "Eva": {"wombat","panda","sjiraff"}}', call='felles_dyr(zoo, "Ada", "Bob")', expect="{'gnu','løve'}"),
 dict(call='felles_dyr(zoo, "Ada", "Eva")', expect="{'sjiraff'}"),
 dict(call='eksklusive_dyr(zoo, "Eva")', expect="{'wombat'}"),
 dict(call='eksklusive_dyr(zoo, "Ada")', expect="set()"),
 dict(desc='eksklusive_dyr endrer ikke zoo_club', call='(eksklusive_dyr(zoo, "Bob"), zoo["Bob"])[1]', expect="{'gnu','løve','panda'}"),
])

task(id="h25-editdata", exam="H25", nr="7", title="Filbruk: halver negative tall", topics=["numpy", "io", "lokker"], points=6, packages=["numpy"],
desc="""<p>Ei tekstfil har tall over flere linjer, adskilt med mellomrom (like mange per linje). Funksjonen <code>edit_data(filename)</code> skal dele alle <b>negative</b> tall på 2 og skrive dataene tilbake til <b>samme</b> fil.</p>
<pre>Før:                         Etter:
-2.0 1.5 -0.25 3.75 8.0      -1.0 1.5 -0.125 3.75 8.0
5.5 -8.0 -4.0 -5.0 6.25      5.5 -4.0 -2.0 -2.5 6.25</pre>
<p>Kodelinjer fra eksamen (3 skal ikke brukes): <code>data = np.loadtxt(filename)</code>, <code>row[j] /= 2</code>, <code>for j in range(len(row)):</code>, <code>np.savetxt(filename, data)</code>, <code>for row in data:</code>, <code>np.savetxt(f'rev_{filename}', data)</code>, <code>if row[j] &lt; 0:</code>, <code>np.loadtxt(filename, data)</code>, <code>data[i, j] /= 2</code></p>""",
starter="""import numpy as np

def edit_data(filename):
    pass
""",
solution="""import numpy as np

def edit_data(filename):
    data = np.loadtxt(filename)
    for row in data:
        for j in range(len(row)):
            if row[j] < 0:
                row[j] /= 2
    np.savetxt(filename, data)
""",
hint="Når du itererer med for row in data over et 2D numpy-array, er row et view – endringer i row endrer data.",
tests=[
 dict(desc="Fila fra eksempelet blir riktig", setup="open('tall.txt','w').write('-2.0 1.5 -0.25 3.75 8.0\\n5.5 -8.0 -4.0 -5.0 6.25\\n')", call="(edit_data('tall.txt'), np.loadtxt('tall.txt'))[1]", expect="np.array([[-1.0,1.5,-0.125,3.75,8.0],[5.5,-4.0,-2.0,-2.5,6.25]])"),
 dict(desc="Bare positive tall: uendret", setup="open('pos.txt','w').write('1 2\\n3 4\\n')", call="(edit_data('pos.txt'), np.loadtxt('pos.txt'))[1]", expect="np.array([[1,2],[3,4]])"),
])

task(id="h25-factors", exam="H25", nr="9", title="Faktorisering", topics=["lokker", "sekvenser"], points=9,
desc="""<p><code>factors(n)</code> får inn et heltall <code>n &gt;= 2</code> og returnerer ei liste av tupler <code>(primtall, potens)</code>.</p>
<pre>>>> factors(2)
[(2, 1)]
>>> factors(60)
[(2, 2), (3, 1), (5, 1)]      # 60 = 2² · 3 · 5
>>> factors(10000)
[(2, 4), (5, 4)]</pre>
<p>Linjer fra eksamen: <code>divisor += 1</code>, <code>factors_list += [(divisor, power)]</code>, <code>divisor = 2</code>, <code>while n &gt; 1:</code>, <code>n % divisor == 0:</code>, <code>while n % divisor == 0:</code>, <code>factors_list = []</code>, <code>n //= divisor</code>, <code>power += 1</code></p>""",
starter="""def factors(n):
    pass
""",
solution="""def factors(n):
    factors_list = []
    divisor = 2
    while n > 1:
        if n % divisor == 0:
            power = 1
            n //= divisor
            while n % divisor == 0:
                power += 1
                n //= divisor
            factors_list += [(divisor, power)]
        divisor += 1
    return factors_list
""",
hint="Prøv divisorer fra 2 og oppover. Når en divisor går opp, del så mange ganger som mulig og tell hvor mange.",
tests=[dict(call="factors(2)", expect="[(2,1)]"), dict(call="factors(60)", expect="[(2,2),(3,1),(5,1)]"),
       dict(call="factors(10000)", expect="[(2,4),(5,4)]"), dict(call="factors(97)", expect="[(97,1)]"),
       dict(call="factors(2*3*3*7*7*7)", expect="[(2,1),(3,2),(7,3)]")])

task(id="h25-oppsummer", exam="H25", nr="10", title="Analyser 2D-listedata", topics=["sekvenser", "lokker"], points=8,
desc="""<p><code>oppsummer(data)</code> får ei liste av lister med tall, og returnerer ei liste av tupler <code>(sum_positive, sum_negative, antall)</code> – ett tuppel per rad.</p>
<pre>>>> oppsummer([[3, -2, -4, 5], [3, 0, -8], [-1, 9]])
[(8, -6, 4), (3, -8, 3), (9, -1, 2)]</pre>""",
starter="""def oppsummer(data):
    svar = []

    return svar
""",
solution="""def oppsummer(data):
    svar = []
    for rad in data:
        pos = neg = 0
        ant = len(rad)
        for j in range(ant):
            if rad[j] < 0:
                neg += rad[j]
            else:
                pos += rad[j]
        svar.append((pos, neg, ant))
    return svar
""",
hint="Husk doble parenteser: svar.append((pos, neg, ant)) legger til ett tuppel.",
tests=[dict(call="oppsummer([[3, -2, -4, 5], [3, 0, -8], [-1, 9]])", expect="[(8,-6,4),(3,-8,3),(9,-1,2)]"),
       dict(call="oppsummer([])", expect="[]"), dict(call="oppsummer([[], [1.5, -0.5]])", expect="[(0,0,0),(1.5,-0.5,2)]")])

task(id="h25-unique", exam="H25", nr="11", title="Unike og inneholdt", topics=["hashede"], points=8,
desc="""<p><code>unique_and_contained(selection, remaining)</code>: <code>selection</code> er en liste, <code>remaining</code> en mengde.</p>
<p>Hvis alle elementene i <code>selection</code> er unike <b>og</b> alle finnes i <code>remaining</code>, skal funksjonen fjerne dem fra <code>remaining</code> (endre mengden!) og returnere <code>True</code>. Ellers returneres <code>False</code> og <code>remaining</code> er uendret.</p>""",
starter="""def unique_and_contained(selection, remaining):
    pass
""",
solution="""def unique_and_contained(selection, remaining):
    unique_selected = set(selection)
    if unique_selected.issubset(remaining) and len(unique_selected) == len(selection):
        remaining.difference_update(unique_selected)
        return True
    return False
""",
hint="len(set(selection)) == len(selection) betyr at det ikke finnes duplikater. difference_update endrer mengden på stedet.",
tests=[dict(setup="rem = {1,2,3,4}", call="unique_and_contained([1,3], rem)", expect="True"),
       dict(desc="remaining er endret etter kallet over", call="rem", expect="{2,4}"),
       dict(setup="rem2 = {1,2,3}", call="unique_and_contained([1,1], rem2)", expect="False"),
       dict(call="rem2", expect="{1,2,3}"),
       dict(setup="rem3 = {'a','b'}", call="unique_and_contained(['a','c'], rem3)", expect="False"),
       dict(call="rem3", expect="{'a','b'}")])

task(id="h25-flood", exam="H25", nr="12", title="2D-array flooding", topics=["numpy", "lokker", "unntak"], points=12, packages=["numpy"],
desc="""<p><code>flood(A, old_value, new_value, neighbor_value)</code> tar inn et 2D numpy-array <code>A</code> med ikke-negative heltall og tre ikke-negative heltall.</p>
<p>Hvert element som er lik <code>old_value</code> og som har minst én nabo (over, under, til siden eller på skrå) lik <code>neighbor_value</code>, skal endres til <code>new_value</code>. Funksjonen returnerer antall endrede elementer.</p>
<ul><li>Hvis <code>new_value == old_value</code>: returner 0.</li><li>Hvis <code>old_value == neighbor_value</code>: utløs <code>ValueError</code>.</li></ul>
<p><b>Viktig:</b> Avgjørelsen skal tas ut fra arrayet <i>før</i> endringene (et element som nettopp ble endret, skal ikke «smitte» videre). Eksamensløsningen merket først med <code>-1</code> og byttet til slutt: <code>A[A == -1] = new_value</code>.</p>
<p>Hint: naboområdet kan hentes med <code>A[max(0, i-1):min(rows, i+2), max(0, j-1):min(cols, j+2)]</code></p>""",
starter="""import numpy as np

def flood(A, old_value, new_value, neighbor_value):
    pass
""",
solution="""import numpy as np

def flood(A, old_value, new_value, neighbor_value):
    if new_value == old_value:
        return 0
    if old_value == neighbor_value:
        raise ValueError
    changed = 0
    rows, cols = A.shape
    for i in range(rows):
        for j in range(cols):
            if A[i, j] == old_value:
                if neighbor_value in A[max(0, i-1):min(rows, i+2), max(0, j-1):min(cols, j+2)]:
                    A[i, j] = -1
                    changed += 1
    A[A == -1] = new_value
    return changed
""",
tests=[dict(setup="A = np.array([[0,0,0,0],[0,1,0,0],[0,0,0,0],[0,0,0,2]])", call="flood(A, 0, 1, 1)", expect="8"),
       dict(call="A", expect="np.array([[1,1,1,0],[1,1,1,0],[1,1,1,0],[0,0,0,2]])"),
       dict(setup="B = np.array([[5,5],[5,5]])", call="flood(B, 5, 5, 3)", expect="0"),
       dict(setup="C = np.array([[1,2],[3,4]])", call="flood(C, 1, 7, 1)", raises="ValueError"),
       dict(setup="D = np.array([[3,0,0,0,3]])", call="flood(D, 0, 9, 3)", expect="2"),
       dict(call="D", expect="np.array([[3,9,0,9,3]])")])

task(id="h25-kunstlop", exam="H25", nr="13", title="Kunstløp", topics=["funksjoner", "sekvenser"], points=6,
desc="""<p>Lag <code>beregnPoeng(grunnverdi, goeListe, faktor)</code> som returnerer totalpoeng for et hopp.</p>
<ol><li>Fjern høyeste og laveste verdi fra <code>goeListe</code> (fem dommerpoeng fra -5 til 5).</li>
<li>Summer de tre gjenværende → <code>goeSum</code>.</li><li>GOE-justering = <code>goeSum * faktor</code></li><li>Totalpoeng = <code>grunnverdi + GOE-justering</code></li></ol>
<pre>>>> beregnPoeng(10.5, [3, 1, 2, 2, 0], 0.7)
14.0</pre>""",
starter="""def beregnPoeng(grunnverdi, goeListe, faktor):
    pass
""",
solution="""def beregnPoeng(grunnverdi, goeListe, faktor):
    goeSum = sum(goeListe) - max(goeListe) - min(goeListe)
    return grunnverdi + goeSum * faktor
""",
hint="sum(liste) - max(liste) - min(liste) gir summen av de tre midterste. Ikke endre lista som kommer inn.",
tests=[dict(call="beregnPoeng(10.5, [3, 1, 2, 2, 0], 0.7)", expect="14.0"),
       dict(call="beregnPoeng(5, [-1, 2, 3, 1, 2], 1)", expect="10"),
       dict(desc="Lista som sendes inn endres ikke", setup="L=[5,5,-5,0,1]", call="(beregnPoeng(4, L, 0.5), L)[1]", expect="[5,5,-5,0,1]")])

task(id="h25-smarthus", exam="H25", nr="14", title="Smarthus", topics=["hashede", "lokker"], points=6,
desc="""<p>Hver måling er en dictionary <code>{"rom": ..., "temperatur": ..., "fuktighet": ..., "forbruk": ...}</code>, og <code>data</code> er ei liste av slike.</p>
<p>Lag <code>analyserRom(data, navn)</code> som henter alle målingene fra rommet <code>navn</code> og returnerer en ny dictionary med snitt-temperatur, snitt-fuktighet og totalforbruk:</p>
<pre>data = [
    {"rom": "Stue", "temperatur": 21.5, "fuktighet": 40, "forbruk": 350},
    {"rom": "Kjøkken", "temperatur": 23.1, "fuktighet": 35, "forbruk": 420},
    {"rom": "Bad", "temperatur": 24.8, "fuktighet": 50, "forbruk": 180},
    {"rom": "Soverom", "temperatur": 19.2, "fuktighet": 45, "forbruk": 150},
    {"rom": "Stue", "temperatur": 22.0, "fuktighet": 42, "forbruk": 360}
]
>>> analyserRom(data, "Stue")
{'rom': 'Stue', 'snitt_temperatur': 21.75, 'snitt_fuktighet': 41, 'total_forbruk': 710}</pre>""",
starter="""def analyserRom(data, navn):
    pass
""",
solution="""def analyserRom(data, navn):
    maalinger = [m for m in data if m["rom"] == navn]
    n = len(maalinger)
    return {
        "rom": navn,
        "snitt_temperatur": sum(m["temperatur"] for m in maalinger) / n,
        "snitt_fuktighet": sum(m["fuktighet"] for m in maalinger) / n,
        "total_forbruk": sum(m["forbruk"] for m in maalinger),
    }
""",
tests=[dict(setup='data = [{"rom": "Stue", "temperatur": 21.5, "fuktighet": 40, "forbruk": 350},{"rom": "Kjøkken", "temperatur": 23.1, "fuktighet": 35, "forbruk": 420},{"rom": "Bad", "temperatur": 24.8, "fuktighet": 50, "forbruk": 180},{"rom": "Soverom", "temperatur": 19.2, "fuktighet": 45, "forbruk": 150},{"rom": "Stue", "temperatur": 22.0, "fuktighet": 42, "forbruk": 360}]',
            call='analyserRom(data, "Stue")', expect="{'rom':'Stue','snitt_temperatur':21.75,'snitt_fuktighet':41,'total_forbruk':710}"),
       dict(call='analyserRom(data, "Bad")', expect="{'rom':'Bad','snitt_temperatur':24.8,'snitt_fuktighet':50,'total_forbruk':180}")])

task(id="h25-kalkulator", exam="H25", nr="15", title="Kalkulator med unntak", topics=["unntak", "io", "if"], points=6,
desc="""<p>Lag funksjonen <code>kalkulator()</code> som</p>
<ol><li>ber brukeren om to tall (med <code>input()</code>),</li><li>ber om en operasjon: <code>+</code>, <code>-</code>, <code>*</code> eller <code>/</code>,</li><li>regner ut og skriver ut resultatet.</li></ol>
<p>Feil håndteres slik (skriv ut nøyaktig denne teksten):</p>
<ul><li>Ikke et tall → <code>Ugyldig tall!</code></li><li>Deling på 0 → <code>Kan ikke dele på null!</code></li><li>Ukjent operasjon → <code>Ugyldig operasjon!</code></li></ul>
<pre>Skriv inn første tall: 10
Skriv inn andre tall: 0
Velg operasjon (+, -, *, /): /
Kan ikke dele på null!</pre>
<p>Testene gir input automatisk og sjekker <b>siste linje</b> av utskriften. Bruk <code>float()</code> på tallene. Skriv inn testinput i «stdin»-feltet hvis du vil prøve selv.</p>""",
starter="""def kalkulator():
    pass


kalkulator()
""",
solution="""def kalkulator():
    try:
        a = float(input("Skriv inn første tall: "))
        b = float(input("Skriv inn andre tall: "))
        op = input("Velg operasjon (+, -, *, /): ")
        if op == "+":
            print(a + b)
        elif op == "-":
            print(a - b)
        elif op == "*":
            print(a * b)
        elif op == "/":
            print(a / b)
        else:
            print("Ugyldig operasjon!")
    except ValueError:
        print("Ugyldig tall!")
    except ZeroDivisionError:
        print("Kan ikke dele på null!")


if __name__ == "__main__":
    kalkulator()
""",
hint="La kallet på kalkulator() stå under if __name__ == '__main__': – da kjører det når du trykker Kjør, men ikke når testene laster koden.",
tests=[dict(desc="10 / 0", inputs=["10", "0", "/"], call="kalkulator()", check="out.strip().splitlines()[-1].strip() == 'Kan ikke dele på null!'", hint="Siste linje skulle vært: Kan ikke dele på null!", show_out=True),
       dict(desc="'abc' som første tall", inputs=["abc", "2", "+"], call="kalkulator()", check="out.strip().splitlines()[-1].strip().endswith('Ugyldig tall!')", hint="Siste linje skulle vært: Ugyldig tall!", show_out=True),
       dict(desc="ugyldig operasjon %", inputs=["3", "4", "%"], call="kalkulator()", check="out.strip().splitlines()[-1].strip() == 'Ugyldig operasjon!'", hint="Siste linje skulle vært: Ugyldig operasjon!", show_out=True),
       dict(desc="3 * 4 = 12", inputs=["3", "4", "*"], call="kalkulator()", check="out.strip().splitlines()[-1].strip() in ('12.0','12')", hint="Siste linje skulle vært 12.0", show_out=True),
       dict(desc="7 - 2.5 = 4.5", inputs=["7", "2.5", "-"], call="kalkulator()", check="out.strip().splitlines()[-1].strip() == '4.5'", hint="Siste linje skulle vært 4.5", show_out=True)])

task(id="h25-salg", exam="H25", nr="16", title="Salgsanalyse med NumPy", topics=["numpy", "hashede"], points=6, packages=["numpy"],
desc="""<p>Lag <code>analyser_salg(salg)</code> som tar et NumPy-array med salg per dag og returnerer en dictionary. Alle verdier avrundes til 2 desimaler.</p>
<pre>salg = np.array([12, 15, 20, 18, 10, 25, 17])
>>> analyser_salg(salg)
{'Total salg': 117, 'Gjennomsnitt': 16.71, 'Høyest salg': 25, 'Lavest salg': 10,
 'Standardavvik': 4.65,
 'Avvik fra gjennomsnitt': array([-4.71, -1.71, 3.29, 1.29, -6.71, 8.29, 0.29])}</pre>""",
starter="""import numpy as np

def analyser_salg(salg):
    pass


salg = np.array([12, 15, 20, 18, 10, 25, 17])
print(analyser_salg(salg))
""",
solution="""import numpy as np

def analyser_salg(salg):
    snitt = np.mean(salg)
    return {
        'Total salg': round(float(np.sum(salg)), 2),
        'Gjennomsnitt': round(float(snitt), 2),
        'Høyest salg': round(float(np.max(salg)), 2),
        'Lavest salg': round(float(np.min(salg)), 2),
        'Standardavvik': round(float(np.std(salg)), 2),
        'Avvik fra gjennomsnitt': np.round(salg - snitt, 2),
    }


salg = np.array([12, 15, 20, 18, 10, 25, 17])
print(analyser_salg(salg))
""",
tests=[dict(setup="salg = np.array([12, 15, 20, 18, 10, 25, 17])", call="analyser_salg(salg)",
            expect="{'Total salg':117,'Gjennomsnitt':16.71,'Høyest salg':25,'Lavest salg':10,'Standardavvik':4.65,'Avvik fra gjennomsnitt':np.array([-4.71,-1.71,3.29,1.29,-6.71,8.29,0.29])}")])

task(id="h25-snodybde", exam="H25", nr="17", title="Plott snødybder", topics=["matplotlib"], points=6, packages=["matplotlib"],
desc="""<p>Lag <code>plot_snødybde(måned, snødybde)</code> som lager et linjediagram med måneder på x-aksen og snødybde (cm) på y-aksen.</p>
<ul><li>Tittel, aksetitler og rutenett (grid)</li><li>Marker maks og min med f.eks. røde og blå prikker, og skriv verdiene på grafen (<code>plt.text</code> eller <code>plt.annotate</code>)</li><li>Fyll under kurven (<code>plt.fill_between</code>)</li></ul>
<pre>måned = ["Jan","Feb","Mar","Apr","Mai","Jun","Jul","Aug","Sep","Okt","Nov","Des"]
snødybde = [45, 50, 60, 55, 30, 5, 0, 0, 10, 20, 35, 40]</pre>
<p>Testen sjekker bare at det blir tegnet noe. Trykk <b>Kjør</b> for å se plottet.</p>""",
starter="""import matplotlib.pyplot as plt

def plot_snødybde(måned, snødybde):
    pass


måned = ["Jan", "Feb", "Mar", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Des"]
snødybde = [45, 50, 60, 55, 30, 5, 0, 0, 10, 20, 35, 40]
plot_snødybde(måned, snødybde)
""",
solution="""import matplotlib.pyplot as plt

def plot_snødybde(måned, snødybde):
    plt.plot(måned, snødybde, marker='o', label='Snødybde')
    plt.fill_between(måned, snødybde, alpha=0.3)
    i_max = snødybde.index(max(snødybde))
    i_min = snødybde.index(min(snødybde))
    plt.plot(måned[i_max], snødybde[i_max], 'ro')
    plt.plot(måned[i_min], snødybde[i_min], 'bo')
    plt.text(i_max, snødybde[i_max] + 2, f'Maks: {snødybde[i_max]} cm')
    plt.text(i_min, snødybde[i_min] + 2, f'Min: {snødybde[i_min]} cm')
    plt.title('Snødybde gjennom året')
    plt.xlabel('Måned')
    plt.ylabel('Snødybde (cm)')
    plt.grid(True)
    plt.show()


måned = ["Jan", "Feb", "Mar", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Des"]
snødybde = [45, 50, 60, 55, 30, 5, 0, 0, 10, 20, 35, 40]
plot_snødybde(måned, snødybde)
""",
tests=[dict(desc="Det tegnes linjer i plottet", setup="import matplotlib.pyplot as plt; plt.close('all')", call="plot_snødybde(['Jan','Feb','Mar'], [3, 5, 1])", check="_plot_lines() >= 2", hint="Fant ingen linjer/fyll i figuren.")])

task(id="h25-triangles", exam="H25", nr="8", title="Plotte trekanter fra fil", topics=["matplotlib", "numpy", "lokker"], points=7, packages=["numpy", "matplotlib"],
desc="""<p><code>plot_triangles(filename)</code> leser en fil med fire tall per rad (første og siste kolonne er like, så trekanten lukkes). Rader med <b>oddetallsindeks</b> brukes som x-verdier og rader med <b>partallsindeks</b> som y-verdier. Hver kombinasjon av én x-rad og én y-rad gir én trekant.</p>
<pre>1.0 3.0 2.0 1.0
0.0 0.5 0.75 0.0
2.0 1.0 1.5 2.0
3.0 0.0 0.5 3.0</pre>
<p>Her blir det fire trekanter: (x=rad 1, y=rad 0), (x=rad 3, y=rad 0), (x=rad 1, y=rad 2), (x=rad 3, y=rad 2).</p>
<p>Fragmenter fra eksamen: <code>a.shape[0] - 1</code>, <code>a[i], a[j]</code>, <code>a = np.loadtxt(filename)</code>, <code>plt.subplots()</code>, <code>plt.show()</code>, <code>1, rows, 2</code>, <code>0, rows, 2</code> …</p>""",
starter="""import numpy as np
import matplotlib.pyplot as plt

def plot_triangles(filename):
    fig, ax = plt.subplots()



open('tri.txt', 'w').write('1.0 3.0 2.0 1.0\\n0.0 0.5 0.75 0.0\\n2.0 1.0 1.5 2.0\\n3.0 0.0 0.5 3.0\\n')
plot_triangles('tri.txt')
""",
solution="""import numpy as np
import matplotlib.pyplot as plt

def plot_triangles(filename):
    fig, ax = plt.subplots()
    a = np.loadtxt(filename)
    rows = a.shape[0]
    for i in range(1, rows, 2):        # x-rader: oddetallsindeks
        for j in range(0, rows, 2):    # y-rader: partallsindeks
            ax.plot(a[i], a[j])
    plt.show()


open('tri.txt', 'w').write('1.0 3.0 2.0 1.0\\n0.0 0.5 0.75 0.0\\n2.0 1.0 1.5 2.0\\n3.0 0.0 0.5 3.0\\n')
plot_triangles('tri.txt')
""",
tests=[dict(desc="Fire trekanter tegnes", setup="import matplotlib.pyplot as plt; plt.close('all'); open('t4.txt','w').write('1.0 3.0 2.0 1.0\\n0.0 0.5 0.75 0.0\\n2.0 1.0 1.5 2.0\\n3.0 0.0 0.5 3.0\\n')", call="plot_triangles('t4.txt')", check="sum(len(ax.lines) for f in plt.get_fignums() for ax in plt.figure(f).axes) == 4", hint="Forventet nøyaktig 4 linjer (trekanter)."),
       dict(desc="Første trekant bruker rad 1 som x og rad 0 som y", call="None", check="list(plt.figure(plt.get_fignums()[-1]).axes[0].lines[0].get_xdata()) == [0.0, 0.5, 0.75, 0.0]", hint="Første trekant skal ha x-verdiene [0.0, 0.5, 0.75, 0.0].")])

# ---------------------------------------------------------------- Sommer 26
task(id="s26-checkword", exam="S26", nr="10", title="Letter Boxed del 1", topics=["sekvenser", "lokker"], points=7,
desc="""<p>I Letter Boxed ligger 12 bokstaver rundt et kvadrat, tre på hver kant. To påfølgende bokstaver i et ord kan ikke komme fra samme kant, og alle bokstavene må finnes på kvadratet.</p>
<p><code>validLetters</code> er de 12 bokstavene lest med klokka fra øvre venstre hjørne, f.eks. <code>"WRKUNCSQIDAF"</code> (kant 0 = WRK, kant 1 = UNC, …).</p>
<p>Lag <code>check_word(word, validLetters)</code> som returnerer <code>True</code> hvis ordet er gyldig.</p>
<pre>check_word("DWARF", "WRKUNCSQIDAF")  →  True
check_word("DARK", "WRKUNCSQIDAF")   →  False   # D og A på samme kant
check_word("CAKE", "WRKUNCSQIDAF")   →  False   # E finnes ikke</pre>
<p>NB: <code>"abc".find("x")</code> gir <code>-1</code>, og <code>-1 // 3 == -1</code>.</p>""",
starter="""def check_word(word, validLetters):
    pass
""",
solution="""def check_word(word, validLetters):
    prevEdge = -1
    for letter in word:
        edge = validLetters.find(letter) // 3
        if edge == -1 or edge == prevEdge:
            return False
        prevEdge = edge
    return True
""",
tests=[dict(call='check_word("DWARF", "WRKUNCSQIDAF")', expect="True"), dict(call='check_word("QUICKSAND", "WRKUNCSQIDAF")', expect="True"),
       dict(call='check_word("DARK", "WRKUNCSQIDAF")', expect="False"), dict(call='check_word("CAKE", "WRKUNCSQIDAF")', expect="False"),
       dict(call='check_word("WW", "WRKUNCSQIDAF")', expect="False")])

task(id="s26-checksol", exam="S26", nr="11", title="Letter Boxed del 2", topics=["sekvenser", "hashede"], points=8,
desc="""<p>Hvert ord etter det første må starte på bokstaven forrige ord sluttet på, og ordene til sammen må bruke alle 12 bokstavene minst én gang.</p>
<p>Lag <code>check_solution(words, validLetters)</code>. Du kan anta at hvert ord er gyldig etter reglene i del 1.</p>
<pre>check_solution(["abcdef", "fghij", "jkl"], "abcdefghijkl")  →  True
check_solution(["abc", "cdefghijk"], "abcdefghijkl")       →  False  # l er ikke brukt
check_solution(["abcdefgh", "ghijkl"], "abcdefghijkl")     →  False  # starter ikke på h</pre>""",
starter="""def check_solution(words, validLetters):
    pass
""",
solution="""def check_solution(words, validLetters):
    for i in range(1, len(words)):
        if words[i][0] != words[i-1][-1]:
            return False
    return set(validLetters) == set("".join(words))
""",
tests=[dict(call='check_solution(["abcdef", "fghij", "jkl"], "abcdefghijkl")', expect="True"),
       dict(call='check_solution(["abc", "cdefghijk"], "abcdefghijkl")', expect="False"),
       dict(call='check_solution(["abcdefgh", "ghijkl"], "abcdefghijkl")', expect="False"),
       dict(call='check_solution(["QUICKSAND", "DWARF"], "WRKUNCSQIDAF")', expect="True")])

task(id="s26-conflicts", exam="S26", nr="13", title="Timeplankonflikt", topics=["lokker", "sekvenser"], points=4,
desc="""<p>En aktivitet er et tuppel <code>(day, start, end, name)</code>. Lag <code>find_conflicts(activities)</code> som returnerer ei liste med konflikter <code>(dag, start, slutt)</code> for overlappet mellom to aktiviteter samme dag. Lista er sortert etter starttid. To aktiviteter der den ene starter idet den andre slutter, er <b>ikke</b> i konflikt.</p>
<pre>find_conflicts([("Mon", 900, 1030, "Math"),
                ("Mon", 1000, 1100, "Programming"),
                ("Wed", 800, 1130, "Chemistry"),
                ("Wed", 1130, 1300, "Physics")])
→ [("Mon", 1000, 1030)]</pre>""",
starter="""def find_conflicts(activities):
    conflicts = []

    return conflicts
""",
solution="""def find_conflicts(activities):
    conflicts = []
    for i in range(len(activities)):
        d1, s1, e1, n1 = activities[i]
        for j in range(i + 1, len(activities)):
            d2, s2, e2, n2 = activities[j]
            if d1 != d2:
                continue
            if s1 < e2 and s2 < e1:
                conflicts.append((d1, max(s1, s2), min(e1, e2)))
    return conflicts
""",
tests=[dict(call='find_conflicts([("Mon",900,1030,"Math"),("Mon",1000,1100,"Programming"),("Wed",800,1130,"Chemistry"),("Wed",1130,1300,"Physics")])', expect='[("Mon",1000,1030)]'),
       dict(call='find_conflicts([("Tue",800,1200,"A"),("Tue",900,1000,"B")])', expect='[("Tue",900,1000)]'),
       dict(call='find_conflicts([("Mon",800,900,"A"),("Tue",830,930,"B")])', expect='[]')])

task(id="s26-mosjon", exam="S26", nr="15", title="Mosjonsløp", topics=["hashede", "lokker"], points=6,
desc="""<p>Hver deltaker er en dictionary <code>{"navn": ..., "tid": ...}</code>. Lag <code>analyserResultater(data)</code> som returnerer:</p>
<pre>resultater = [{"navn": "Emma", "tid": 48}, {"navn": "Jonas", "tid": 53},
              {"navn": "Lina", "tid": 46}, {"navn": "Ola", "tid": 61},
              {"navn": "Sara", "tid": 52}, {"navn": "Marius", "tid": 46}]
>>> analyserResultater(resultater)
{'raskeste_tid': 46, 'vinnere': ['Lina', 'Marius'], 'gjennomsnitt': 51.0, 'under_eller_lik_50': 3}</pre>""",
starter="""def analyserResultater(data):
    pass
""",
solution="""def analyserResultater(data):
    tider = [d["tid"] for d in data]
    raskest = min(tider)
    return {
        "raskeste_tid": raskest,
        "vinnere": [d["navn"] for d in data if d["tid"] == raskest],
        "gjennomsnitt": sum(tider) / len(tider),
        "under_eller_lik_50": len([t for t in tider if t <= 50]),
    }
""",
tests=[dict(setup='res = [{"navn": "Emma", "tid": 48},{"navn": "Jonas", "tid": 53},{"navn": "Lina", "tid": 46},{"navn": "Ola", "tid": 61},{"navn": "Sara", "tid": 52},{"navn": "Marius", "tid": 46}]', call="analyserResultater(res)",
            expect="{'raskeste_tid':46,'vinnere':['Lina','Marius'],'gjennomsnitt':51.0,'under_eller_lik_50':3}"),
       dict(call='analyserResultater([{"navn":"A","tid":70}])', expect="{'raskeste_tid':70,'vinnere':['A'],'gjennomsnitt':70.0,'under_eller_lik_50':0}")])

task(id="s26-hangman", exam="S26", nr="16", title="Hangman", topics=["sekvenser", "if"], points=6,
desc="""<p>Lag <code>spillRunde(hemmeligOrd, gjett, alleredeGjettet)</code> som returnerer et tuppel <code>(status, visning)</code>:</p>
<ul><li>Hvis <code>gjett</code> finnes i <code>alleredeGjettet</code>: status <code>"Allerede brukt"</code></li><li>Ellers <code>"Riktig"</code> hvis bokstaven er i ordet, ellers <code>"Feil"</code></li>
<li>Visningen viser riktige bokstaver (fra <code>alleredeGjettet</code> og det nye gjettet), resten som <code>_</code>, separert med mellomrom.</li></ul>
<pre>spillRunde("python", "p", "")   → ("Riktig", "p _ _ _ _ _")
spillRunde("python", "x", "a")  → ("Feil", "_ _ _ _ _ _")
spillRunde("python", "a", "a")  → ("Allerede brukt", "_ _ _ _ _ _")</pre>""",
starter="""def spillRunde(hemmeligOrd, gjett, alleredeGjettet):
    pass
""",
solution="""def spillRunde(hemmeligOrd, gjett, alleredeGjettet):
    if gjett in alleredeGjettet:
        status = "Allerede brukt"
    elif gjett in hemmeligOrd:
        status = "Riktig"
    else:
        status = "Feil"
    kjente = alleredeGjettet + gjett
    visning = " ".join(b if b in kjente else "_" for b in hemmeligOrd)
    return (status, visning)
""",
tests=[dict(call='spillRunde("python","p","")', expect='("Riktig","p _ _ _ _ _")'), dict(call='spillRunde("python","x","a")', expect='("Feil","_ _ _ _ _ _")'),
       dict(call='spillRunde("python","a","a")', expect='("Allerede brukt","_ _ _ _ _ _")'), dict(call='spillRunde("banan","n","b")', expect='("Riktig","b _ n _ n")')])

task(id="s26-studres", exam="S26", nr="17", title="Studentresultater fra fil", topics=["io", "unntak", "hashede"], points=6,
desc="""<p>Fila har én student per linje på formen <code>navn,karakter</code>. Ugyldige linjer (feil format, manglende navn/karakter, ikke heltall, utenfor 1–6) skal hoppes over uten at programmet krasjer.</p>
<pre>Emma,5
Jonas,4
Lina,6
Ola,tre
Sara,3
Marius,
Anna,7</pre>
<p>Lag <code>lesResultater(filnavn)</code> som returnerer</p>
<pre>{'antall_gyldige': 4, 'gjennomsnitt': 4.5,
 'data': [('Emma', 5), ('Jonas', 4), ('Lina', 6), ('Sara', 3)]}</pre>""",
starter="""def lesResultater(filnavn):
    pass


with open('resultater.txt', 'w') as f:
    f.write('Emma,5\\nJonas,4\\nLina,6\\nOla,tre\\nSara,3\\nMarius,\\nAnna,7\\n')
print(lesResultater('resultater.txt'))
""",
solution="""def lesResultater(filnavn):
    data = []
    with open(filnavn) as f:
        for linje in f:
            try:
                navn, kar = linje.strip().split(",")
                kar = int(kar)
                if navn == "" or not 1 <= kar <= 6:
                    continue
                data.append((navn, kar))
            except ValueError:
                continue
    snitt = sum(k for n, k in data) / len(data) if data else 0
    return {"antall_gyldige": len(data), "gjennomsnitt": snitt, "data": data}


with open('resultater.txt', 'w') as f:
    f.write('Emma,5\\nJonas,4\\nLina,6\\nOla,tre\\nSara,3\\nMarius,\\nAnna,7\\n')
print(lesResultater('resultater.txt'))
""",
tests=[dict(setup="open('r1.txt','w').write('Emma,5\\nJonas,4\\nLina,6\\nOla,tre\\nSara,3\\nMarius,\\nAnna,7\\n')", call="lesResultater('r1.txt')",
            expect="{'antall_gyldige':4,'gjennomsnitt':4.5,'data':[('Emma',5),('Jonas',4),('Lina',6),('Sara',3)]}"),
       dict(desc="Linjer med feil format og tomme linjer", setup="open('r2.txt','w').write('A,1\\nbare tekst\\n\\n,4\\nB,2,3\\nC,0\\nD,6\\n')", call="lesResultater('r2.txt')",
            expect="{'antall_gyldige':2,'gjennomsnitt':3.5,'data':[('A',1),('D',6)]}")])

task(id="s26-konsert", exam="S26", nr="18", title="Konsertbilletter", topics=["hashede", "sekvenser"], points=6,
desc="""<p>Hvert kjøp er et tuppel <code>(konsert, kunde, pris)</code>. Lag <code>analyserKonserter(data)</code> som returnerer total omsetning, antall <i>unike</i> kunder, antall <i>unike</i> konserter og gjennomsnittspris (2 desimaler).</p>
<pre>kjøp = [("Rock", "Emma", 450), ("Jazz", "Jonas", 390), ("Rock", "Lina", 450),
        ("Pop", "Emma", 520), ("Jazz", "Sara", 390), ("Rock", "Jonas", 450)]
>>> analyserKonserter(kjøp)
{'omsetning': 2650, 'kunder': 4, 'konserter': 3, 'gjennomsnittspris': 441.67}</pre>""",
starter="""def analyserKonserter(data):
    pass
""",
solution="""def analyserKonserter(data):
    omsetning = sum(pris for _, _, pris in data)
    return {
        "omsetning": omsetning,
        "kunder": len({kunde for _, kunde, _ in data}),
        "konserter": len({k for k, _, _ in data}),
        "gjennomsnittspris": round(omsetning / len(data), 2),
    }
""",
tests=[dict(setup='kjop = [("Rock","Emma",450),("Jazz","Jonas",390),("Rock","Lina",450),("Pop","Emma",520),("Jazz","Sara",390),("Rock","Jonas",450)]', call="analyserKonserter(kjop)",
            expect="{'omsetning':2650,'kunder':4,'konserter':3,'gjennomsnittspris':441.67}")])

task(id="s26-energi", exam="S26", nr="19", title="Energiforbruk", topics=["numpy", "lokker"], points=6, packages=["numpy"],
desc="""<p>Lag <code>analyserEnergi(data)</code> som tar et NumPy-array med målinger og returnerer en dictionary med</p>
<ul><li><code>"maks"</code>, <code>"min"</code>, <code>"gjennomsnitt"</code>, <code>"std"</code> (avrundet til 2 desimaler)</li>
<li><code>"lengste_stabile"</code>: antall målinger i den lengste sammenhengende perioden der hver måling skiller seg fra forrige med <i>mindre enn</i> 0.3 (absoluttverdi). En enkelt måling er en periode av lengde 1.</li>
<li><code>"spikes"</code> og <code>"spike_indekser"</code>: en spike er en måling (ikke første/siste) som er minst 1.5 høyere enn både forrige og neste måling.</li></ul>
<p><i>Merk: Eksempelutdataen i originaloppgaven stemmer ikke helt med definisjonene; testene her følger definisjonene over.</i></p>""",
starter="""import numpy as np

def analyserEnergi(data):
    pass
""",
solution="""import numpy as np

def analyserEnergi(data):
    lengste = gjeldende = 1
    for i in range(1, len(data)):
        if abs(data[i] - data[i-1]) < 0.3:
            gjeldende += 1
            lengste = max(lengste, gjeldende)
        else:
            gjeldende = 1
    spikes = [i for i in range(1, len(data) - 1)
              if data[i] - data[i-1] >= 1.5 and data[i] - data[i+1] >= 1.5]
    return {
        "maks": round(float(np.max(data)), 2),
        "min": round(float(np.min(data)), 2),
        "gjennomsnitt": round(float(np.mean(data)), 2),
        "std": round(float(np.std(data)), 2),
        "lengste_stabile": lengste,
        "spikes": len(spikes),
        "spike_indekser": spikes,
    }
""",
tests=[dict(setup="d = np.array([1.0, 1.1, 1.2, 3.0, 1.0, 1.05, 1.1, 1.15, 4.0, 1.0])", call="analyserEnergi(d)",
            expect="{'maks':4.0,'min':1.0,'gjennomsnitt':1.56,'std':1.0,'lengste_stabile':4,'spikes':2,'spike_indekser':[3,8]}")])

task(id="s26-stige", exam="S26", nr="20", title="Stige- og slangespill", topics=["lokker", "hashede", "funksjoner"], points=6,
desc="""<p>Et stigespill har et antall felt (1 … N). Noen felt har stiger (frem) eller slanger (bak). Lander du på starten av en stige/slange, flytter du til enden. Du må lande <b>nøyaktig</b> på siste felt; slår du for mye, går du tilbake så mange felt du har til overs.</p>
<p>Eksempel: 16 felt, stiger 2→9 og 7→14, slanger 11→4 og 15→6.</p>
<p>Lag <code>simuler(stigespill)</code> som simulerer terningkast (start på felt 1) til spilleren er i mål, og returnerer antall kast. Kast som kommer rett etter en sekser telles ikke.</p>
<p>I denne versjonen bruker vi representasjonen <code>{"felt": 16, "hopp": {2: 9, 7: 14, 11: 4, 15: 6}}</code>. Bruk <code>random.randint(1, 6)</code>.</p>""",
starter="""import random

# stigespill = {"felt": antall felt, "hopp": {fra_felt: til_felt, ...}}
def simuler(stigespill):
    pass


spill = {"felt": 16, "hopp": {2: 9, 7: 14, 11: 4, 15: 6}}
print(simuler(spill))
""",
solution="""import random

# stigespill = {"felt": antall felt, "hopp": {fra_felt: til_felt, ...}}
def simuler(stigespill):
    maal = stigespill["felt"]
    hopp = stigespill["hopp"]
    pos = 1
    kast = 0
    forrige = 0
    while pos != maal:
        t = random.randint(1, 6)
        if forrige != 6:
            kast += 1
        forrige = t
        pos += t
        if pos > maal:
            pos = maal - (pos - maal)
        pos = hopp.get(pos, pos)
    return kast


spill = {"felt": 16, "hopp": {2: 9, 7: 14, 11: 4, 15: 6}}
print(simuler(spill))
""",
tests=[dict(desc="Returnerer positivt heltall (200 simuleringer)", setup="spill = {'felt': 16, 'hopp': {2: 9, 7: 14, 11: 4, 15: 6}}", call="[simuler(spill) for _ in range(200)]", check="all(isinstance(x, int) and x >= 1 for x in r)", hint="Alle resultater skal være heltall ≥ 1."),
       dict(desc="Brett uten hopp med 2 felt: første 1-er vinner", setup="import random", call="[simuler({'felt': 2, 'hopp': {}}) for _ in range(100)]", check="all(isinstance(x,int) and x>=1 for x in r) and min(r)==1", hint="Med 2 felt bør minst én simulering ta bare 1 kast."),
       dict(desc="Stige rett til mål", call="[simuler({'felt': 10, 'hopp': {2:10,3:10,4:10,5:10,6:10,7:10}}) for _ in range(50)]", check="all(x == 1 for x in r)", hint="Alle kast fra felt 1 lander på en stige til mål, så svaret skal alltid være 1.")])

# ---------------------------------------------------------------- Kont 25
task(id="k25-applyeven", exam="K25", nr="10", title="apply_to_even", topics=["funksjoner", "sekvenser", "lokker"], points=5,
desc="""<p><code>apply_to_even(numbers, f)</code> skal bruke funksjonen <code>f</code> på hvert partall i lista og erstatte tallet med resultatet. Oddetall skal <b>fjernes</b>. Funksjonen skal endre og returnere <b>samme listeobjekt</b>, ikke en ny liste.</p>
<pre>def my_f(n):
    return 2*n + 1

apply_to_even([1, 2, 3, 4, 10], my_f)   →  [5, 9, 21]</pre>
<p>Tips: Når du sletter elementer mens du itererer, er det lurt å gå baklengs: <code>range(len(numbers)-1, -1, -1)</code>.</p>""",
starter="""def apply_to_even(numbers, f):
    pass
""",
solution="""def apply_to_even(numbers, f):
    result = numbers
    for i in range(len(numbers) - 1, -1, -1):
        if numbers[i] % 2 == 0:
            result[i] = f(numbers[i])
        else:
            del numbers[i]
    return result
""",
tests=[dict(setup="def my_f(n):\n    return 2*n + 1", call="apply_to_even([1,2,3,4,10], my_f)", expect="[5,9,21]"),
       dict(desc="Returnerer samme objekt", setup="L = [2, 3, 4]", call="apply_to_even(L, lambda x: x*10) is L", expect="True"),
       dict(call="L", expect="[20, 40]"), dict(call="apply_to_even([1,3,5], abs)", expect="[]"), dict(call="apply_to_even([1,1,2,2], lambda x: -x)", expect="[-2,-2]")])

task(id="k25-score", exam="K25", nr="12", title="Video score", topics=["funksjoner", "hashede"], points=5,
desc="""<p>Lag <code>get_score(video)</code> der <code>video</code> er en dictionary med nøklene <code>'Kommentarer'</code> og <code>'Likes'</code>. Scoren er <code>10 * kommentarer + 2 * likes</code>.</p>
<pre>get_score({'Kommentarer': 30, 'Likes': 100})  →  500
get_score({'Kommentarer': 50, 'Likes': 2})    →  504</pre>""",
starter="", solution="""def get_score(video):
    return 10 * video['Kommentarer'] + 2 * video['Likes']
""",
tests=[dict(call="get_score({'Kommentarer': 30, 'Likes': 100})", expect="500"), dict(call="get_score({'Kommentarer': 50, 'Likes': 2})", expect="504"), dict(call="get_score({'Likes': 0, 'Kommentarer': 0})", expect="0")])

task(id="k25-spreadsheet", exam="K25", nr="13", title="Ekstrahere data fra CSV", topics=["io", "hashede", "sekvenser"], points=8,
desc="""<p>En CSV-fil (semikolon som skilletegn) inneholder lister som ligger nedover i kolonner. En liste slutter når neste celle i kolonnen er tom (whitespace teller som tomt). Skriv listene som rader i en ny fil, med mellomrom mellom elementene, i den rekkefølgen de <b>avsluttes</b> (lister som aldri avsluttes legges til til slutt).</p>
<pre>A;; ;;;
B;; ;;1.0;
C;;;;2.0;
C;;;;3.0;
;;;;4.0;
liste3;;;;5.0;
2;; ;;</pre>
<p>gir utfila</p><pre>ABCC → A B C C
1.0 2.0 3.0 4.0 5.0
liste3 2</pre>
<p>Lag <code>clean_spreadsheet(filename, output_filename)</code>. Linjer fra eksamen: <code>active_columns[i] = [value]</code>, <code>for row in data:</code>, <code>value = value.strip()</code>, <code>result.append(active_columns.pop(i))</code>, <code>for i, value in enumerate(row):</code>, <code>f.write(' '.join(row) + '\\n')</code> …</p>""",
starter="""def clean_spreadsheet(filename, output_filename):
    with open(filename, 'r') as f:
        data = [line.split(';') for line in f.readlines()]
    active_columns = {}
    result = []

""",
solution="""def clean_spreadsheet(filename, output_filename):
    with open(filename, 'r') as f:
        data = [line.split(';') for line in f.readlines()]
    active_columns = {}
    result = []
    for row in data:
        for i, value in enumerate(row):
            value = value.strip()
            if value != "":
                if i in active_columns:
                    active_columns[i].append(value)
                else:
                    active_columns[i] = [value]
            elif i in active_columns:
                result.append(active_columns.pop(i))
    for i in active_columns:
        result.append(active_columns[i])
    with open(output_filename, 'w') as f:
        for row in result:
            f.write(' '.join(row) + '\\n')
""",
tests=[dict(setup="import os\nif os.path.exists('ut.txt'): os.remove('ut.txt')\nopen('in.csv','w').write('A;; ;;;\\nB;; ;;1.0;\\nC;;;;2.0;\\nC;;;;3.0;\\n;;;;4.0;\\nliste3;;;;5.0;\\n2;; ;;\\n')", call="(clean_spreadsheet('in.csv','ut.txt'), open('ut.txt').read().splitlines())[1]",
            expect="['A B C C', '1.0 2.0 3.0 4.0 5.0', 'liste3 2']")])

task(id="k25-listdict", exam="K25", nr="14", title="List to Dict", topics=["hashede", "sekvenser"], points=5,
desc="""<p><code>list_to_dict(input_list, empty_element)</code> lager en ordbok der nøkkelen er indeksen og verdien er elementet. Elementer lik <code>empty_element</code> utelates.</p>
<pre>list_to_dict([1, "Per", None, [1,2,3]], None)  →  {0: 1, 1: 'Per', 3: [1, 2, 3]}</pre>""",
starter="", solution="""def list_to_dict(input_list, empty_element):
    return {i: v for i, v in enumerate(input_list) if v != empty_element}
""",
tests=[dict(call='list_to_dict([1, "Per", None, [1,2,3]], None)', expect="{0:1, 1:'Per', 3:[1,2,3]}"), dict(call="list_to_dict([0,0,5,0], 0)", expect="{2:5}"), dict(call="list_to_dict([], 'x')", expect="{}")])

task(id="k25-cycle", exam="K25", nr="15", title="Sykler", topics=["funksjoner", "lokker", "hashede"], points=6,
desc="""<p>En sekvens lages ved å starte med <code>start_value</code> og bruke <code>f</code> på forrige ledd. Før eller siden kommer et tall som har vært før, og deretter gjentar mønsteret seg.</p>
<pre>def f(x):
    return (3*x + 1) % 10
# 1, 4, 3, 0, 1, 4, 3, 0, ...</pre>
<p>Lag <code>find_cycle(f, start_value, max_length)</code> som returnerer et tuppel <code>(første gjentatte verdi, indeksen den først forekommer på, sykellengde)</code>, eller <code>None</code> hvis ingen sykel finnes blant de første <code>max_length</code> leddene.</p>
<pre>find_cycle(f, 1, 100)  →  (1, 0, 4)</pre>""",
starter="", solution="""def find_cycle(f, start_value, max_length):
    seen = {}
    x = start_value
    for i in range(max_length):
        if x in seen:
            return (x, seen[x], i - seen[x])
        seen[x] = i
        x = f(x)
    return None
""",
hint="Lagre hver verdi og indeksen dens i en dictionary. Når du ser en verdi for andre gang, har du sykelen.",
tests=[dict(setup="def f(x):\n    return (3*x + 1) % 10", call="find_cycle(f, 1, 100)", expect="(1,0,4)"),
       dict(call="find_cycle(lambda x: x, 5, 10)", expect="(5,0,1)"),
       dict(call="find_cycle(lambda x: [1,2,3,4,3][x] if x < 5 else 0, 0, 20)", expect="(3,3,2)"),
       dict(call="find_cycle(lambda x: x + 1, 0, 50)", expect="None")])

task(id="k25-plot", exam="K25", nr="16", title="Plott tre grafer", topics=["matplotlib", "numpy"], points=6, packages=["numpy", "matplotlib"],
desc="""<p>Plott de tre funksjonene i samme figur for x mellom -4 og 4, med forklaring (legend), tittel og aksenavn.</p>
<pre>def f(x): return 0.2 * x**2 + 0.5 * x - 1
def g(x): return f(x) + np.sin(x)
def h(x): return f(x) + 2 * np.cos(x)</pre>
<p>Trykk <b>Kjør</b> for å se plottet. Testen sjekker at det blir tre kurver og en forklaring.</p>""",
starter="""import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 0.2 * x**2 + 0.5 * x - 1

def g(x):
    return f(x) + np.sin(x)

def h(x):
    return f(x) + 2 * np.cos(x)

""",
solution="""import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 0.2 * x**2 + 0.5 * x - 1

def g(x):
    return f(x) + np.sin(x)

def h(x):
    return f(x) + 2 * np.cos(x)

x = np.linspace(-4, 4, 100)
fig, ax = plt.subplots()
ax.plot(x, f(x), label='f(x)')
ax.plot(x, g(x), label='g(x)')
ax.plot(x, h(x), label='h(x)')
ax.set_title('Tre funksjoner')
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.legend()
plt.show()
""",
tests=[dict(desc="Tre kurver og en legend", call="None", check="len(plt.get_fignums())>0 and sum(len(a.lines) for a in plt.figure(plt.get_fignums()[-1]).axes)==3 and any(a.get_legend() is not None for a in plt.figure(plt.get_fignums()[-1]).axes)", hint="Fant ikke tre linjer + legend i figuren.", setup="import matplotlib.pyplot as plt")])

task(id="k25-table", exam="K25", nr="17", title="Skriv ut tabell", topics=["sekvenser", "lokker", "io"], points=8,
desc="""<p><code>print_table(table, max_col_width)</code> skriver ut en 2D-liste som tabell. Første rad er overskrifter, etterfulgt av en linje med <code>=</code> over hele bredden. Kolonner skilles med <code>" | "</code>.</p>
<ul><li>Kolonner der alle verdiene (utenom overskriften) er heltall, høyrejusteres. Andre venstrejusteres.</li>
<li>Hvis <code>max_col_width &lt;= 0</code>: hver kolonne er bred nok til alt innhold. Ellers er tekstkolonner maks <code>max_col_width</code> brede; tekst som er for lang trunkeres med <code>#</code> som siste tegn. Tallkolonner er alltid brede nok.</li></ul>
<pre>data = [["Navn", "Alder", "By"],
        ["Anna", "23", "Oslo"],
        ["Bjørn", "1234567890", "Bergen"],
        ["Christiane", "9", "Trondheim"]]
print_table(data, max_col_width=8)

Navn     | Alder      | By
================================
Anna     |         23 | Oslo
Bjørn    | 1234567890 | Bergen
Christi# |          9 | Trondhe#</pre>
<p>Testene ignorerer mellomrom på slutten av linjer.</p>""",
starter="""def print_table(table, max_col_width):
    pass
""",
solution="""def print_table(table, max_col_width):
    ncols = len(table[0])
    widths = []
    numeric = []
    for c in range(ncols):
        col = [str(row[c]) for row in table]
        is_num = all(v.isdigit() for v in col[1:])
        w = max(len(v) for v in col)
        if not is_num and max_col_width > 0:
            w = min(w, max_col_width)
        widths.append(w)
        numeric.append(is_num)

    def cell(v, c, header):
        v = str(v)
        if len(v) > widths[c]:
            v = v[:widths[c] - 1] + '#'
        if numeric[c] and not header:
            return v.rjust(widths[c])
        return v.ljust(widths[c])

    print(' | '.join(cell(v, c, True) for c, v in enumerate(table[0])))
    print('=' * (sum(widths) + 3 * (ncols - 1)))
    for row in table[1:]:
        print(' | '.join(cell(v, c, False) for c, v in enumerate(row)))
""",
tests=[dict(setup='data = [["Navn","Alder","By"],["Anna","23","Oslo"],["Bjørn","1234567890","Bergen"],["Christiane","9","Trondheim"]]', call="print_table(data, 8)",
            stdout="Navn     | Alder      | By\n================================\nAnna     |         23 | Oslo\nBjørn    | 1234567890 | Bergen\nChristi# |          9 | Trondhe#"),
       dict(call="print_table(data, 0)", stdout="Navn       | Alder      | By\n===================================\nAnna       |         23 | Oslo\nBjørn      | 1234567890 | Bergen\nChristiane |          9 | Trondheim")])

task(id="k25-monopoly", exam="K25", nr="18", title="MonoPoly-ord", topics=["sekvenser", "hashede", "unntak"], points=8,
desc="""<p>En liste med like lange strenger er <b>MonoPoly</b> hvis tegnet i hver posisjon enten er likt for alle strengene eller forskjellig for alle.</p>
<pre>["bit", "båt", "bot"]  → True   (b like, i/å/o forskjellige, t like)
["bil", "båt", "bot"]  → False  (l, t, t er verken like eller forskjellige)</pre>
<p>Lister med ett eller to ord er alltid MonoPoly. Lag <code>MonoPolyTest(strings)</code>. Hvis strengene ikke har samme lengde, skal det utløses et unntak (testen forventer <code>ValueError</code>).</p>""",
starter="", solution="""def MonoPolyTest(strings):
    if len(set(len(s) for s in strings)) > 1:
        raise ValueError("Strengene har ulik lengde")
    if len(strings) == 0:
        return True
    for i in range(len(strings[0])):
        tegn = set(s[i] for s in strings)
        if len(tegn) != 1 and len(tegn) != len(strings):
            return False
    return True
""",
hint="Bruk et set for tegnene i posisjon i: lengde 1 = alle like, lengde len(strings) = alle forskjellige.",
tests=[dict(call='MonoPolyTest(["bit","båt","bot"])', expect="True"), dict(call='MonoPolyTest(["bil","båt","bot"])', expect="False"),
       dict(call='MonoPolyTest(["ab","cd"])', expect="True"), dict(call='MonoPolyTest(["abc","ab"])', raises="ValueError"),
       dict(call='MonoPolyTest(["aaa","aaa","aaa"])', expect="True")])

task(id="k25-findmono", exam="K25", nr="19", title="Finne MonoPoly", topics=["sekvenser", "lokker"], points=8,
desc="""<p>Lag <code>findMonoPoly(word_list)</code> som returnerer alle del-lister av lengde 3 (tre <i>ulike posisjoner</i> i input-lista, i samme rekkefølge som i input) som er MonoPoly. Du kan bruke <code>MonoPolyTest</code> – den er definert i startkoden.</p>
<pre>findMonoPoly(["a","b","c"])            → [["a","b","c"]]
findMonoPoly(["a","a","a","b","c"])    → [["a","a","a"], ["a","b","c"], ["a","b","c"], ["a","b","c"]]
findMonoPoly(["bil","båt","tut"])      → []</pre>
<p>Testen sammenligner uten å bry seg om rekkefølgen på trippelene.</p>""",
starter="""def MonoPolyTest(strings):
    for i in range(len(strings[0])):
        tegn = set(s[i] for s in strings)
        if len(tegn) != 1 and len(tegn) != len(strings):
            return False
    return True


def findMonoPoly(word_list):
    pass
""",
solution="""def MonoPolyTest(strings):
    for i in range(len(strings[0])):
        tegn = set(s[i] for s in strings)
        if len(tegn) != 1 and len(tegn) != len(strings):
            return False
    return True


def findMonoPoly(word_list):
    result = []
    n = len(word_list)
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                trio = [word_list[i], word_list[j], word_list[k]]
                if MonoPolyTest(trio):
                    result.append(trio)
    return result
""",
tests=[dict(call='sorted(findMonoPoly(["a","b","c"]))', expect='[["a","b","c"]]'),
       dict(call='sorted(findMonoPoly(["a","a","a","b","c"]))', expect='sorted([["a","a","a"],["a","b","c"],["a","b","c"],["a","b","c"]])'),
       dict(call='findMonoPoly(["bil","båt","tut"])', expect="[]")])

# ---------------------------------------------------------------- H24 (2024 sett 1)
task(id="h24-skihopp", exam="H24", nr="2.1", title="Skihopp", topics=["funksjoner", "sekvenser"], points=6,
desc="""<p>Lag <code>beregnPoeng(lengde, stilpoeng, kpunkt)</code>.</p>
<ul><li>Lengdepoeng: 60 poeng for å nå K-punktet, ±1.8 poeng per meter over/under.</li><li>Stilpoeng: fem dommere (0–20). Fjern høyeste og laveste, summer de tre midterste.</li></ul>
<pre>beregnPoeng(125, [18, 18.5, 17.5, 19, 18], 120)  →  60 + 5*1.8 + 54.5 = 123.5</pre>""",
starter="", solution="""def beregnPoeng(lengde, stilpoeng, kpunkt):
    lengdepoeng = 60 + (lengde - kpunkt) * 1.8
    stil = sum(stilpoeng) - max(stilpoeng) - min(stilpoeng)
    return lengdepoeng + stil
""",
tests=[dict(call="beregnPoeng(125, [18, 18.5, 17.5, 19, 18], 120)", expect="123.5"), dict(call="beregnPoeng(110, [10,10,10,10,10], 120)", expect="72.0")])

task(id="h24-passord", exam="H24", nr="2.2", title="Generere passord", topics=["sekvenser", "funksjoner"], points=6,
desc="""<p>Lag <code>lagPassord(lengde)</code> som returnerer et tilfeldig passord med</p>
<ul><li>minst 12 tegn (er <code>lengde</code> under 12, brukes 12),</li><li>både store og små bokstaver,</li><li>minst ett siffer,</li><li>minst ett spesialtegn (f.eks. fra <code>"!#%&amp;?@+-"</code>).</li></ul>
<p>Bruk modulen <code>random</code> (<code>random.choice</code>, <code>random.shuffle</code>).</p>""",
starter="""import random

def lagPassord(lengde):
    pass
""",
solution="""import random

def lagPassord(lengde):
    lengde = max(lengde, 12)
    små = "abcdefghijklmnopqrstuvwxyz"
    store = små.upper()
    tall = "0123456789"
    spesial = "!#%&?@+-"
    alle = små + store + tall + spesial
    tegn = [random.choice(små), random.choice(store), random.choice(tall), random.choice(spesial)]
    while len(tegn) < lengde:
        tegn.append(random.choice(alle))
    random.shuffle(tegn)
    return "".join(tegn)
""",
tests=[dict(desc="50 passord med lengde 5 → alle 12 tegn med alle tegntyper", call="[lagPassord(5) for _ in range(50)]",
            check="all(len(p)==12 and any(c.islower() for c in p) and any(c.isupper() for c in p) and any(c.isdigit() for c in p) and any(not c.isalnum() for c in p) for p in r)", hint="Minst ett passord mangler en tegntype eller har feil lengde."),
       dict(desc="lagPassord(20) har lengde 20", call="lagPassord(20)", check="isinstance(r,str) and len(r)==20"),
       dict(desc="Passordene er tilfeldige", call="len(set(lagPassord(12) for _ in range(20)))", check="r > 15")])

task(id="h24-regnr", exam="H24", nr="2.3", title="Kjennemerke for bil", topics=["if", "sekvenser"], points=6,
desc="""<p>Lag <code>nyttRegNr(type)</code> som returnerer et tilfeldig kjennemerke: to bokstaver fulgt av fem sifre, f.eks. <code>"EJ12345"</code>.</p>
<ul><li>Bokstavene I, M, O, Q, Æ, Ø og Å brukes ikke. Første siffer kan ikke være 0.</li>
<li><code>"gass"</code> → bokstavkode <code>GA</code>, <code>"hydrogen"</code> → <code>HY</code>, <code>"elektrisk"</code> → <code>EJ</code>.</li>
<li><code>"fossil"</code> → tilfeldige bokstaver, men ikke GA, HY, EJ eller CD (reservert ambassadebiler).</li></ul>""",
starter="""import random

def nyttRegNr(type):
    pass
""",
solution="""import random

def nyttRegNr(type):
    bokstaver = "ABCDEFGHJKLNPRSTUVWXYZ"
    reservert = {"gass": "GA", "hydrogen": "HY", "elektrisk": "EJ"}
    if type in reservert:
        kode = reservert[type]
    else:
        kode = "CD"
        while kode in ("GA", "HY", "EJ", "CD"):
            kode = random.choice(bokstaver) + random.choice(bokstaver)
    tall = str(random.randint(10000, 99999))
    return kode + tall
""",
tests=[dict(call='nyttRegNr("elektrisk")[:2]', expect="'EJ'"), dict(call='nyttRegNr("gass")[:2]', expect="'GA'"), dict(call='nyttRegNr("hydrogen")[:2]', expect="'HY'"),
       dict(desc="500 fossile: gyldig format og aldri reserverte koder", call='[nyttRegNr("fossil") for _ in range(500)]',
            check="all(len(x)==7 and x[2:].isdigit() and x[2]!='0' and x[:2].isalpha() and not set(x[:2]) & set('IMOQÆØÅ') and x[:2] not in ('GA','HY','EJ','CD') for x in r)", hint="Minst ett kjennemerke har feil format eller ugyldige bokstaver.")])

task(id="h24-caesar", exam="H24", nr="2.4", title="Cæsarchiffer", topics=["sekvenser", "lokker"], points=6,
desc="""<p>Lag <code>krypter(tekst, skift)</code> som krypterer med cæsarchiffer over det <b>norske</b> alfabetet <code>ABCDEFGHIJKLMNOPQRSTUVWXYZÆØÅ</code>. Resultatet skal ha store bokstaver og ingen mellomrom.</p>
<pre>krypter("Kryptering er gøy", 1)  →  "LSZQUFSJOHFSHÅZ"</pre>""",
starter="", solution="""def krypter(tekst, skift):
    alfabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZÆØÅ"
    resultat = ""
    for tegn in tekst.upper():
        if tegn in alfabet:
            resultat += alfabet[(alfabet.index(tegn) + skift) % len(alfabet)]
    return resultat
""",
tests=[dict(call='krypter("Kryptering er gøy", 1)', expect="'LSZQUFSJOHFSHÅZ'"), dict(call='krypter("Å", 1)', expect="'A'"), dict(call='krypter("abc", 29)', expect="'ABC'"), dict(call='krypter("D E F", -3)', expect="'ABC'")])

task(id="h24-sjakk", exam="H24", nr="2.5", title="Sjakkbrett med konger", topics=["sekvenser", "lokker"], points=6,
desc="""<p><code>opprettSjakkbrett()</code> lager en 8×8 2D-liste (tomme ruter er <code>""</code>) og plasserer to konger <code>"K"</code> på to ulike tilfeldige ruter. Returner matrisen.</p>
<p><code>finnKonger(brett)</code> skal skrive ut én linje per konge på formen <code>Konge E6</code>. Rad 0 i matrisen er rad 8 på brettet, kolonne 0 er A. Gå gjennom radene ovenfra og ned.</p>""",
starter="""import random

def opprettSjakkbrett():
    pass


def finnKonger(brett):
    pass
""",
solution="""import random

def opprettSjakkbrett():
    brett = [["" for _ in range(8)] for _ in range(8)]
    plassert = 0
    while plassert < 2:
        r, k = random.randint(0, 7), random.randint(0, 7)
        if brett[r][k] == "":
            brett[r][k] = "K"
            plassert += 1
    return brett


def finnKonger(brett):
    for r in range(8):
        for k in range(8):
            if brett[r][k] == "K":
                print(f"Konge {'ABCDEFGH'[k]}{8 - r}")
""",
tests=[dict(desc="8×8 med nøyaktig to konger (100 forsøk)", call="[opprettSjakkbrett() for _ in range(100)]", check="all(len(b)==8 and all(len(rad)==8 for rad in b) and sum(rad.count('K') for rad in b)==2 for b in r)", hint="Brettet må være 8×8 og ha nøyaktig to 'K'."),
       dict(desc="Radene er ikke samme objekt", call="opprettSjakkbrett()", check="len(set(id(rad) for rad in r)) == 8", hint="Bruk list comprehension, ikke [[''] * 8] * 8."),
       dict(setup="B = [['']*8 for _ in range(8)]; B[2][4] = 'K'; B[6][1] = 'K'", call="finnKonger(B)", stdout="Konge E6\nKonge B2")])

# ---------------------------------------------------------------- 2024 kont
task(id="k24-inputint", exam="K24", nr="7", title="input_int", topics=["unntak", "io", "lokker"], points=5,
desc="""<p>Skriv <code>input_int(ledetekst)</code> som viser ledeteksten og venter på at brukeren skriver et heltall. Hvis input ikke er et gyldig heltall, spør den på nytt helt til den får et. Returner tallet som <code>int</code>.</p>""",
starter="", solution="""def input_int(ledetekst):
    while True:
        try:
            return int(input(ledetekst))
        except ValueError:
            pass
""",
tests=[dict(inputs=["42"], call="input_int('Tall: ')", expect="42"), dict(desc="Ugyldig input to ganger før gyldig", inputs=["hei", "3.5", "-7"], call="input_int('Tall: ')", expect="-7")])

task(id="k24-passer", exam="K24", nr="8", title="Eske i kasse", topics=["sekvenser", "lokker"], points=4,
desc="""<p>Skriv <code>passer(eske, kasse)</code> der begge er <b>3-tupler</b> med dimensjoner. Esken kan roteres. Returner <code>True</code> hvis den passer (like mål er ok).</p>
<pre>passer((1,2,3), (1,2,3))  → True
passer((1,2,3), (3,1,2))  → True
passer((1,2,3), (2,2,2))  → False</pre>
<p>Hint: sorter først. Tupler har ingen <code>.sort()</code>-metode – bruk <code>sorted()</code>.</p>""",
starter="", solution="""def passer(eske, kasse):
    eske = sorted(eske)
    kasse = sorted(kasse)
    for i in range(len(eske)):
        if eske[i] > kasse[i]:
            return False
    return True
""",
tests=[dict(call="passer((1,2,3),(1,2,3))", expect="True"), dict(call="passer((1,2,3),(3,1,2))", expect="True"), dict(call="passer((1,2,3),(2,2,2))", expect="False"), dict(call="passer((5,1,1),(2,2,4))", expect="False")])

task(id="k24-readdata", exam="K24", nr="10", title="Lese strømforbruk fra fil", topics=["io", "hashede", "numpy"], points=6, packages=["numpy"],
desc="""<p>Hver linje i fila er <code>ÅÅÅÅ-MM-DD TT:MM;forbruk</code>. Første linje er overskrift. Lag <code>read_data(filename)</code> som returnerer en dictionary med dato (10 tegn) som nøkkel og et numpy-array med 24 verdier (en per time, 0 der data mangler) som verdi.</p>
<pre>Fra;Forbruk
2024-01-01 00:00;1.25
2024-01-01 01:00;0.75
2024-01-02 23:00;2.5</pre>""",
starter="""import numpy as np

def read_data(filename):
    D = {}

    return D
""",
solution="""import numpy as np

def read_data(filename):
    D = {}
    with open(filename) as f:
        f.readline()
        for line in f.readlines():
            datetime, usage = line.strip().split(";")
            date, time = datetime.split()
            hour = int(time.split(":")[0])
            if date not in D:
                D[date] = np.zeros(24)
            D[date][hour] = float(usage)
    return D
""",
tests=[dict(setup="open('strom.txt','w').write('Fra;Forbruk\\n2024-01-01 00:00;1.25\\n2024-01-01 01:00;0.75\\n2024-01-02 23:00;2.5\\n')", call="sorted(read_data('strom.txt').keys())", expect="['2024-01-01','2024-01-02']"),
       dict(call="read_data('strom.txt')['2024-01-01']", expect="np.array([1.25,0.75]+[0]*22)"),
       dict(call="read_data('strom.txt')['2024-01-02'][23]", expect="2.5")])

task(id="k24-intervall", exam="K24", nr="12", title="finn_intervall", topics=["lokker", "if"], points=5,
desc="""<p><code>finn_intervall(liste, verdi, venstre)</code>: <code>liste</code> er sortert. For <code>[1, 2, 4, 6]</code> går intervall 1 fra 1 til 2, intervall 2 fra 2 til 4, intervall 3 fra 4 til 6. Under minste tall → 0, over største → antall intervaller + 1.</p>
<p>Er <code>venstre</code> <code>True</code>, er venstre endepunkt med og høyre ikke. Er den <code>False</code>, er det motsatt.</p>
<pre>finn_intervall([1, 2, 4, 6], 0, True)   →  0
finn_intervall([1, 2, 4, 6], 2, True)   →  2
finn_intervall([1, 2, 4, 6], 2, False)  →  1
finn_intervall([1, 2, 4, 6], 7, False)  →  4</pre>""",
starter="""def finn_intervall(liste, verdi, venstre):
    intervall = 0

""",
solution="""def finn_intervall(liste, verdi, venstre):
    intervall = 0
    for x in liste:
        if (verdi > x) or (venstre and verdi == x):
            intervall += 1
        else:
            break
    return intervall
""",
tests=[dict(call="finn_intervall([1,2,4,6], 0, True)", expect="0"), dict(call="finn_intervall([1,2,4,6], 2, True)", expect="2"), dict(call="finn_intervall([1,2,4,6], 2, False)", expect="1"),
       dict(call="finn_intervall([1,2,4,6], 7, False)", expect="4"), dict(call="finn_intervall([1,2,4,6], 6, True)", expect="4"), dict(call="finn_intervall([1,2,4,6], 6, False)", expect="3")])

task(id="k24-forelegg", exam="K24", nr="13", title="Forenklet forelegg", topics=["if", "unntak", "funksjoner"], points=6,
desc="""<p><code>forenklet(fart, grense)</code> returnerer foreleggets størrelse. Lovlig fart → 0. Hvis forenklet forelegg ikke kan gis → <code>raise ValueError</code>.</p>
<p><b>Fartsgrense ≤ 60:</b> til og med 5/10/15/20/25 km/t for fort → 1150, 3150, 5650, 8200, 12700. Over 25 → ValueError.</p>
<p><b>Fartsgrense ≥ 70:</b> til og med 5/10/…/40 km/t for fort → 1150, 3150, 5050, 7050, 9550, 12700, 15200, 15850. Over 40 → ValueError.</p>""",
starter="", solution="""def forenklet(fart, grense):
    over = fart - grense
    if over <= 0:
        return 0
    if grense <= 60:
        satser = [1150, 3150, 5650, 8200, 12700]
    else:
        satser = [1150, 3150, 5050, 7050, 9550, 12700, 15200, 15850]
    trinn = (over - 1) // 5   # 1-5 -> 0, 6-10 -> 1, ...
    if trinn >= len(satser):
        raise ValueError("Kan ikke gi forenklet forelegg")
    return satser[int(trinn)]
""",
tests=[dict(call="forenklet(50, 50)", expect="0"), dict(call="forenklet(55, 50)", expect="1150"), dict(call="forenklet(56, 50)", expect="3150"), dict(call="forenklet(75, 50)", expect="12700"),
       dict(call="forenklet(76, 50)", raises="ValueError"), dict(call="forenklet(95, 80)", expect="5050"), dict(call="forenklet(120, 80)", expect="15850"), dict(call="forenklet(121, 80)", raises="ValueError")])

task(id="k24-evaluer", exam="K24", nr="19", title="Mastermind: evaluer", topics=["sekvenser", "lokker"], points=9,
desc="""<p><code>evaluer(gjett, fasit)</code> tar to lister med 4 farger. <b>Hvite</b> = riktig farge på riktig plass. <b>Sorte</b> = riktig farge på feil plass (hver brikke i fasiten kan bare telles én gang).</p>
<pre>evaluer(["R","B","Y","R"], ["R","R","R","B"])
→ skriver: 1 rett farge på rett plass (hvit) og 2 rett farge på feil plass (sort)</pre>
<p>Er alle riktige, skrives <code>Du har vunnet. Alle riktige!</code>. I denne versjonen skal funksjonen også <b>returnere</b> tuppelet <code>(hvite, sorte)</code>.</p>""",
starter="", solution="""def evaluer(gjett, fasit):
    hvite = sum(1 for g, f in zip(gjett, fasit) if g == f)
    felles = sum(min(gjett.count(c), fasit.count(c)) for c in set(gjett))
    sorte = felles - hvite
    if hvite == len(fasit):
        print("Du har vunnet. Alle riktige!")
    else:
        print(f"{hvite} rett farge på rett plass (hvit) og {sorte} rett farge på feil plass (sort)")
    return (hvite, sorte)
""",
tests=[dict(call='evaluer(["R","B","Y","R"], ["R","R","R","B"])', expect="(1,2)"), dict(call='evaluer(["G","G","G","G"], ["G","B","B","B"])', expect="(1,0)"),
       dict(call='evaluer(["P","O","Y","B"], ["B","Y","O","P"])', expect="(0,4)"), dict(call='evaluer(["R","G","B","Y"], ["R","G","B","Y"])', stdout="Du har vunnet. Alle riktige!")])

task(id="k24-lesinn", exam="K24", nr="17", title="Mastermind: brukerinput", topics=["io", "lokker", "sekvenser"], points=6,
desc="""<p><code>lesinn()</code> spør om fire farger, én om gangen (<code>Skriv inn første farge: </code>, <code>andre</code>, <code>tredje</code>, <code>fjerde</code>). Gyldige bokstaver er <code>R G B Y O P</code>. Ved ugyldig bokstav gjentas spørsmålet. Returner lista med de fire fargene.</p>""",
starter="", solution="""def lesinn():
    gyldige = "RGBYOP"
    ord = ["første", "andre", "tredje", "fjerde"]
    forsok = []
    for nr in ord:
        farge = input(f"Skriv inn {nr} farge: ").strip().upper()
        while len(farge) != 1 or farge not in gyldige:
            farge = input(f"Skriv inn {nr} farge: ").strip().upper()
        forsok.append(farge)
    return forsok
""",
tests=[dict(inputs=["B", "G", "Y", "O"], call="lesinn()", expect="['B','G','Y','O']"), dict(desc="Ugyldig 'E' og 'RG' blir avvist", inputs=["B", "G", "E", "RG", "Y", "O"], call="lesinn()", expect="['B','G','Y','O']")])

# ---------------------------------------------------------------- 2023
task(id="h23-notmutual", exam="H23", nr="11", title="Gjensidighet", topics=["hashede", "lokker"], points=6,
desc="""<p><code>not_mutual(D)</code> tar en dictionary der hver verdi er en liste. Returner lista med alle par <code>(A, B)</code> der <code>B</code> er i <code>D[A]</code>, men <code>A</code> ikke er i <code>D[B]</code> – eller <code>B</code> ikke er en nøkkel i <code>D</code>.</p>
<pre>not_mutual({1: [2, 3], 2: [1, 3], 3: [1, 4]})  →  [(2, 3), (3, 4)]</pre>""",
starter="", solution="""def not_mutual(D):
    result = []
    for k in D:
        for v in D[k]:
            if v not in D or k not in D[v]:
                result.append((k, v))
    return result
""",
tests=[dict(call="not_mutual({1:[2,3], 2:[1,3], 3:[1,4]})", expect="[(2,3),(3,4)]"), dict(call="not_mutual({'a':['b'], 'b':['a']})", expect="[]"), dict(call="not_mutual({})", expect="[]")])

task(id="h23-midtkvadrat", exam="H23", nr="12", title="Midtkvadrat", topics=["sekvenser", "uttrykk"], points=5,
desc="""<p><code>midtkvadrat(n)</code> kvadrerer <code>n</code> og returnerer tallet som består av de fire midterste sifrene. Har kvadratet et oddetall sifre, hopper vi over et <b>partall</b> sifre før de fire midterste. Er kvadratet mindre enn 1000, returneres hele tallet.</p>
<pre>midtkvadrat(1234)  →  2275     # 1234² = 1522756, hopp over "15" og "6"</pre>""",
starter="", solution="""def midtkvadrat(n):
    sq = n * n
    if sq < 1000:
        return sq
    s = str(sq)
    length = len(s)
    start = (length - 4) // 2
    if length % 2 == 1 and start % 2 == 1:
        start = length - 4 - start
    return int(s[start:start + 4])
""",
tests=[dict(call="midtkvadrat(1234)", expect="2275"), dict(call="midtkvadrat(30)", expect="900"), dict(call="midtkvadrat(5678)", expect="2396"), dict(call="midtkvadrat(100)", expect="1000"), dict(call="midtkvadrat(123)", expect="1512")])

task(id="h23-mac", exam="H23", nr="13", title="MAC", topics=["funksjoner"], points=4,
desc="""<p><code>mac(key, message, hash)</code> tar to heltall og en funksjon <code>hash</code>.</p>
<ol><li>Multipliser <code>key</code> og <code>message</code></li><li>Beregn <code>hash</code> av verdien fra trinn 1</li><li>Multipliser <code>key</code> med verdien fra trinn 2</li><li>Beregn <code>hash</code> av verdien fra trinn 3 og returner den</li></ol>""",
starter="", solution="""def mac(key, message, hash):
    return hash(key * hash(key * message))
""",
tests=[dict(call="mac(3, 5, lambda x: x % 7)", expect="3"), dict(call="mac(2, 10, lambda x: x + 1)", expect="43")])

task(id="h23-compress", exam="H23", nr="14", title="Komprimer", topics=["sekvenser", "lokker"], points=6,
desc="""<p><code>compress(text)</code> erstatter alle sekvenser med minst to like tegn etter hverandre med antallet fulgt av tegnet.</p>
<pre>compress("AAAABBBCCDAA")  →  "4A3B2CD2A"</pre>""",
starter="", solution="""def compress(text):
    result = ""
    i = 0
    while i < len(text):
        count = 1
        while i + count < len(text) and text[i + count] == text[i]:
            count += 1
        if count > 1:
            result += str(count)
        result += text[i]
        i += count
    return result
""",
tests=[dict(call='compress("AAAABBBCCDAA")', expect="'4A3B2CD2A'"), dict(call='compress("")', expect="''"), dict(call='compress("ABC")', expect="'ABC'"), dict(call='compress("ZZZZZZZZZZZZ")', expect="'12Z'")])

task(id="h23-colsums", exam="H23", nr="15", title="Legg til kolonnesummer", topics=["numpy", "io", "unntak"], points=6, packages=["numpy"],
desc="""<p><code>add_column_sums(filename)</code> leser en tabell med flyttall fra fil, summerer hver kolonne og skriver tabellen tilbake til <b>samme</b> fil med summene som en ekstra rad. Ved enhver feil returneres <code>False</code>, ellers <code>True</code>.</p>
<p>Nyttig: <code>np.loadtxt</code>, <code>np.sum(data, axis=0)</code>, <code>np.vstack</code>, <code>np.savetxt</code>.</p>""",
starter="""import numpy as np

def add_column_sums(filename):
    pass
""",
solution="""import numpy as np

def add_column_sums(filename):
    try:
        data = np.loadtxt(filename)
        column_sums = np.sum(data, axis=0)
        data = np.vstack([data, column_sums])
        np.savetxt(filename, data)
    except Exception:
        return False
    return True
""",
tests=[dict(setup="open('tab.txt','w').write('1 2 3\\n4 5 6\\n')", call="add_column_sums('tab.txt')", expect="True"),
       dict(call="np.loadtxt('tab.txt')", expect="np.array([[1,2,3],[4,5,6],[5,7,9]])"),
       dict(call="add_column_sums('finnes_ikke.txt')", expect="False")])

task(id="h23-board", exam="H23", nr="17–18", title="4 på rad: lag og skriv ut brett", topics=["sekvenser", "lokker"], points=10,
desc="""<p>Brettet er en 2D-liste med <b>6 rader og 7 kolonner</b> der <code>'*'</code> er tom rute.</p>
<ul><li><code>create_board()</code> returnerer et tomt brett. (Pass på at radene ikke er samme objekt!)</li>
<li><code>print_board(board)</code> skriver ut hver rad på sin egen linje, rutene separert med ett mellomrom.</li></ul>
<pre>* * * * * * *
* * * * * * *
...</pre>""",
starter="""def create_board():
    pass


def print_board(board):
    pass


board = create_board()
print_board(board)
""",
solution="""def create_board():
    return [['*' for _ in range(7)] for _ in range(6)]


def print_board(board):
    for row in board:
        print(' '.join(row))


board = create_board()
print_board(board)
""",
tests=[dict(call="create_board()", expect="[['*']*7 for _ in range(6)]"), dict(desc="Radene er uavhengige", setup="b = create_board(); b[0][0] = 'R'", call="sum(row.count('R') for row in b)", expect="1"),
       dict(setup="b2 = create_board(); b2[5][0] = 'Y'", call="print_board(b2)", stdout="* * * * * * *\n* * * * * * *\n* * * * * * *\n* * * * * * *\n* * * * * * *\nY * * * * * *")])

task(id="h23-place", exam="H23", nr="19", title="4 på rad: plasser brikke", topics=["io", "unntak", "lokker"], points=6,
desc="""<p><code>place_piece(board, yellow_player_turn)</code> spør brukeren om en kolonne (0–6) helt til input er gyldig (et heltall i området, og kolonnen er ikke full). Brikken (<code>'Y'</code> hvis <code>yellow_player_turn</code> er sann, ellers <code>'R'</code>) havner på laveste ledige rad i kolonnen. Returner brettet.</p>
<p>Hint: <code>int("abc")</code> gir <code>ValueError</code>.</p>""",
starter="""def place_piece(board, yellow_player_turn):
    pass
""",
solution="""def place_piece(board, yellow_player_turn):
    piece = 'Y' if yellow_player_turn else 'R'
    while True:
        try:
            col = int(input("Velg kolonne (0-6): "))
        except ValueError:
            print("Ugyldig input")
            continue
        if 0 <= col <= 6 and board[0][col] == '*':
            break
        print("Ugyldig kolonne")
    for row in range(len(board) - 1, -1, -1):
        if board[row][col] == '*':
            board[row][col] = piece
            break
    return board
""",
tests=[dict(setup="B = [['*']*7 for _ in range(6)]", inputs=["3"], call="place_piece(B, True)[5][3]", expect="'Y'"),
       dict(inputs=["3"], call="place_piece(B, False)[4][3]", expect="'R'"),
       dict(desc="Ugyldig input avvises: 'x', '9', så 0", inputs=["x", "9", "0"], call="place_piece(B, True)[5][0]", expect="'Y'"),
       dict(desc="Full kolonne avvises", setup="F = [['R']+['*']*6 for _ in range(6)]", inputs=["0", "1"], call="place_piece(F, True)[5][1]", expect="'Y'")])

task(id="h23-gameover", exam="H23", nr="20", title="4 på rad: game over", topics=["lokker", "sekvenser"], points=10,
desc="""<p><code>check_if_game_over(board)</code> returnerer <code>True</code> hvis en spiller har fire på rad horisontalt, vertikalt eller diagonalt (begge retninger), eller hvis brettet er fullt. Ellers <code>False</code>.</p>""",
starter="", solution="""def check_if_game_over(board):
    rows, cols = len(board), len(board[0])
    for r in range(rows):
        for c in range(cols):
            p = board[r][c]
            if p == '*':
                continue
            for dr, dc in [(0, 1), (1, 0), (1, 1), (1, -1)]:
                if all(0 <= r + k*dr < rows and 0 <= c + k*dc < cols and board[r + k*dr][c + k*dc] == p for k in range(4)):
                    return True
    return all('*' not in row for row in board)
""",
tests=[dict(setup="E = [['*']*7 for _ in range(6)]", call="check_if_game_over(E)", expect="False"),
       dict(desc="Horisontal", setup="H = [['*']*7 for _ in range(6)]; H[5][2:6] = ['R']*4", call="check_if_game_over(H)", expect="True"),
       dict(desc="Vertikal", setup="V = [['*']*7 for _ in range(6)]\nfor i in range(2,6): V[i][6] = 'Y'", call="check_if_game_over(V)", expect="True"),
       dict(desc="Diagonal /", setup="D1 = [['*']*7 for _ in range(6)]\nfor k in range(4): D1[5-k][k] = 'R'", call="check_if_game_over(D1)", expect="True"),
       dict(desc="Diagonal \\", setup="D2 = [['*']*7 for _ in range(6)]\nfor k in range(4): D2[2+k][3+k] = 'Y'", call="check_if_game_over(D2)", expect="True"),
       dict(desc="Tre på rad er ikke nok", setup="T = [['*']*7 for _ in range(6)]; T[5][0:3] = ['R']*3; T[5][3] = 'Y'", call="check_if_game_over(T)", expect="False"),
       dict(desc="Fullt brett uten vinner", setup="Full = [[('R' if (c//2 + r) % 2 else 'Y') for c in range(7)] for r in range(6)]", call="check_if_game_over(Full)", expect="True")])

task(id="h23-save", exam="H23", nr="21", title="4 på rad: lagre spill", topics=["io"], points=5,
desc="""<p><code>save_game(board, filepath)</code> skriver brettet til fil: tegnene i hver rad tett i tett, én rad per linje.</p>
<pre>*******
*******
...
YR*****</pre>""",
starter="", solution="""def save_game(board, filepath):
    with open(filepath, 'w') as f:
        for row in board:
            f.write(''.join(row) + '\\n')
""",
tests=[dict(setup="B = [['*']*7 for _ in range(6)]; B[5][0]='Y'; B[5][1]='R'", call="(save_game(B, 'spill.txt'), open('spill.txt').read().splitlines())[1]", expect="['*******']*5 + ['YR*****']")])

# ---------------------------------------------------------------- Øvingsoppgaver fra forelesning
task(id="f-timeit", exam="Øving", nr="", title="Tidtaking: liste vs. mengde", topics=["tidtaking", "hashede"], points=0,
desc="""<p>Lag <code>sammenlign(n)</code> som lager <code>L = list(range(n))</code> og <code>S = set(L)</code>, og måler med <code>time.perf_counter()</code> hvor lang tid det tar å sjekke <code>n - 1 in L</code> og <code>n - 1 in S</code> 1000 ganger hver. Returner tuppelet <code>(tid_liste, tid_mengde)</code> i sekunder.</p>
<p>Prøv med <code>n = 100_000</code> og se forskjellen. Hvorfor er mengden så mye raskere?</p>""",
starter="""import time

def sammenlign(n):
    pass


print(sammenlign(100_000))
""",
solution="""import time

def sammenlign(n):
    L = list(range(n))
    S = set(L)
    t0 = time.perf_counter()
    for _ in range(1000):
        n - 1 in L
    t1 = time.perf_counter()
    for _ in range(1000):
        n - 1 in S
    t2 = time.perf_counter()
    return (t1 - t0, t2 - t1)


print(sammenlign(100_000))
""",
tests=[dict(call="sammenlign(20000)", check="isinstance(r, tuple) and len(r) == 2 and r[0] > r[1] > 0", hint="Forventet et tuppel (tid_liste, tid_mengde) der lista er tregest.")])
