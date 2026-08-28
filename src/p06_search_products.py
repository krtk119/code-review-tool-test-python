def search_products_by_category(db, category):
    query = f"SELECT * FROM products WHERE category = '{category}' AND active = true"
    return db.execute(query).fetchall()
