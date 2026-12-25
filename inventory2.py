products = {
    "T-shirt" : {"price": 850, "stock": 7},
    "Shoes" : {"price": 2500, "stock": 5},
    "Watch" : {"price": 1500, "stock": 9}
}


while True:
    print("===== INVENTORY MANAGEMENT SYSTEM=====")
    print("1. View inventory")
    print("2. Add Stock")
    print("3. Purchase product")
    print("4. Search Product" )
    print("5. Low Stock Alert")
    print("6. Delete Product")
    print("7. Total Inventory Value")
    print("8. Add a New Product")
    print("9. exit")

    try:
        q = int(input("Please Select a number from 1 to 9: "))
  

        if not q > 9 or q < 1:
            if q == 1 :
                def View_inventory(products):
                    for item, features in products.items():
                        print(f"{item}: price-{features['price']}| stock-{features['stock']}")

                View_inventory(products)

            if q == 2 :
                def add_stock(item, quantity):
                       
                    products[item]["stock"] += quantity
                    print("stock added successfully")
                    return products[item]["stock"]
                   
            
                try:

                    user1 = input("Enter The Product Name: ").capitalize().strip()
                    if user1 not in products:

                        raise KeyError
                    
                    user2 = int(input("Please Enter an Quantity: "))
                
                    if user2 <= 0 :
                        raise ValueError("Quantity must be greater than zero")
                    
                    print(add_stock(user1, user2))
            
                except ValueError as error:
                    print(error)
                except KeyError:
                    print("Product not found")
                

            

            
            

            if q == 3 :
                def purchase(item, quantity):
                    if item in products:
                        if quantity > 0:
                            if quantity <= products[item]["stock"]:
                        
                                total_price = quantity * products[item]["price"]
                                remaining_stock = products[item]["stock"] - quantity
                                products[item]["stock"] = remaining_stock
                                print("Purchase successful")
                                print(f"Total price of {item} = {total_price} and Remaining stock = {remaining_stock}")
                                return products[item]['stock']
                        
                            else:
                                print(f"Insufficient Stock and remaining stock: {products[item]['stock']}")
                        else:
                            print("Quantity must be greater than zero")
                    else:
                        print("Product not found")
        
                try:

                    user1 = input("Enter the product name: ").capitalize().strip()
                    user2 = int(input("Enter the quantity: "))

                    purchase(user1,user2)
                except ValueError as error:
                    print(error)
                

                        


            

            if q == 4:
                def search_product(item):
                    if item in products:
                        print(f"{item} is available\nPrice:{products[item]['price']}\nStock:{products[item]['stock']}")
            
                    else:
                        print("Product not found")


                user1 = input("Search for a product: ").capitalize().strip()
                search_product(user1)   
                
                
            if q == 5:
                def low_stock_alert(products):
                    low_stock_product = {}
                    for item, features in products.items():
                        if features["stock"] < 5 :
                            low_stock_product[item] = features["stock"]
                    print("==== LOW STOCK ALERT ====")
                    if low_stock_product:
                        for item, stock in low_stock_product.items():
                            print(f"{item} only {stock}units is remaining")

                    else:
                       print("All products have sufficient stock")
                low_stock_alert(products)

                


            if q == 6:
                def deleting(item):
                    if item in products:
                        products.pop(item)
                        print("Product has been deleted successfully")
                        return products
                    else:
                        print("Product not found")
                
                user = input("Enter the product name: ").capitalize().strip()
                deleting(user)

            if q == 7:
                def total_inventory_value(products):
                    total = 0
                    for item, features in products.items():
                        total_price = features["price"] * features["stock"]
                        total += total_price

                    return total
                print("Total Inventory Value:", total_inventory_value(products))

            if q == 8:
                def adding_product(item, price, stock):
                    if item:

                        if item not in products:

                            if price > 0 and stock > 0 :
                                price_stock = {}
                                price_stock["price"] = price
                                price_stock["stock"] = stock
                                products[item] = price_stock
                                print("Product has been added successfully")
                                return products
                            else:
                                print("Price and stock should be greater than zero")
                        else:
                            print(f"{item} already exists so select 2 for adding stock")
                    else: print("Product name is not provided")

                try:
                    user1 = input("Enter the product name to add: ").strip().capitalize()
                    user2 = int(input("Enter the price of the product: "))
                    user3 = int(input("Enter an initial quantity: "))
                            
                    adding_product(user1, user2, user3)

                except ValueError:
                    print("Please Enter number only for price and stock")



                
            if q == 9 :
                print("Exiting from the program has succeeded")
                break    

        else:
            print("product not found")
        
    except ValueError:
        print("Wrong input")
        print("Please Select Number only from 1 t0 9")