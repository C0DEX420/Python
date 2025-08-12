f = open("file.txt")
print(f.read())
f.close()

# the same thing you can written with (with) stament like this
with open("file.txt") as f:
print(f.read())
#  you dont have to close the file with with statement  using