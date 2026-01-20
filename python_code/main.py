import mysql.connector
import os
from dotenv import load_dotenv

# 載入env檔
load_dotenv()

def connect_sql():
    try:
        db_connection = mysql.connector.connect(
            host = os.getenv('DB_HOST'),
            user =  os.getenv('DB_USER'),
            password =  os.getenv('DB_PASSWORD'),
            database =  os.getenv('DB_NAME')
        )    
        if db_connection.is_connected():
            print("成功連接")
    except Exception as e:
        print(f'連線失敗，錯誤原因:{e}')

if __name__ == '__main__':
    connect_sql()