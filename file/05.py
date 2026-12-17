f = open('demo1.txt', 'a')
f.write("\nThis is the new line added to the file.\n")
f.close()

try:
    with open('demo1.txt', 'r') as f:
        content = f.read()
        print(content)
except FileNotFoundError:
    print("File not found error")