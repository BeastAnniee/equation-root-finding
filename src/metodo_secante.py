import numpy as np
import matplotlib.pyplot as plt
from sympy import sympify, lambdify, Symbol
from sympy.core.sympify import SympifyError
import pandas as pd

def metodo_secante():
    print("==================== Método de la Secante ====================")
    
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
            x0 = float(input("Ingrese el valor inicial x0: "))
            x1 = float(input("Ingrese el valor inicial x1: "))
            tol = float(input("Ingrese el criterio de convergencia (tolerancia): "))
            if tol <= 0:
                raise ValueError("La tolerancia debe ser un número positivo.")
            break
        except ValueError as e:
            print(f"Error: {e}")
    
    iteraciones = []
    while True:
        f_x0 = f(x0)
        f_x1 = f(x1)
        
        if f_x1 - f_x0 == 0:
            print("La diferencia entre los valores de la función es cero. No se puede continuar.")
            return
        
        # Método de la secante
        x2 = x1 - f_x1 * (x1 - x0) / (f_x1 - f_x0)
        iteraciones.append((len(iteraciones) + 1, x0, x1, x2, abs(x2 - x1)))
        
        if abs(x2 - x1) < tol:
            break
        
        x0, x1 = x1, x2
    
    # Tabla de iteraciones
    df_iteraciones = pd.DataFrame(iteraciones, columns=["Iteración", "x(k)", "x(k+1)", "x(k+2)", "Error"])
    print("\nIteraciones del Método de la Secante:")
    print(df_iteraciones.to_string(index=False, float_format="%.5f"))
    
    raiz_aprox = x2
    print(f"\nRaíz aproximada encontrada: x ≈ {raiz_aprox:.5f}")
    
    # Graficar evolución
    plt.figure(figsize=(10, 6))
    x_vals = np.linspace(iteraciones[0][1] - 1, iteraciones[-1][3] + 1, 1000)
    y_vals = f(x_vals)
    
    plt.plot(x_vals, y_vals, label=f'f(x) = {funcion}', color='blue')
    plt.axhline(0, color='black', linewidth=0.8, linestyle='--', label='Eje x')
    plt.title("Evolución del Método de la Secante")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.grid(True)
    
    # Graficar las iteraciones
    for i, (_, x_k, x_k1, x_k2, _) in enumerate(iteraciones[:4], 1):
        plt.scatter(x_k2, 0, color='red', label=f"Iteración {i}: x ≈ {x_k2:.5f}")
        plt.plot([x_k1, x_k2], [f(x_k1), 0], color='gray', linestyle='dotted', label=f"Iteración {i}: Secante")
    
    plt.legend()
    plt.show()

metodo_secante()