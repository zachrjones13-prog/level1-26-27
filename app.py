print("Hello world")

# Hashtags in Python can be used for line comments 
# this will not be run or interpreted by python 

#Our first variable!
first_name = "Bill" #Note: This is a string. It is surrounded with quotes ""
print(first_name)
sport = "Cross Country" 

#fstrings - allow you to embed variables into strings 
print(f"{first_name} likes {sport}") 


#int (or integer) dem:
age = 100 
# "Bill likes cross country and he is 100 years old" 
print(f"{first_name} likes {sport} amd is {age} years old.")

#floats (decimal numbers)
gpa = 1.89 
print(f"Unfortanutnaley, {first_name}'s gpa is {gpa}")
# booleans (true/false)
# more often used for conditinal logic
allowed_to_play = True
print(f"{first_name} is allowed to play: {allowed_to_play}")

#demo of an if statement!
if allowed_to_play: 
    print(f"{first_name} is allowed to play! Huzzah!")
else: 
    print(f"{first_name} cannot play. What a bum.")  
# ifstateent_is_true

triangle = True
if triangle: 
    print("  *")
    print(" * *")
    print("*****")
else:
    print("****")
    print("****")
    print("****")
    print("****")










      
