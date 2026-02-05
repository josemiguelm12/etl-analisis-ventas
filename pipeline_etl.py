import pandas as pd
import pyodbc


# CONEXIÓN A SQL SERVER

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=(local);"
    "DATABASE=BD_AnalisisVentas;"
    "Trusted_Connection=yes;"
)

cursor = conn.cursor()

print("Conectando a SQL Server...")

# FUNCIÓN DE LIMPIEZA
def limpiar_dataframe(df):
    df = df.drop_duplicates()
    df = df.dropna()
    return df

# EXTRACCIÓN
clientes = pd.read_csv("data/clientes.csv")
productos = pd.read_csv("data/productos.csv")
facturas = pd.read_csv("data/facturas.csv")
ventas = pd.read_csv("data/ventas.csv")
fuentes = pd.read_csv("data/fuentes.csv")

# TRANSFORMACIÓN
clientes = limpiar_dataframe(clientes)
productos = limpiar_dataframe(productos)
facturas = limpiar_dataframe(facturas)
ventas = limpiar_dataframe(ventas)
fuentes = limpiar_dataframe(fuentes)

facturas["FechaFactura"] = pd.to_datetime(facturas["FechaFactura"])
fuentes["FechaCarga"] = pd.to_datetime(fuentes["FechaCarga"])


# CARGA
def insertar_clientes(df):
    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO Clientes (IdCliente, Nombre, Email, Region)
            VALUES (?, ?, ?, ?)
        """,
            int(row.IdCliente),
            str(row.Nombre),
            str(row.Email),
            str(row.Region)
        )
    conn.commit()
    print("Clientes cargados")

def insertar_productos(df):
    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO Productos (IdProducto, Nombre, Categoria, Precio)
            VALUES (?, ?, ?, ?)
        """,
            int(row.IdProducto),
            str(row.Nombre),
            str(row.Categoria),
            float(row.Precio)
        )
    conn.commit()
    print("Productos cargados")

def insertar_facturas(df):
    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO Facturas (IdFactura, IdCliente, FechaFactura, TotalFactura)
            VALUES (?, ?, ?, ?)
        """,
            int(row.IdFactura),
            int(row.IdCliente),
            row.FechaFactura.to_pydatetime(),
            float(row.TotalFactura)
        )
    conn.commit()
    print("Facturas cargadas")

def insertar_ventas(df):
    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO Ventas (IdVenta, IdFactura, IdProducto, Cantidad, Precio, TotalLinea)
            VALUES (?, ?, ?, ?, ?, ?)
        """,
            int(row.IdVenta),
            int(row.IdFactura),
            int(row.IdProducto),
            int(row.Cantidad),
            float(row.Precio),
            float(row.TotalLinea)
        )
    conn.commit()
    print("Ventas cargadas")

def insertar_fuentes(df):
    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO FuenteDatos (IdFuente, TipoFuente, FechaCarga)
            VALUES (?, ?, ?)
        """,
            int(row.IdFuente),
            str(row.TipoFuente),
            row.FechaCarga.to_pydatetime()
        )
    conn.commit()
    print("FuenteDatos cargada")

# EJECUCIÓN DEL PIPELINE
insertar_clientes(clientes)
insertar_productos(productos)
insertar_facturas(facturas)
insertar_ventas(ventas)
insertar_fuentes(fuentes)

print("Pipeline ETL ejecutado correctamente")
