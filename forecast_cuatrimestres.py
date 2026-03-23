# Importación de librerías necesarias
import pandas as pd                     # Para manipulación de datos en DataFrames
import numpy as np                      # Para operaciones numéricas
from sklearn.linear_model import LinearRegression  # Modelo de regresión lineal


def predecir_ventas_desde_excel(ruta_archivo_excel):
    """
    Lee un archivo Excel con columnas:
    - periodo (int)
    - ventas (float/int)
    y predice el siguiente cuatrimestre
    """

    # Leer el archivo Excel y cargarlo en un DataFrame
    dataframe_ventas = pd.read_excel(ruta_archivo_excel)

    # Validar que las columnas necesarias existan en el archivo
    if 'periodo' not in dataframe_ventas.columns or 'ventas' not in dataframe_ventas.columns:
        raise ValueError("El archivo debe tener columnas: 'periodo' y 'ventas'")

    # Seleccionar la variable independiente (feature): periodo
    variable_independiente = dataframe_ventas[['periodo']]

    # Seleccionar la variable dependiente (target): ventas
    variable_dependiente = dataframe_ventas['ventas']

    # Crear una instancia del modelo de regresión lineal
    modelo_regresion = LinearRegression()

    # Entrenar el modelo usando los datos históricos
    modelo_regresion.fit(variable_independiente, variable_dependiente)

    # Calcular el siguiente periodo (máximo periodo + 1)
    siguiente_periodo = np.array([[dataframe_ventas['periodo'].max() + 1]])

    # Realizar la predicción para el siguiente periodo
    prediccion_ventas = modelo_regresion.predict(siguiente_periodo)[0]

    # Retornar el valor de la predicción
    return prediccion_ventas


# Punto de entrada del script
if __name__ == "__main__":
    
    # Definir la ruta del archivo Excel (ajustar según tu entorno)
    ruta_excel = "ventas.xlsx"

    try:
        # Ejecutar la función de predicción
        resultado_prediccion = predecir_ventas_desde_excel(ruta_excel)

        # Mostrar el resultado formateado con 2 decimales
        print(f"Predicción para el siguiente cuatrimestre: {resultado_prediccion:.2f}")

    except Exception as error:
        # Manejo de errores mostrando el mensaje correspondiente
        print(f"Error: {error}")