from extract.extracts import extract_countries, extract_cities, extract_categories, extract_products, extract_orders, extract_order_details
from extract.load_from_csv import load_customers, pd
from config.loggings import logging

REQUIRED_CUSTOMER_COLUMNS = ["CustomerID", "FirstName", "LastName", "Email", "Phone", "City", "Country"]
REQUIRED_PRODUCT_COLUMNS = ["ProductID", "ProductName", "Category", "Price", "Stock"]
REQUIRED_ORDER_COLUMNS = ["OrderID", "CustomerID", "OrderDate", "Status"]
REQUIRED_ORDER_DETAIL_COLUMNS = ["OrderID", "ProductID", "Quantity", "TotalPrice"]

def transform_countries():
    countries = extract_countries()
    if countries is None:
        return []

    countries = countries.dropna().unique()
    return countries

def transform_cities():
  cities = extract_cities()
  if cities is None or cities.empty:
      return {}

  countries = transform_countries()
  cities_dict = {}

  for country in countries:
    cities_dict[country] = cities[cities["Country"] == country]["City"].dropna().unique()

  return cities_dict

def transform_customers():
    customers = load_customers()
    if customers is None or customers.empty:
        return customers

    missing = [col for col in REQUIRED_CUSTOMER_COLUMNS if col not in customers.columns]
    if missing:
        logging.error(f"Columnas faltantes en customers.csv: {missing}")
        return customers.iloc[0:0]

    customers = customers[REQUIRED_CUSTOMER_COLUMNS].copy()
    customers.dropna(inplace=True)

    return customers

def transform_categories():
    categories = extract_categories()
    if categories is None:
        return []

    return categories.dropna().unique()

def transform_products():
    products = extract_products()
    if products is None or products.empty:
        return products

    missing = [col for col in REQUIRED_PRODUCT_COLUMNS if col not in products.columns]
    if missing:
        logging.error(f"Columnas faltantes en products.csv: {missing}")
        return products.iloc[0:0]

    products = products[REQUIRED_PRODUCT_COLUMNS].copy()
    products.dropna(inplace=True)

    try:
        products["ProductID"] = products["ProductID"].astype(int)
        products["Price"] = products["Price"].astype(float)
        products["Stock"] = products["Stock"].astype(int)
    except ValueError as e:
        logging.error(f"Error convirtiendo tipos en products.csv: {e}")
        return products.iloc[0:0]

    return products

def transform_orders():
    orders = extract_orders()
    if orders is None or orders.empty:
        return orders

    missing = [col for col in REQUIRED_ORDER_COLUMNS if col not in orders.columns]
    if missing:
        logging.error(f"Columnas faltantes en orders.csv: {missing}")
        return orders.iloc[0:0]

    orders = orders[REQUIRED_ORDER_COLUMNS].copy()
    orders.dropna(subset=["OrderID", "CustomerID", "OrderDate"], inplace=True)

    try:
        orders["OrderID"] = orders["OrderID"].astype(int)
        orders["CustomerID"] = orders["CustomerID"].astype(int)
    except ValueError as e:
        logging.error(f"Error convirtiendo tipos en orders.csv: {e}")
        return orders.iloc[0:0]

    return orders

def transform_order_details():
    details = extract_order_details()
    if details is None or details.empty:
        return details

    missing = [col for col in REQUIRED_ORDER_DETAIL_COLUMNS if col not in details.columns]
    if missing:
        logging.error(f"Columnas faltantes en order_details.csv: {missing}")
        return details.iloc[0:0]

    details = details[REQUIRED_ORDER_DETAIL_COLUMNS].copy()
    details.dropna(inplace=True)

    try:
        details["OrderID"] = details["OrderID"].astype(int)
        details["ProductID"] = details["ProductID"].astype(int)
        details["Quantity"] = details["Quantity"].astype(int)
        details["TotalPrice"] = details["TotalPrice"].astype(float)
    except ValueError as e:
        logging.error(f"Error convirtiendo tipos en order_details.csv: {e}")
        return details.iloc[0:0]

    return details