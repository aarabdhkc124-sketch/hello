bank = ("Nabil Bank")

print(f"Welcome to the bank of {bank}")
print("Please choose an option below from 1-3")
print("1. Check Balance")
print("2. Deposit Money")
print("3. Withdraw Money")

balance = 1000

option = int(input("Please choose (1-3): "))

if option == 1:
    print(f"Your balance is {balance}")


elif option == 2:
     
     deposit = float(input("Please enter the amount of money you want to deposit:"))
     if deposit >= 0:
      balance += deposit 
      print(f"{deposit} was deposited successfully.")
      print(f"Your new balance is : {balance}")
     else:
      print("You have entred invalid amount !!")

elif option == 3:
   withdraw = float(input("Please enter the amount you want to withdraw:") )
   if 0 < withdraw <= balance:
     balance -= withdraw
     print(f"{withdraw} has been taken out. ")   
     print(f"Your remaining balance is: {balance}")
   else:
      print("Your request is invalid ")

else:
   print("Please choose between 1,2,3 ")

   







