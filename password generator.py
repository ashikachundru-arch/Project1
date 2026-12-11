import random
import string
n=int(input("Enter lenght of password"))
u=input("include uppercase?type 'y' or 'n':")
l=input("include lowercase?type 'y' or 'n':")
c=input("include characters?type 'y' or 'n':")
num=input("include numbers?type 'y' or 'n':")
U=string.ascii_uppercase
L=string.ascii_lowercase
C=string.punctuation
N=string.digits
total=""
if u=='y':
    total=total+U
    
if l=='y':
    total=total+L
  
if c=='y':
    total=total+C
    
if num=='y':
    total=total+N
password=""
for i in range(n):
    password=password+random.choice(total)
print("genrated password",password)









    
