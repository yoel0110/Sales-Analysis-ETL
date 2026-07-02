import pandas as pd
from config.database import get_conn, pyodbc
from config.loggings import logging
from transform.transforms import (transform_countries, transform_cities, transform_customers,
                                   transform_categories, transform_products, transform_orders,
                                   transform_order_details)
from utils.functions import getCountryId, getCityId, getCategoryId


def _count_duplicates(df, columns):
    if df is None or df.empty:
        return 0
    return int(df.duplicated(subset=columns, keep='first').sum())


def load_country():
    countries = transform_countries()
    stats = {'procesados': len(countries), 'insertados': 0, 'duplicados': 0, 'rechazados': 0}

    if len(countries) == 0:
        logging.error("No hay datos disponibles para iniciar la carga de países")
        return stats

    cursor = get_conn().cursor()
    try:
        for index, value in enumerate(countries):
            id = index + 1
            cursor.execute("{CALL usp_load_country(?, ?)}", (id, value))
            logging.info(f"Insertando país {value} con id {id}")

        cursor.connection.commit()
        stats['insertados'] = stats['procesados']
    except pyodbc.Error as e:
        cursor.connection.rollback()
        logging.error(f"Error cargando países: {e}")
        stats['rechazados'] = stats['procesados']
    finally:
        cursor.close()

    return stats


def load_cities():
    stats = {'procesados': 0, 'insertados': 0, 'duplicados': 0, 'rechazados': 0}
    cursor = get_conn().cursor()

    try:
        id = 0
        cities_dict = transform_cities()
        total_cities = sum(len(city_list) for city_list in cities_dict.values())
        stats['procesados'] = total_cities

        for country, city_list in cities_dict.items():
            countryId = getCountryId(cursor, country)
            if countryId is None:
                logging.warning(f"País '{country}' no encontrado. Se omiten sus ciudades.")
                stats['rechazados'] += len(city_list)
                continue

            for _, value in enumerate(city_list):
                id = id + 1
                cursor.execute("{CALL usp_load_city(?, ?, ?)}", (id, countryId, value))
                logging.info(f"Insertando ciudad {value} con id {id}")

        cursor.connection.commit()
        stats['insertados'] = stats['procesados'] - stats['rechazados']
    except pyodbc.Error as e:
        cursor.connection.rollback()
        logging.error(f"Error cargando ciudades: {e}")
        stats['rechazados'] = stats['procesados'] - stats['insertados']
    finally:
        cursor.close()

    return stats


def load_categories():
    categories = transform_categories()
    stats = {'procesados': len(categories), 'insertados': 0, 'duplicados': 0, 'rechazados': 0}

    if len(categories) == 0:
        logging.error("No hay datos disponibles para iniciar la carga de categorías")
        return stats

    cursor = get_conn().cursor()
    try:
        for index, value in enumerate(categories):
            id = index + 1
            cursor.execute("{CALL usp_load_category(?, ?)}", (id, value))
            logging.info(f"Insertando categoría {value} con id {id}")

        cursor.connection.commit()
        stats['insertados'] = stats['procesados']
    except pyodbc.Error as e:
        cursor.connection.rollback()
        logging.error(f"Error cargando categorías: {e}")
        stats['rechazados'] = stats['procesados']
    finally:
        cursor.close()

    return stats


def load_products():
    products = transform_products()
    stats = {'procesados': 0, 'insertados': 0, 'duplicados': 0, 'rechazados': 0}

    if products is None or products.empty:
        logging.error("No hay datos de productos para cargar")
        return stats

    stats['procesados'] = len(products)
    stats['duplicados'] = _count_duplicates(products, ["ProductID"])
    products = products.drop_duplicates(subset=["ProductID"], keep="first")

    cursor = get_conn().cursor()
    category_cache = {}

    try:
        product_id = products["ProductID"].values
        product_name = products["ProductName"].values
        product_category = products["Category"].values
        product_price = products["Price"].values
        product_stock = products["Stock"].values

        for i in range(len(product_id)):
            category_name = str(product_category[i])
            categoryId = category_cache.get(category_name)
            if categoryId is None:
                categoryId = getCategoryId(cursor, categoryName=category_name)
                if categoryId is None:
                    logging.warning(f"Fila {i}: no se encontró la categoría '{category_name}'. Se omite.")
                    stats['rechazados'] += 1
                    continue
                category_cache[category_name] = categoryId

            query = "{CALL usp_load_product(?, ?, ?, ?, ?)}"
            params = (
                int(product_id[i]),
                product_name[i],
                categoryId,
                float(product_price[i]),
                int(product_stock[i])
            )
            cursor.execute(query, params)

        cursor.connection.commit()
        stats['insertados'] = stats['procesados'] - stats['duplicados'] - stats['rechazados']
    except pyodbc.Error as e:
        cursor.connection.rollback()
        logging.error(f"Error cargando productos: {e}")
        stats['rechazados'] = stats['procesados'] - stats['duplicados'] - stats['insertados']
    finally:
        cursor.close()

    return stats


