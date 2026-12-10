import numpy as np


#***********************************************************************
# OPERACIONES MATRICIALES 
#***********************************************************************

def my_dot(A, X):  # vector, vector
    return np.sum(A * X)


def my_matrix_dot(A, B):  # matrix, matrix
    return np.array([
        [my_dot(A[i, :], B[:, j]) for j in range(B.shape[1])]
        for i in range(A.shape[0])
    ])


def my_matrix_array_dot(A, B):  # matrix, vector
    return np.array([
        my_dot(A[i, :], B)
        for i in range(A.shape[0])
    ])


def my_transpose(A):  # matrix
    return np.array([list(row) for row in zip(*A)])


#***********************************************************************
# RESOLUCIÓN DE SISTEMAS DE ECUACIONES (GAUSS)
#***********************************************************************

def my_solve_system(A, b):  # matrix, vector

    B = np.array(A, dtype=float, copy=True)
    v = np.array(b, dtype=float, copy=True)

    filas, columnas = B.shape
    solution = np.zeros(columnas)

    # Eliminación hacia delante
    for c in range(columnas):

        if np.all(B[c:, c] == 0):
            continue

        for f in range(c + 1, filas):

            if B[c, c] == 0:
                for i in range(c + 1, filas):
                    if B[i, c] != 0:
                        swap_row = i
                        break

                B[[c, swap_row]] = B[[swap_row, c]]
                v[[c, swap_row]] = v[[swap_row, c]]

            factor = B[f, c] / B[c, c]

            B[f, :] -= B[c, :] * factor
            v[f] -= v[c] * factor

    # Eliminación hacia atrás
    for c in range(columnas - 1, -1, -1):

        for f in range(c):

            factor = B[f, c] / B[c, c]

            B[f, :] -= B[c, :] * factor
            v[f] -= v[c] * factor

    # Sustitución
    solution = v[:columnas] / np.diag(B[:columnas, :columnas])

    return solution


#***********************************************************************
# REGRESIÓN LINEAL POR MÍNIMOS CUADRADOS
#***********************************************************************

def my_lin_minim_cuad(a, b):  # vector, vector

    A = np.column_stack((np.ones(len(a)),
                         a))

    At = my_transpose(A)

    solution = my_solve_system(
        my_matrix_dot(At, A),
        my_matrix_array_dot(At, b)
    )

    return solution[1], solution[0]


#***********************************************************************
# BÚSQUEDA DE LÍMITES
#***********************************************************************

def find_lw_bound(value, vector):  # float, vector

    vector = np.asarray(vector)

    return vector[vector < value][-1] if np.any(vector < value) else None


def find_up_bound(value, vector):  # float, vector

    vector = np.asarray(vector)

    return vector[vector >= value][0] if np.any(vector >= value) else None


#***********************************************************************
# AJUSTE POLINÓMICO DE GRADO 4
#***********************************************************************

def my_4deg_minim_cuad(t_reg, t_crud, a_crud):  # vector, vector, vector

    t_reg = np.asarray(t_reg)
    t_crud = np.asarray(t_crud)
    a_crud = np.asarray(a_crud)

    A = np.column_stack((np.ones(len(t_crud)),
                         t_crud,
                         t_crud**2,
                         t_crud**3,
                         t_crud**4
                         ))

    At = my_transpose(A)

    poly_coef = my_solve_system(
        my_matrix_dot(At, A),
        my_matrix_array_dot(At, a_crud)
    )

    h_reg = (
        poly_coef[0]
        + poly_coef[1] * t_reg
        + poly_coef[2] * t_reg**2
        + poly_coef[3] * t_reg**3
        + poly_coef[4] * t_reg**4
    )

    return h_reg, poly_coef


#***********************************************************************
# BÚSQUEDA BINARIA
#***********************************************************************
# hemos usado el metodo de biseccion porque, aunque la convergencia so sea tan eficiente, 
# es un metodo muy preciso que ademas evita errores con las derivadas e indeterminacioens

def my_biseccion(range, f, target):     # vector, function, float

    lw_bnd = range[0]
    up_bnd = range[-1]

    mid = (lw_bnd + up_bnd) / 2

    iteration_index = [1]
    iteration_value = [mid]

    buffer = mid - 1

    while True:

# Se toma la torlerancia minima de python porque en este caso, se resuelve en relativamente pocas iteraciones, alrededor de 50

        if buffer == mid:
            return mid, np.array(iteration_index), np.array(iteration_value)

        elif f(mid) < target and f(mid) < f(mid + 1):
            lw_bnd = mid

        elif f(mid) > target and f(mid) < f(mid + 1):
            up_bnd = mid

        elif f(mid) < target and f(mid) > f(mid + 1):
            up_bnd = mid

        elif f(mid) > target and f(mid) > f(mid + 1):
            lw_bnd = mid

        elif f(mid) == target:
            return mid, np.array(iteration_index), np.array(iteration_value)

        buffer = mid
        mid = (lw_bnd + up_bnd) / 2

        iteration_index.append(iteration_index[-1] + 1)
        iteration_value.append(mid)


#***********************************************************************
# INTERPOLACIÓN LINEAL Y VELOCIDAD
#***********************************************************************

def my_interpolate_dx(t_reg, h_reg):   # vector, vector

    t_reg = np.asarray(t_reg)
    h_reg = np.asarray(h_reg)

    velocidad = np.zeros(len(t_reg))

    # Diferencias centradas (interior)
    velocidad[1:-1] = (
        (h_reg[2:] - h_reg[:-2]) /
        (t_reg[2:] - t_reg[:-2])
    )

    # Diferencia progresiva de segundo orden (inicio)
    velocidad[0] = (
        (-3*h_reg[0] + 4*h_reg[1] - h_reg[2]) /
        (2*(t_reg[1] - t_reg[0]))
    )

    # Diferencia regresiva de segundo orden (final)
    velocidad[-1] = (
        (3*h_reg[-1] - 4*h_reg[-2] + h_reg[-3]) /
        (2*(t_reg[-1] - t_reg[-2]))
    )

    return velocidad


#***********************************************************************
# CÁLCULO DE ENERGÍA
#***********************************************************************

def my_calc_energy(tiempo, velocidad):  # vector, vector

    tiempo = np.asarray(tiempo)
    velocidad = np.asarray(velocidad)

    potencia = 5 + np.abs(velocidad) * 0.1 + tiempo * 0.02

    energias = np.zeros(len(tiempo))

    energias[:-1] = (
        (potencia[:-1] + potencia[1:]) / 2
        * np.diff(tiempo)
    )

    energias[-1] = energias[-2]

    return energias, potencia


#***********************************************************************
# MAIN
#***********************************************************************

if __name__ == "__main__":

    print("Hello world")
