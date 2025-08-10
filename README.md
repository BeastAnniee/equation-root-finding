# equation-root-finding
Implementation of various numerical methods to solve nonlinear equations, including Newton-Raphson, Bisection, Secant, and more. Each method is demonstrated with sample problems and step-by-step calculations.

Numerical methods project to find roots of nonlinear equations in Python. It provides interactive CLI scripts and matplotlib visualizations that show the function and the iteration progress.

Included methods
- Bisection: `src/metodo_biseccion.py`
- False Position (Regula Falsi): `src/metodo_falsa_posicion.py`
- Fixed Point: `src/metodo_punto_fijo.py`
- Newton–Raphson: `src/metodo_Newton-Raphson.py`
- Modified Newton–Raphson: `src/metodo_Newton-Raphson_modificado.py`
- Secant: `src/metodo_secante.py`
- Graphical Method: `src/metodo_grafico.py`

Each script asks for the function and required parameters, computes an approximate root based on a convergence tolerance, prints an iterations table (pandas), and displays a plot with the function and markers for a few iterations.

Requirements
- Python 3.9+ (recommended)
- numpy
- sympy
- matplotlib
- pandas

Install dependencies
If you have `requirements.txt`:
```
pip install -r requirements.txt
```

Virtual environment (optional, recommended)
Windows (PowerShell):
```
python -m venv .venv
.venv\Scripts\Activate
```
Then install dependencies as shown above.

Quick start
From the project root, run the desired method:
```
python src/metodo_biseccion.py
python src/metodo_falsa_posicion.py
python src/metodo_punto_fijo.py
python src/metodo_Newton-Raphson.py
python src/metodo_Newton-Raphson_modificado.py
python src/metodo_secante.py
python src/metodo_grafico.py
```

Input format (functions)
- Use Python/SymPy syntax. Examples:
  - `x**3 - 4*x + 1`
  - `sin(x) - x/2`
- Use `**` for powers and `*` for multiplication. Decimal separator is `.` (dot).

Results and plots
- The console shows a table with iteration number, approximations, and error.
- The matplotlib window displays the function over the relevant interval and highlights a few iterations (e.g., the first 4) to keep the figure readable.
- Close the plot window to fully end the script execution.

Project structure
```
equation-root-finding/
├─ src/
│  ├─ metodo_biseccion.py
│  ├─ metodo_falsa_posicion.py
│  ├─ metodo_punto_fijo.py
│  ├─ metodo_Newton-Raphson.py
│  ├─ metodo_Newton-Raphson_modificado.py
│  ├─ metodo_secante.py
│  └─ metodo_grafico.py
├─ requirements.txt
├─ .gitignore
└─ README.md
```

License
MIT License