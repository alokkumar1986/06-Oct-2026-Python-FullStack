
try :
   f = open('demo.txt', 'r') #default read mode
except FileNotFoundError:
    print("File not found error")
else:
    print(f.read())



#============================================


try:
   with open('demo.txt', 'r') as f:
      print(f.read())
except FileNotFoundError:
    print("File not found error")

