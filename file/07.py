try: 
    f =  open('demo2.txt', 'x') 
except FileExistsError:
    print("File already exists error")
else:
    print("File created successfully")
        