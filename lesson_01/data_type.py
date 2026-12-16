age = 17 #int
price = 18.33 #float
name = "Aida" #string
is_name = True #boolean

fruits = ["apple","orange"] #list список
colors = ("red","blue") #tuple(кортеж)
student = {"name":"Aida","age":17} #dict(словарь)
score = {2,5,3,7,3,4,7} #set(множество) уникальные значения
print(score)

print(type(score))
print(type(student))

#=============String============

str1 = "Aida"
str2 = "Maxim"
print(str1+str2)
str3 = "My name is Aida. \"Hello\""
print(str3)
str4 = "My name is Aida. \nHello"
print(str4)

str5 = str1 + " " + str2   #ctrl+alt+l = выравние строк
print(str5)

long_str = "Mama "*10
print(long_str)

city = "London"
temperature = 29.9
print(city,temperature)
print(f"Today in {city} temperature is {temperature} degree celsius")

text1 = "My name is {} and i live in {}.".format(name,city)
print(text1)

word = "Privet"
print(word[0])
print(word[4])
print(word[2:5])
print(word[2:])
print(word[:4])
print(word[1:len(word)])
print(word[-1])
print(word[::-1])

#========================
text2 = " I like swimming. "
text3 = "i like swimming."
print(text2.lower())
print(text2.upper())
print(text3.capitalize())
print(text3.title())
print(text2.strip())
print(text2.lstrip())
print(text2.rstrip())

print(text2.strip().replace("swimming.","running"))
parts = text3.split(" ")
print(parts)
print(" ,".join(parts))

print("423521".isdigit())
print("ferrari".isalpha())

#================================
#16.12.2026 --> "Year: 2026, month: 12, day: 16"

year = 2026
month = 12
day = 16
print(f"Year:{year}, month:{month}, day:{day}")

text1 = "Year:{},month:{},day:{}.".format(year,month,day)
print(text1)

text5 = "16.12.2026"
text6 = text5.split(".")
print(f"Year: {text6[2]}, month: {text6[1]}, day: {text6[0]}")

date = '16.12.2026'
day, month, year = date.split('.')
print(f"Year: {year}, month: {month}, day: {date}")