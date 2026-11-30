# ==========================================
# ANALISIS DE DATOS - COMERCIAL ANDINA
# ==========================================

"""Actualmente, la empresa registra sus ventas en una hoja de cálculo, pero necesita transformar esos registros en información útil para tomar decisiones sobre inventario, productos, vendedores y comportamiento de sus clientes.

La gerencia solicita desarrollar un análisis de datos que permita responder preguntas como:

¿Qué productos generan mayores ingresos?

¿Qué categoría tiene mejor desempeño?

¿Qué vendedor registra más ventas?

¿En qué ciudad se vende más?

¿Qué método de pago es el más utilizado?

¿Qué día de la semana se generan mayores ingresos?

¿Qué productos deberían tener mayor disponibilidad en inventario?

Para resolver esta situación, el estudiante deberá construir y analizar un conjunto de datos utilizando Python."""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from database import Database

#CREO EL DATAFRAME CON LOS DATOS INICIALES 

#1. Crear un DataFrame con los 30 registros proporcionados.

df = pd.DataFrame(
    Database.datos,
    columns=Database.columnas
)

print(df)

#2. Incorporar las nuevas columnas solicitadas.
#3. Completar los valores de las columnas adicionales.

df["Ciudad"] = np.random.choice(
    ["Quito", "Guayaquil", "Cuenca", "Manta"],
    size=len(df)
)

df["Metodo_Pago"] = np.random.choice(
    ["Efectivo", "Tarjeta", "Transferencia"],
    size=len(df)
)

df["Descuento"] = np.random.choice(
    [0, 10, 20, 35],
    size=len(df)
)

print(df.head())

#4. Agregar 20 registros nuevos.
nuevos_registros = [
    [31, "2026-10-31", "Laptop HP", "Computación", 1, 750, "Carlos"],
    [32, "2026-11-01", "Mouse Logitech", "Accesorios", 6, 18, "Ana"],
    [33, "2026-11-02", "Monitor LG", "Computación", 2, 240, "Pedro"],
    [34, "2026-11-03", "Disco SSD", "Almacenamiento", 4, 65, "María"],
    [35, "2026-11-04", "Impresora Epson", "Impresión", 1, 180, "Carlos"],
    [36, "2026-11-05", "Laptop Lenovo", "Computación", 2, 680, "Ana"],
    [37, "2026-11-06", "Audífonos JBL", "Accesorios", 5, 35, "Pedro"],
    [38, "2026-11-07", "Memoria USB", "Almacenamiento", 15, 12, "María"],
    [39, "2026-11-08", "Monitor Samsung", "Computación", 1, 220, "Carlos"],
    [40, "2026-11-09", "Teclado mecánico", "Accesorios", 3, 45, "Ana"],
    [41, "2026-11-10", "Laptop HP", "Computación", 2, 750, "Pedro"],
    [42, "2026-11-11", "Disco SSD", "Almacenamiento", 6, 65, "Carlos"],
    [43, "2026-11-12", "Mouse Logitech", "Accesorios", 10, 18, "María"],
    [44, "2026-11-13", "Impresora Epson", "Impresión", 2, 180, "Ana"],
    [45, "2026-11-14", "Monitor LG", "Computación", 2, 240, "Carlos"],
    [46, "2026-11-15", "Audífonos JBL", "Accesorios", 8, 35, "Pedro"],
    [47, "2026-11-16", "Laptop Lenovo", "Computación", 1, 680, "María"],
    [48, "2026-11-17", "Memoria USB", "Almacenamiento", 20, 12, "Ana"],
    [49, "2026-11-18", "Teclado mecánico", "Accesorios", 4, 45, "Carlos"],
    [50, "2026-11-19", "Monitor Samsung", "Computación", 3, 220, "Pedro"]
]

df = pd.DataFrame(
    Database.datos,
    columns=Database.columnas
)

df_nuevos = pd.DataFrame(
    nuevos_registros,
    columns=df.columns
)

df = pd.concat(
    [df, df_nuevos],
    ignore_index=True
)

print(df.head())

print(f"Dataframe con los nuevos registros {df.shape}")


df["Ciudad"] = np.random.choice(
    ["Quito", "Guayaquil", "Cuenca", "Manta"],
    size=len(df)
)

df["Metodo_Pago"] = np.random.choice(
    ["Efectivo", "Tarjeta", "Transferencia"],
    size=len(df)
)

df["Descuento"] = np.random.choice(
    [0, 10, 20, 35],
    size=len(df)
)

print(df.head())

#5. Verificar que no existan registros incompletos.
print(f"Si cada variable tiene valor cero no hy valores incompletos {df.isnull().sum()}")

#6. Mostrar los primeros 10 registros.

print(f"Mostrar los primeros 10 registros. {df.head(10)}")

#7. Mostrar las dimensiones del conjunto de datos.

print("Dimensiones del DataFrame:")
print(df.shape)

#8. Identificar los tipos de datos de cada columna.

print(f"Identificar los tipos de datos de cada columna. {df.dtypes}")

"""
Creación de nuevas variables
Mediante operaciones de Python, calcular:

Subtotal = Cantidad × Precio.

Valor del descuento = Subtotal × Descuento / 100.

Total de venta = Subtotal − Valor del descuento.

Costo total = Cantidad × Costo unitario.

Ganancia = Total de venta − Costo total.

El estudiante deberá incorporar estas variables al DataFrame.
"""
# Descuento
df["Descuento"] = np.random.choice(
    [0, 10, 20, 35],
    size=len(df)
)

# costo unitario 
df["Costo_Unitario"] = (
    df["Precio_Unitario"] * 0.70
).round(2)

# Subtotal
df["Subtotal"] = (
    df["Cantidad"] *
    df["Precio_Unitario"]
)

# Valor descuento
df["Valor_Descuento"] = (
    df["Subtotal"] *
    df["Descuento"] / 100
)

# Total venta
df["Total_Venta"] = (
    df["Subtotal"] -
    df["Valor_Descuento"]
)

# Costo total
df["Costo_Total"] = (
    df["Cantidad"] *
    df["Costo_Unitario"]
)

# Ganancia
df["Ganancia"] = (
    df["Total_Venta"] -
    df["Costo_Total"]
)

print(
    df[
        [
            "Producto",
            "Cantidad",
            "Precio_Unitario",
            "Costo_Unitario",
            "Descuento",
            "Subtotal",
            "Valor_Descuento",
            "Total_Venta",
            "Costo_Total",
            "Ganancia"
        ]
    ].head(10)
)
print(df.columns.tolist())