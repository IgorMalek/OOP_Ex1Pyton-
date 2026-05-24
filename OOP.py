COLOR_BLUE = '\033[94m'
COLOR_RESET = '\033[0m'


def run_calculator():
    print("\n--- Prosty kalkulator ---")

    while True:
        try:
            liczba1 = float(input("Podaj pierwszą liczbę: "))
            break
        except ValueError:
            print("Błąd: Nieprawidłowe dane! Podaj wartość liczbową.")

    operacja = ""
    while operacja not in ("+", "-", "*", "/"):
        operacja = input("Wybierz działanie (+, -, *, /): ")
        if operacja not in ("+", "-", "*", "/"):
            print("Błąd: Nieprawidłowe działanie! Wprowadź +, -, * lub /.")

    while True:
        try:
            liczba2 = float(input("Podaj drugą liczbę: "))
            break
        except ValueError:
            print("Błąd: Nieprawidłowe dane! Podaj wartość liczbową.")

    if operacja == "+":
        wynik = liczba1 + liczba2
    elif operacja == "-":
        wynik = liczba1 - liczba2
    elif operacja == "*":
        wynik = liczba1 * liczba2
    elif operacja == "/":
        if liczba2 != 0:
            wynik = liczba1 / liczba2
        else:
            print("Błąd: Nie można dzielić przez zero!")
            return

    # Wyświetl wynik jako liczbę całkowitą, jeśli nie ma części ułamkowej
    wynik_str = int(wynik) if wynik == int(wynik) else wynik
    print(f"Wynik: {wynik_str}")


def run_temperature_converter():
    print("\n--- Konwerter temperatur ---")

    kierunek = ""
    while kierunek not in ("C", "F"):
        kierunek = input("Wybierz konwersję (C – Celsjusz na Fahrenheita, F – Fahrenheit na Celsjusza): ").upper()
        if kierunek not in ("C", "F"):
            print("Błąd: Nieprawidłowy wybór! Wprowadź C lub F.")

    while True:
        try:
            temperatura = float(input("Podaj temperaturę: "))
            break
        except ValueError:
            print("Błąd: Nieprawidłowe dane! Podaj wartość liczbową.")

    if kierunek == "C":
        fahrenheit = temperatura * 1.8 + 32
        print(f"{temperatura:g}°C = {fahrenheit:g}°F")
    elif kierunek == "F":
        celsius = (temperatura - 32) / 1.8
        print(f"{temperatura:g}°F = {celsius:.2f}°C")


def run_grade_average():
    print("\n--- Średnia ocen ucznia ---")

    while True:
        try:
            liczba_ocen = int(input("Podaj liczbę ocen: "))
            if liczba_ocen > 0:
                break
            else:
                print("Błąd: Liczba ocen musi być większa od zera.")
        except ValueError:
            print("Błąd: Nieprawidłowe dane! Podaj liczbę całkowitą.")

    suma = 0.0

    for i in range(liczba_ocen):
        while True:
            try:
                ocena = float(input(f"Podaj ocenę {i + 1} (1–6): "))
                if 1 <= ocena <= 6:
                    suma += ocena
                    break
                else:
                    print("Błąd: Ocena musi być w przedziale 1–6. Spróbuj ponownie.")
            except ValueError:
                print("Błąd: Nieprawidłowe dane! Podaj wartość liczbową.")

    srednia = suma / liczba_ocen
    print(f"Średnia: {srednia:.2f}")

    if srednia >= 3.0:
        print("Uczeń zdał.")
    else:
        print("Uczeń nie zdał.")


def main():
    is_running = True

    while is_running:
        print(f"{COLOR_BLUE}")
        print("Dostępne programy:")
        print("1. Prosty kalkulator")
        print("2. Konwerter temperatur")
        print("3. Średnia ocen ucznia")
        print("4. Wyjście")
        wybor = input(f"Wybierz program (1, 2, 3 lub 4): {COLOR_RESET}")

        if wybor == "1":
            run_calculator()
        elif wybor == "2":
            run_temperature_converter()
        elif wybor == "3":
            run_grade_average()
        elif wybor == "4":
            is_running = False
        else:
            print("\nBłąd: Nieprawidłowy wybór! Wprowadź 1, 2, 3 lub 4.")


if __name__ == "__main__":
    main()