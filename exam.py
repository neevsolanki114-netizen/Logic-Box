print("Welcome to the pattern generator and number analyzer!")

print()

print("Select an option:")

print()

while True:

 print("1. Right-angled triangle")
 print("2. Pyramid")
 print("3. Left-angled triangle")
 print("4. Analyze a range of number ")
 print("5. Exit program")

 print()
 print()

 a=int(input("Enter your choice number from 1 to 5 :"))

 if(a==1):
  for i in range(1,6):
     for j in range (i,0,-1):
         print("*",end=" ")
     print()


 elif(a==2):
  n=int(input("Enter number of rows:"))
  for i in range(1,n):
     for s in range (i,n-1):
         print(" ",end=" ")
     for j in range(2 * i-1):
         print("*",end=" ")
     print()

 elif(a==3):
  for i in range(1,6):
     for s in range (i,5):
         print(" ",end=" ")
     for j in range(i,0,-1):
         print("*",end=" ")
     print()

 elif(a==4):

    num1=int(input("Enter strating Number :"))
    num2=int(input("Enter ENding Number :"))
    sum=0

    for i in range(num1,num2+1):
        if i%2==0:
            print(i,"is even number ")
        else:
           print(i,"is odd number")
        sum=sum+i

    print(f"Total from {num1} to {num2} is :",sum)
        

 elif(a==5):
     break

 else:
    print("invalid choice")



  