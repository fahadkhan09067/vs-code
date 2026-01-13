from cryptography.fernet import Fernet

def write_key():
    key=Fernet.generate_key()
    with open("key.key","wb")as key_file:
        key_file.write(key)

def load_key():
    file=open("key.key","rb")
    key=file.read()
    file.close()
    return key

key=load_key
fer=Fernet(key)

def add():
    name = input("What is your account name? : ")
    pow =input("What is your password? :")
    encrypted=fer.encrypt(pow.encode()).decode()
    with open("password.txt","a") as f:
        f.write(name+"|"+ encrypted +"\n")

def view():
    with open("password.txt", "r") as f:
        for line in f.readlines():
            data= line.rstrip()
            user, pws = data.split("|")
            print("User:",user," , Password:",fer.decrypt(pws.encode()).decode())

while True:
    how = input("What you want to do do you want to add or view or q to quit ? : ")

    if how=="q":
        print("Goodbye!")
        break
    if how=="view":
        view()
    elif how=="add":
        add()
    else:
        print("Invalid option")
        continue
