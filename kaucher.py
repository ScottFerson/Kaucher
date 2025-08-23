# -*- coding: utf-8 -*-
# kaucher.py
#
# Class library for generalized interval arithmetic
#
# An interval arithmetic that allows inverted intervals [a, b] where a can be
# smaller than, equal to, or larger than b. Such intervals are variously called 
#        Kaucher intervals,
#        generalized intervals,
#        directed intervals, or
#        modal intervals.
# See kboxes.py for Kaucher p-boxes based on generalised Kaucher intervals, and
# see kexercise.py for many tests, applications, and checks for this library.
# The library implements trigonometric functions which are needed for tricks.  
# This library implements print-time outward- and inward-directed rounding,  
# but not chip-level directed rounding.  In contrast, the KaucherPy library by 
# Maraschin et al. does not implement trigonometric functions, and it handles 
# rounding incorrectly.
#
# @author: Scott Ferson 
# © Copyright 2025 Scott Ferson. All rights reserved
#
# References
# Dirceu Maraschin, Jr, Lucas M. Tortelli, Alice F. Finger and Aline B. Loret 2019. KaucherPy: interval package for Kaucher arithmetic. International Journal of Latest Engineering Research and Applications 4(9): 34-45. http://www.ijlera.com/papers/v4-i9/4.201909094.pdf
# Yan Wang 2008. Imprecise probabilities with a generalized interval form. Proceedings of the Reliable Engineering Computing. https://msse.gatech.edu/publication/REC2008_wang.pdf
# Yan Wang 2010. Imprecise probabilities based on generalized intervals for system reliability assessment. International Journal of Reliability and Safety 4(4): 319-342. https://www.researchgate.net/publication/228615634_Imprecise_probabilities_based_on_generalised_intervals_for_system_reliability_assessment
# Vladik Kreinovich, Vyacheslav M. Nesterov, and Nina A. Zheludeva. 1996. Interval methods that are guaranteed to underestimate (and the resulting new justification of Kaucher arithmetic). Reliable Computing 2(2): 119-124. https://link.springer.com/article/10.1007/BF02425913
# Sergey P. Shary. 1996. Algebraic approach to the interval linear static identification, tolerance, and control problems, or One more application of Kaucher arithmetic. Reliable Computing 2(1): 3-33. https://www.researchgate.net/publication/220252645_Algebraic_approach_to_the_interval_linear_static_identification_tolerance_and_control_problems_or_One_more_application_of_Kaucher_arithmetic?enrichId=rgreq-ab07937da3d8a65aef89cf33632c80e1-XXX&enrichSource=Y292ZXJQYWdlOzIyMDI1MjY0NTtBUzo5NzE0Mzg4MDY4MzUzN0AxNDAwMTcyMzE1MTI5&el=1_x_3&_esc=publicationCoverPdf
# Sergey P. Shary. 2019. Numerical computation of formal solutions to interval linear systems of equations. https://arxiv.org/abs/1903.10272
# Sergey P. Shary. 2022. Non-traditional intervals and their use: which ones really make sense? https://arxiv.org/abs/2202.03058

import math
import random
from decimal import localcontext, Decimal, ROUND_FLOOR, ROUND_CEILING

def sgnumber(user_input: str): # number plus or minus its significant-digit imprecision
    user_input = user_input.strip().lower()
    tens = '0'
    if 'e' in user_input: mantissa, tens = user_input.split('e', 1)
    else: mantissa = user_input
    if '.' in mantissa: j = len(mantissa.split('.')[1])
    #else: j = len(mantissa.split('0', 1)) - len(mantissa) + 1           
    else: j = len(mantissa.rstrip('0')) - len(mantissa) 
    pm = 10**(-j) * 10**int(tens) / 2
    #print('input:',user_input,', mantissa:',mantissa, ', j:',j, ', tens:',tens, ', pm:',pm)
    return([float(user_input)-pm, float(user_input)+pm])

