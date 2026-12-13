#***********************************************************************
# VALIDACIÓN: nuestras funciones frente a numpy / scipy
#***********************************************************************
# Para cada apartado se calcula el resultado con nuestra función
# (mathematics.py) y con la función equivalente de numpy o scipy,
# y se imprime la diferencia máxima entre los dos.
#
# Ejecutar con:  python validacion.py

import numpy as np
import matplotlib.pyplot as plt

import mathematics


#***********************************************************************
# DATOS (los mismos que en physics.py)
#***********************************************************************

voltajes_anemometro = np.array([[1.2, 0.3, 0.1],
                                [0.2, 1.5, 0.4],
                                [0.1, 0.2, 1.1]])
viento_referencia = np.array([15.5, -5.2, 3.1])

v_sensor = np.array([0.5, 1.2, 2.0, 2.8, 3.5, 4.1, 5.0])
ln_presion = np.array([11.5, 10.8, 9.9, 9.1, 8.2, 7.5, 6.4])

t_telemetria = np.array([0, 12, 25, 43, 58, 71, 89, 105, 120, 145])
altitud_cruda = np.array([500, 650, 820, 1050, 1280, 1500, 1790, 2100, 2350, 2800])

t_reg = np.linspace(0, 145, 200)


def T(t):  # temperatura con el signo corregido, igualada a -10 ºC
    return 15 - 0.05 * t - 0.001 * t**2 - 0.00002 * t**3 + 10


def titulo(texto):
    print("\n" + "=" * 60)
    print(texto)
    print("=" * 60)


#***********************************************************************
# APARTADO 1: sistema lineal
#***********************************************************************

titulo("APARTADO 1 · my_solve_system  vs  np.linalg.solve")

my_c = mathematics.my_solve_system(voltajes_anemometro, viento_referencia)
np_c = np.linalg.solve(voltajes_anemometro, viento_referencia)

print("nuestro :", my_c)
print("numpy   :", np_c)
print("diferencia máxima:", np.max(np.abs(my_c - np_c)))


#***********************************************************************
# APARTADO 2: regresión lineal
#***********************************************************************

titulo("APARTADO 2 · my_lin_minim_cuad  vs  np.polyfit(grado 1)")

my_m, my_n = mathematics.my_lin_minim_cuad(v_sensor, ln_presion)
np_m, np_n = np.polyfit(v_sensor, ln_presion, 1)

print(f"nuestro : m = {my_m:.6f}   n = {my_n:.6f}")
print(f"numpy   : m = {np_m:.6f}   n = {np_n:.6f}")
print("diferencia máxima:", max(abs(my_m - np_m), abs(my_n - np_n)))


#***********************************************************************
# APARTADO 3: ajuste polinómico de grado 4
#***********************************************************************

titulo("APARTADO 3 · my_4deg_minim_cuad  vs  np.polyfit(grado 4)")

my_h, my_coef = mathematics.my_4deg_minim_cuad(t_reg, t_telemetria, altitud_cruda)

np_coef = np.polyfit(t_telemetria, altitud_cruda, 4)   # de mayor a menor grado
np_h = np.polyval(np_coef, t_reg)

print("coeficientes nuestros (a0 ... a4):", my_coef)
print("coeficientes numpy    (a0 ... a4):", np_coef[::-1])
print("diferencia máxima en h (m):", np.max(np.abs(my_h - np_h)))


#***********************************************************************
# APARTADO 4: bisección
#***********************************************************************

titulo("APARTADO 4 · my_biseccion  vs  np.roots")

my_t, iteraciones, _ = mathematics.my_biseccion(t_telemetria, T, 0)


raices = np.roots([-0.00002, -0.001, -0.05, 25])
np_t = [r.real for r in raices if abs(r.imag) < 1e-9 and 0 <= r.real <= 145][0]
nombre = "np.roots"

print(f"nuestro : t = {my_t:.10f} s   ({iteraciones[-1]} iteraciones)")
print(f"{nombre:8s}: t = {np_t:.10f} s")
print("diferencia:", abs(my_t - np_t), "s")


#***********************************************************************
# APARTADO 5: derivación numérica
#***********************************************************************

titulo("APARTADO 5 · my_interpolate_dx  vs  np.gradient(edge_order=2)")

my_v = mathematics.my_interpolate_dx(t_reg, my_h)
np_v = np.gradient(my_h, t_reg, edge_order=2)

print(f"nuestro : v de {my_v.min():.3f} a {my_v.max():.3f} m/s")
print(f"numpy   : v de {np_v.min():.3f} a {np_v.max():.3f} m/s")
print("diferencia máxima (m/s):", np.max(np.abs(my_v - np_v)))


#***********************************************************************
# APARTADO 6: integración (trapecio)
#***********************************************************************

titulo("APARTADO 6 · my_calc_energy  vs  np.trapezoid")

energias, _ = mathematics.my_calc_energy(t_reg, my_v)
my_E = np.sum(energias[:-1])      # el último valor es una copia

P = 5 + 0.1 * np.abs(my_v) + 0.02 * t_reg
trapecio = getattr(np, "trapezoid", None) or np.trapz   # numpy >= 2.0 / anterior
np_E = trapecio(P, t_reg)

print(f"nuestra : E = {my_E:.4f} J")
print(f"numpy   : E = {np_E:.4f} J")
print("diferencia (J):", abs(my_E - np_E))


#***********************************************************************
# GRÁFICAS DE COMPARACIÓN (apartados 2, 3 y 5)
#***********************************************************************

plt.rcParams.update({"font.size": 16})

fig, ax = plt.subplots(1, 3, figsize=(18, 6))

ax[0].plot(v_sensor, ln_presion, "o", color="black", label="datos")
ax[0].plot(v_sensor, my_m * v_sensor + my_n, lw=4, label="nuestra")
ax[0].plot(v_sensor, np_m * v_sensor + np_n, "--", lw=2, label="np.polyfit")
ax[0].set_title("Apartado 2")
ax[0].set_xlabel("V (V)")
ax[0].set_ylabel("ln P")
ax[0].legend()

ax[1].plot(t_telemetria, altitud_cruda, "o", color="black", label="10 puntos medidos")
ax[1].plot(t_reg, my_h, lw=4, label="nuestro")
ax[1].plot(t_reg, np_h, "--", lw=2, label="np.polyfit")
ax[1].set_title("Apartado 3")
ax[1].set_xlabel("t (s)")
ax[1].set_ylabel("h (m)")
ax[1].legend()

ax[2].plot(t_reg, my_v, lw=4, label="nuestra")
ax[2].plot(t_reg, np_v, "--", lw=2, label="np.gradient")
ax[2].set_title("Apartado 5")
ax[2].set_xlabel("t (s)")
ax[2].set_ylabel("v_z (m/s)")
ax[2].legend()

plt.tight_layout()
plt.show()
