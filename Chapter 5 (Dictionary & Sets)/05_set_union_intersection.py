s1 = {1,2,35}
s2 = {3,4,5,56,2,35,1}
print(s1.union(s2)) # this will give the union of two sets
print(s1.intersection(s2)) # this will give the intersection of two sets/commom elements in both sets
print(s1.difference(s2)) # this will give the difference of two sets/ elements that are in s1 but not in s2
print(s2.difference(s1)) # this will give the difference of two sets/ elements that are in s2 but not in s1
print(s1.symmetric_difference(s2)) # this will give the symmetric difference of two sets/              
print(s1.issubset(s2)) # this will check if s1 is subset of s2
print(s2.issubset(s1)) # this will check if s2 is subset                                                 