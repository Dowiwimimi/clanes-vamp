#clase derivada de vampiro ancestral
#hereda de vampiro y redefine el comportamiento

from Modelos.V4mp import Vampiro

class VampiroAncestral(Vampiro):
    def __init__(self, clan, nivel_sangre, era):
        super().__init__(clan, nivel_sangre) #herencia
        self.era = era

    #este es polimorfirmo, sobrescribe el metodo de la clase base
    def alimentarse(self):
        return (
            f"El vampiro ancestral del clan {self.get_clan()} "
            f"absorbe sangre prohibida pero magistrallll de la era {self.era}."
        )