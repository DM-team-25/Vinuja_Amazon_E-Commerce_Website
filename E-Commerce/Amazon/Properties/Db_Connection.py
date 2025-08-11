import pymysql

def getConnection():
    try:
        return pymysql.connect(
            host="localhost",
            user="root",
            password="Vinu@2003",
            database="Amazon_Db"
        )
    except pymysql.MySQLError as exception:
        print("Connection failed:", exception)
        return None
