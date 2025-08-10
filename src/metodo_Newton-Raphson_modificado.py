import numpy as np
import matplotlib.pyplot as plt
from sympy import sympify, lambdify, Symbol
from sympy.core.sympify import SympifyError
import pandas as pd

def metodo_newton_modificado():
    print("==================== Método de Newton Modificado ====================")
    
    while True:
        try:
            ecuacion_str = input("\nIngrese la función en términos de x (por ejemplo, x**3 - 4*x + 1):\n----> f(x) = ")
            funcion = sympify(ecuacion_str)
            break
        except SympifyError:
            print("La ecuación ingresada no es válida. Inténtelo nuevamente.")
    
    x = Symbol('x')
    
    # Mantener las expresiones simbólicas para la función y su derivada
    f = funcion
    f_prime = f.diff(x)  # Derivada primera
    
    # Crear funciones numéricas a partir de las expresiones simbólicas
    f_lambda = lambdify(x, f)
    f_prime_lambda = lambdify(x, f_prime)
    
    while True:
        try:
            x0 = float(input("Ingrese el valor inicial x0: "))
            tol = float(input("Ingrese el criterio de convergencia (tolerancia): "))
            epsilon = float(input("Ingrese el valor de epsilon (pequeña constante para evitar división por cero): "))
            if tol <= 0 or epsilon <= 0:
                raise ValueError("La tolerancia y epsilon deben ser números positivos.")
            break
        except ValueError as e:
            print(f"Error: {e}")
    
    iteraciones = []
    x_k = x0
    while True:
        # Evaluar la función y su derivada en el punto x_k
        f_xk = f_lambda(x_k)
        f_prime_xk = f_prime_lambda(x_k)
        
        # Método de Newton Modificado
        delta_x = f_xk / (f_prime_xk + epsilon)
        x_k1 = x_k - delta_x
        iteraciones.append((len(iteraciones) + 1, x_k, x_k1, abs(x_k1 - x_k)))
        
        if abs(x_k1 - x_k) < tol:
            break
        
        x_k = x_k1
    
    # Tabla de iteraciones
    df_iteraciones = pd.DataFrame(iteraciones, columns=["Iteración", "x(k)", "x(k+1)", "Error"])
    print("\nIteraciones del Método de Newton Modificado:")
    print(df_iteraciones.to_string(index=False, float_format="%.5f"))
    
    raiz_aprox = x_k1
    print(f"\nRaíz aproximada encontrada: x ≈ {raiz_aprox:.5f}")
    
    # Graficar evolución
    plt.figure(figsize=(10, 6))
    x_vals = np.linspace(iteraciones[0][1] - 1, iteraciones[-1][2] + 1, 1000)
    y_vals = f_lambda(x_vals)
    
    plt.plot(x_vals, y_vals, label=f'f(x) = {funcion}', color='blue')
    plt.axhline(0, color='black', linewidth=0.8, linestyle='--', label='Eje x')
    plt.title("Evolución del Método de Newton Modificado")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.grid(True)
    
    # Graficar las iteraciones
    for i, (_, x_k, x_k1, _) in enumerate(iteraciones[:4], 1):
        plt.scatter(x_k1, 0, color='red', label=f"Iteración {i}: x ≈ {x_k1:.5f}")
        plt.plot([x_k, x_k1], [f_lambda(x_k), 0], color='gray', linestyle='dotted', label=f"Iteración {i}: Secante")
    
    plt.legend()
    plt.show()

metodo_newton_modificado()