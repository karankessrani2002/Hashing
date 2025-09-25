import hashlib
import os


x=input("Enter the username:")
y=input("Enter your password:")


data1=y.encode('utf8')
salt=os.urandom(16)
salted_password=data1+salt#stored password with salt
final_y=hashlib.sha256(salted_password).hexdigest()
print(final_y)

stored_password={x:final_y}
print(stored_password)

print("salt:",salt)




def login_function():
    logins=0
    while(logins<3):
        input_username=input("Enter the username:")
        input_password=input("Enter the password:")
        salted_password_login=input_password.encode('utf8')+salt
        final_y_login=hashlib.sha256(salted_password_login).hexdigest()
        username_inlist=list(stored_password.keys())[0]
        if(username_inlist==input_username):
            if(stored_password[x]==final_y_login):
                print("Acces Granted")
                break
            else:
                print("access denied")
                logins=logins+1
                if(logins<3):
                    print("try again")
                else:
                    print("Too many attemots login failed")
        else:
            print("No such account found")
            logins=logins+1
            if(logins<3):
                print("try again")
            else:
                print("Too many attempts")

login_function()