class Kaucher:
    
    def __init__(self, a, b=None):
        if type(a)==Kaucher and b is None: 
            self.a = a.a
            self.b = a.b
            self.index = 0  # needed to support __iter__
            return
        if (b is None) : b = a
        if isinstance(a,Kaucher): a = a[0]
        if (isinstance(a,list) and (len(a)==1)): a,_ = sgnumber(str(a[0]))
        if isinstance(a,(list,tuple)): a = a[0]               # could be min(a)
        if isinstance(a,str): a,_ = sgnumber(a)       
        self.a = a
        if isinstance(b,Kaucher): b = b[1]
        if (isinstance(b,list) and (len(b)==1)): _,b = sgnumber(str(b[0]))
        if isinstance(b,(list,tuple)): b = b[-1]      # could be max(b) or b[1]
        if isinstance(b,str): _,b = sgnumber(b)       
        self.b = b
        self.index = 0   # needed to support __iter__?

    colorized = True
    GRAY     = "\033[1;30m"  
    RED      = "\033[1;31m"  
    GREEN    = "\033[0;32m"
    ORANGE   = '\033[33m' 
    BLUE     = "\033[1;34m"
    PURPLE   = '\033[35m'   
    CYAN     = "\033[1;36m"
    RESET    = "\033[0;0m"  # white
    STARK    = "\033[1;38m" # white
    BOLD     = "\033[;1m"
    REVERSE  = "\033[;7m"
    MAGENTA  = '\x1b[35m\x1b[1m' 
    color    = CYAN
    colorend = '\x1b[0m'
    negligibledifference = 1e-12 #cf. math.isclose(a,b,*,rel_tol=1e-09,abs_tol=0.0)

    def __getitem__(self, i):   
        if (i==0) : return(self.a)
        else: return(self.b)

    def __setitem__(self, i, v):   
        if (i==0) : self.a = v
        if (i==1) : self.b = v

    def __iter__(self):# Do you really need this?
        return self

    def __next__(self):
        if self.index > 1 : 
            self.index = 0
            raise StopIteration
        if self.index == 0 : r = self.a
        else : r = self.b
        self.index += 1
        return r
    
    def __contains__(self, other): # associated with 'in'; see also contains()
        if isinstance(other, Kaucher): return (other.a >= self.a) and (self.b >= other.b)
        return self.a <= other and self.b >= other    
    
    def __str__(self):  # attached to print() and str()
        #if abs(self.a-self.b) < Kaucher.negligibledifference : return f"{self.a}"
        if self.is_scalar() : return f"{self.a}"
        if Kaucher.colorized : 
            if not Kaucher.is_proper(self) : return Kaucher.color + f"[{self.a}, {self.b}]" + Kaucher.colorend
        return f"[{self.a}, {self.b}]"

    def __repr__(self):
        if Kaucher.colorized : 
            if not Kaucher.is_proper(self) : return Kaucher.color + 'k'+f"({self.a}, {self.b})" + Kaucher.colorend
        return 'k'+f"({self.a}, {self.b})"

    def colorless(self):
        #if isinstance(self,(tuple,list)) : return ()
        if not isinstance(self,Kaucher) : return str(self)
        return f"[{self.a}, {self.b}]"

    def is_proper(self):
        if isinstance(self,float) : return True
        return self.a <= self.b
    
    def proper(self):
        return Kaucher(min(self.a,self.b),max(self.a,self.b))

    def improper(self):
        return Kaucher(max(self.a,self.b),min(self.a,self.b))

    def dual(self): # attached to the ~ operator
        return Kaucher(self.b, self.a)
    
    def add(self, other): # attached to the + infix operator
        return Kaucher(self.a + other.a, self.b + other.b)

    def sub(self, other):  # this is difference (not subtraction, or inverse addition)
        return Kaucher(self.a - other.b, self.b - other.a)

    def dot(self, other) :
        return Kaucher(self.a * other.a, self.b * other.b) # hyperbolic product
        
    def mooremul(self, other):
        a1, b1 = self.a, self.b
        a2, b2 = other.a, other.b
        products = [a1*a2, a1*b2, b1*a2, b1*b2]
        return Kaucher(min(products), max(products))

    def mul(self, other) : # attached to the * infix operator
        x, X = self.a, self.b
        y, Y = other.a, other.b      
        xP = (0 <= x) and (0 <= X)
        yP = (0 <= y) and (0 <= Y)      
        xZ = (x < 0) and (0 <= X)
        yZ = (y < 0) and (0 <= Y)
        xN = (0 < -X) and (0 < -x)
        yN = (0 < -Y) and (0 < -y)
        xD = (X < 0) and (0 <= x) 
        yD = (Y < 0) and (0 <= y) 
        if xP:
            if yP: return(Kaucher(x*y, X*Y))
            if yZ: return(Kaucher(X*y, X*Y))
            if yN: return(Kaucher(X*y, x*Y))
            if yD: return(Kaucher(x*y, x*Y))
        if xZ:
            if yP: return(Kaucher(x*Y, X*Y))
            if yZ: return(Kaucher(min(x*Y,X*y), max(x*y,X*Y)))
            if yN: return(Kaucher(X*y, x*y))
            if yD: return(Kaucher(0))
        if xN:
            if yP: return(Kaucher(x*Y, X*y))
            if yZ: return(Kaucher(x*Y, x*y))
            if yN: return(Kaucher(X*Y, x*y))
            if yD: return(Kaucher(X*Y, X*y))  # typo in Maraschin et al.?
        if xD:
            if yP: return(Kaucher(x*y, X*y))
            if yZ: return(Kaucher(0))
            #if yN: return(Kaucher(X*Y, X*y)) # typo in Maraschin et al.?
            if yN: return(Kaucher(X*Y, x*Y))
            if yD: return(Kaucher(max(x*y,X*Y), min(x*Y,X*y)))
        return('MUL FELL THROUGH!')

    def wang(self, other) : # same as mul
        x, X = self.a, self.b
        y, Y = other.a, other.b      
        if (0 <= x) and (0 <= X):
            if (0 <= y) and (0 <= Y): return(Kaucher(x*y, X*Y))
            if (0 <= y) and (Y < 0):  return(Kaucher(x*y, x*Y)) # inequality!
            if (y < 0) and (0 <= Y):  return(Kaucher(X*y, X*Y)) # inequality!
            if (y < 0) and (Y < 0):   return(Kaucher(X*y, x*Y)) # inequalities!    
        if (0 <= x) and (X < 0):                          # inequality
            if (0 <= y) and (0 <= Y): return(Kaucher(x*y, X*y))
            if (0 <= y) and (Y < 0):  return(Kaucher(max(x*y,X*Y),min(x*Y,X*y)))  
            if (y < 0) and (0 <= Y):  return(Kaucher(0))    
            if (y < 0) and (Y < 0):   return(Kaucher(X*Y, x*Y)) # maybe it's k(X*Y,X*y) 
        if (x < 0) and (0 <= X):                          # inequality
            if (0 <= y) and (0 <= Y): return(Kaucher(x*Y, X*Y)) 
            if (0 <= y) and (Y < 0):  return(Kaucher(0))
            if (y < 0) and (0 <= Y):  return(Kaucher(min(x*Y,X*y),max(x*y,X*Y)))
            if (y < 0) and (Y < 0):   return(Kaucher(X*y, x*y))
        if (x < 0) and (X < 0):                # inequalities!
            if (0 <= y) and (0 <= Y): return(Kaucher(x*Y, X*y))
            if (0 <= y) and (Y < 0):  return(Kaucher(X*Y, X*y))
            if (y < 0) and (0 <= Y):  return(Kaucher(x*Y, x*y))
            if (y < 0) and (Y < 0):   return(Kaucher(X*Y, x*y))
        return('WANG FELL THROUGH!')

    def wangdiv(self, other):                                     # same as div
        x, X = self.a, self.b
        y, Y = other.a, other.b      
        if (0 <= x):
            if (0 <= X):
                if (0 < y) and (0 < Y): return(Kaucher(x/Y, X/y))
                if (y < 0) and (Y < 0): return(Kaucher(X/Y, x/y))
            if (X < 0):
                if (0 < y) and (0 < Y): return(Kaucher(x/Y, X/Y))
                if (y < 0) and (Y < 0): return(Kaucher(X/y, x/y))
        else:
            if (0 <= X):    
                if (0 < y) and (0 < Y): return(Kaucher(x/y, X/y))
                if (y < 0) and (Y < 0): return(Kaucher(X/Y, x/Y))
            if (X < 0):
                if (0 < y) and (0 < Y): return(Kaucher(x/y, X/Y))
                if (y < 0) and (Y < 0): return(Kaucher(X/y, x/Y))
        return('WANGDIV FELL THROUGH!')

    def invadd(self): # unique additive inverse
        return Kaucher(-self.a, -self.b)
        # for interval a, a+k.invadd(a) and a+a.invadd() correctly yield k(0,0)  
    
    opp = invadd

    def reciprocal(self): #zero can't be in self prime, i.e., neither self nor dual self
        if 0 >= min(self.a, self.b) and 0 <= max(self.a, self.b):
            raise ValueError("Reciprocal undefined")
        return Kaucher(1/self.b, 1/self.a)

    def div(self, other): return self.mul(other.reciprocal())  # attached to /

    def round(self, n): return(self.__round__(n)) # attached to round
    
    def rout(self,prec=None) :           # print-time outward-directed rounding
      with localcontext() as ctx:
        if not prec is None : ctx.prec = prec
        ctx.rounding = ROUND_FLOOR          # round towards -Inf
        c0 = +Decimal(self.a)                    # the + is required
        ctx.rounding = ROUND_CEILING        # round towards Inf
        c1 = +Decimal(self.b)                    # the + is required
      return Kaucher(float(str(c0)),float(str(c1)))
        
    def rin(self,prec=None) :             # print-time inward-directed rounding  
      with localcontext() as ctx:
        if not prec is None : ctx.prec = prec
        ctx.rounding = ROUND_CEILING        # round towards Inf
        c0 = +Decimal(self.a)                    # the + is required
        ctx.rounding = ROUND_FLOOR          # round towards -Inf
        c1 = +Decimal(self.b)                    # the + is required
      return Kaucher(float(str(c0)),float(str(c1)))
  
    # Rather than twiddling the chip to handle directed rounding, it might be 
    # easier (and more reentrant) to simply tweak the computational results:
    # math.nextafter(0, math.inf)       # 5e-324
    # math.nextafter(.1, math.inf)      # 0.10000000000000002
    # math.nextafter(1e6, math.inf)     # 1000000.0000000001
    # math.nextafter(-.1, math.inf)     # -0.09999999999999999
    # math.nextafter(0,-math.inf)       # -5e-324
    # math.nextafter(.1, -math.inf)     # 0.09999999999999999
    # math.nextafter(1e6, -math.inf)    # 999999.9999999999
    # math.nextafter(-.1, -math.inf)    # -0.10000000000000002
    # a = math.nextafter(0,1)           # '{0:.8g}'.format(a) is 4.9406565e-324
    # math.nextafter(a,-math.inf)       # 0.0
     
    # define the infix operators +, -, *, /
    def __add__(self, other): return(self.add(Kaucher(other)))
    def __sub__(self, other): return(self.sub(Kaucher(other)))
    def __mul__(self, other): return(self.mul(Kaucher(other)))
    def __div__(self, other): return(self.div(Kaucher(other)))
    def __truediv__(self, other): return(self.div(Kaucher(other)))
    #def __floordiv__(self, other): return(self.floordiv(Kaucher(other)))
    
    def __pow__(self, expo):
        if isinstance(expo, (int, float)):  # scalar
            r = k(self.a ** expo, self.b ** expo).range()
            if self.is_proper() : return r
            else: return ~r
        #elif isinstance(expo, Kaucher) : return self.pow(expo)
        #else : raise TypeError("Exponent must be a scalar or Kaucher")        
        return self.pow(expo)

    def pow(self, expo):                                # both args are Kaucher
        if (not self.is_positif()) and (not expo.is_integer()) :
        #    raise ValueError('Negative base cannot be raised to a fractional power')
            return None # complex numbers are not supported   
        #print(self,expo,self.zeroish(),not expo.is_positif())
        if self.zeroish() and not expo.is_positif() : 
        #    raise ValueError('Zero cannot be raised to a negative power')
            return None # zero cannot be raised to a negative power
        if isinstance(expo, (int, float)): return self.__pow__(expo)
        return Kaucher.exp(Kaucher.log(self) * expo)

    def POW(self, expo):                                # both args are Kaucher
        if (not self.is_positif()) and (not expo.is_integer()) :
        #    raise ValueError('Negative base cannot be raised to a fractional power')
            return None # complex numbers are not supported   
        #print(self,expo,self.zeroish(),not expo.is_positif())
        if self.zeroish() and not expo.is_positif() : 
        #    raise ValueError('Zero cannot be raised to a negative power')
            return None # zero cannot be raised to a negative power
        if isinstance(expo, (int, float)): return self.__pow__(expo)
        x_vals = [self.a, self.b]
        y_vals = [expo.a, expo.b]
        results = []
        for x in x_vals:
            for y in y_vals:
                try:
                    results.append(x ** y)
                except ValueError:
                    pass  # skip invalid computations (like 0^negative)
        if not results:
            raise ValueError("No valid x^y values in the provided intervals")
        result_min = min(results)
        result_max = max(results)
        # base_dir = 1 if self.a <= self.b else -1
        # exp_dir = 1 if expo.a <= expo.b else -1
        output_dir = 1 if self.is_proper() and expo.is_proper() else -1   # base_dir * exp_dir
        return Kaucher(result_min, result_max) if output_dir >= 0 else Kaucher(result_max, result_min)

    # def POW(self, expo: float):
    #     a, b = self.a, self.b
    #     low, high = min(a, b), max(a, b)
    #     if expo == 0 : return Kaucher(1.0, 1.0)   # incl. if low==0 and high==0             
    #     if isinstance(expo, int) or (isinstance(expo, float) and expo.is_integer()):
    #         exponent = int(expo)
    #         if expo % 2 == 1 : return Kaucher(a**expo, b**expo)
    #         else :                                                 # even power
    #             values = [a**exponent, b**exponent]
    #             if low <= 0 <= high : values.append(0**exponent)
    #             if a <= b : return Kaucher(min(values), max(values))
    #             else : return Kaucher(max(values), min(values))
    #     else :                                            # noninteger exponent
    #         if low < 0 : raise ValueError("Cannot raise negative interval to fractional power")
    #         return Kaucher(a**expo,b**expo) if a <= b else Kaucher(b**expo,a**expo)
   
    def __abs__(self): return(self.abs()) # the absolute value transformation
    def __pos__(self): return(self)
    def __neg__(self): return(Kaucher(-self.b, -self.a)) # -k(2,3) is k(-3, -2)
    def __invert__(self): return(self.dual()) # ~k(2,3) is k(3, 2)
    
    # not at all clear that these will behave reasonably
    def __round__(self,n=0): return(Kaucher(round(self.a,n),round(self.b,n)))
    def __trunc__(self): return(Kaucher(math.trunc(self.a),math.trunc(self.b)))
    def __floor__(self): return(Kaucher(math.floor(self.a),math.floor(self.b)))
    def __ceil__(self): return(Kaucher(math.ceil(self.a),math.ceil(self.b)))
    
    # degenerate functions
    def __int__(self): return(int(self.mid())) # should be NotImplemented?
    def __float__(self): return(self.mid())    # round for sigfigs?  should be NotImplemented?
    def __len__(self): return(2)

    def __radd__(self, other): return(self.add(Kaucher(other)))
    def __rmul__(self, other): return(self.mul(Kaucher(other)))
    def __rsub__(self, other): return(-self.sub(Kaucher(other)))
    def __rdiv__(self, other): return(self.div(Kaucher(other)).reciprocal())
    def __rtruediv__(self, other): return(self.div(Kaucher(other)).reciprocal())
    def __rpow__(self, other): return(Kaucher.__pow__(Kaucher(other),self))
    def __eq__(self,other): return self.equiv(other)
    def __iadd__(self, other):  # other such functions maybe wouldn't make sense...why not?
        self.a = self.a + other.a
        self.b = self.b + other.b
        return(self)
    #def __ipow__(self, other[, modulo])¶

    def __coerce__(self, other): return((self,Kaucher(other)))
    
    def min(self):         # not really clear what this should be for impropers
        return min([self.a, self.b])

    def max(self):         # not really clear what this should be for impropers
        return max([self.a, self.b])

    # Maraschin et al. suggest these definitions for minimum and maximum.
    # ChatGPT says minimum and maximum are not well defined for improper 
    # intervals, and defining them requires a custom semantic model (e.g., 
    # modal logic or interval analysis).
    def minimum(self, other):  # Maraschin et al.
        return Kaucher(min([self.a, other.a]), min([self.b, other.b]))

    def maximum(self, other):  # Maraschin et al.
        return Kaucher(max([self.a, other.a]), max([self.b, other.b]))

    def intersection(self, other):                                # same as imp
        return Kaucher(max([self.a, other.a]), min([self.b, other.b]))
    
    def union(self, other):                                       # same as env
        return Kaucher(min([self.a, other.a]), max([self.b, other.b]))

    def imp(self, other):  # intersection
        L = max([self.a, other.a])
        R = min([self.b, other.b])
        return Kaucher(L,R)

    def env(self, other):  # same as union 
        L = min(self.a, other.a)
        R = max(self.b, other.b)
        return Kaucher(L,R)

    def subsetof(self, other): # subset or equal to (Kaucher, Wang)
        other = Kaucher(other)
        return((other.a <= self.a) and (self.b <= other.b))
                             
