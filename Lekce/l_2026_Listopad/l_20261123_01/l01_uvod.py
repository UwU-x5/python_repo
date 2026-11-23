print("Ahoj světe! Vítejte v kurzu Pythonu.")

# Toto je celořádkový komentář
print("Program běží.")  # Komentář může být i za příkazem (oddělený alespoň 2 mezerami)
print("Python", "je", "skvělý")               # Vypíše: Python je skvělý
print("2026", "11", "12", sep="-")            # Vypíše: 2026-11-12
print("Načítám data", end="... ")
print("Hotovo!")                              # Vypíše na stejný řádek: Načítám data... Hotovo!
print()                                       # Prázdný print() pouze odřádkuje

skore = 0          # Zavedení proměnné skore s hodnotou 0
skore = skore + 10 # Zvýšení hodnoty o 10 (nyní 10)
print(f"Skóre: {skore}")

# Stejná výchozí hodnota pro více proměnných
body_domaci = body_hoste = 0

# Rozbalení více hodnot na jednom řádku (počet stran musí sedět)
sirka, vyska = 1920, 1080

leva_kapsa = "klíče"
prava_kapsa = "mobil"

# Elegantní pythonovské prohození hodnot
leva_kapsa, prava_kapsa = prava_kapsa, leva_kapsa

print(leva_kapsa)   # mobil
print(prava_kapsa)  # klíče

cena = 49.90
aktivni = True
nic = None

print(type(cena))     # <class 'float'>
print(type(aktivni))  # <class 'bool'>
print(type(nic))      # <class 'NoneType'>

rok_narozeni_text = input("Zadejte rok narození: ")
rok_narozeni = int(rok_narozeni_text)  # Převod textu např. "2009" na celé číslo 2009

# V praxi obojí spojujeme do jednoho řádku:
cena_za_kus = float(input("Zadejte cenu za kus v Kč: "))
pocet_kusu = int(input("Zadejte počet kusů: "))

celkem = cena_za_kus * pocet_kusu
print("Celková cena v Kč:", celkem)

obyvatele_cr = 10_900_000   # Stejné jako 10900000, ale mnohem čitelnější
binarni = 0b1010            # Dvojkově 1010 -> desítkově 10
osmickove = 0o17            # Osmičkově 17  -> desítkově 15
sestnactkove = 0xFF         # Šestnáctkově FF -> desítkově 255

print(obyvatele_cr, binarni, osmickove, sestnactkove)  # 10900000 10 15 255

celkem_minut = 135
hodiny = celkem_minut // 60           # 2 (celé hodiny)
zbyvajici_minuty = celkem_minut % 60  # 15 (zbytek po dělení 60)

# Zkrácené přiřazení šetří psaní při úpravě existující proměnné:
pokladna = 500
pokladna += 120   # Totéž jako: pokladna = pokladna + 120 (nyní 620)
pokladna -= 50    # Totéž jako: pokladna = pokladna - 50  (nyní 570)

veta_1 = ' Řekl: "Programování mě baví!" '
veta_2 = "Tohle je Petrův notebook."

nabidka = """Denní menu:
1. Česnečka - 45 Kč
2. Svíčková - 165 Kč"""
print(nabidka)

# Bez předpony r by se \n pochopilo jako nový řádek a \t jako tabulátor!
cesta = r"C:\novy_projekt\test\skript.py"
print(cesta)  # Vypíše přesně: C:\novy_projekt\test\skript.py

oddelovac = "=" * 30
surovy_vstup = "   Jan Novák   "

ciste_jmeno = surovy_vstup.strip()   # Odstraní mezery (a odřádkování) na okrajích
print(oddelovac)
print(ciste_jmeno.upper())           # JAN NOVÁK (vše velkými písmeny)
print(ciste_jmeno.lower())           # jan novák (vše malými písmeny)
print(len(ciste_jmeno))              # 9 (počet znaků očištěného jména)

produkt = "Sešit A4"
cena = 29.5
kusy = 3

# Do složených závorek lze psát proměnné, výpočty i volání funkcí/metod:
print(f"Kupujete {kusy}x {produkt.upper()} za celkem {cena * kusy} Kč.")

print(f"{'Položka':<18} | {'Cena':>10}")
print("-" * 31)
print(f"{'Chléb Šumava':<18} | {42.90:>7.2f} Kč")
print(f"{'Máslo 250 g':<18} | {64.50:>7.2f} Kč")

# ŠPATNĚ – spojí dva texty ("10" + "20" -> "1020"):
a = input("Zadejte první číslo: ")
b = input("Zadejte druhé číslo: ")
print(a + b)

# SPRÁVNĚ – převod vstupu na číslo:
a = float(input("Zadejte první číslo: "))
b = float(input("Zadejte druhé číslo: "))
print(a + b)

# ŠPATNĚ – v kódu vytvoří dvojici čísel (tuple) a ve float("3,14") vyvolá ValueError:
pi = 3,14

# SPRÁVNĚ:
pi = 3.14

cena = 150

# ŠPATNĚ – vypíše doslova: Cena je {cena} Kč
print("Cena je {cena} Kč")

# SPRÁVNĚ – vypíše: Cena je 150 Kč
print(f"Cena je {cena} Kč")

# ŠPATNĚ – obsahuje \n a \t, takže cestu rozlomí na nový řádek a tabulátor:
cesta = "C:\novy\tabulka.xlsx"

# SPRÁVNĚ – surový (raw) řetězec s předponou r:
cesta = r"C:\novy\tabulka.xlsx"

# ŠPATNĚ – přepíše vestavěnou funkci str(), takže str(42) následně selže:
str = "Ahoj"

# SPRÁVNĚ – zvolte výstižný název proměnné:
pozdrav = "Ahoj"