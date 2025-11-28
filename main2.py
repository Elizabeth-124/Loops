password=""
attempts=3
while password!="secret123":
    password=input("Enter the password:")
    if password!="secret123":
        print("incorrect pasword try again!!")
        attempts-=1
        if attempts<1:
            break
if attempts<1:
    print("Account blocked!!")
else:
    print("Successfull login!!")