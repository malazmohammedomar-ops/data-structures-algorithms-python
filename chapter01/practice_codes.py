 # R-1.1
 test n , m multiple values  
def testm (n , m) :
    if n % m == 0 :
        return True 
    else :
        return False


print (f"The result is {testm(5,8)}") # The result is False 
print (f"The result is {testm(8 ,4)}") # The result is True 

#-----------------------------------------------------------

#R-1.2
def is_even (numbers) :                            
    for n in numbers:
      if n & 1 == 0 :
         print (f"The number {n} is : even ")
      else :
         print (f"The number {n} is : odd")

test = [1,35,66,13,18,9]

is_even(test)

#-----------------------------------------------------------

# R-1.3
def minmax (seq) :
    maxn = seq[0] 
    for num in seq :
        if num > maxn :
            maxn = num 
    print(f"The max number in the seq list is : {maxn}")


    minn = seq[0]
    for num in seq :
        if num < minn :
            minn = num 
    print(f"The min number in the seq list is : {minn}")


seq = [3,5,46,77,12,4,90]
minmax (seq)

#-----------------------------------------------------------

# R-1.4
sum the square root of num < n 
def sums (n) :
    totals = 0
    for i in  range(1 ,n) :
      totals += i**2

    return  print (totals)

sums (35)

#-----------------------------------------------------------

# R-1.5
use the comprehension syntax / list 
def comp_sums (n) :
    return sum (i**2 for i in range(0 , n))

print (comp_sums(22))


# R-1.6
return the odd positive int < n
def o_sums(n) :
    total = 0
    for i in range (1 , n) :
      if i % 2 != 0 :
        total += i ** 2

    return total 

print(o_sums (47))

#-----------------------------------------------------------

# R-1.7
def o_sums2 (n) :
    return sum(i ** 2 for i in range(1 , n , 2))

print (o_sums2(53))


#R-1.8
j = n + k           
j = positive index   k = -n 
n = length           j = k-1
k = nigative index   j = n-1

#-----------------------------------------------------------

# R1.9
print (list(range(50 , 90 , 10)))

#-----------------------------------------------------------

#R-1.10
print(list(range(8,-10,-2)))

#-----------------------------------------------------------

# R-1.11
print([2**n for n in range (9)])

#-----------------------------------------------------------

# R-1.12
from random import randrange 
rand_list = ['Coffee' , 'Tea' , 'Pepsi' , 'Juice' , 'Matcha']
rand_choice = randrange(5)
print(rand_list[rand_choice])

#-----------------------------------------------------------

# R-1.13 
new_list  = []
old_list = [1,2,3,4,5,6,7,8,9]
temp = -1
for n in old_list :                         # firt try 
    val = old_list[temp]
    new_list.append(val)
    temp-= 1
    
print (new_list)

# ================================

new_list  = []
old_list = [1,2,3,4,5,6,7,8,9]
count = old_list[::-1]                        # Try using slicing 
print(new_list.append(count))

# ================================

old_list = [1,2,3,4,5,6,7,8,9]
old_list.reverse()                            # Try with built_in function
print(old_list)   

#-----------------------------------------------------------


# R-1.14
def check_pairs (pairs) :
    counter = 0
    for n in pairs :
        if n % 2 != 0 : 
          counter += 1
    
    if counter >=2 :
        return True               
    else :
        return False

pairs = [2,45,66,3,7,9,11,3]
print(check_pairs(pairs))

#-----------------------------------------------------------

# R-1.15
def check_distinct (list_d) :
    for i in range(len(list_d)) :
        for j in range(i + 1 , len(list_d)) :
            if list_d[i] == list_d[j] :
                return False

    return True                              # Good try 

list_d = [2,3,5,2,4,5,22,77]
print(check_distinct(list_d))    


# =================================


def check_distinct (list_d) :
    if len(list_d) == len(set(list_d)) :
        return True
    return False
                                            # Perfect

