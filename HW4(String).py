A = "Why fit in, When you are Born to Stand Out!"

print(len(A))

print(A.count("o")+A.count("O"))

print(A.upper())
print(A.lower())

print(A.title())

print(A.find("fit in"))
#or
print(A.index("fit in"))





#length = len( )                    #including space
#count = .count("")
#upper = .upper()
#lower = .lower()
#index = .index("")                 # string or letter can be given
#capitalize = .capitalize()         #only 1st letter capital of sentence
#casefold = .casefold()             #make every capital letter small
#find = .find("")                   #giving you starting index number
#format =  **
#center = ****



#**
name = "tiyasa"
age = 23
a="My Name is {} and my age is {}"
print(a.format(name,age))

#****
print(name.center(10))
print(name.center(25,"$"))

#example
print(A.index("t",35,43))        #giving range for searching
                                 # (also can use range in find func)


#difference between find and index func
'''Feature 	      find()	                             index()
   Found	      Returns the first (lowest) index	     Returns the first (lowest) index
   Not Found	  Returns -1	                         Raises ValueError
   Data Types	  Strings only	                         Strings, Lists, and Tuples
   Usage	      Best for optional searches	         Best for required substrings'''








a = "hello"
b = "Hello123"
c = "123456"
d = "HELLO"
e = " "
f = "Hello 123@"
g = "1.234"





#isalnum  - Returns True if all characters in the string are alphanumeric
print(a.isalnum())
print(b.isalnum())
print(c.isalnum())
print(d.isalnum())
print(e.isalnum())
print(f.isalnum())
print(g.isalnum())
#isalpha  - Returns True if all characters in the string are in the alphabet
print(a.isalpha())
print(b.isalpha())
print(c.isalpha())
print(d.isalpha())
print(e.isalpha())
print(f.isalpha())
print(g.isalpha())
#isdecimal - Returns True if all characters in the string are decimals
print(a.isdecimal())
print(b.isdecimal())
print(c.isdecimal())
print(d.isdecimal())
print(e.isdecimal())
print(f.isdecimal())
print(g.isdecimal())
#isdigit  - Returns True if all characters in the string are digits
#isnumeric - Returns True if all characters in the string are numeric
#islower  - Returns True if all characters in the string are lower case
#isupper  - Returns True if all characters in the string are upper case
#isspace  - Returns True if all characters in the string are whitespaces
#istitle  - Returns True if the string follows the rules of a title




'''difference between isdigit and isnumeric and isdecimal in python
isdeimal - True for "123". False for "²" (superscript) or "½" (fraction)
isdigit - True for "123" and "²". False for "½"
isnumeric - True for "123", "²", "½", and "Ⅳ" '''








x = "Harry Potter"

#endswith() - Returns True if the string ends with  the specified value
print(x.endswith("r"))
print(x.endswith("t",6,9))
#startswith() - Returns True if the string starts with  the specified value
print(x.startswith("h"))
print(x.startswith("P",6,9))
#swapcase() - Swaps cases, lower case becomes upper case and vice versa
print(x.swapcase())
#strip() - Returns a trimmed version of the string
print(x.strip())                   #by default only space trimming
print(x.strip("Harry"))
print(x.strip("H,er,"))            #only you have to trim from any of the side
#split() - Splits the string at the specified separator, and returns a list
print(x.split(" "))
print(x.split("r"))
#ljust() - Returns a left justified version of the string
print(x.ljust(20),"is my fav movie")          #20 is including Harry Potter
print(x.ljust(20,"_"),"is my fav movie")
#rjust() - Returns a right justified version of the string
print(x.rjust(20),"is my fav movie")
print(x.rjust(20,"."),"is my fav movie")
#replace() - Returns a string where a specified value is replaced with a specified value
print(x.replace("Potter","Hermione"))          #work for every specified value in the sentence
#rindex() - Searches the string for a specified value and returns the last position of where it was found
print(x.rindex("Potter"))
#rfind() -  Searches the string for a specified value and returns the last position of where it was found
print(x.rfind("r",6,12))
print(x.rfind("r",10,15))







X="Harry Potter and the Goblet of fire"
Y="123456789"                            #not working if int
#slicing
print(X[0:5])
print(X[21:26])
print(X[:16])
print(X[-5:])
print(Y[::2])
print(Y[:6:2])
print(Y[::-1])
print(Y[5::-1])
