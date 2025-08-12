post = (input("Enter The Post:"))

if("Harry".lower() in  post.lower() ):       # HERE WE USE 'in' as a keyword to check if "Harry" is present in the post
    # The `lower()` method is used to make the check case-insensitive.
    print("this post is talking about harry")
    
else:
    print("this post is not talking about harry")    
# This code checks if the word "Harry" or "harry" is present in the input post and prints a message accordingly.
# It uses the `in` operator to check for the presence of the word in the string
print("post")