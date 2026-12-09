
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

    radio, slider = gui.crea_ejes()

    physics.solve(-10)

    gui.display_results(radio, slider)


#***********************************************************************
# MAIN
#***********************************************************************

if __name__ == "__main__":

    main()
