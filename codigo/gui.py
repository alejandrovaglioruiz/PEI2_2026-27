
import matplotlib.pyplot as plt
from matplotlib.widgets import RadioButtons, Slider

import physics
import mathematics


#***********************************************************************
# VARIABLES GLOBALES: EJES DE LAS GRÁFICAS
#***********************************************************************

ej1g = None
ej2g = None
ej3g = None
ej4g = None
ej5g = None
ej6g = None

ej1s = None
ej2s = None
ej3s = None
ej4s = None
ej5s = None
ej6s = None

ej2t = None
ej3t = None
ej4t = None
ej5t = None
ej6t = None


#***********************************************************************
# FUNCIONES AUXILIARES
#***********************************************************************

def hide_axes(axes):

    for ax in axes:
        ax.set_visible(False)


def show_axes(axes):

    for ax in axes:
        ax.set_visible(True)


def plot_vector_3d(ax, v):

    ax.quiver(
        0, 0, 0,
        v[0], v[1], v[2],
        color="red",
        arrow_length_ratio=0.08
    )

    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")

    ax.set_title(
        f"Vector de Coeficientes de Calibracion\n"
        f"V = ({v[0]:.2f}, {v[1]:.2f}, {v[2]:.2f})"
    )

    margin = 1.2

    ax.set_xlim(0, v[0] * margin)
    ax.set_ylim(0, v[1] * margin)
    ax.set_zlim(0, v[2] * margin)


#***********************************************************************
# CREACIÓN DE EJES Y CONTROLES
#***********************************************************************

def crea_ejes():

    global ej1g, ej2g, ej3g, ej4g, ej5g, ej6g
    global ej1s, ej2s, ej3s, ej4s, ej5s, ej6s
    global ej2t, ej3t, ej4t, ej5t, ej6t

    fig = plt.figure(figsize=(15, 7))

    # Gráficas principales
    ej1g = fig.add_subplot(231, projection="3d")
    ej2g = fig.add_subplot(232)
    ej3g = fig.add_subplot(233)
    ej4g = fig.add_subplot(234)
    ej5g = fig.add_subplot(235)
    ej6g = fig.add_subplot(236)

    fig.subplots_adjust(
        wspace=0.25,
        hspace=0.38,
        left=0.19,
        right=0.97,
        top=0.93,
        bottom=0.084
    )

    # Gráficas ampliadas
    ej1s = fig.add_axes(
        [0.15, 0.15, 0.7, 0.7],
        projection="3d"
    )

    ej2s = fig.add_axes([0.4, 0.15, 0.53, 0.7])
    ej2t = fig.add_axes([0.18, 0.15, 0.1, 0.7])

    ej3s = fig.add_axes([0.5, 0.15, 0.43, 0.7])
    ej3t = fig.add_axes([0.2, 0.15, 0.15, 0.7])

    ej4s = fig.add_axes([0.45, 0.15, 0.4, 0.7])
    ej4t = fig.add_axes([0.18, 0.00, 0.2, 1])

    ej5s = fig.add_axes([0.35, 0.15, 0.6, 0.7])
    ej5t = fig.add_axes([0.18, 0.15, 0.1, 0.7])

    ej6s = fig.add_axes([0.35, 0.15, 0.6, 0.7])
    ej6t = fig.add_axes([0.18, 0.15, 0.1, 0.7])

    # Ocultar los ejes de las tablas
    for ax in [ej2t, ej3t, ej4t, ej5t, ej6t]:
        ax.axis("off")

    # Ocultar gráficas ampliadas inicialmente
    hide_axes([
        ej1s, ej2s, ej3s, ej4s, ej5s, ej6s,
        ej2t, ej3t, ej4t, ej5t, ej6t
    ])

    # RadioButtons
    rax = fig.add_axes([0.01, 0.3, 0.12, 0.4])

    radio = RadioButtons(
        rax,
        (
            "Todos",
            "Vector",
            "Presion",
            "Altitud",
            "Convergencia",
            "Velocidad",
            "Energia"
        ),
        radio_props={
            's': 150,
            'facecolor': '#3498DB',
            'edgecolor': '#333333'
        },
        label_props={
            'fontsize': [11],
            'color': ['#333333']
        }
    )

    # Slider de temperatura crítica
    sax = fig.add_axes([0.9, 0.15, 0.03, 0.65])

    slider = Slider(
        ax=sax,
        label="Temperatura Critica",
        valmin=-20,
        valmax=0,
        valinit=-10,
        valstep=1,
        orientation="vertical"
    )

    sax.set_visible(False)

    # --------------------------------------------------------
    # CAMBIO DE VISTA
    # --------------------------------------------------------

    def change_view(label):

        # Ocultar todas las gráficas y tablas
        hide_axes([
            ej1s, ej2s, ej3s, ej4s, ej5s, ej6s,
            ej1g, ej2g, ej3g, ej4g, ej5g, ej6g,
            ej2t, ej3t, ej4t, ej5t, ej6t,
            sax
        ])

        # Mostrar la vista seleccionada
        if label == "Todos":

            show_axes([
                ej1g, ej2g, ej3g,
                ej4g, ej5g, ej6g
            ])

        elif label == "Vector":

            show_axes([ej1s])

        elif label == "Presion":

            show_axes([ej2s, ej2t])

        elif label == "Altitud":

            show_axes([ej3s, ej3t])

        elif label == "Convergencia":

            show_axes([ej4s, ej4t, sax])

        elif label == "Velocidad":

            show_axes([ej5s, ej5t])

        elif label == "Energia":

            show_axes([ej6s, ej6t])

        fig.canvas.draw_idle()

    # --------------------------------------------------------
    # ACTUALIZACIÓN DE TEMPERATURA
    # --------------------------------------------------------

    def update_temp(ntemp):

        ej4g.clear()
        ej4s.clear()
        ej4t.clear()

        ej4t.axis("off")

        # Recalcular la convergencia con la nueva temperatura
        physics.solve_4(ntemp)

        fig.canvas.draw_idle()

    radio.on_clicked(change_view)
    slider.on_changed(update_temp)

    return radio, slider


