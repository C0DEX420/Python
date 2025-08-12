def f_to_c(f):
    return 5 *(f-32)/9  # formula c/5 = (f-32)/9
f = int(input("Enter The Temperature in F :- "))
print(f"{round(f_to_c(f), 5)} °c")   #here we use round to round of the number upto 2 decimal numbers