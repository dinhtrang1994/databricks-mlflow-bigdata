from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import mysql.connector
from mysql.connector import Error

app = FastAPI(title="Database Explorer & CRUD Tool")

class DBConnectRequest(BaseModel):
    host: str
    username: str
    password: str
    database: str

class DBTableRequest(BaseModel):
    host: str
    username: str
    password: str
    database: str
    table_name: str

class DBInsertRequest(BaseModel):
    host: str
    username: str
    password: str
    database: str
    table_name: str
    row_data: Dict[str, Any]

@app.post("/api/db/connect")
def db_connect(req: DBConnectRequest):
    try:
        connection = mysql.connector.connect(
            host=req.host,
            user=req.username,
            password=req.password,
            database=req.database
        )
        if connection.is_connected():
            cursor = connection.cursor()
            cursor.execute("SHOW TABLES;")
            tables = [row[0] for row in cursor.fetchall()]
            cursor.close()
            connection.close()
            return {"status": "success", "message": "Kết nối thành công!", "tables": tables}
    except Error as e:
        raise HTTPException(status_code=400, detail=f"Lỗi kết nối: {str(e)}")

@app.post("/api/db/table-columns")
def db_table_columns(req: DBTableRequest):
    try:
        connection = mysql.connector.connect(
            host=req.host,
            user=req.username,
            password=req.password,
            database=req.database
        )
        if connection.is_connected():
            cursor = connection.cursor()
            cursor.execute(f"DESCRIBE `{req.table_name}`;")
            columns = [row[0] for row in cursor.fetchall()]
            cursor.close()
            connection.close()
            return {"status": "success", "columns": columns}
    except Error as e:
        raise HTTPException(status_code=400, detail=f"Lỗi lấy cấu trúc bảng: {str(e)}")

@app.post("/api/db/fetch-rows")
def db_fetch_rows(req: DBTableRequest):
    try:
        connection = mysql.connector.connect(
            host=req.host,
            user=req.username,
            password=req.password,
            database=req.database
        )
        if connection.is_connected():
            cursor = connection.cursor(dictionary=True)
            cursor.execute(f"SELECT * FROM `{req.table_name}` LIMIT 20;")
            rows = cursor.fetchall()
            cursor.close()
            connection.close()
            return {"status": "success", "rows": rows}
    except Error as e:
        raise HTTPException(status_code=400, detail=f"Lỗi lấy dữ liệu bảng: {str(e)}")

@app.post("/api/db/insert-row")
def db_insert_row(req: DBInsertRequest):
    try:
        connection = mysql.connector.connect(
            host=req.host,
            user=req.username,
            password=req.password,
            database=req.database
        )
        if connection.is_connected():
            cursor = connection.cursor()
            columns = list(req.row_data.keys())
            values = list(req.row_data.values())
            
            placeholders = ", ".join(["%s"] * len(columns))
            cols_str = ", ".join([f"`{col}`" for col in columns])
            
            insert_query = f"INSERT INTO `{req.table_name}` ({cols_str}) VALUES ({placeholders});"
            cursor.execute(insert_query, values)
            connection.commit()
            cursor.close()
            connection.close()
            return {"status": "success", "message": "Thêm hàng thành công!"}
    except Error as e:
        raise HTTPException(status_code=400, detail=f"Lỗi chèn dữ liệu: {str(e)}")

# Mount static files
app.mount("/", StaticFiles(directory="static", html=True), name="static")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8002)
