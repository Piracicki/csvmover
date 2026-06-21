class Operacje:
    @staticmethod
    def dodaj(a, b):
        """Dodawanie dwóch liczb"""
        return a + b
    
    @staticmethod
    def odejmij(a, b):
        """Odejmowanie dwóch liczb"""
        return a - b
    
    @staticmethod
    def pomnoz(a, b):
        """Mnożenie dwóch liczb"""
        return a * b
    
    @staticmethod
    def podziel(a, b):
        """Dzielenie dwóch liczb"""
        if b == 0:
            return "Błąd: Dzielenie przez zero!"
        return a / b
    
    @staticmethod
    def potega(a, b):
        """Potęgowanie"""
        return a ** b
    
    @staticmethod
    def pierwiastek(a):
        """Pierwiastek kwadratowy"""
        if a < 0:
            return "Błąd: Pierwiastek z liczby ujemnej!"
        return a ** 0.5
    
    @staticmethod
    def modulo(a, b):
        """Reszta z dzielenia"""
        if b == 0:
            return "Błąd: Dzielenie przez zero!"
        return a % b
