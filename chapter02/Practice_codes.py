# R-2.3
#=> Describing a component from a text _editor GUI and the methods that are encapsulated 
# HEADINGS option in notepad
text_target()         # => to take the text 
update_font_size()    # => to change the font size 
is_it_bold ()         # => to check if is the text already bold 

# -------------------------------------------------------------------------

# R-2.4 :
class Flower () :
    def __init__ (self , name , petals ,price ) :
        self._name = str(name )
        self._petals = int(petals)
        self._price =float(price )


    def set_name (name):
        self._name = str(name)

    def set_petals (petals) :
        self._petals = int(petals)


    def set_price (price) :
        self._price = float(price)

    def get_name (name) :
        return self._name


    def get_petals () :
        return se;f._petals

    def get_price () :
        return self.price 

# -------------------------------------------------------------------------

# R-2.5

class CreditCard () :
    def __init__ (self,customer,bank , acnt , limit , balance = 0) :
        self._customer = customer
        self._bank = bank 
        self._account = act
        self._limit = limit 
        self._balance = balance

    def charge (self , price):
        if not isinstance(price , (int,float)) :
            raise TypeError("charge must be numeric !")

        if price + self._balance > self._limit :
            return False

        else :
            self._balance += price
            return True


    def make_payment (self , amount) :
        if not isinstance(amount , (int,float)) :
            raise TypeError ("amount must be numeric !")

        if amount <= 0 :
            raise ValueError("Enter a valid number !")

        self._balance -= amount
    

# -------------------------------------------------------------------------


# R -2.9 :

class Vector () :
    def __init__ (self , d) :

      if isinstance(d , int):
       self._coords = [0] * d
      else :
         self._coords = list(d)

    def __len__(self) :
      return len(self._coords)


    def __getitem__(self , j) :
      return self._coords[j]


    def __setitem__ (self , j , val) :
      self._coords[j] = val


    def __sub__(self ,other) :
      if len(self) != len(other) :
         raise ValueError("dimentions must agree !")

      result = vector(len(self))
      for i in range(len(self)) :
         result[i] = self[i] - other[i]
      
      return result

    def __neg__(self) :

      new = Vector(len(self)) 
      for n in range(len(self)) :
         new[n] = -self[n]
      
      return new 


    def __add__ (self , other) :

      if len(self) != len(other) :
         raise ValueError("dimentions must agree !")

      result = vector(len(self))
      for i in range(len(self)) :
         result[i] = self[i] + other[i]
      
      return result

    def __radd__ (self ,other) :

     return self.__add__(other)


    def __mul__(self , factor ) :

      muls = Vector(len(self))

      for i in range(len(self)) :
         muls[i] = self[i] * factor

      return muls 

   
    def __rmul__(self , factor) :

      return self.__mul__(factor)     #  or    return self * factor



    def __mul__(self , other) :
      
      if len(self) != len(other) :
         raise ValueError("dimentions must agree !")
      
      total = 0
    
      for i in range(len(self)) :
         total += self[i] * other[i]

      return total



# -------------------------------------------------------------------------



      