#    def elementof(self, n=0): # suggested by ChatGPT, but conflicts with Wang subsetof
#        if self.a <= self.b : return self.a <= n <= self.b
#        return(n <= self.b) or (n >= self.a)  
    
    def contains(self, other): # reverse of subsetof
        other = Kaucher(other)
        return(other.subsetof(self))
    
    def inbow(self, other): # (Kaucher 1980, but he didn't call it a 'bow')   
        # a bow is all intervals in a box whose corners are self and dual(self)
        d = ~self
        return (d.subsetof(other) and other.subsetof(self)) or (self.subsetof(other) and other.subsetof(d))
       
    def left(self) :
        return self.a
    
    def right(self) :
        return self.b
         
    def straddles(self, n=0): # same as contains(), but with default 2nd arg
        return(Kaucher.subsetof(Kaucher(n), self))# could test it's a singleton

    def zeroish(b) : # 0 is never 'in' an improper interval, but you can't divide by it if zero is in its range 
        return b.straddles() or (~b).straddles() 
    
    def is_positive(self):
        return 0 < self.a and 0 < self.b 

    def is_positif(self) : # bigger than or equal to zero (John Conway)
        return 0 <= self.a and 0 <= self.b 

    def is_singleton(self):
        return self.a == self.b

    def is_scalar(self) : 
        if self.a == self.b : return True
        if abs(self.a-self.b) < Kaucher.negligibledifference : return True
        return False

    def is_integer(self) : # tell me Python isn't stupid;  1.2.is_integer() is defined, but 2.is_integer isn't, so this code has to be ugly
        integral = False
        if isinstance(self.a,int) : integral = True
        if isinstance(self.a,float) and self.a.is_integer() : integral = True
        return self.a == self.b and integral
            
    def mid(self): return((self.a+self.b)/2)  # midpoint of the interval

    def breadth(self): return(abs(self.a-self.b))  # (Wang)
    
    def rad(self): return (self.b - self.a)/2  # can be negative (Kaucher)

    def mig(self): # mignitude, least distance between points and zero
        # not clear that the Scott line should be present; see the discussion
        # at https://github.com/ekmett/intervals/issues/15
        if self.contains(0): return 0               # Scott wants this line too
        return min(abs(self.a), abs(self.b))
        
    def shary_mig(self): # (Shary, OneMoreKaucher.pdf)
        if self.contains(0): return 0   # N.B. Shary doesn't define elementhood
        return min(abs(self.a), abs(self.b))
       
    def shary_abs(self):        # (Shary, OneMoreKaucher.pdf) # norm() function
        return max(abs(self.a), abs(self.b))

    def maraschin_or(self, other):   # (Kaucher.py) # same as our intersection!
        return Kaucher(max([self.a, other.a]), min([self.b, other.b]))
    
    def marschin_and(self, other):  # (Kaucher.py) # same as our union!
        return Kaucher(min([self.a, other.a]), max([self.b, other.b]))

    def maraschin_abs(self):    # (Maraschin et al., KaucherPy's KMath.py) 
        return Kaucher(abs(self.a), abs(self.b))

    range = proper   # prime operator; is this reasonable given Python's range?
    
    # we want abs() as the absolute value transformation, NOT the norm function
    def abs(self):    # seems wrong without Scott's line, at least for propers!
        abs_a, abs_b = abs(self.a), abs(self.b)
        if self.is_proper():
            m = min(abs_a, abs_b)
            if self.contains(0): m = 0                  # Scott wants this line
            return Kaucher(m, max(abs_a, abs_b))
        else:
            return Kaucher(max(abs_a, abs_b), min(abs_a, abs_b))

    def norm(self):                                         # same as shary_abs
        return max(abs(self.a), abs(self.b))

    def Map(self,f) : return Kaucher(f(self.a), f(self.b))
    def RMap(self,f) : return Kaucher(1/f(self.b), 1/f(self.a))
    
    def sqrt(self):  # (Maraschin et al.)
        if self.a < 0 or self.b < 0:
            raise ValueError("Square root undefined for intervals that include negative numbers")
        return Kaucher(self.a**0.5, self.b**0.5) 

    def log(self, base=math.e): # (inferred from Maraschin et al.)
        if self.a <= 0 or self.b <= 0:
            raise ValueError("Logarithm undefined for intervals including non-positive numbers")
        return Kaucher(math.log(self.a, base), math.log(self.b, base)) 

    def exp(self):  # (inferred from Maraschin et al.)
        return Kaucher(math.exp(self.a),math.exp(self.b))

    def sin(self) :                                            # sine (radians)
        s = self.range() 
        r = Kaucher(math.sin(s.a),math.sin(s.b)).range()
        pi = math.pi
        k_start = math.ceil(s.a/pi - 0.5)
        k_end = math.floor(s.b/pi - 0.5)   
        for k in range(k_start, k_end + 1): 
            crit_x = pi / 2 + k * pi
            _crit = math.sin(crit_x)
            r.a = min(r.a, _crit)
            r.b = max(r.b, _crit)
        if self.is_proper() : return Kaucher(r.a, r.b)
        else:                 return Kaucher(r.b, r.a)        

    def cos(self) : return Kaucher.sin(self + math.pi/2)     # cosine (radians)

    def tan(self) :                                         # tangent (radians) 
        low, high = min(self.a, self.b), max(self.a, self.b)
        k_start = math.ceil((low/math.pi - 0.5))
        k_end = math.floor((high/math.pi - 0.5))
        if k_end >= k_start:
            min_ = -math.inf 
            max_ = math.inf
        else : 
            _low = math.tan(low)
            _high = math.tan(high)    
            min_ = min(_low, _high)
            max_ = max(_low, _high)
        if self.is_proper(): return Kaucher(min_, max_)
        else:                return Kaucher(max_, min_)

    def sec(self) :                                          # secant (radians)
        s = self.range() 
        if math.ceil(s.a/math.pi-0.5) <= math.floor(s.b/math.pi-0.5) : r = Kaucher(-math.inf, math.inf)
        else : r = Kaucher(1/math.cos(s.a), 1/math.cos(s.b)).range()
        if self.is_proper(): return Kaucher(r.a, r.b)
        else:                return Kaucher(r.b, r.a)

    def csc(self) :                                        # cosecant (radians)
        s = self.range() 
        if math.ceil(s.a/math.pi) <= math.floor(s.b/math.pi) : r = Kaucher(-math.inf, math.inf)
        else : r = Kaucher(1/math.sin(s.a), 1/math.sin(s.b)).range()
        if self.is_proper(): return Kaucher(r.a, r.b)
        else:                return Kaucher(r.b, r.a)
    
    def cot(self) :                                       # cotangent (radians)
        s = self.range() 
        if math.ceil(s.a/math.pi) <= math.floor(s.b/math.pi) : r = k(-math.inf, math.inf)
        else : r = k(1/math.tan(s.a), 1/math.tan(s.b)).range()
        if self.is_proper(): return Kaucher(r.a, r.b)
        else:                return Kaucher(r.b, r.a)

    def asin(self) :                                      # arcsine, in radians
        if not self.norm() <= 1 : return 'error'
        return Kaucher.Map(self,math.asin)  
    def acos(self) :                                    # arccosine, in radians
        if not self.norm() <= 1 : return 'error'
        return ~Kaucher.Map(self,math.acos) 
    def atan(self) : return Kaucher.Map(self,math.atan)    # arctan, in radians
    def asec(self) : 
        if abs(self.a) < 1 or abs(self.b) < 1:
            return 'error' # raise ValueError(
        return ~Kaucher.Map(1/self,math.acos)           # arcsecant, in radians
    def acsc(self) :
        def arccsc(x: float) -> float:
            if abs(x) < 1: return 'error' # raise ValueError("Arc cosecant undefined for |x| < 1")
            return math.asin(1 / x)
        if abs(self.a) < 1 or abs(self.b) < 1:
            return 'error' # raise ValueError("Arc cosecant is undefined for values between -1 and 1")
        a_a = arccsc(self.a)
        a_b = arccsc(self.b)
        if self.is_proper() : return Kaucher(min(a_a, a_b), max(a_a, a_b))
        else:                 return Kaucher(max(a_a, a_b), min(a_a, a_b))    
    def acot(self) : return math.pi/2 - Kaucher.Map(self,math.atan) # arc cotangent, in radians
    
    def sinh(self) : return Kaucher.Map(self,math.sinh)       # hyperbolic sine
    def cosh(self) :                                        # hyperbolic cosine
        low, high = min(self.a, self.b), max(self.a, self.b)
        cosh_a = math.cosh(self.a)
        cosh_b = math.cosh(self.b)
        cosh_0 = math.cosh(0) if low <= 0 <= high else float('inf')
        min_cosh = min(cosh_a, cosh_b, cosh_0)
        max_cosh = max(cosh_a, cosh_b, cosh_0)
        if self.is_proper(): return Kaucher(min_cosh, max_cosh)
        else:                return Kaucher(max_cosh, min_cosh)    
    def tanh(self) : return Kaucher.Map(self,math.tanh)    # hyperbolic tangent   
    
