cislo_1 = float(input("Zadej první číslo: "))
cislo_2 = float(input("Zadej druhé číslo: "))
operace = input("Zadej operaci (+, -, *, /, //, %): ").strip( )

match operace:
    case "+" | "plus": 
        print(f"vysledek {cislo_1}+{cislo_2}: {cislo_1 + cislo_2}")
    case "-" | "minus":
        print(f"vysledek {cislo_1}-{cislo_2}: {cislo_1 - cislo_2}") 
    case "*" | "krat":
        print(f"vysledek {cislo_1}*{cislo_2}: {cislo_1 * cislo_2}")
    case "/" | "deleno":
        if cislo_2 == 0:
            print("Chyba: Dělení nulou není povoleno.")
        else:
            print(f"vysledek {cislo_1}/{cislo_2}: {cislo_1 / cislo_2}")
    case "//" | "celo":
        if cislo_2 == 0:
            print("Chyba: Dělení nulou není povoleno.")
        else:
            print(f"vysledek {cislo_1}//{cislo_2}: {cislo_1 // cislo_2}")
    case "%" | "zbytek":
        if cislo_2 == 0:
            print("Chyba: Dělení nulou není povoleno.")
        else:
            print(f"vysledek {cislo_1}%{cislo_2}: {cislo_1 % cislo_2}")
