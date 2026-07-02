import pandas as pd
from config.loggings import logging
from config.settings import (ORDER_DETAILS_PATH, ORDERS_PATH,
                             CUSTOMERS_PATH, PRODUCTS_PATH)

def load_customers():
  try:
    df_customers = pd.read_csv(CUSTOMERS_PATH)
    return df_customers
  
  except FileNotFoundError:
    logging.error(f"Archivo {CUSTOMERS_PATH} no encontrado")  
    return pd.DataFrame()
  except pd.errors.EmptyDataError:
    logging.error(f"No es posible leer {CUSTOMERS_PATH}")
    return pd.DataFrame()


def load_orders():
  try:
    df_orders = pd.read_csv(ORDERS_PATH)
    return df_orders
  
  except FileNotFoundError:
    logging.error(f"Archivo {ORDERS_PATH} no encontrado.") 
    return pd.DataFrame()

  except pd.errors.EmptyDataError:
    logging.error(f"No es posible leer {ORDERS_PATH}")
    return pd.DataFrame()

def load_orders_details():
  try:
    df_orders_details = pd.read_csv(ORDER_DETAILS_PATH)
    return df_orders_details
  
  except FileNotFoundError:
    logging.error(f"Archivo {ORDER_DETAILS_PATH} no encontrado.")  
    return pd.DataFrame()
  except pd.errors.EmptyDataError:
    logging.error(f"No es posible leer {ORDER_DETAILS_PATH}")
    return pd.DataFrame()

def load_products():
  try:
    df_products = pd.read_csv(PRODUCTS_PATH)
    return df_products

  except FileNotFoundError:
    logging.error(f"Archivo {PRODUCTS_PATH} no encontrado.")  
    return pd.DataFrame()
  
  except pd.errors.EmptyDataError:
    logging.error(f"No es posible leer {PRODUCTS_PATH}")
    return pd.DataFrame()