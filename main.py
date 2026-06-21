from kalkulator import Kalkulator

def main():
    kalkulator = Kalkulator()
    
    print("╔════════════════════════════════════════╗")
    print("║           KALKULATOR v1.0              ║")
    print("╚════════════════════════════════════════╝")
    
    while True:
        print("\n--- MENU GŁÓWNE ---")
        print("1. Dodawanie (+)")
        print("2. Odejmowanie (-)")
        print("3. Mnożenie (*)")
        print("4. Dzielenie (/)")
        print("5. Potęgowanie (**)")
        print("6. Modulo (%)")
        print("7. Pierwiastek kwadratowy (√)")
        print("8. Historia obliczeń")
        print("9. Wyczyść historię")
        print("0. Wyjście")
        
        wybor = input("\nWybierz opcję (0-9): ").strip()
        
        if wybor == '0':
            print("\nDziękuję za użycie kalkulatora! 👋")
            break
        
        elif wybor == '1':
            try:
                a = float(input("Podaj pierwszą liczbę: "))
                b = float(input("Podaj drugą liczbę: "))
                wynik = kalkulator.oblicz(a, b, '+')
                print(f"\nWynik: {a} + {b} = {wynik}")
            except ValueError:
                print("❌ Błąd: Podaj poprawne liczby!")
        
        elif wybor == '2':
            try:
                a = float(input("Podaj pierwszą liczbę: "))
                b = float(input("Podaj drugą liczbę: "))
                wynik = kalkulator.oblicz(a, b, '-')
                print(f"\nWynik: {a} - {b} = {wynik}")
            except ValueError:
                print("❌ Błąd: Podaj poprawne liczby!")
        
        elif wybor == '3':
            try:
                a = float(input("Podaj pierwszą liczbę: "))
                b = float(input("Podaj drugą liczbę: "))
                wynik = kalkulator.oblicz(a, b, '*')
                print(f"\nWynik: {a} * {b} = {wynik}")
            except ValueError:
                print("❌ Błąd: Podaj poprawne liczby!")
        
        elif wybor == '4':
            try:
                a = float(input("Podaj pierwszą liczbę: "))
                b = float(input("Podaj drugą liczbę: "))
                wynik = kalkulator.oblicz(a, b, '/')
                print(f"\nWynik: {a} / {b} = {wynik}")
            except ValueError:
                print("❌ Błąd: Podaj poprawne liczby!")
        
        elif wybor == '5':
            try:
                a = float(input("Podaj liczbę: "))
                b = float(input("Podaj potęgę: "))
                wynik = kalkulator.oblicz(a, b, '**')
                print(f"\nWynik: {a} ** {b} = {wynik}")
            except ValueError:
                print("❌ Błąd: Podaj poprawne liczby!")
        
        elif wybor == '6':
            try:
                a = float(input("Podaj pierwszą liczbę: "))
                b = float(input("Podaj drugą liczbę: "))
                wynik = kalkulator.oblicz(a, b, '%')
                print(f"\nWynik: {a} % {b} = {wynik}")
            except ValueError:
                print("

