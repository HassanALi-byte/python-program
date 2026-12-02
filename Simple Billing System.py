price1=float(input("Enter the price of Item 1 in Rs:"))
quantity1=int(input("Enter the quantity of Item 1:"))
price2=float(input("Enter the price of Item 2 in Rs:"))
quantity2=int(input("Enter the quantity of Item 2:"))
total1=price1*quantity1
total2=price2*quantity2
grand_total=total1+total2
if grand_total>1000:
              discount=grand_total*0.10
else:
    discount=0
final_total=grand_total-discount
print("----GROCERY BILL----")
print("Item 1 total:Rs",total1)
print("Item 2 total:Rs",total2)
print("Grand Total:Rs",grand_total)
print("Dicount:Rs",discount)
print("Final Total:Rs",final_total)
if total1>total2:
      print("Item 1 is more expensive")
elif total1<total2:
    print("Item 2 is more expensive")
else:
    print("Both of the items have the same total cost")



      
