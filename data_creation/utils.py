

def execute_query(query: str, data_to_write: list, table_name: str, executemany: bool = False) -> None:
    import sqlite3
    conn = sqlite3.connect('/Users/valentina.botero/sales_analytics/database/sales_analytics.db')
    cursor = conn.cursor()
    if executemany:
        cursor.executemany(query, data_to_write)
        print(f"Data written to {table_name} table")
    else:
        print(f"To execute query {query}")
        cursor.execute(query)
        return cursor.fetchall()
    conn.commit()
    conn.close()

def delete_table_data(table_name: str) -> None:
    query = f"DELETE FROM {table_name}"
    execute_query(query, [], table_name, executemany=True)

def write_to_db(data_to_write: list, columns: list, table_name: str) -> None:
    """
    Write data to a database table.
    """
    query = create_query_write(columns, table_name)
    print(f"Query: {query.split('VALUES')[0]}")
    # Usamos executemany para insertar múltiples filas
    placeholders = ', '.join(['?' for _ in range(len(columns))])
    full_query = f"INSERT INTO {table_name} ({', '.join(columns)}) VALUES ({placeholders})"
    execute_query(full_query, data_to_write, table_name, executemany=True)

def create_query_write( columns: list, table_name: str) -> str:
    columns_str = ', '.join(columns)
    
    # Para evitar intentar insertar todos los registros a la vez, usaremos solo el primero
    # Como ejemplo de consulta para imprimir
    placeholders = ', '.join(['?' for _ in range(len(columns))])
    query = f"INSERT INTO {table_name} ({columns_str}) VALUES ({placeholders})"
    return query

def get_customer_ids() -> list:
    query = "SELECT DISTINCT customer_id FROM customers"
    return execute_query(query, [], 'customers')
    
def get_product_data() -> list:
    print("Getting product data")
    query = "SELECT product_id, price FROM products"
    return execute_query(query, [], 'products')