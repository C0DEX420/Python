f = open("poem.txt")
data = f.read()
if("Twinkle" in data):
    print("the word 'Twinkle' is present in data")
else:
    print("the data does not contain the word 'Twinkle' ")
f.close()
# This code reads a poem from a file and checks if the word "Twinkle" is present in it.