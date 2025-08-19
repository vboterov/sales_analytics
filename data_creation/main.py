from syntetic_data import generate_customers, generate_products, generate_orders
from utils import write_to_db, delete_table_data


#customers, columns = generate_customers(100)
#print(f"To write into customer table")
#write_to_db(customers, columns, 'customers')

#products, columns = generate_products(100)
#print(f"To write into product table")
#write_to_db(products, columns, 'products')

"""delete_table_data('orders')
delete_table_data('orders_detail')
orders, order_details = generate_orders(100)
orders_columns = ['customer_id', 'order_date', 'order_status']
order_details_columns = ['product_id', 'order_id', 'quantity', 'price']
write_to_db(orders, orders_columns, 'orders')
write_to_db(order_details, order_details_columns, 'orders_detail')"""