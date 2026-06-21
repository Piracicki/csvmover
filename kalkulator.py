from operacje import Operacje

class Kalkulator:
    def __init__(self):
        self.historia = []
        self.operacje = Operacje()
    
    def oblicz(self, a, b, operacja):
        """Wykonuje obliczenie na podstawie wybranej operacji"""
        if operacja == '+':
            wynik = self.operacje.dodaj(a, b)
        elif operacja == '-':
            wynik = self.operacje.odejmij(a, b)
        elif operacja == '*':
            wynik = self.operacje.pomnoz(a, b)
        elif operacja == '/':
            wynik = self.operacje.podziel(a, b)
        elif operacja == '**':
            wynik = self.operacje.potega(a, b)
        elif operacja == '%':
            wynik = self.operacje.modulo(a, b)
        else:
            wynik = "Błąd: Nieznana operacja!"
        
        # Dodaj do historii
        self.historia.append(f"{a} {operacja} {b} = {wynik}")
        return wynik
    
    def pierwiastek(self, a):
        """Oblicza pierwiastek kwadratowy"""
        wynik = self.operacje.pierwiastek(a)
        self.historia.append(f"√{a} = {wynik}")
        return wynik
    
    def wyswietl_historie(self):
        """Wyświetla historię obliczeń"""
        if not self.historia:
            print("\nHistoria jest pusta!")
            return
        
        print("\n╔════════════════════════════════╗")
        print("║      HISTORIA OBLICZEŃ         ║")
        print("╚════════════════════════════════╝")
        for i, operacja in enumerate(self.historia, 1):
            print(f"{i}. {operacja}")
    
    def wyczysc_historie(self):
        """Czyści historię"""
        self.historia = []
        print("\nHistoria została wyczyszczona!")
    
    def wyswietl_menu(self):
        """Wyświetla menu kalkulatora"""
        print("\n╔════════════════════════════════╗")
        print("║        KALKULATOR v1.0         ║")
        print("╚════════════════

