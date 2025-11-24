import os
from cryptography.fernet import Fernet
files = []
for file in os.listdir():
    if file == "encrypt.py" or file == "thekey.key" or file =="decrypt.py":
        continue
    if os.path.isfile(file):
        files.append(file)
print(files)
with open("thekey.key", "rb") as thekey:
    secretkey=thekey.read()
secret="Hacked"
user=input("Enter the Secretkey to decrypt your files \n")
if user==secret:
    for file in files:
        with open(file, "rb") as thefile:
            contents = thefile.read()
        contents_decrypted = Fernet(secretkey).decrypt(contents)
        with open(file, "wb") as thefile:
            thefile.write(contents_decrypted)
            print("Your Files Are Decrypted....")
else:
    print("You Entered Wrong key")