#***********************************************************************
# MOSTRAR RESULTADOS
#***********************************************************************

def display_results(radio, slider):

    # Se mantienen las referencias activas durante plt.show()
    _ = radio, slider

    plt.show()


#***********************************************************************
# EJERCICIO 1: VECTOR DE CALIBRACIÓN
#***********************************************************************

def display_1(v):

    plot_vector_3d(ej1g, v)
    plot_vector_3d(ej1s, v)


#***********************************************************************
# EJERCICIO 2: CALIBRACIÓN DEL ALTÍMETRO
#***********************************************************************

def display_2(m, n, v, lnP):

    for ax in [ej2g, ej2s]:

        ax.scatter(v, lnP, color="green")

        ax.plot(
            [v[0], v[-1]],
            [(v[0] * m) + n, (v[-1] * m) + n],
            color="green"
        )

        ax.set_xlabel("Voltaje (Voltios)")
        ax.set_ylabel("ln(Presion)")
        ax.set_title("Recta de ajuste Voltaje frente Ln(Presion)")

    # Tabla de coeficientes
    datos = [[
        round(m, 2),
        round(n, 2)
    ]]

    tabla = ej2t.table(
        cellText=datos,
        colLabels=["m", "n"],
        loc="center"
    )

    ej2t.text(
        0.5, 0.6,
        r"$f(x) = mx+n$",
        transform=ej2t.transAxes,
        ha="center",
        va="bottom",
        fontsize=12
    )

    for row in range(2):
        for col in range(2):
            tabla[(row, col)].set_height(0.05)


#***********************************************************************
# EJERCICIO 3: ALTITUD FRENTE AL TIEMPO
#***********************************************************************

def display_3(h_reg, t_reg, t_telemetria, altitud_cruda, poly_coef):

    for ax in [ej3g, ej3s]:

        ax.scatter(
            t_telemetria,
            altitud_cruda,
            color="blue"
        )

        ax.plot(
            t_reg,
            h_reg,
            color="blue"
        )

        ax.set_xlabel("Tiempo (segundos)")
        ax.set_ylabel("Altitud (metros)")
        ax.set_title("Altitud frente Tiempo Interpolada")

    # Redondear los coeficientes para mostrarlos en la tabla
    coef_redondeados = [
        round(poly_coef[0], 2),
        round(poly_coef[1], 2),
        round(poly_coef[2], 3),
        round(poly_coef[3], 4),
        round(poly_coef[4], 6)
    ]

    nombres = [r"$C_{0}$", r"$C_{1}$", r"$C_{2}$", r"$C_{3}$", r"$C_{4}$"]

    datos = [
        [nombre, coef]
        for nombre, coef in zip(nombres, coef_redondeados)
    ]

    tabla = ej3t.table(
        cellText=datos,
        colLabels=["Cn", "Valor"],
        loc="center"
    )

    ej3t.text(
        0.55, 0.70,
        r"$P(x) = C_{0} + C_{1}x + C_{2}x^2 + C_{3}x^3 + C_{4}x^4$",
        transform=ej3t.transAxes,
        ha="center",
        va="bottom",
        fontsize=12
    )

    for row in range(6):
        for col in range(2):
            tabla[(row, col)].set_height(0.05)


