# import library
import mysql.connector as mydbconnection
from mysql.connector import Error

def connect():

# establish connection
    conn = None

    try:
        conn = mydbconnection.connect(database='classicmodels', user='root', password='password')

# perform sql operation
        if conn.is_connected():
            print('✅Connected to MySQL DB')

    except Error as e:
        print(f'❌ Error: {e}')

    finally:
        if conn is not None and conn.is_connected():
            conn.close() 
            print('🛑 DB Connection Closed')   
# return results (get results from sql)


# close connection 

if __name__ == '__main__':
    connect()