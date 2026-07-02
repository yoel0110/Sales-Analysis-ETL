import pyodbc as db

def getCountryId(cursor: db.Cursor, countryName: str):
    cursor.execute('''
        SELECT CountryID FROM Countries
        WHERE CountryName = ?
    ''', (countryName,))

    row = cursor.fetchone()
    return row.CountryID if row else None

def getCityId(cursor: db.Cursor, cityName: str, countryId: int):
    cursor.execute('''
        SELECT CityID FROM Cities
        WHERE CityName = ? AND CountryID = ?
    ''', (cityName, countryId))

    row = cursor.fetchone()
    return row.CityID if row else None

def getCategoryId(cursor: db.Cursor, categoryName: str):
    cursor.execute('''
        SELECT CategoryID FROM Categories
        WHERE CategoryName = ?
    ''', (categoryName,))

    row = cursor.fetchone()
    return row.CategoryID if row else None