#***********************************************************************
# EJERCICIO 4: CONVERGENCIA DE TEMPERATURA
#***********************************************************************

def display_4(value, iteration_index, iteration_value, t):

    for ax in [ej4g, ej4s]:

        ax.plot(
            iteration_index,
            iteration_value,
            color="purple"
        )

        ax.set_xlabel("Indice de iteracion")
        ax.set_ylabel("Valor de la iteracion (segundos)")

        ax.set_title(
            f"Conv. de T(t) a {t} grados\n"
            f"Resultado de la convergencia = {value:.2f} s"
        )

    # Mostrar una iteración de cada dos en la tabla
    datos = [
        [int(index), f"{iteration:.14f}"]
        for index, iteration in zip(
            iteration_index[0:200:2],
            iteration_value[0:200:2]
        )
    ]

    tabla = ej4t.table(
        cellText=datos,
        colLabels=["Indice", "Valor de iteracion"],
        loc="center"
    )

    tabla.auto_set_font_size(False)
    tabla.set_fontsize(12)

    for row in range(len(datos) + 1):

        tabla[(row, 0)].set_width(0.25)
        tabla[(row, 1)].set_width(0.75)

        tabla[(row, 0)].set_height(0.03)
        tabla[(row, 1)].set_height(0.03)


#***********************************************************************
# EJERCICIO 5: VELOCIDAD FRENTE AL TIEMPO
#***********************************************************************

def display_5(tiempos, velocidades):

    ej5g.plot(
        tiempos,
        velocidades,
        color="orange"
    )

    ej5g.set_xlabel("Tiempo (segundos)")
    ej5g.set_ylabel("Velocidad (m/s)")
    ej5g.set_title("Velocidad de la Sonda frente el Tiempo")

    ej5s.plot(
        tiempos,
        velocidades,
        color="orange"
    )

    ej5s.plot(
        tiempos[0:200:5],
        velocidades[0:200:5],
        marker=".",
        markerfacecolor="orange",
        markeredgecolor="red",
        linestyle="none"
    )

    ej5s.set_xlabel("Tiempo (segundos)")
    ej5s.set_ylabel("Velocidad (m/s)")
    ej5s.set_title("Velocidad de la Sonda frente el Tiempo")

    # Tabla de tiempos y velocidades
    datos = [
        [
            round(t, 2),
            round(v, 2)
        ]
        for t, v in zip(
            tiempos[0:200:5],
            velocidades[0:200:5]
        )
    ]

    tabla = ej5t.table(
        cellText=datos,
        colLabels=["Tiempo", "Velocidad"],
        loc="center"
    )

    tabla.auto_set_font_size(False)
    tabla.set_fontsize(8)

    for row in range(len(datos) + 1):

        tabla[(row, 0)].set_height(0.03)
        tabla[(row, 1)].set_height(0.03)


#***********************************************************************
# EJERCICIO 6: ENERGÍA CONSUMIDA
#***********************************************************************

def display_6(energia, tiempo):

    energia_total = sum(energia) - energia[-1]

    ej6g.plot(
        tiempo,
        energia,
        color="brown"
    )

    ej6g.set_xlabel("Tiempo (segundos)")
    ej6g.set_ylabel("Energia (Julios)")

    ej6g.set_title(
        f"Energia total consumida = {energia_total:.2f} Julios"
    )

    ej6s.plot(
        tiempo,
        energia,
        color="brown"
    )

    ej6s.plot(
        tiempo[0:200:5],
        energia[0:200:5],
        marker=".",
        markerfacecolor="brown",
        markeredgecolor="black",
        linestyle="none"
    )

    ej6s.set_xlabel("Tiempo (segundos)")
    ej6s.set_ylabel("Energia (Julios)")

    ej6s.set_title(
        f"Energia total consumida = {energia_total:.2f} Julios"
    )

    # Tabla de tiempos y energía
    datos = [
        [
            round(t, 2),
            round(e, 2)
        ]
        for t, e in zip(
            tiempo[0:200:5],
            energia[0:200:5]
        )
    ]

    tabla = ej6t.table(
        cellText=datos,
        colLabels=["Tiempo", "Energia"],
        loc="center"
    )

    tabla.auto_set_font_size(False)
    tabla.set_fontsize(8)

    for row in range(len(datos) + 1):

        tabla[(row, 0)].set_height(0.03)
        tabla[(row, 1)].set_height(0.03)


#***********************************************************************
# MAIN
#***********************************************************************

if __name__ == "__main__":

    print("hello world!")
