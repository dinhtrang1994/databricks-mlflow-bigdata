import os
import pandas as pd
import mysql.connector
from mysql.connector import Error

# Configuration
DB_HOST = "localhost"
DB_PORT = 3306
DB_USER = "root"
DB_PASS = "root"
DB_NAME = "ecommerce_db"
CSV_PATH = r"D:\Ai\pre_end_project\ECommerce_Shipping_Data.csv"

def main():
    print("=== Starting E-commerce CSV Data Import to MySQL ===")
    
    if not os.path.exists(CSV_PATH):
        print(f"Error: CSV file not found at '{CSV_PATH}'")
        return
        
    print(f"Found CSV file at: {CSV_PATH}")
    
    # 1. Connect to MySQL server (without database first)
    try:
        connection = mysql.connector.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASS
        )
        if connection.is_connected():
            print("Connected to MySQL server successfully.")
            cursor = connection.cursor()
            
            # Create database if it doesn't exist
            print(f"Creating database '{DB_NAME}' if not exists...")
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME};")
            connection.commit()
            
            # Switch to the database
            cursor.execute(f"USE {DB_NAME};")
            
            # Create Table
            create_table_query = """
            CREATE TABLE IF NOT EXISTS shipping_data (
                Order_ID VARCHAR(50) PRIMARY KEY,
                Warehouse_Block VARCHAR(10),
                Mode_of_Shipment VARCHAR(50),
                Customer_Care_Calls INT,
                Customer_Rating INT,
                Cost_of_the_Product INT,
                Prior_purchases INT,
                Product_importance VARCHAR(50),
                Gender VARCHAR(10),
                Discount_offered INT,
                Weight_in_gms INT,
                Reached_on_Time INT
            );
            """
            print("Creating table 'shipping_data' if not exists...")
            cursor.execute(create_table_query)
            connection.commit()
            
            # 2. Read CSV
            print("Reading CSV data with Pandas...")
            df = pd.read_csv(CSV_PATH)
            total_rows = len(df)
            print(f"Loaded {total_rows} rows from CSV.")
            
            # Clear existing data or keep it? Let's truncate to ensure clean import
            print("Truncating existing 'shipping_data' table to prevent duplicate key errors...")
            cursor.execute("TRUNCATE TABLE shipping_data;")
            connection.commit()
            
            # 3. Insert data in batches
            insert_query = """
            INSERT INTO shipping_data (
                Order_ID, Warehouse_Block, Mode_of_Shipment, Customer_Care_Calls, 
                Customer_Rating, Cost_of_the_Product, Prior_purchases, 
                Product_importance, Gender, Discount_offered, Weight_in_gms, 
                Reached_on_Time
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
            """
            
            # Convert dataframe records to a list of tuples
            records = [tuple(x) for x in df.to_numpy()]
            
            print("Importing records in batches of 1000...")
            batch_size = 1000
            for i in range(0, len(records), batch_size):
                batch = records[i:i + batch_size]
                cursor.executemany(insert_query, batch)
                connection.commit()
                print(f"Imported {min(i + batch_size, total_rows)} / {total_rows} rows...")
                
            print("\nImport completed successfully!")
            
            # Verify count
            cursor.execute("SELECT COUNT(*) FROM shipping_data;")
            count = cursor.fetchone()[0]
            print(f"Verification: Total records in database table: {count}")
            
    except Error as e:
        print(f"Error while connecting to MySQL or importing data: {e}")
    finally:
        if 'connection' in locals() and connection.is_connected():
            cursor.close()
            connection.close()
            print("MySQL connection closed.")

if __name__ == "__main__":
    main()
