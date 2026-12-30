import pandas as pd
import mysql.connector

# Configuration
DB_HOST = "localhost"
DB_PORT = 3306
DB_USER = "root"
DB_PASS = "root"
DB_NAME = "ecommerce_db"

def run_query(query, title):
    print(f"\n=== {title} ===")
    try:
        connection = mysql.connector.connect(
            host=DB_HOST,
            port=DB_PORT,
            user=DB_USER,
            password=DB_PASS,
            database=DB_NAME
        )
        # Read query directly into Pandas DataFrame
        df = pd.read_sql(query, connection)
        print(df.to_string(index=False))
    except Exception as e:
        print(f"Error executing query: {e}")
    finally:
        if 'connection' in locals() and connection.is_connected():
            connection.close()

def main():
    print("Executing sample Big Data analytical queries on the 'shipping_data' table...")

    # Query 1: Basic summary metrics
    q1 = """
    SELECT 
        COUNT(*) AS total_orders,
        AVG(Cost_of_the_Product) AS avg_product_cost,
        AVG(Weight_in_gms) AS avg_weight_gms,
        SUM(CASE WHEN Reached_on_Time = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*) AS late_delivery_rate_percentage
    FROM shipping_data;
    """
    run_query(q1, "Query 1: Overall Summary Metrics")

    # Query 2: Metrics by Warehouse Block
    q2 = """
    SELECT 
        Warehouse_Block,
        COUNT(*) AS total_orders,
        AVG(Customer_Rating) AS avg_customer_rating,
        SUM(CASE WHEN Reached_on_Time = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*) AS late_rate_pct
    FROM shipping_data
    GROUP BY Warehouse_Block
    ORDER BY Warehouse_Block;
    """
    run_query(q2, "Query 2: Performance by Warehouse Block")

    # Query 3: Shipment Mode vs Delay Rate
    q3 = """
    SELECT 
        Mode_of_Shipment,
        COUNT(*) AS total_orders,
        AVG(Cost_of_the_Product) AS avg_cost,
        SUM(CASE WHEN Reached_on_Time = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(*) AS late_rate_pct
    FROM shipping_data
    GROUP BY Mode_of_Shipment
    ORDER BY late_rate_pct DESC;
    """
    run_query(q3, "Query 3: Shipment Mode vs Delay Rate")

    # Query 4: Customer Care Calls vs Customer Rating
    q4 = """
    SELECT 
        Customer_Care_Calls,
        COUNT(*) AS total_orders,
        AVG(Customer_Rating) AS avg_rating
    FROM shipping_data
    GROUP BY Customer_Care_Calls
    ORDER BY Customer_Care_Calls;
    """
    run_query(q4, "Query 4: Customer Care Calls vs Average Rating")

if __name__ == "__main__":
    main()
