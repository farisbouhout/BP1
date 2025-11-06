# ------------------------------------------
# bestelmenu.py - Opdracht week 05
# ------------------------------------------
# Auteur: [jouw naam hier]
# Doel: Een bestelmenu maken voor een eetcafé
# ------------------------------------------

# 1️⃣ Dictionary met gerechten en prijzen
menu = {
    "pizza": 8.50,
    "pasta": 7.00,
    "salade": 6.50,
    "soep": 4.00,
    "hamburger": 9.00
}

# 2️⃣ Functie om het menu te tonen
def toon_menu():
    """Toont het menu netjes onder elkaar"""
    print("\n--- MENU ---")
    for gerecht, prijs in menu.items():
        print(f"{gerecht.capitalize():<15} - €{prijs:.2f}")
    print("-------------\n")

# 3️⃣ Functie om bestelling op te nemen
def neem_bestelling_op():
    """Vraagt gerechten aan de gebruiker en slaat ze op in een dictionary"""
    bestelling = {}

    while True:
        gerecht = input("Wat wilt u bestellen? ").lower()

        if gerecht == "klaar":
            print("Bestelling afgesloten.\n")
            break
        elif gerecht not in menu:
            print(f"'{gerecht}' staat niet op het menu!")
            continue
        else:
            # Voeg toe of verhoog aantal
            if gerecht in bestelling:
                bestelling[gerecht] += 1
            else:
                bestelling[gerecht] = 1

    return bestelling

# 4️⃣ Functie om de totaalprijs te berekenen
def bereken_totaal(bestelling):
    """Bereken en toon de rekening"""
    totaal = 0
    print("--- UW REKENING ---")
    for gerecht, aantal in bestelling.items():
        prijs = menu[gerecht] * aantal
        totaal += prijs
        print(f"{gerecht.capitalize():<15} x{aantal:<3} = €{prijs:.2f}")
    print("--------------------")
    print(f"TOTAAL TE BETALEN: €{totaal:.2f}\n")

# 5️⃣ Main-functie
def main():
    """Hoofdprogramma dat het menu toont, bestelling opneemt en totaal berekent"""
    toon_menu()
    bestelling = neem_bestelling_op()
    if bestelling:
        bereken_totaal(bestelling)
    else:
        print("Geen bestelling geplaatst.")

# Start het programma
if __name__ == "__main__":
    main()
