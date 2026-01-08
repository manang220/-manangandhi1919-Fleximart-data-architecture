Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information
import pandas as pd
customers=pd.read_csv("coustmers_raw.csv")
products=pd.read_csv("products_raw.csv")
sales=pd.read_csv("sales_raw.csv")

customers=costumers.drop_duplicates()
products=products.drop_duplicates()
sales=sales.drop_duplicates()

customers=customers.dropna(subset=["email"]

products["price"]=
                           products["price"].fillna(produccts["price"].mean())
                           products["stock"]=products["stock"].fillna(0)

 sales=sales.dropna(subset=[customer_id","product_id"])

 def cleam_phone(phone):
     phone=str(phone)
     phone=phone.replace("","").replace("-","")
     if phone.startswith("0"):
         phone=phone[1:]
         if not phone.startswith("+91"):
             phone="+91" +phone
             return phone

            customers["phone"]=
            customers["phone"].apply(clean_phone)


products["category"]=
products['category"].str.strip().str.title()

         sales ["date"]=pd.to_datetime(sales["date"],
                                       errors="coerce")
         sales=sales.dropna(subset=["date"])


         customers.to_csv("customers_clean.csv",index=False)
         products.to_csv("products_clean.csv",index=False)
         sales.to_csv("sales_clean.csv",index=False)
         
