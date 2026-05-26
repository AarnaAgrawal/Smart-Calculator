import math

#Input from the user for what they want to calculate.
calculation = input('What do you want to calculate? Type a p for pythagorean theorem, s for slope between two points, n for scientific notation, a for average, + for addition, - for subtration, * for multiplication, / for division, ^ for exponents, q for square roots, c for combinations, f for factorial and e for permutations: ') 

#Defining pythagorean theorem function
def pyth():
    pythagVar= input('Which will you calculate: leg 1(a), leg 2(b) or hypotenuse(c)? Type the respective letter. ')
  
    if pythagVar.__eq__('a'):
      otherValues = input('Please input the other values that are needed to solve the last variable with a space in between as shown in the form: (b c) where b represents the second leg and c is the hypotenuse. ');
      values = otherValues.split()
      b = int(values.__getitem__(0))
      c = int(values.__getitem__(1))
      c = math.pow(c, 2)
      b = math.pow(b,2)
      a = c-b
      print(math.pow(a,0.5))

    if pythagVar.__eq__('b'):
      otherValues = input('Please input the other values that are needed to solve the last variable with a space in between as shown in the form: (a c) where a represents the first leg and c is the hypotenuse. ')
      values = otherValues.split()
      a = math.pow(int(values.__getitem__(0)),2)
      c = math.pow(int(values.__getitem__(1)),2)
      b = c-a
      print(math.pow(b,0.5))
      
    if pythagVar.__eq__('c'):
      otherValues = input('Please input the other values that are needed to solve the last variable with a space in between as shown in the form: (a b) where a represents the first leg and b is the second leg. ')
      values = otherValues.split()
      a = math.pow(int(values.__getitem__(0)),2)
      b = math.pow(int(values.__getitem__(1)),2)
      c = a+b
      print(math.pow(c,0.5))

#Defining scientific notation function
def scinot():
    sciNOT = input('Our program converts standard notation (like 1000 or 0.0001) into scientific notation (a x 10^n). ALSO DO NOT PUT COMMAS. So please give a number to convert into scientific notation. ')
    firstValue = ""
    addNoMore = False;
    if float(sciNOT)>1:
      c=0
      for i in sciNOT:
        if i == ".":
          addNoMore = True;
        else: 
          if addNoMore == False:
            c+=1
          firstValue = firstValue + i
      new_Int_A = float(firstValue)/(math.pow(10, len(firstValue)-1))
      print(str(new_Int_A) + "*" + "10^" + str(c-1))
    else:
      neg_SCINOT = ""
      secondValue = ""
      for i in sciNOT:
        neg_SCINOT= i + neg_SCINOT
      for i in neg_SCINOT:
        if i == ".":
          break
        firstValue = firstValue + i
      for i in firstValue:
        secondValue = i + secondValue
      new_Int_A = int(secondValue)/(math.pow(10,len(str(int(secondValue)))-1))
      c =float(sciNOT)/float(new_Int_A)
      logOFc = math.log10(c)
      print(str(new_Int_A) + "*" + "10^" + str(logOFc))
        
#Defining Average Function
def average():
    dataSet = input("Please input a set of values each followed by a space such as with: 1 3 5 7 ")
    dataList = dataSet.split()
    sum = 0
    for i in dataList:
      sum = sum + int(i)
    print(sum/len(dataList))

#Defining slope funtion
def slope():
  xAndYs = input("Please input the x and y values of the two points with a space in between such as if your points were (10, 7) and (6, 5): 10 7 6 5 ")
  ListofPoints = xAndYs.split( )
  slope = (int(ListofPoints[1]) - int(ListofPoints[3]))/(int(ListofPoints[0]) - int(ListofPoints[2]))
  print("Your slope is: " + str(slope))

#Defining addition function
def add():
  addnumbersString = input("Please input a set of numbers to add, each followed by a space such as with: 1 3 5 7 ")
  addnumbers = addnumbersString.split()
  sum = 0
  for i in addnumbers:
    sum += int(i)
  print("Your sum is " + str(sum))

#Defining subtraction function
def subtract():
  subnumbersString = input("Please input the two numbers you wish to subtract in the format: 3 1 ")
  subnumbers = subnumbersString.split()
  difference = int(subnumbers[0]) - int(subnumbers[1])
  print('Your difference is ' + str(difference))

#Defining multiplication function
def multiply():
  mulnumbersString = input("Please input the set of numbers you wish to multiply, each followed by a space such as with: 1 3 5 7 ")
  mulnumbers = mulnumbersString.split()
  product = 1
  for i in mulnumbers:
    product *= int(i)
  print('Your product is ' + str(product))

#Defining division function
def divide():
  divnumbersString = input("Please input the two numbers you wish to divide in the format: 3 1 ")
  divnumbers = divnumbersString.split()
  quotient = int(divnumbers[0])/int(divnumbers[1])
  print('Your quotient is ' + str(quotient))

#Defining exponent function
def exponent():
  expnumbersString = input( "Please input the two numbers you wish to exponentiate in the format: 3 1 if you would like to do 3^1 ")
  expnumbers = expnumbersString.split()
  exponent = math.pow(int(expnumbers[0]), int(expnumbers[1]))
  print('Your exponent is ' + str(exponent))

#Defining square root function
def squareRoot():
  sqrtnumber = int(input("Please input the number you wish to square root in the format: 3 "))
  sqrt = sqrtnumber**0.5
  print('Your square root is ' + str(sqrt))

#Defining factorial function
def factorial():
  N_factorial = input("Input a whole number (no decimals, fractions or negative numbers) to get the factorial value (n*(n-1)*(n-2)...). ")
  finalFactorial = 1
  for i in range(int(N_factorial)):
    finalFactorial = finalFactorial * (i+1)
  print(finalFactorial)

#Defining combinations function
def combinations():
  total_N_items = input("Name a number, N, that you will choose k items from. ")
  choose_k = input("Name the number k you will choose from N ")
  N_factorial = 1
  k_factorial = 1
  d_factorial = 1
  for i in range(int(total_N_items)):
    N_factorial = N_factorial * (i+1)
  for i in range(int(choose_k)):
    k_factorial = k_factorial * (i+1)
  differenceFactorial = int(total_N_items) - int(choose_k)
  for i in range(differenceFactorial):
    d_factorial = d_factorial * (i+1)
  print(N_factorial/((d_factorial) * k_factorial))

#Defining permutations function
def permutations():
  total_N_items = input("Name a number, N, that you will choose k items from. ")
  choose_k = input("Name the number k you will choose from N ")
  N_factorial = 1
  differenceFactorial = 1; 
  difference = int(total_N_items) - int(choose_k);
  for i in range(int(total_N_items)):
    N_factorial = N_factorial * (i+1)
  for i in range(difference):
    differenceFactorial = differenceFactorial * (i+1)
  print(N_factorial/(differenceFactorial))

#Calling the Functions
if calculation == "p":
  pyth()

if calculation == "n":
  scinot()

if calculation == "a":
  average()

if calculation == "s":
  slope()

if calculation == "+":
  add()

if calculation == "-":
  subtract()

if calculation == "*":
  multiply()

if calculation == "/":
  divide()

if calculation == "^":
  exponent()

if calculation == "q":
  squareRoot()

if calculation == "c":
  combinations()

if calculation == "f":
  factorial()

if calculation == "e":
  permutations()