def load_customers():
    customers = transform_customers()
    stats = {'procesados': 0, 'insertados': 0, 'duplicados': 0, 'rechazados': 0}

    if customers is None or customers.empty:
        logging.error("No hay datos de clientes para cargar")
        return stats

    stats['procesados'] = len(customers)
    stats['duplicados'] = _count_duplicates(customers, ["CustomerID"])
    customers = customers.drop_duplicates(subset=["CustomerID"], keep="first")

    cursor = get_conn().cursor()
    country_cache = {}
    city_cache = {}

    try:
        customers_name = customers["FirstName"].values
        customers_lastName = customers["LastName"].values
        customers_id = customers["CustomerID"].values
        customers_email = customers["Email"].values
        customers_phone = customers["Phone"].values
        customers_city = customers["City"].values
        customers_country = customers["Country"].values

        for i in range(len(customers_id)):
            country_name = str(customers_country[i])
            countryId = country_cache.get(country_name)
            if countryId is None:
                countryId = getCountryId(cursor, countryName=country_name)
                if countryId is None:
                    logging.warning(f"Fila {i}: no se encontró el país '{country_name}'. Se omite.")
                    stats['rechazados'] += 1
                    continue
                country_cache[country_name] = countryId

            city_name = str(customers_city[i])
            city_key = (city_name, countryId)
            cityId = city_cache.get(city_key)
            if cityId is None:
                cityId = getCityId(cursor, cityName=city_name, countryId=countryId)
                if cityId is None:
                    logging.warning(f"Fila {i}: no se encontró la ciudad '{city_name}' para el país '{country_name}'. Se omite.")
                    stats['rechazados'] += 1
                    continue
                city_cache[city_key] = cityId

            query = "{CALL usp_load_customer (?, ?, ?, ?, ?, ?, ?)}"
            params = (
                int(customers_id[i]),
                customers_name[i],
                customers_lastName[i],
                customers_email[i],
                customers_phone[i],
                countryId,
                cityId
            )
            cursor.execute(query, params)

        cursor.connection.commit()
        stats['insertados'] = stats['procesados'] - stats['duplicados'] - stats['rechazados']
    except pyodbc.Error as e:
        cursor.connection.rollback()
        logging.error(f"Error cargando clientes: {e}")
        stats['rechazados'] = stats['procesados'] - stats['duplicados'] - stats['insertados']
    finally:
        cursor.close()

    return stats


def load_orders():
    orders = transform_orders()
    stats = {'procesados': 0, 'insertados': 0, 'duplicados': 0, 'rechazados': 0}

    if orders is None or orders.empty:
        logging.error("No hay datos de órdenes para cargar")
        return stats

    stats['procesados'] = len(orders)
    stats['duplicados'] = _count_duplicates(orders, ["OrderID"])
    orders = orders.drop_duplicates(subset=["OrderID"], keep="first")

    cursor = get_conn().cursor()

    try:
        order_id = orders["OrderID"].values
        customer_id = orders["CustomerID"].values
        order_date = orders["OrderDate"].values
        status = orders["Status"].values

        for i in range(len(order_id)):
            query = "{CALL usp_load_order(?, ?, ?, ?)}"
            params = (
                int(order_id[i]),
                int(customer_id[i]),
                str(order_date[i]),
                str(status[i]) if pd.notna(status[i]) else None
            )
            cursor.execute(query, params)

        cursor.connection.commit()
        stats['insertados'] = stats['procesados'] - stats['duplicados'] - stats['rechazados']
    except pyodbc.Error as e:
        cursor.connection.rollback()
        logging.error(f"Error cargando órdenes: {e}")
        stats['rechazados'] = stats['procesados'] - stats['duplicados'] - stats['insertados']
    finally:
        cursor.close()

    return stats


def load_order_details():
    details = transform_order_details()
    stats = {'procesados': 0, 'insertados': 0, 'duplicados': 0, 'rechazados': 0}

    if details is None or details.empty:
        logging.error("No hay datos de detalles de orden para cargar")
        return stats

    stats['procesados'] = len(details)
    stats['duplicados'] = _count_duplicates(details, ["OrderID", "ProductID"])
    details = details.drop_duplicates(subset=["OrderID", "ProductID"], keep="first")

    cursor = get_conn().cursor()

    try:
        order_id = details["OrderID"].values
        product_id = details["ProductID"].values
        quantity = details["Quantity"].values
        total_price = details["TotalPrice"].values

        for i in range(len(order_id)):
            query = "{CALL usp_load_order_detail(?, ?, ?, ?)}"
            params = (
                int(order_id[i]),
                int(product_id[i]),
                int(quantity[i]),
                float(total_price[i])
            )
            cursor.execute(query, params)

        cursor.connection.commit()
        stats['insertados'] = stats['procesados'] - stats['duplicados'] - stats['rechazados']
    except pyodbc.Error as e:
        cursor.connection.rollback()
        logging.error(f"Error cargando detalles de orden: {e}")
        stats['rechazados'] = stats['procesados'] - stats['duplicados'] - stats['insertados']
    finally:
        cursor.close()

    return stats
