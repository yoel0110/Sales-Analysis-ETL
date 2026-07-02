# Sales Analysis ETL

Este pepile de datos es una soluccion acorde al problema planteado sobre el analisis de ventas con el objetivo de cargar los datos a la base de datos relacional Sql Server.

## Estructura del proyecto

```
src/
  config/         # Configuración, conexión a BD y logging
  data_sources/   # Archivos CSV de origen
  extract/        # Lectura de CSV
  transform/      # Limpieza y preparación de datos
  load/           # Carga en SQL Server mediante stored procedures
  logs/           # Archivos de log generados por la ejecución
  main.py         # Archivo de ejecucion
sql/
  ventas_db.sql         # Script de creación de la base de datos
  stored_procedure.sql  # Stored procedures de carga
  query.sql             #Consultas para validar la carga en la base de dato
  view                  #Vista con resultado estructurado
```

## Requisitos 

- Python 3
- SQL Server
- Dependencias en `requirements.txt`

## Instalación

1. Crear y activar un entorno virtual:

```bash
python -m venv venv
venv\Scripts\activate
```

2. Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Configuración

1. Crear el archivo `src/config/.env` a partir de `template.env`.
2. Completar las variables:

```env
DB_CONNECTION_STRING='DRIVER={ODBC Driver 17 for SQL Server};SERVER=tu_servidor;DATABASE=ventas_db;Trusted_Connection=yes;'
CUSTOMERS_PATH='C:\ruta\al\proyecto\src\data_sources\customers.csv'
ORDER_DETAILS_PATH='C:\ruta\al\proyecto\src\data_sources\order_details.csv'
ORDERS_PATH='C:\ruta\al\proyecto\src\data_sources\orders.csv'
PRODUCTS_PATH='C:\ruta\al\proyecto\src\data_sources\products.csv'
```

## Crear la base de datos

Ejecutar en SQL Server los scripts del directorio `sql/` en este orden:

1. `sql/ventas_db.sql`
2. `sql/stored_procedure.sql`
3. `sql/view.sql`

## Ejecutar el ETL

```bash
cd src
python main.py
```

El pipeline carga las tablas en este orden:

1. Countries
2. Cities
3. Categories
4. Products
5. Customers
6. Orders
7. Order_Details

Los logs se guardan en `src/logs/etl.log` y también se muestran en consola.
