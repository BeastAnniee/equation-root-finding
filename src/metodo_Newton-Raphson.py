import numpy as np
import matplotlib.pyplot as plt
from sympy import sympify, lambdify, Symbol, diff
from sympy.core.sympify import SympifyError
import pandas as pd

def metodo_newton_raphson():
    print("==================== Método de Newton-Raphson ====================")
    
    while True:
        try:
            ecuacion_str = input("\nIngrese la función en términos de x (por ejemplo, x**3 - 4*x + 1):\n----> f(x) = ")
            funcion = sympify(ecuacion_str)
            break
        except SympifyError:
            print("La ecuación ingresada no es válida. Inténtelo nuevamente.")
    
    x = Symbol('x')
    f = lambdify(x, funcion)
    
    # Calcular la derivada de la función
    derivada = diff(funcion, x)
    df = lambdify(x, derivada)
    
    while True:
        try:
            x0 = float(input("Ingrese el valor inicial x0: "))
            tol = float(input("Ingrese el criterio de convergencia (tolerancia): "))
            if tol <= 0:
                raise ValueError("La tolerancia debe ser un número positivo.")
            break
        except ValueError as e:
            print(f"Error: {e}")
    
    iteraciones = []
    x_ant = x0
    while True:
        f_x = f(x_ant)
        df_x = df(x_ant)
        
        # Evitar división por cero
        if df_x == 0:
            print("La derivada es cero en este punto. No se puede continuar.")
            return
        
        # Método de Newton-Raphson
        x_n = x_ant - f_x / df_x
        iteraciones.append((len(iteraciones) + 1, x_ant, x_n, abs(x_n - x_ant)))
        
        if abs(x_n - x_ant) < tol:
            break
        x_ant = x_n
    
    # Tabla de iteraciones
    df_iteraciones = pd.DataFrame(iteraciones, columns=["Iteración", "x(k)", "x(k+1)", "Error"])
    print("\nIteraciones del Método de Newton-Raphson:")
    print(df_iteraciones.to_string(index=False, float_format="%.5f"))
    
    raiz_aprox = x_n
    print(f"\nRaíz aproximada encontrada: x ≈ {raiz_aprox:.5f}")
    
    # Graficar evolución
    plt.figure(figsize=(10, 6))
    x_vals = np.linspace(iteraciones[0][1] - 1, iteraciones[-1][2] + 1, 1000)
    y_vals = f(x_vals)
    
    plt.plot(x_vals, y_vals, label=f'f(x) = {funcion}', color='blue')
    plt.axhline(0, color='black', linewidth=0.8, linestyle='--', label='Eje x')
    plt.title("Evolución del Método de Newton-Raphson")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.grid(True)
    
    # Graficar las iteraciones
    for i, (_, x_k, x_k1, _) in enumerate(iteraciones[:4], 1):
        plt.scatter(x_k1, 0, color='red', label=f"Iteración {i}: x ≈ {x_k1:.5f}")
        plt.plot([x_k, x_k1], [f(x_k), 0], color='gray', linestyle='dotted', label=f"Iteración {i}: Tangente")
    
    plt.legend()
    plt.show()

metodo_newton_raphson()