try: 
  with open('demo3.txt', 'r') as f :
    content = f.read()
    words = content.split()
    updated_words = ['was' if word=='is' else word for word in words]
    updated_words = ''.join(updated_words)
except :
  print('file not found')

f = open('demo3.txt', 'w')
f.write(updated_words)
f.close()
