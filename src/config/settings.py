from dotenv import load_dotenv
import os

load_dotenv(override=True)

DB_CONNECTION_STRING = os.getenv('DB_CONNECTION_STRING')
CUSTOMERS_PATH = os.getenv('CUSTOMERS_PATH')
ORDER_DETAILS_PATH = os.getenv('ORDER_DETAILS_PATH')
ORDERS_PATH = os.getenv('ORDERS_PATH')
PRODUCTS_PATH = os.getenv('PRODUCTS_PATH')

required_vars = {
    'DB_CONNECTION_STRING': DB_CONNECTION_STRING,
    'CUSTOMERS_PATH': CUSTOMERS_PATH,
    'ORDER_DETAILS_PATH': ORDER_DETAILS_PATH,
    'ORDERS_PATH': ORDERS_PATH,
    'PRODUCTS_PATH': PRODUCTS_PATH,
}

missing = [name for name, value in required_vars.items() if not value]
if missing:
    raise EnvironmentError(f"Faltan variables de entorno requeridas: {', '.join(missing)}")