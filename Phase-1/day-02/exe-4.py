lappy = {"brand":"lenovo", "price":55000 , "model":"ideaPadSlim3" , "ram_GB":16}

lappy["price"] = 50000
lappy["color"] = "silverGrey"

print(lappy.get("warranty", "Not listed"))
print(lappy.keys())