# _proc constraint()  {_if ($2=_add) {; $4 = _imp($1+$3,$4); $3 = _imp($3,$4-$1); $1 = _imp($1,$4-$3); };   
# 			   _if ($2=_multiply) {; $4 = _imp($1*$3,$4); $3 = _imp($3,$4/$1); $1 = _imp($1,$4/$3); };
#                      _if ($2=_subtract) {; $4 = _imp($1-$3,$4); $3 = _imp($3,-($4-$1)); $1 = _imp($1,$4+$3);}; 
# 			   _if ($2=_raiseto) {; $4 = _imp($1^$3,$4); $3 = _imp($3,_ln($4)/_ln($1)); $1 = _imp($1,_exp(_ln($4)/$3));}; 
# 			   _if ($2=_divide) {; $4 = _imp($1/$3,$4); $3 = _imp($3,1/($4/$1)); $1 = _imp($1,$4*$3); }; };

#     def o()           _return [ 10^(_log10(_left($1))-1), 10^(_log10(_right($1))+1)]; 
#     def count( )      _return [ $1 +- _sqrt($1) ]; 
#     def wider( )      _return $1 + [-((($2+0)/2) * (_right($1)-_left($1))) , ((($2+0)/2) * (_right($1)-_left($1)))];  
#     def widen( )      _return wider($1, 100%);  
#     def overlapdegree(){_if ((_kind($1)===2) & (_kind($2)===2)) _return ($1===$2); _return 2*_max(0,(_min(_right($1),_right($2)) - _max(_left($1),_left($2)))) / (_right($1)-_left($1)+_right($2)-_left($2)); }
#     def setdiff(self,other) : return {_if ((_right($1)<_left($2)) | (_right($2)<_left($1))) _return $1;_if (_left($1)<_left($2)) _if (_right($2)<_right($1)) _return $1 _else _return [_left($1), _left($2)];_if (_left($2)<_left($1)) _if (_right($2)<_right($1)) _return [_right($2), _right($1)];};

    def equiv(self,other): return((self.a==other.a) and (self.b==other.b))
    def dist(self,other):  return((abs(self.a-other.a) + abs(self.b-other.b))/2)
    def dist0(self,other): 
        other = Kaucher(other) # other distances don't use this
        d = self.dist2(other) 
        return(min(d[0],d[1])) # smallest distance;  # a.dist0(k(0)) is a.mig()
    def dist1(self,other): return(((self.a-other.a)**2 + (self.b-other.b)**2)**0.5)
    def dist2(self,other): return(Kaucher.abs(Kaucher.sub(self,other))) # yields interval
    def dist3(self,other): return (self-other.dual()).norm() # Kaucher, p. 39
    def dist4(self,other): return(max(abs(self.a-other.a),abs(self.b-other.b)))

    # Logic 
    
    # The Python operators and, or cannot be redefined, but we can redefine 
    # &, | via __and__, __or__, and define complement.  See the discussion in 
    # kexercise.py.
    #
    # Don't commit the French error of confounding logic and set operations.
    # See maraschin_and and maraschin_or.
    
    def __bool__(self): return(not self.equiv(Kaucher(0,0)))

    def complement(self):
        return(1-dual(self))
    
    # def .__and__(self, other)¶
    # def __xor__(self, other)
    # def __or__(self, other)
    
    # def __rand__(self, other)
    # def __rxor__(self, other)
    # def __ror__(self, other)
        
    # def __iand__(self, other)
    # def __ixor__(self, other)¶
    # def __ior__(self, other)

    # Inequality comparisons

    # Kaucher (1980) did not define <, <=, >, >=

    def __le__(self, other):  # less than or equal, attached to <=  (Wang)
        other = Kaucher(other)
        return((self.a <= other.a) and (self.b <= other.b))
    
    def __ge__(self, other):  # greater than or equal, attached to >=  (Wang)
        other = Kaucher(other)
        return((other.a <= self.a) and (other.b <= self.b))
    
    def __lt__(self, other):  # less than, attached to <
        other = Kaucher(other)
        return((self.a < other.a) and (self.b < other.b))
    
    def __gt__(self, other):  # greater than, attached to >  
        other = Kaucher(other)
        return((other.a < self.a) and (other.b < self.b))
    
    # # proper intervals
    # a = k(0,1) #            don't overlap
    # b = k(2,3)
    # a <= b     # True
    # b <= a     # False
    # a = k(0,2) #            intervals overlap
    # b = k(1,3)
    # a <= b     # True*
    # b <= a     # False*
    # a = k(0,4) #            one inside the other
    # b = k(1,3)
    # a <= b     # False*
    # b <= a     # False* 
    
    # Scott thinks the starred results above should be dunno

    # # proper and improper (inverted) intervals
    # a = ~k(0,1) 
    # b = k(2,3)
    # a <= b     # True
    # b <= a     # False
    # a = ~k(0,2) 
    # b = k(1,3)
    # a <= b     # False
    # b <= a     # False
    # a = ~k(0,4) 
    # b = k(1,3)
    # a <= b     # False
    # b <= a     # False

    # # improper inverted intervals
    # a = ~k(0,1) 
    # b = ~k(2,3)
    # a <= b     # True
    # b <= a     # False
    # a = ~k(0,2) 
    # b = ~k(1,3)
    # a <= b     # True
    # b <= a     # False
    # a = ~k(0,4) 
    # b = ~k(1,3)
    # a <= b     # False
    # b <= a     # False
    
    # Python supports chained comparisons such as (a < x < b)
    # ~k(0,1) <= k(2,3) <= k(3,3)    # True
    
     # Wang (2010) emphasizes    
    #   p1 ≤ p2 ⇔ p1 + p3 ≤ p2 + p3
    #   p1 ⊆ p2 ⇔ p1 + p3 ⊆ p2 + p3
    #   p1 ≤ p2 ⇔ p1p3 ≤ p2p3
    #   p1 ⊆ p2 ⇔ p1p3 ⊆ p2p3

