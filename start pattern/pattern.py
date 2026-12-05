#Simple Triangle
n = 4 
for i in range(1, n+1):
     for j in range(i):
          print("*", end=" ")
     print()

#Pyramid
n = 4 
for i in range(1, n+1):
     print(" "*(n-i) + "* "*i)
     
#Inverted Triangle
n = 4
for i in range(n, 0, -1):
     for j in range(i):
          print("*", end=" ")
     print()   

#Number Triangle
n = 4
for i in range(1, n+1):
     for j in range(1, i+1):
          print(j, end=" ")
     print()                 

#Floyd’s Triangle
n = 4
num = 1
for i in range(1, n+1):
     for j in range(i):
          print(num, end=" ")
          num += 1 
     print()          

#Diamond Pattern     
n = 4
for i in range(1, n+1):
     print(" "*(n-i) + "* "*i)
     
for i in range(n-1, 0, -1):
     print(" "*(n-i) + "* "*i)

#Right-Angled Triangle
n = 5

for i in range(1, n+1):
     print("*" * i)

# Pyramid Pattern (Center Triangle)   
n = 5

for i in range(1, n+1):
     for j in range(n-i):
          print(" ", end="")
     
     for k in range(2*i-1):
          print("*", end="")
          
     print()    

# normal pyramid pattern           
n = 5
for i in range(1, n+1):
    print(" "*(n-i) + "*"*(2*i-1))

# invert pyramid pattern
n = 5
for i in range(n, 0, -1):
     print(" "*(n-i) + "*"*(2*i-1))

# Half Pyramid (Left-aligned)
n = 5
for i in range(1, n+1):
     print("*"*i)

#Half Pyramid (Right-aligned)
n = 5
for i in range(1, n+1):
     print(" "*(n-i) + "*"*i)

# 5. Diamond Pattern     
row = 5 

for i in range(1, row+1):
     print(" " * (row - i) + "*" * (2*i-1))
for i in range(row-1, 0, -1):
     print(" " * (row - i) + "*" * (2*i-1))     

#Hollow Square     
row = 5
for i in range(row):
     if i == 0 or i == row -1:
          print("*" * row)
     else:
          print("*" + " " * (row-2) + "*")    

# 2. Hollow Pyramid      
row = 5

for i in range(1, row + 1):
     leading_space = " " * (row - i)
     if i == 1:
          print(leading_space + "*")
     elif i == row:
           print("*" * (2 * row -1 ))
     else:
          inner_space = " " * (2*i-3)
          print(leading_space + "*" + inner_space + "*")

# 3. Hourglass Pattern        
row = 5  

for i in range(row, 0, -1):
     print(" " * (row - i) + "*" * (2 * i - 1))

for i in range(0, row + 1):
     print(" " * (row - i) + "*" * (2 * i - 1))     

# Row-Wise Number Triangle
row = 5
for i in range(1, row+1):
     for j in range(1, i+1):
          print(j, end=" ")
     print()     

# Continuous Number Triangle (Floyd's Triangle)
row = 4
num = 1
for i in range(1, row+1):
     for j in range(1, i+1):
          print(num, end=" ")
          num += 1
     print()     

#Inverted Triangle Patterns
n = 5
for i in range(n, 0, -1):
     for j in range(1, i+1):
          print("*", end=" ")
     print()     

# .2: Reverse Number Triangle 
n = 5    
for i in range(n, 0, -1):
     for j in range(1, i+1):
          print(j, end=" ")
     print()

# Star Butterfly     
for i in range(1, n+1):
     print("* " * i, end="")
     print("  " * (2 * (n-i)), end="")
     print("* " * i)
for i in range(n-1, 0, -1):
     print("* " * i, end=" ")
     print("  " * (2 * (n-i)), end="")
     print("* " * i)     