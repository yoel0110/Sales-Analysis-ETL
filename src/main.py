from config.loggings import logging
from load.loaders import (load_country, load_cities, load_categories,
                          load_products, load_customers, load_orders,
                          load_order_details)


def _format_stats(stats):
    return (f"{stats['procesados']:>8} procesados | "
            f"{stats['insertados']:>8} insertados | "
            f"{stats['rechazados']:>8} rechazados | "
            f"{stats['duplicados']:>8} duplicados")


def main():
    logging.info("Iniciando pipeline ETL")

    results = {
        'Países': load_country(),
        'Ciudades': load_cities(),
        'Categorías': load_categories(),
        'Productos': load_products(),
        'Clientes': load_customers(),
        'Órdenes': load_orders(),
        'Detalles de orden': load_order_details(),
    }

    totals = {'procesados': 0, 'insertados': 0, 'duplicados': 0, 'rechazados': 0}

    print("\n" + "=" * 80)
    print("RESUMEN DEL PROCESO ETL")
    print("=" * 80)

    for entity, stats in results.items():
        print(f"{entity:<20} {_format_stats(stats)}")
        for key in totals:
            totals[key] += stats[key]

    print("-" * 80)
    print(f"{'TOTAL':<20} {_format_stats(totals)}")
    print("=" * 80 + "\n")

    logging.info("Pipeline ETL finalizado")


if __name__ == '__main__':
    main()