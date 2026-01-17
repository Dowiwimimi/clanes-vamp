#clase base: vampiro
# aplica encapsulacion y define un comportamiento común

class Vampiro:
    def __init__(self, clan, nivel_sangre):
        self.__clan = clan #atributo privado, es encapsulado

        self.__nivel_sangre = nivel_sangre

    def get_clan(self):
        return self.__clan

    def get_nivel_sangre(self):
        return self.__nivel_sangre

    # será sobrescrito, es polimorfismo
    def alimentarse(self):
        return "El vampiro se alimenta como nunca bajo la luna."
