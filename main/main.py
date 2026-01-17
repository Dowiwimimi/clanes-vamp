#punto de inicio del sistema vampírico :p

from Modelos.V4mp import Vampiro
from Modelos.v4mp_ancestral import VampiroAncestral
from Servicioss.ritual import Ritual

def main():
    vampiro_comun = Vampiro("Luna perfecta, la elegida y esperada", 45)
    vampiro_antiguo = VampiroAncestral("Sombra frivolas", 100, "viejote pero elegante y audaz")

    ritual = Ritual()
    ritual.ejecutar(vampiro_comun)
    ritual.ejecutar(vampiro_antiguo)

if __name__ == "__main__":
    main()