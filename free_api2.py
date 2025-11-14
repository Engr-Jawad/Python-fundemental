import requests
def get_random_product():
    url="https://api.freeapi.app/api/v1/public/randomproducts/product/random"
    response=requests.get(url)
    product_data = response.json()
    if product_data["success"] and "data" in product_data:
        product=product_data["data"]
        product_id=product_data["data"]["id"]
        product_title= product_data["data"]["title"]
        price=product_data["data"]["price"]
        return  product_id,product_title,price
    else:
       raise Exception("Failed to fetch random product")

def main():
    try:
        product_id, product_title,price=get_random_product()
        print(f"proudct id : {product_id} \ntitle : {product_title} \nprice : {price}")
    except Exception as exc:
         print(f"Error: {str(exc)}")


if __name__=="__main__":
    main()