# END OF THE KAUCHER CLASS

# other constructors

k = Kaucher

empty = k(math.inf,-math.inf) # better name?   empty.env(k(2,3)) is k(2, 3); empty.env(k(12,3)) is k(12, 3)
allreals = k(-math.inf,math.inf) # allreals.imp(k(2,3)) is k(2, 3); allreals.imp(k(12,3)) is k(12, 3)
positives = k(math.nextafter(0,1),math.inf)# NOT 1/math.inf so straddles() is False
positifs = k(0,math.inf) 

def randk(m=0,M=1,prop=False):
    e = [random.random() * (M-m) + m, random.random() * (M-m) + m]
    if (prop): e.sort()
    return(Kaucher(e[0],e[1])) 
    
def randintk(m=0,M=100,prop=False):
    e = [random.random() * (M-m) + m, random.random() * (M-m) + m]
    e = [math.trunc(_) for _ in e]
    if (prop): e.sort()
    return(Kaucher(e[0],e[1])) 
    
def midrad(mid : float, rad : float) : 
    return Kaucher(mid - rad, mid + rad)
    
def dual(a): # it's so clumsy to say k.dual(a) or a.dual(), and ~a is cryptic
    return(Kaucher.dual(a))

def env(*args, s=empty) :    # f(k), f(k,k), f(k,k,k), f([k,k,k]), f(k,[k,k,k]) see also https://realpython.com/python-ellipsis/
    for i in args : 
        if isinstance(i,(list,tuple)) :
            for ii in i : s = s.env(Kaucher(ii))
        else : s = s.env(Kaucher(i))
    return s

def imp(*args, s=allreals):  # f(k), f(k,k), f(k,k,k), f([k,k,k]), f(k,[k,k,k])
    for i in args : 
        if isinstance(i,(list,tuple)) :
            for ii in i : s = s.imp(Kaucher(ii))
        else : s = s.imp(Kaucher(i))
    return s

def skim(*args, s=Kaucher(0), f=Kaucher.add):  # skim(2,3,4,k(3,5), k(12,3),[k(1,2),k(2,1)]) is k(27, 20)
    for i in args :                            # skim(a,s=empty,f=Kaucher.env) is k(2, 5)
        if isinstance(i,(list,tuple)) :
            for ii in i : s = f(s,Kaucher(ii))
        else : s = f(s,Kaucher(i))
    return s

def kind(x):
    if isinstance(x, (int, float)): return 'scalar'
    if isinstance(x,Kaucher):
        if x.is_proper() : return('proper')
        else : return('improper')
    if type(x) == 'Kaucher' : print('**********kind***********')
    return type(x)

#print('out from kaucher', __name__)
