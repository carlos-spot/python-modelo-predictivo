# Archivo: forecast_cuatrimestres.py
# Ubicación sugerida:
# /Users/tu_usuario/proyectos/forecast/forecast_cuatrimestres.py
# (En Windows: C:\Users\tu_usuario\proyectos\forecast\forecast_cuatrimestres.py)

import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression


def forecast_from_excel(path_excel):
    """
    Lee un archivo Excel con columnas:
    - periodo (int)
    - ventas (float/int)
    y predice el siguiente cuatrimestre
    """

    # Leer datos
    df = pd.read_excel(path_excel)

    # Validación básica
    if 'periodo' not in df.columns or 'ventas' not in df.columns:
        raise ValueError("El archivo debe tener columnas: 'periodo' y 'ventas'")

    # Variables
    X = df[['periodo']]
    y = df['ventas']

    # Modelo
    model = LinearRegression()
    model.fit(X, y)

    # Siguiente periodo
    next_period = np.array([[df['periodo'].max() + 1]])

    # Predicción
    pred = model.predict(next_period)[0]

    return pred


if __name__ == "__main__":
    # Ruta del archivo Excel (modificar según tu entorno)
    path = "ventas.xlsx"

    try:
        resultado = forecast_from_excel(path)
        print(f"Predicción para el siguiente cuatrimestre: {resultado:.2f}")
    except Exception as e:
        print(f"Error: {e}")
