#davaleba_1
sentence = "Python is an interesting programming language"
print(len(sentence))
print(sentence[:10])
print(sentence[-10:])
sentence = sentence.replace("interesting", "powerful")
print(sentence.upper())
print(sentence.lower())

#davaleba_2
name = input("Enter your name: ")
surname = input("Enter your surname: ")
age = int(input("Enter your age: "))
city = input("Enter your city: ")
favorite_language = input("Enter your favorite programming language: ")
hobby = input("Enter your hobby: ")

print(f"""
========== MY PROFILE ==========

Name: {name} {surname}
Age: {age}
City: {city}
Favorite programming language: {favorite_language}
Hobby: {hobby}

================================
""")