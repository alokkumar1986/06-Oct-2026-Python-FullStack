#write program to read the content file and find number words in it line by line.
try:
    with open('demo.txt', 'r') as f:
        for line in f:            
            content = line.strip()
            words = content.split()
            print(words)
            num_words = len(words)
            print(f"Number of words in the file: {num_words}")
except FileNotFoundError:
    print("File not found error")