import numpy as np
import matplotlib.pyplot as plt
from sympy import sympify, lambdify, Symbol
from sympy.core.sympify import SympifyError
import pandas as pd  # Importar pandas para la tabla

def metodo_biseccion():
    print("==================== Método de Bisección ====================")
    
    # Verificar entrada de la ecuación
    while True:
        try:
            ecuacion_str = input("\nIngrese la función en términos de x (por ejemplo, x**3 - 4*x + 1):\n----> f(x) = ")
            funcion = sympify(ecuacion_str)  # Convertir la cadena a expresión simbólica
            break
        except SympifyError:
            print("La ecuación ingresada no es válida. Inténtelo nuevamente.")
    
    x = Symbol('x')  # Definir variable simbólica
    f = lambdify(x, funcion)  # Crear función evaluable numéricamente
    
    # Verificar entrada del intervalo y la tolerancia
    while True:
        try:
            a = float(input("Ingrese el límite inferior del intervalo (a): "))
            b = float(input("Ingrese el límite superior del intervalo (b): "))
            if f(a) * f(b) >= 0:
                raise ValueError("La función debe cambiar de signo en el intervalo. Inténtelo nuevamente.")
            break
        except ValueError as e:
            print(f"Error: {e}")
        except Exception:
            print("Error: Asegúrese de ingresar valores válidos para a y b.")
    
    while True:
        try:
            tol = float(input("Ingrese el criterio de convergencia (tolerancia): "))
            if tol <= 0:
                raise ValueError("La tolerancia debe ser un número positivo.")
            break
        except ValueError as e:
            print(f"Error: {e}")
    
    # Iteración del método
    iteraciones = []
    c_ant = None
    while True:
        c = (a + b) / 2
        iteraciones.append((len(iteraciones) + 1, a, b, c, f(c)))
        if c_ant is not None and abs(c - c_ant) < tol:
            break
        c_ant = c
        
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
    
    # Tabla de iteraciones
    df = pd.DataFrame(iteraciones, columns=["Iteración", "a", "b", "c", "f(c)"])
    print("\nIteraciones del Método de Bisección:")
    print(df.to_string(index=False, float_format="%.5f"))  # Mostrar tabla con formato

    # Raíz aproximada
    raiz_aprox = c
    print(f"\nRaíz aproximada encontrada: x ≈ {raiz_aprox:.5f}")
    
    # Graficar evolución
    plt.figure(figsize=(10, 6))
    x_vals = np.linspace(iteraciones[0][1], iteraciones[0][2], 1000)
    y_vals = f(x_vals)
    
    plt.plot(x_vals, y_vals, label=f'f(x) = {funcion}', color='blue')
    plt.axhline(0, color='black', linewidth=0.8, linestyle='--', label='Eje x')
    plt.title("Evolución del Método de Bisección")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.grid(True)
    
    # Agregar intervalos de las iteraciones
    for i, (_, a_i, b_i, c_i, _) in enumerate(iteraciones[:4], 1):
        plt.scatter(c_i, 0, color='red', label=f"Iteración {i}: c ≈ {c_i:.5f}")
        plt.vlines([a_i, b_i], min(y_vals), max(y_vals), color='gray', linestyles='dotted')
    
    plt.legend()
    plt.show()

metodo_biseccion()