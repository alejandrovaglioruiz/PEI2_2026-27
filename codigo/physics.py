
import numpy as np
import mathematics
import gui


#***********************************************************************
# DATOS DE CALIBRACIÓN DEL ANEMÓMETRO 3D
#***********************************************************************

# Matriz de calibración del anemómetro 3D (Voltajes)
# y vector de velocidades de viento de referencia (m/s)

voltajes_anemometro = [
    [1.2, 0.3, 0.1],
    [0.2, 1.5, 0.4],
    [0.1, 0.2, 1.1]
]

viento_referencia = [15.5, -5.2, 3.1]


#***********************************************************************
# DATOS DE CALIBRACIÓN DEL ALTÍMETRO BAROMÉTRICO
#***********************************************************************

# Voltaje (V) frente a Presión logarítmica (ln(Pa))

v_sensor = [0.5, 1.2, 2.0, 2.8, 3.5, 4.1, 5.0]

ln_presion = [11.5, 10.8, 9.9, 9.1, 8.2, 7.5, 6.4]


#***********************************************************************
# TELEMETRÍA DE LA SONDA
#***********************************************************************

# Tiempos de recepción (s) y altitud registrada (m)

t_telemetria = [0, 12, 25, 43, 58, 71, 89, 105, 120, 145]

altitud_cruda = [500, 650, 820, 1050, 1280, 1500, 1790, 2100, 2350, 2800]


#***********************************************************************
# PERFIL DE TEMPERATURA ATMOSFÉRICA
#***********************************************************************

# Modelo polinómico ajustado:
# T(t) = 15 - 0.05*t - 0.001*t^2 - 2e-5*t^3


#***********************************************************************
# CONSUMO DE POTENCIA DEL CALEFACTOR
#***********************************************************************

# Datos de consumo de potencia del calefactor de a bordo (W)
# Se calcularán a partir de los tiempos interpolados
# en el apartado de altitud.


#***********************************************************************
# VARIABLES GLOBALES
#***********************************************************************

# Se utilizan variables globales para no calcular varias veces
# las listas h_ref, t_ref y v_ref, mejorando así la eficiencia
# del programa mediante funciones que permiten guardarlas
# y utilizarlas posteriormente.

h_ref = []
t_ref = []
v_ref = []


def set_t(values):
    global t_ref
    t_ref = list(values)


def set_h(values):
    global h_ref
    h_ref = list(values)


def set_v(values):
    global v_ref
    v_ref = list(values)


def get_t():
    return t_ref


def get_h():
    return h_ref


def get_v():
    return v_ref


#***********************************************************************
# EJECUCIÓN GENERAL
#***********************************************************************

def solve(temp, energ):

    solve_1()
    solve_2()
    solve_3()
    solve_4(temp)
    solve_5()
    solve_6(energ)


#***********************************************************************
# EJERCICIO 1: CALIBRACIÓN DEL ANEMÓMETRO
#***********************************************************************

def solve_1():

    velocity = mathematics.my_solve_system(
        np.array(voltajes_anemometro),
        np.array(viento_referencia)
    )

    gui.display_1(velocity)


#***********************************************************************
# EJERCICIO 2: CALIBRACIÓN DEL ALTÍMETRO
#***********************************************************************

def solve_2():

    m, n = mathematics.my_lin_minim_cuad(
        v_sensor,
        ln_presion
    )

    gui.display_2(m, n, v_sensor, ln_presion)


#***********************************************************************
# EJERCICIO 3: AJUSTE DE ALTITUD Y TELEMETRÍA
#***********************************************************************

def solve_3():

    # Velocidad ascensional de un globo típico: unos 5 m/s.
    # Nuestro valor de 12 a 19 m/s tiene sentido físico.

    # Se necesitan 199 intervalos para obtener 200 tiempos.
    set_t([
        (t_telemetria[-1] / 199) * i
        for i in range(200)
    ])

    h_reg, poly_coef = mathematics.my_4deg_minim_cuad(
        get_t(),
        t_telemetria,
        altitud_cruda
    )

    # Se ha elegido realizar un ajuste por mínimos cuadrados de grado 4 por los siguientes motivos:
    #
    # En primer lugar, si se hubiese utilizado interpolación lineal por tramos, se habría obtenido
    # una función definida a trozos cuya derivada presenta discontinuidades en los puntos de unión.
    # Esto provocaría saltos bruscos en las gráficas de velocidad y energía, que no resultarían
    # adecuados para representar la evolución continua de la trayectoria.
    #
    # Por este motivo, se ha optado por utilizar un único polinomio global mediante mínimos cuadrados,
    # obteniendo así una función continua y derivable que permite calcular la velocidad y la energía
    # sin introducir discontinuidades artificiales.
    #
    # En cuanto al grado del polinomio, aunque con 10 puntos sería posible construir un polinomio
    # interpolador de grado 9 que pasase exactamente por todos ellos, se ha preferido utilizar un
    # grado inferior. El empleo de grados elevados puede provocar problemas de estabilidad numérica,
    # especialmente al trabajar con potencias elevadas de la variable temporal y resolver el sistema
    # mediante ecuaciones normales.
    #
    # Finalmente, se ha seleccionado un grado 4 porque proporciona un compromiso adecuado entre
    # la precisión del ajuste y la suavidad de la trayectoria, ofreciendo resultados suficientemente
    # precisos para los cálculos posteriores de velocidad y energía.
    #
    # Por estos motivos, se ha elegido un ajuste polinómico de grado 4 mediante mínimos cuadrados.

    set_h(h_reg)

    gui.display_3(
        get_h(),
        get_t(),
        t_telemetria,
        altitud_cruda,
        poly_coef
    )


#***********************************************************************
# EJERCICIO 4: CONVERGENCIA DE TEMPERATURA
#***********************************************************************

def solve_4(temp):

    def T(t):

        # El enunciado da una ecuación que no tiene raíces reales
        # con sentido físico (la raíz es -100).
        #
        # Por ello, se ha asumido que la ecuación del enunciado
        # tenía una errata y se ha sustituido:
        #
        # T(t) = 15 - 0.05*t - 0.001*t^2 + 2e-5*t^3
        #
        # por:
        #
        # T(t) = 15 - 0.05*t - 0.001*t^2 - 2e-5*t^3

        return (
            15
            - 0.05 * t
            - 0.001 * t**2
            - 0.00002 * t**3
            - temp
        )

    value, iteration_index, iteration_value = mathematics.my_biseccion(
        t_telemetria,
        T,
        0
    )

    gui.display_4(
        value,
        iteration_index,
        iteration_value,
        temp
    )


#***********************************************************************
# EJERCICIO 5: CÁLCULO DE VELOCIDAD
#***********************************************************************

def solve_5():

    set_v(
        mathematics.my_interpolate_dx(
            get_t(),
            get_h()
        )
    )

    gui.display_5(get_t(), get_v())


#***********************************************************************
# EJERCICIO 6: CÁLCULO DE ENERGÍA
#***********************************************************************

def solve_6(valor):

    # Energía ≈ 1165 J en 145 s, unos 8 W de media:
    # razonable para un calefactor pequeño.

    energy, potencia = mathematics.my_calc_energy(
        get_t(),
        get_v()
    )

    gui.display_6(energy, potencia, get_t(), valor)


#***********************************************************************
# MAIN
#***********************************************************************

if __name__ == "__main__":

    print("hello world!")
