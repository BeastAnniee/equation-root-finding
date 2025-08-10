import numpy as np
import matplotlib.pyplot as plt
from sympy import sympify, lambdify, Symbol
from sympy.core.sympify import SympifyError

def metodo_grafico():
    print("==================== Método Gráfico ====================")
    
    while True:
        try:
            ecuacion_str = input("\nIngrese la función en términos de x (por ejemplo, x**3 - 4*x + 1):\n----> f(x) = ")
            funcion = sympify(ecuacion_str)
            break
        except SympifyError:
            print("La ecuación ingresada no es válida. Inténtelo nuevamente.")
    
    x = Symbol('x') 
    f = lambdify(x, funcion)  
    
    while True:
        try:
            a = float(input("Ingrese el límite inferior del rango: "))
            b = float(input("Ingrese el límite superior del rango: "))
            if a >= b:
                raise ValueError("El límite inferior debe ser menor que el superior.")
            break
        except ValueError as e:
            print(f"Error: {e}. Inténtelo nuevamente.")
    
    x_vals = np.linspace(a, b, 1000)
    y_vals = f(x_vals)

    mask = np.isfinite(y_vals)
    x_seg = x_vals[mask]
    y_seg = y_vals[mask]

    
    # Graficar
    plt.figure(figsize=(8, 6))
    plt.plot(x_seg, y_seg, label=f'f(x) = {funcion}', color='blue')
    plt.axhline(0, color='black', linewidth=0.8, linestyle='--', label='Eje x')
    plt.title("Método Gráfico")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.grid(True)
    
    # Buscar raíces aproximadas
    raices_aprox = []
    for i in range(len(x_seg) - 1):
        if y_seg[i] * y_seg[i + 1] < 0:  # Cambia de signo
            raiz_aprox = (x_seg[i] + x_seg[i + 1]) / 2
            raices_aprox.append(raiz_aprox)
            plt.scatter(raiz_aprox, 0, color='red', zorder=5)  # Marcar raíz en la gráfica
            plt.text(raiz_aprox, 0, f'{raiz_aprox:.3f}', fontsize=8, ha='center', color='red')  # Etiqueta

    print("\n===== Raíces aproximadas (estimadas visualmente) =====")
    if raices_aprox:
        for raiz in raices_aprox:
            print(f"Raíz aproximada: x ≈ {raiz:.5f}")
    else:
        print("No se encontraron raíces en el rango proporcionado.")
    
    plt.legend()
    plt.show()

metodo_grafico()