list_d = [2,3,5,2,4,5,22,77]
print(check_distinct(list_d))

#-----------------------------------------------------------

# R-1.18 :
[0,2,6,12,20,30,42,56,72,90]
print([n*(n+1) for n in range (10)])

#-----------------------------------------------------------

# R-1.19 :
print([chr(n) for n in range(97,123)])
print([chr(n) for n in range (65,92)])

#-----------------------------------------------------------

# R-1.20
from random import randint

def my_shuffle (data) :
    n = len(data)
    for i in range(n) :
        j = randint(0 , n-1)
        data[i] , data [j] = data[j] , data[i]


data = [10 ,20 ,30 ,40 ,50]
my_shuffle(data)
print(data)

#-----------------------------------------------------------


# R-1.21

text = []
print ("Please type and use  stop or  ctrl + z to finish typing ! \n")
while True :
    
    try :
        lines = input (">")
        text.append(lines)
        if lines == 'stop ' :
            break

    except EOFError:
        break

print ("\n___Reversed lines___ :")
for line in text[::-1] :
    print (line)

print("Thanks for typing !")

#-----------------------------------------------------------


# R-1.22
def dot_product (data1 , data2) :
    results = 0 
    if len(data1 ) == len(data2) :
        for i in range (len(data1)) :
            operation = data1[i] * data2[i]

            results += operation


        return results


n1 = [2,4,6,8,10]
n2 = [1,3,5,7,9]
print (dot_product(n1 , n2))      

#-----------------------------------------------------------


# R-1.23

flow = []
print ("Type what do you want to add to your list , and type q to quit ! \n")
while True :
      user_input = input("Add to list >")
      if user_input.lower() == 'q' :
        break
      flow.append(user_input)
     
      
try :
    print("what index do you want to see ?\n")
    user_index =int(input(">"))
    print (f" The element is : {flow[user_index]}")
      

except IndexError :
    print ("Don't try buffer overflow attacks in Python !")
    
except ValueError :
    print("Please enter a valid number !")

finally :
    print("Thanks to use Python !")
    
#-----------------------------------------------------------

# R-1.24

def vowels_counter () :
    count = 0
    vowels = "aeiouAEIOU"
    print ("Please enter the string :\n")
    string = input (">")

    for s in string :
        if s in vowels :
            count += 1
        

    print (f"You have {count} vowels in your string!")

        

vowels_counter()

#-----------------------------------------------------------


# R-1.25

def punc_remove () :
    punc = ",.;':-_!?"
    clean_text = ""
    t = input("Please type : \n")

    for e in t :
        if e not in punc :
            clean_text += e

    print (f"Clean string :{clean_text}")

punc_remove()

#-----------------------------------------------------------

# R-1.26

def formula () :
    integers = input("Please enter only 3 integers : \n")
    s_integers = list(map(int , integers.split ()))
    a ,b ,c = s_integers
    if a + b == c :
        return True
    elif a * b ==c :
        return True
    elif a == b-c :
         return True
    elif b!= 0 and a / b == c :
        return True

    else :
        return False

print(formula())

#-----------------------------------------------------------

# R-1.27
def factors () :
    big_num = []
    k = 1
    n = int(input("Enter number : \n"))
    while k*k < n :
        if n % k == 0 :
            yield k 
            
            big_num.append(n//k)
        k += 1
                                                 # success !

        if k * k == n :
            yield k

    for i in reversed(big_num) :
        yield i 

for x in factors() :
    print (x)

#-----------------------------------------------------------

# R-1.28
def mathes () :
    p = int(input("what's the power , Enter integer only : \n"))
    v_input = input("what's the numbers in your list ? \n")
    v = list(map(int ,v_input.split()))
    total = 0

    for i in v :
        total += i ** p

    result = total ** (1/p)
    print (f"The norm is : {result}")

mathes()

#-----------------------------------------------------------



