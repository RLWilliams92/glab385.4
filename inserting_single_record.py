#import libraries
import mysql.connector as mydbconnection
from mysql.connector import Error

def connection():

    try:
        conn = mydbconnection.connect(
            database='userdb',
            user='root',
            password='password'
        )    

        print('🎉 Connected to SQL DB')

#establish connection
       
        cursor = conn.cursor()

        mySql_insert_query = """INSERT INTO Laptop (Id, Name, Price, Purchase_date) 
                           VALUES 
                           (15, 'Lenovo ThinkPad P71', 6459, '2019-08-14') """
#perform sql action
        cursor.execute(mySql_insert_query)
        
        conn.commit()
        print(cursor.rowcount, "✅Record inserted successfully into Laptop Table")

        cursor.close()


#retrieve result
    except Error as e:
        print(f'❌ Error: {e}')

    finally:
        if conn is not None and conn.is_connected():
            conn.close()
            print('🛑 DB connection closed')

#close connection

if __name__ == '__main__':
    connection()