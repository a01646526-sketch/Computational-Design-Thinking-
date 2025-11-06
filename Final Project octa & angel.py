#ATM octa y angel FINAL PROYECT

print("Welcome to OCTAEL private bank")
print(" Please enter your card")

REALnip = 1234
intentos_permitidos = 0
while intentos_permitidos < 5:
   nip=int(input("Enter your card nip"))
   if nip == REALnip:
      print("Welcome to your bank acount, what do you want to do? ")
      print("Select an option")
      break
   
   else:
      intentos_permitidos +=1
      print("Incorrect nip.")
      if intentos_permitidos == 5:
         print("You exceeded the maximum number of attempts. Try again later")
         break
      
      else:
         logout=int(input("try again(t) or exit(e), select (t/e) for each option"))
         if logout=="e":
            print("You exit the bank, see you soon!")
         if logout=="t":
            nip=int(input("Enter your card nip"))
        


      
#Exercise 4
#ATM system
balance=1000
for i in range(5):
   withdraw= float(input("Enter withdrawal amount: \n"))
   if withdraw <= balance:
      balance -= withdraw
      print("Balance: ", balance)
   else:
      print("Not enough funds")
      print("Balance is ", balance)

