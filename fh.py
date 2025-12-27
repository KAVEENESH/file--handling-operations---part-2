with open("handling.txt", "w")as file:
     file.write("Hello, Welcome to my Python code.") 
file.close() 
with open("handling.txt", "r")as file:
     a=file.readlines() 
     print("These are the words.") 
     for line in a: b=line.split()
     print(b) 
     file.close()
c=open('w.txt','x')
c.close() 
import os 
print('check') 
if os.path.exists('g.txt'):
         os.remove('g.txt') 
else :
         print('it doesnt exist') 
g=open('g.txt','w')
g.write('hi') 
g.close() 
os.remove('nig.txt') 
os.rmdir('folder')