shop_info = ("YOUNUS MEGA STORE","HEAD BAKAINI","03202609659")
print(shop_info[0])
print(shop_info[1]) #dukan ka naam print kri ga
item_rates = {
"daal": {"rate":120,"qty":10},
"cheeni":{"rate":140,"qty":12},
"sabun":{"rate":150,"qty":100}
}
naya_item = input("naya item darj krein:").strip().lower()
naya_rates = float(input(naya_item +" "+ "ki qeemat darj krein (Rs):"))
naya_qty = float(input(naya_item +" "+"ki qty dark krein: "))
if (naya_item in item_rates):
    purany_qty = item_rates[naya_item]["qty"]
    item_rates[naya_item] = {"rate":naya_rates,"qty":purany_qty+naya_qty}
else:
    item_rates.update({naya_item:{"rate":naya_rates,"qty":naya_qty}})
print("dasteyab cheezein:",list(item_rates.keys())) #stock darj kri ga
cust_name = input("gahak ka naam darj krein:").strip().capitalize()
whatsap_num = input("whatsap number likhein:").strip().replace("-","").replace(" ","")
if(whatsap_num.startswith("03")):
    whatsap_num = "92"+whatsap_num[1:] #name aur number leta hi
cart = []
uniqe_item = set()
item1 = input("item inter:").strip().lower()
qty1 = float(input("miqdar inter:"))
info1 = item_rates.get(item1)
if(info1!=None):
    bill1 = info1["rate"]*qty1
    uniqe_item.add(item1)
    cart.append(item1)
    item_rates[item1]["qty"] = info1["qty"]-qty1
else:
    bill1 = 0
    print("ye dukan mein majud nhi!")
item2 = input("item inter:").strip().lower()
qty2 = float(input("miqdar inter:"))
info2 = item_rates.get(item2)
if(info2!=None):
    bill2 = info2["rate"]*qty2
    uniqe_item.add(item2)
    cart.append(item2)
    item_rates[item2]["qty"] = info2["qty"]-qty2
else:
    bill2 = 0
    print("dukan mein majud nhi!") #stock output bill ki tayari
cart.sort()
print("khareedi gai cheesein:",cart)
print("kul alag cheezein:",len(uniqe_item))
total_bill = bill1+bill2
if(total_bill>=500):
    discount = 50
elif(total_bill>=300):
    discount = 20
else:
    discount = 0
final_bill = total_bill - discount
print("final_bill:",final_bill)
cash = float(input("wasool shudah naqd raqm (Rs):"))
udhar = final_bill-cash #ye chek
if(udhar == 0):
    print("mukamal naqd bill ada hu gaya")
else:
   print("baqi udhar khati mein jama hu gaya:",udhar,"Rs")
print(shop_info[0], "\nWhatsApp Link: https://wa.me" + whatsap_num)

