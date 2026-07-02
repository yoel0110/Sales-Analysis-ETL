from extract.load_from_csv import load_customers, load_products, load_orders, load_orders_details
import pandas as pd
from config.loggings import logging

def extract_countries():
  df_customers = load_customers()
  if df_customers is None or df_customers.empty:
      return None

  try:
   return df_customers["Country"]
  except KeyError as ke:
    logging.error(f"La columna {ke} no se ha encontrado")
    return None

def extract_cities():
  df_customers = load_customers()
  if df_customers is None or df_customers.empty:
      return None

  try:
    countries = df_customers["Country"]
    return pd.DataFrame(data={"Country": countries, "City": df_customers["City"]})
  except KeyError as ke:
    logging.error(f"La columna {ke} no se ha encontrado")
    return None

def extract_customers():
  return load_customers()

def extract_categories():
  df_products = load_products()
  if df_products is None or df_products.empty:
      return None

  try:
    return df_products["Category"]
  except KeyError as ke:
    logging.error(f"La columna {ke} no se ha encontrado")
    return None

def extract_products():
  return load_products()

def extract_orders():
  return load_orders()

def extract_order_details():
  return load_orders_details()


