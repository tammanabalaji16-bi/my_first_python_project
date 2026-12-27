
#DIGITAL STOCK REGISTER

product_ids=[101, 102, 103, 104, 105, 106, 107, 108]

products=["Soap","Toothpaste","Rice Bag","Oil","Sugar","Salt","Tea Powder","Shampoo"]

quantities=[50,30,20,25,40,35,50,30]

prices=[35,60,1750,180,60,38,135,149]

customers=[]
orders=[]

while True:

    print("===== DIGITAL STOCK REGISTER =====\n1.Agent Login\n2.Customer Login\n3.Exit")

    choice=input("Enter your choice:")

    #AGENT LOGIN
    if choice=="1":

        while True:

            print("===== AGENT PANEL =====")
            print("1.Add Product")
            print("2.Display Products")
            print("3.Update Product")
            print("4.Delete Product")
            print("5.Search Product")
            print("6.Stock In")
            print("7.Stock Out")
            print("8.View Customer Orders")
            print("9.Back to Main Menu")

            ch=input("Enter your choice:")

            #ADD PRODUCT
            if ch=="1":

                product_id=max(product_ids)+1 if product_ids else 101

                name=input("Enter product name:")
                qty=int(input("Enter quantity:"))
                price=float(input("Enter price:"))

                product_ids.append(product_id)
                products.append(name)
                quantities.append(qty)
                prices.append(price)

                print("Product Added Successfully")
                print("Product ID:",product_id)

            #DISPLAY PRODUCTS
            elif ch=="2":

                if len(products)==0:
                    print("No Products Available")

                else:
                    print("----- AVAILABLE PRODUCTS -----")

                    for i in range(len(products)):

                        print("Product ID:",product_ids[i])
                        print("Product:",products[i])
                        print("Quantity:",quantities[i])
                        print("Price: Rs.",prices[i])

            #UPDATE PRODUCT
            elif ch=="3":

                pid=int(input("Enter Product ID: "))
                found=False

                for i in range(len(products)):

                    if product_ids[i]==pid:

                        products[i]=input("New product name:")
                        quantities[i]=int(input("New quantity:"))
                        prices[i]=float(input("New price:"))

                        print("Product Updated")
                        found=True
                        break

                if found==False:
                    print("Product ID Not Found")

            #DELETE PRODUCT
            elif ch=="4":

                pid=int(input("Enter Product ID:"))
                found=False

                for i in range(len(products)):

                    if product_ids[i]==pid:

                        product_ids.pop(i)
                        products.pop(i)
                        quantities.pop(i)
                        prices.pop(i)

                        print("Product Deleted")
                        found=True
                        break

                if found==False:
                    print("Product ID Not Found")

            #SEARCH PRODUCT
            elif ch=="5":

                pid=int(input("Enter Product ID:"))
                found=False

                for i in range(len(products)):

                    if product_ids[i]==pid:

                        print("Product ID:",product_ids[i])
                        print("Name:",products[i])
                        print("Quantity:",quantities[i])
                        print("Price: Rs.",prices[i])

                        found=True
                        break

                if found==False:
                    print("Product ID Not Found")

            #STOCK IN
            elif ch=="6":

                pid=int(input("Enter Product ID:"))
                found=False

                for i in range(len(products)):

                    if product_ids[i]==pid:

                        qty=int(input("Enter quantity to add:"))

                        if qty>0:
                            quantities[i]+=qty
                            print("Stock Added")
                            print("Available Stock:",quantities[i])
                        else:
                            print("Invalid Quantity")

                        found=True
                        break

                if found==False:
                    print("Product ID Not Found")

            #STOCK OUT
            elif ch=="7":

                pid=int(input("Enter Product ID:"))
                found=False

                for i in range(len(products)):

                    if product_ids[i]==pid:

                        qty=int(input("Enter quantity to remove:"))

                        if 0<qty<=quantities[i]:
                            quantities[i]-=qty
                            print("Stock Removed")
                            print("Remaining Stock:",quantities[i])
                        else:
                            print("Insufficient Stock")

                        found=True
                        break

                if found==False:
                    print("Product ID Not Found")

            #VIEW CUSTOMER ORDERS
            elif ch=="8":

                if len(orders)==0:
                    print("No Customer Orders")

                else:
                    for i in range(len(orders)):

                        print("Customer:",orders[i][0])
                        print("Product ID:",orders[i][1])
                        print("Product:",orders[i][2])
                        print("Quantity:",orders[i][3])
                        print("Total: Rs.",orders[i][4])
                        print("Status:",orders[i][5])

            elif ch=="9":
                break

            else:
                print("Invalid Choice")

    #CUSTOMER LOGIN
    elif choice=="2":

        customer=input("Enter customer name:")

        while True:

            print("===== CUSTOMER PANEL =====")
            print("1.View Products")
            print("2.Search Product")
            print("3.Place Order")
            print("4.View My Orders")
            print("5.Back to Main Menu")

            ch=input("Enter your choice:")

            #VIEW PRODUCTS
            if ch=="1":

                if len(products)==0:
                    print("No Products Available")

                else:
                    print("----- AVAILABLE PRODUCTS -----")

                    for i in range(len(products)):

                        print("Product ID:",product_ids[i])
                        print("Product:",products[i])
                        print("Price: Rs.",prices[i])
                        print("Available Stock:",quantities[i])

            #SEARCH PRODUCT
            elif ch=="2":

                pid=int(input("Enter Product ID:"))
                found=False

                for i in range(len(products)):

                    if product_ids[i]==pid:

                        print("Product ID:",product_ids[i])
                        print("Product:",products[i])
                        print("Price: Rs.",prices[i])
                        print("Available Stock:",quantities[i])

                        found=True
                        break

                if found==False:
                    print("Product ID Not Found")

            #PLACE ORDER
            elif ch=="3":

                pid=int(input("Enter Product ID:"))
                found=False

                for i in range(len(products)):

                    if product_ids[i]==pid:

                        qty=int(input("Enter order quantity:"))

                        if 0<qty<=quantities[i]:

                            total=qty*prices[i]

                            orders.append([
                                customer,
                                product_ids[i],
                                products[i],
                                qty,
                                total,
                                "Pending"
                            ])

                            quantities[i]-=qty

                            print("Order Placed Successfully")
                            print("Customer:",customer)
                            print("Product ID:",product_ids[i])
                            print("Product:",products[i])
                            print("Quantity:",qty)
                            print("Total Amount: Rs.",total)

                        else:
                            print("Insufficient Stock or Invalid Quantity")

                        found=True
                        break

                if found==False:
                    print("Product ID Not Found")

            #VIEW MY ORDERS
            elif ch=="4":

                found=False

                for i in range(len(orders)):

                    if orders[i][0]==customer:

                        print("Product ID:",orders[i][1])
                        print("Product:",orders[i][2])
                        print("Quantity:",orders[i][3])
                        print("Total: Rs.",orders[i][4])
                        print("Status:",orders[i][5])

                        found=True

                if found==False:
                    print("No Orders Found")

            elif ch=="5":
                break

            else:
                print("Invalid Choice")

    #EXIT
    elif choice=="3":

        print("Thank You for Using Digital Stock Register")
        break

    else:
        print("Invalid Choice")
