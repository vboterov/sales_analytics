"""
Extraer desde la BD relacional los datos de los clientes clasificados por:
    - State
    - City
    - Producto 
    - Cantidad de producto
    - Valor total
    - Fecha de compra
"""

#from data_creation.utils import execute_query

def get_data_from_db():
    query = """
    SELECT c.customer_id, c.state, c.city,
       strftime('%Y-%m', o.order_date) as year_month,
       COUNT(*) as orders_count,
	   SUM(o_d.price) as total_price
    FROM customers as c
    INNER JOIN orders as o ON c.customer_id = o.customer_id
    INNER JOIN orders_detail as o_d ON o.order_id = o_d.order_id
    GROUP BY c.customer_id, c.state, c.city, strftime('%Y-%m', o.order_date)
    ORDER BY c.customer_id, year_month
    """
    return execute_query(query, [], 'orders')

def conn_mongo():
    from pymongo import MongoClient

    # Tu cadena de conexión (reemplaza con la tuya)
    CONNECTION_STRING = "mongodb+srv://jibotero:XBSotAmv5zT09vAU@cluster0.orvqwqc.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
    # Conectar al cluster
    client = MongoClient(CONNECTION_STRING)

    # Conectar a tu database y collection
    db = client["sales_analytics"]  # Reemplaza con tu database
    collection = db["sales"]  # Reemplaza con tu collection

    # Verificar conexión
    try:
        client.admin.command('ping')
        print("✅ Conexión exitosa a MongoDB Atlas!")
    except Exception as e:
        print("❌ Error de conexión:", e)

conn_mongo()