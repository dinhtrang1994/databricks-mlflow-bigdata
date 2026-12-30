# Walkthrough: E-commerce Data Import & Bank Interest Calculator Mini-app

This walkthrough covers the database configuration for Big Data study and the development and deployment of the bank interest calculator mini-app.

---

## Part 1: E-commerce Data Import (Big Data Study)

### 1. File Location
- **Original Path**: [ECommerce_Shipping_Data.csv](file:///D:/Ai/pre_end_project/ECommerce_Shipping_Data.csv)
- **Copied to Workspace**: [ECommerce_Shipping_Data.csv](file:///D:/Ai/BD2/25.6/ECommerce_Shipping_Data.csv)

### 2. Database & Table Creation
We connected to the local MySQL instance running inside Docker on port `3306` (credentials: `root`/`root`).
- **Database created**: `ecommerce_db`
- **Table created**: `shipping_data`
  - Columns:
    - `Order_ID` (VARCHAR(50), Primary Key)
    - `Warehouse_Block` (VARCHAR(10))
    - `Mode_of_Shipment` (VARCHAR(50))
    - `Customer_Care_Calls` (INT)
    - `Customer_Rating` (INT)
    - `Cost_of_the_Product` (INT)
    - `Prior_purchases` (INT)
    - `Product_importance` (VARCHAR(50))
    - `Gender` (VARCHAR(10))
    - `Discount_offered` (INT)
    - `Weight_in_gms` (INT)
    - `Reached_on_Time` (INT)

### 3. Data Import
We wrote and executed a helper script: [import_ecommerce.py](file:///D:/Ai/BD2/25.6/import_ecommerce.py).
- Total records read from CSV: **10,999** rows.
- Total records imported successfully: **10,999** rows.

---

## Part 2: Bank Interest Calculator Mini-app (tinhlai.hoiai.net)

We developed a high-fidelity interest calculation web application under [miniapp_tinhlai](file:///D:/Ai/BD2/25.6/miniapp_tinhlai/) and deployed it successfully on the VPS.

### 4. Application Architecture
- **Backend (Python FastAPI)**: Handles calculation endpoint `/api/calculate`, validating parameters and generating precise payment/compounding schedule tables.
- **Frontend (HTML/CSS/JS)**: Clean premium glassmorphism dark-theme dashboard, containing:
  - Form validation with formatted VND currency preview.
  - Dropdown selector for "Phương pháp tính lãi" highlighted in Red.
  - Real-time interactive bar chart rendering using Chart.js.
  - Dynamic payment schedule breakdown.
- **Virtual Environment**: Locally initialized at [venv](file:///D:/Ai/BD2/25.6/miniapp_tinhlai/venv/).

### 5. VPS Deployment Details
- **Domain**: `https://tinhlai.hoiai.net`
- **Service Port**: `8001`
- **Nginx Config**: `/etc/nginx/sites-available/tinhlai.hoiai.net` (Reverse proxying traffic to port 8001)
- **SSL Certificate**: ✅ Issued via Certbot Let's Encrypt with HTTP-to-HTTPS redirect enabled.
- **Systemd Daemon**: `tinhlai.service` keeps the app running continuously and ensures auto-restart on boot.

### 6. Automated Testing Results
A browser subagent conducted comprehensive functionality and visual verification:
- **Compound Interest Test**: Validated $P = 100,000,000$ VND at $6.5\%$ rate for 12 months with monthly compounding ($m=12$). Result matched manual formula exactly ($A = 106,697,185.22$ VND).
- **Simple Interest Test**: Validated flat rate logic ($A = 106,500,000$ VND).
- **Chart.js**: Verified dynamic assets growth bar chart rendering.
