
# ************************************************************
# Análisis de telemetría y ascenso de una sonda meteorológica
# estratosférica
# ************************************************************

import physics
import gui


def main():

    # Se tienen que pasar radio y slider como argumentos
    # para mantener las referencias activas durante todo
    # el código y permitir que los controles funcionen.

    radio, slider1, slider2 = gui.crea_ejes()

    physics.solve(-10, 145)

    gui.display_results(radio, slider1, slider2)


#***********************************************************************
# MAIN
#***********************************************************************

if __name__ == "__main__":

    main()
