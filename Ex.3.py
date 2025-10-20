# -*- coding: utf-8 -*-
"""
Ex.3
o
Biography
"""
a=(input("Enter your first name: "))#this first variable is for getting the answer by using user input
print("your first is name is: ",a)#This is for printing whatever you entered in the first line,i put a "," there to print them seperately
print('')#for spacing

b=(input("Enter your second and last name: "))#this second variable is for getting the second answer by using user input also
print("your second name is: ",b)#the same goes here as for the first one
print('')#for spacing

c=print("your full name is",a+"",b)#this is for printing both the first and second vairable which is the full name of the user
print('')#for spacing

d=(input("Enter your home town: "))#this third variable is for getting the hometown by using user input
print("your from",d)#used for printing and differentiating the two codes inside the parenthesis
print("")#for spacing

e=(input("Enter your age: "))#this fourth variable is for getting the age of the user by using user input also
print(f"your age is: {e}")#i put this here to get the answer of whatever the user may put and it can include both letters and numbers
print('')#for spacing
print(f"the type of your input is:{type(e)}")#this is for identifying which type of input you typed in the question