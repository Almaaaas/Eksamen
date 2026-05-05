class Batteri:
    def __init__(self, batteriID = str, energinivå = float, energikapasitet = float):
        self.__batteriID = batteriID
        self.__energinivå = energinivå
        self.__energikapasitet = energikapasitet
        
    def ladOpp(self, energi: float):
        if energi > 0 and energi < self.__energikapasitet:
            self.__energinivå += energi
    
    def brukEnergi(self, energi: float):
        try:
            energi = float(energi)
            if energi <= self.__energinivå:
                self.__energinivå -= energi

        except:
            print("Du må bruke en gyldig verdi for energi. Vennligst skriv inn et desimaltall")
    
    def visEnerginivå(self):
        return self.__energinivå
    
mittBatteri = Batteri("b1", 50, 100)

mittBatteri.brukEnergi(70)
print(mittBatteri.visEnerginivå())

mittBatteri.ladOpp(-3)
print(mittBatteri.visEnerginivå())

mittBatteri.brukEnergi("50%")

