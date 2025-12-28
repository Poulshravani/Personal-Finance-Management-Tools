expensesList = []
print("Welcome To Expense Tracker")
while True:
    print("======Manu=====")
    print("1.Add Expense")
    print("2.Viwe All Expense")
    print("3.Viwe Total Amount")
    print("4.Exit")

    choice= int(input("Please Enter Your Choice:"))
    if(choice == 1):
        Date= input("Enter The Date:")
        Category= input("Enter category:(Like..Food,Travel,Makeup)")
        Decription= input("Enter Short Decription:")
        Amount= float(input("Enter The Amount:"))

        expense={
            "Date":Date,
            "Category":Category,
            "Decription":Decription,
            "Amount":Amount
            }
        expensesList.append(expense)
        print("\nDONE.Expense is added succesfully:")
        
    elif(choice == 2):
        if (len(expensesList)==0):
             print("No Expenses Added. Please Add expense:")
        else:
             print("====Your All Expense:====")
             count= 1
             for eachAmount in expensesList:
                 print(f"EachAmount {count} -> {eachAmount["Date"]},{eachAmount["Category"]},{eachAmount["Decription"]},{eachAmount["Amount"]}")
                 count= count+1

    elif(choice == 3):
        total = 0
        for eachAmount in expensesList:
            total = total + eachAmount["Amount"]

        print("\n Total Amount =", total)    


    elif(choice == 4):
        print("Thank You using This System:")
        break

    else:
         print("Invalid Choice: Please Try Again...")


