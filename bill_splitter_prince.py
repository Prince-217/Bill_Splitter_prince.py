print()
print("Welcome To Inventory list Analyzer :- ")
print()
items = []
eachqt = []
catset = []
count = 0
quanct = 0

while True:
    choice = input("Do You Want To Continue Add items (y/n) :- ")
    
    if choice == 'y':
        name = input("Enter The Name Of Your Item :- ")
        catg = input("Enter The category of it :- ")
        quan = int(input("Enter The  Quantity Of This Item :- "))
        item = {
            'name' : name,
            'category' : catg,
            'quantity' : quan
            }
        items.append(item)
        eachqt.append(quan)
        catset.append(catg)
        count += 1
        quanct += quan
    elif choice == 'n':
        break
    else:
        print("Please Enter The Valid Choice...!!")
print()
print()
print('=========== Inventory Summary ================')
print()
print(f"The Total Number Of items = {count}")
print()
print(f"The Total Quantity Of All items Is :- {quanct}")
avgct = quanct / count
print()
print(f"The Average Quantity Per Item Is :- {avgct}")
print()
mxqun = max(eachqt)
minquan = min(eachqt)
for itm in items:
    if (itm['quantity'] == mxqun):
        print(f"The Most Stocked item Is {itm['name']}  ({itm['quantity']} units) .")
        break
for itm in items:
    if (itm['quantity'] == minquan):
        print(f"The Least Stocked Item Is {itm['name']} ({itm['quantity']} units) .")
        break
print()
print('==============================================')
print()
print('----------------------------------------------')
print()
print()
print(f"The Unique Categories In Inventory : {catset}")
print()
print()
print('----------------------------------------------')
print()
print("Items Sorted By Quantity ( High To Low ) :")
print()
print()
# eachqt.sort()
# eachqt.reverse()

sortedList =  sorted(items, key=lambda x: x['quantity'], reverse=True)

print("Soretd List >> ",sortedList)


# while True:
#     rw = 0
#     sim = 1

#     for ittm in items:
#         # if ittm['quantity'] == eachqt[rw]:
#         #     print(f"{sim}. {ittm['name']} - {eachqt[rw]}")
#         #     rw+=1
#         #     sim+=1
#         ittm['quantity']
#     break
print()
print()
print('----------------------------------------------')
print()
print('Categories In Alphabetical Order :')
print()
catset.sort()
bis = 1
for a in range(0,len(catset)):
    print(f'{bis} . {catset[a]}')
    bis+=1
print()
print()
print('================ End Of Report ================')
