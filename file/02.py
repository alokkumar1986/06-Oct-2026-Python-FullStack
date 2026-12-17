try:
    f = open('demo.txt', 'r') 
except FileNotFoundError:
    print("File not found error")   
else: 
    print(f.readline())
    print(f.readline())
    print(f.readline())
    print(f.readline())
    print(f.readline())
    print(f.readline())
