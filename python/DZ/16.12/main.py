from module import string_utils
from module import random_utils
from module import constants

#string_utils
print(string_utils.upper("капуста"))
print(string_utils.count("cucumber"))
print(string_utils.palindrome("шалаш"))

#random_utils
print(random_utils.random_integer(2,60))
print(random_utils.random_lst(8,3,80))
lst = [45,7,2,9,3,6,12]
print(random_utils.p_list(lst))

#constants
print("Число Пи", constants.Pi)
print("Гравитационная постоянная", constants.g)
print("Скорость света", constants.c)
#Расчёты
r = 8
s = constants.Pi * r ** 2
print("Площадь круга:", s)