un = "Devarsh"
pwd = "d@123"

while True:
    user = input("Enter Username: ")
    
    if un == user:
        password = input("Enter Password: ")
        
        if pwd == password:
            print('Login Successful')
            break
        
        else:
            print('Invalid Password')
            
    else:
        print("Invalid username")
