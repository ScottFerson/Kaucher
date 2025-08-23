# -*- coding: utf-8 -*-
# kexercise.py
#
# Assorted calculations exercising the Kaucher interval arithmetic library
#
# These curated examples are designed for interactive execution by cells in 
# Spyder.  You can also run the file in its entirety.  When the calculations 
# pause, press the Enter key to continue.  Numerical results are displayed 
# in plots and output to the Console.

# The examples have also been migrated to Jupyter, although the animations have 
# not yet been turned into animations (see # https://jckantor.github.io/CBE30338/A.03-Animation-in-Jupyter-Notebooks.html#:~:text=Animation%20features%20are%20built%20into,the%20visualization%20of%20simulation%20results.

# Scott never learned about printing F-strings, so we have lots of clumsy tables.

# @author: Scott Ferson 
# Copyright © 2025 Scott Ferson. All rights reserved

import matplotlib.pyplot as plt
from kaucher import *

stopping = False # False to Shift-Return cells; True to step through everything
 
def sinput(prompt) :
    if stopping : input(prompt)
    else : print(prompt)

def highlight(msg,textcolor=(246,247,246),background=(25,35,45),): # rgb codes (default for Spyder console)
    s = '\33[38;2;'
    for _ in textcolor : s += str(_) + ';'
    s += '48;2'
    for _ in background : s += ';' + str(_) 
    print(('{0}' + msg).format(s+'m'),'\33[0m') 

highlight('\nTests for the Kaucher interval library', (255,255,0))
if k.colorized : 
    print('\nImproper (inverted) intervals such as') 
    print(k(3,2),'are displayed in color',)

#print(k.RED,'RED',k.BLUE,'BLUE',k.CYAN,'CYAN',k.ORANGE,'ORANGE',k.GREEN,'GREEN',k.PURPLE,'PURPLE',k.MAGENTA,'MAGENTA')

###############################################################################
# %% Interpreting significant digits
print('\n\nInterpreting significant digits')
   
def outs(s) : return '{:>10}\t'.format(s)
s = '200.000';  print(outs(s),sgnumber(s)) # 199.9995, 200.0005 
s = '200.00';   print(outs(s),sgnumber(s)) # 199.995, 200.005
s = '200.0';    print(outs(s),sgnumber(s)) # 199.95, 200.05
s = '200.';     print(outs(s),sgnumber(s)) # 199.5, 200.5
s = '20.e1';    print(outs(s),sgnumber(s)) # 195, 205
s = '1.23';     print(outs(s),sgnumber(s)) # 1.225, 1.235 extra 9s are a feature of Python
s = '1.2300';   print(outs(s),sgnumber(s)) # 1.22995, 1.23005
s = '12.3';     print(outs(s),sgnumber(s)) # 12.25, 12.35
s = '1.23e8';   print(outs(s),sgnumber(s)) # 122500000.0, 123500000.0
s = '12.3e2';   print(outs(s),sgnumber(s)) # 1225.0, 1235.0
s = '12.3e-4';  print(outs(s),sgnumber(s)) # 0.001225, 0.001235
s = '12300';    print(outs(s),sgnumber(s)) # 12250.0, 12350.0
s = '12300e4';  print(outs(s),sgnumber(s)) # 122500000.0, 123500000.0    
s = '9';        print(outs(s),sgnumber(s)) # 8.5,9.5
s = '2e2';      print(outs(s),sgnumber(s)) # 150, 250
s = '200';      print(outs(s),sgnumber(s)) # 150,250
s = '10';       print(outs(s),sgnumber(s)) # 5,15
s = '1000';     print(outs(s),sgnumber(s)) # 500,1500
s = '1000000';  print(outs(s),sgnumber(s)) # 5e5,15e5
s = '123400';   print(outs(s),sgnumber(s)) # 123350,123450
s = '12000';    print(outs(s),sgnumber(s)) # 11500,12500
s = '1203400';  print(outs(s),sgnumber(s)) # 1203350.0, 1203450.0
s = '12034';    print(outs(s),sgnumber(s)) # 12033.5, 12034.5
s = '12034.00'; print(outs(s),sgnumber(s)) # 12033.995, 12034.005

sinput("\nThe significant digits imply an interval. [Press Enter]")

# ###############################################################################
# # %% Interpreting significant digits
# print('\n\nMinus signs are no problem')
   
# def outs(s) : return '{:>10}\t'.format(s)
# s = '-200.000';  print(outs(s),sgnumber(s)) # 199.9995, 200.0005 
# s = '-200.00';   print(outs(s),sgnumber(s)) # 199.995, 200.005
# s = '-200.0';    print(outs(s),sgnumber(s)) # 199.95, 200.05
# s = '-200.';     print(outs(s),sgnumber(s)) # 199.5, 200.5
# s = '-20.e1';    print(outs(s),sgnumber(s)) # 195, 205
# s = '-1.23';     print(outs(s),sgnumber(s)) # 1.225, 1.235 extra 9s are a feature of Python
# s = '-1.2300';   print(outs(s),sgnumber(s)) # 1.22995, 1.23005
# s = '-12.3';     print(outs(s),sgnumber(s)) # 12.25, 12.35
# s = '-1.23e8';   print(outs(s),sgnumber(s)) # 122500000.0, 123500000.0
# s = '-12.3e2';   print(outs(s),sgnumber(s)) # 1225.0, 1235.0
# s = '-12.3e-4';  print(outs(s),sgnumber(s)) # 0.001225, 0.001235
# s = '-12300';    print(outs(s),sgnumber(s)) # 12250.0, 12350.0
# s = '-12300e4';  print(outs(s),sgnumber(s)) # 122500000.0, 123500000.0    
# s = '-9';        print(outs(s),sgnumber(s)) # 8.5,9.5
# s = '-2e2';      print(outs(s),sgnumber(s)) # 150, 250
# s = '-200';      print(outs(s),sgnumber(s)) # 150,250
# s = '-10';       print(outs(s),sgnumber(s)) # 5,15
# s = '-1000';     print(outs(s),sgnumber(s)) # 500,1500
# s = '-1000000';  print(outs(s),sgnumber(s)) # 5e5,15e5
# s = '-123400';   print(outs(s),sgnumber(s)) # 123350,123450
# s = '-12000';    print(outs(s),sgnumber(s)) # 11500,12500
# s = '-1203400';  print(outs(s),sgnumber(s)) # 1203350.0, 1203450.0
# s = '-12034';    print(outs(s),sgnumber(s)) # 12033.5, 12034.5
# s = '-12034.00'; print(outs(s),sgnumber(s)) # 12033.995, 12034.005

# sinput("\nThe significant digits imply an interval. [Press Enter]")

###############################################################################
# %% Constructing Kaucher intervals
print('\n\nConstructing Kaucher generalized intervals')

def comp(a, b):
    c = eval(a)
    if not type(c)==Kaucher: c = Kaucher(c)
    ok = c == b
    if not ok : ok = k.dist(c,b) < Kaucher.negligibledifference
    if ok : print('{:>18}'.format(a),'  =  ',b)
    else : print(a,'\t',b, '\t',c, '******* ERROR *********')

comp('k(2,3)',k(2, 3))
comp('k(3,2)', k(3, 2))
comp('k([2,3])', k(2, 3))
comp('k([3,2])', k(3, 2))
comp('[2,3]', k(2, 3) )              # if a Kaucher interval is expected
comp('[3,2]', k(3, 2))               # if a Kaucher interval is expected
comp('k(k(1,2))', k(1, 2))           # idempotent function
comp('k([1,2], [3,4])', k(1, 4))
comp('k(k(1,2), k(3,4))', k(1, 4))     
comp('k(k(2,1), k(4,3))', k(2, 3))   # okay for improper intervals? same as env:  (k(2,1)).env( k(4,3))
comp('k(k(1,2), (3,4))', k(1, 4))
comp('k(k(1,2), [3,4])', k(1, 4))
comp('k(3.45)', k(3.45, 3.45))
comp('k([3.45])', k(3.445, 3.455))   # special cases for convenience
comp("k('3.45')", k(3.445, 3.455))
comp("k('3.45e-6')", k(3.445e-06, 3.455e-06))
comp("k(23.00,40)", k(23, 40))
comp("k('23.00',40)", k(22.995, 40))
comp("k('23.00',40.00)", k(22.995, 40.0))
comp("k('23.00','40.00')", k(22.995, 40.005))

sinput('''
Various ways to create a Kaucher interval. The colored
ones are improper.  [Press Enter]''')

###############################################################################
# %% ChatGPT example
print('\n\nExample suggested by ChatGPT')

# Example intervals
A = Kaucher(2, 4)      # proper
B = Kaucher(6, 3)      # improper

# Operations
sum_ = A.add(B)
diff = A.sub(B)
prod = A.mul(B)
quot = A.div(B)
recip = A.reciprocal()
dual_ = B.dual()

print("A (proper):", A)
print("B (improper):", B)
print("A + B:", sum_)
print("A - B:", diff)
print("A * B:", prod)
print("A / B:", quot)
print("Reciprocal of A:", recip)
print("Dual of B:", dual_)

def plot_interval(ax, interval, y, label, color):     # used by ChatGPT example
    a, b = interval.a, interval.b
    ax.plot([a, b], [y, y], marker="o", color=color, lw=3)
    ax.text((a + b)/2, y + 0.1, label, ha='center') # devil-may-care hardcoding

fig, ax = plt.subplots(figsize=(8, 5))
plot_interval(ax, A, 5, "A " + kind(A), "blue")
plot_interval(ax, B, 4, "B " + kind(B), "red")
plot_interval(ax, sum_, 3, "A + B", "green")
plot_interval(ax, diff, 2, "A - B", "purple")
plot_interval(ax, prod, 1, "A * B", "orange")
plot_interval(ax, quot, 0, "A / B", "teal")

ax.axvline(0, color="gray", linestyle="--")
ax.set_ylim(-1, 6)
ax.set_title("Kaucher interval arithmetic: proper and improper intervals")
ax.set_xlabel("Real number line")
ax.set_yticks([])
plt.grid(True)
plt.tight_layout()
plt.show()
sinput('\nThese examples illustrate Kaucher arithmetic. [Press Enter]')

###############################################################################
# %% Vladik's inner bound justification
print("\n\nVladik's inner bound justification")

print("""
Kreinovich et al. note that Moore's naive interval 
arithmetic yields [-1,1] for the expression x-x^2 
when x is [0,1], which is obviously way too wide.  
They seem to suggest that evaluation in Kaucher 
arithmetic would be better using the expression 

    x - dual(x * x) 

which yields zero.  I may be missing something, 
but this answer seems clearly wrong too. Brute 
force calculations using 

    many = 20000;  m=math.inf;  M=-m; 
    for i in range(many) : 
        x = i / (many-1)
        d = x - x * x
        if d < m : m = d
        if M < d : M = d
    print([m,M])

demonstrate the values are actually across the 
interval [0, 0.25].
""")

x = k(0,1)
x - x * x              # [-1,1] traditional answer without reducing repetitions
x - dual(x * x)        # 0;  see bottom of page 122 of Kreinovich et al. (1996)
 
###############################################################################
# %% Inequality examples
print('\n\nExamples with inequalities')

A = Kaucher(1, 4)
B = Kaucher(3, 5)
C = Kaucher(6, 2)  # Improper intervals
D = Kaucher(5, 2)  # try [5,2]
print('\nA =',A)
print('B =',B)
print('C =',C)  
print('D =',D)   

print('Proper interval comparisons')
print("A < B:", A < B)    # True
print("A <= B:", A <= B)  # True
print("A > B:", A > B)    # False
print("A >= B:", A >= B)  # False
print("A == B:", A == B)  # False
print("A != B:", A != B)  # True

print('Mixed interval comparisons')
print("A < C:", A < C)    # False
print("A <= C:", A <= C)  # False
print("A > C:", A > C)    # False
print("A >= C:", A >= C)  # False
print("A == C:", A == C)  # False
print("A != C:", A != C)  # True

print('Improper interval comparisons')
print("D < C:", D < C)    # False
print("D <= C:", D <= C)  # True
print("D > C:", D > C)    # False
print("D >= C:", D >= C)  # False
print("D == C:", D == C)  # False
print("D != C:", D != C)  # True

sinput('\nConsider these comparison examples tentative; they may be wrong.')

# Wang, Shary (?) and Maraschin et al. all agree that <= is defined by
#
#   [x0,x1] <= [y0,y1]  <==>  (x0 <= y0) and (x1 <= y1).
#
# ChatGPT says that, for proper intervals, comparisons use the lower and upper 
# bounds, but, for improper intervals, the comparisons aren’t defined (the 
# logic might be reversed depending on application-specific semantics), so it
# suggests returning False for these comparisons.
#
# Scott thinks all of these inequalities, even the ones for proper intervals,
# may be wrong under our model that intervals represent statements about reals.


    # # Moore intervals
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

    # # Moore and Kaucher inverted intervals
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

    # # Kaucher inverted intervals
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
    
    # Scott says the ChatGPT inequality formulas are NOT correct, even  
    # for proper intervals. For instance, when 
    #   A = [1, 4]
    #   B = [3, 5]
    # the inequality A < B should evaluate to the dunno interval [0,1], but 
    # ChatGPT's code says it is True.
    #
    # def __lt__(self, other):  # suggested by ChatGPT
    #     """Less than or equal: A < B"""
    #     if self.is_proper() and other.is_proper():
    #         return self.b < other.a
    #     return False  # Improper intervals are not directly comparable

    # Wang (2010) emphasizes    
    #   p1 ≤ p2 ⇔ p1 + p3 ≤ p2 + p3
    #   p1 ⊆ p2 ⇔ p1 + p3 ⊆ p2 + p3
    #   p1 ≤ p2 ⇔ p1p3 ≤ p2p3
    #   p1 ⊆ p2 ⇔ p1p3 ⊆ p2p3

###############################################################################
# %% Thermostat example
print('\n\nThermostat example')

sinput('\nLet us consider an example with a home thermostat\nsuggested by Maraschin et al.')
qhc = k(26300, 24100)  # W
rth = k(0.001, 0.01)  # K per W
s = k(5e6,6e6)  # J per K
deltat = k(120,120)  # s
tink = k(18.0, 18.1)  # K
tinkp1 = k(18.7, 18.2)  # K
toutk = k(17,20)  # K
phc = (tink-toutk)/rth + (tinkp1 - tink) * s / deltat  # J per s

print('    qhc = k(26300, 24100)     W')
print('    rth = k(0.001, 0.01)      K per W')
print('    s = k(5e6,6e6)            J per K')
print('    deltat = k(120,120)       s')
print('    tink = k(18.0, 18.1)      K')
print('    tinkp1 = k(18.7, 18.2)    K')
print('    toutk = k(17,20)          K   THIS VALUE NOT SUPPLIED')
print('    phc = (tink-toutk)/rth+(tinkp1-tink)*s/deltat  # J per s')
print('\nMaraschin et al. say phc should be',qhc)   # k(26300, 24100) W
print('but, guessing the input for toutk, we computed',phc.__round__(2))   # k(6333.33, 31100) J per s = W

###############################################################################
# %% Stochastic search 
sinput('\nA stochastic search for a better toutk yields...')
D = math.inf
plt.plot(qhc[0],qhc[1],'ro')
aim = phc
print('  distance            toutk             phc')
def o(a,fmt='>20') : return format(str(a),fmt)
for _ in range(10000):
    toutk = randk(1,255,True)
    phc = (tink-toutk)/rth + (tinkp1 - tink) * s / deltat
    d = k.dist(phc,qhc)
    if (d < D):
        #plt.plot([toutk[0],phc[0]],[toutk[1],phc[1]],'-')
        plt.plot([aim[0],phc[0]],[aim[1],phc[1]],'-')
        plt.text(phc[0],phc[1],str(_))
        print(o(round(D,2),'>10'),o(round(toutk)),o(round(phc)))	
        best = toutk
        aim = phc
        D = d
print('\nbest toutk',best)
print('achieves ',aim)
print('it should be',qhc)   # k(26300, 24100) W
print('distance is',D)
plt.show()

# Results of a previous search:
# Best toutk = [4.2484746, 4.8226865]
# It yields phc = [26317, 23851]
# which should be [26300, 24100]

###############################################################################
# %% Tighten the stochastic search
sinput('\nWe can tighten the stochastic search for a better toutk.\n[Press Enter]')

plt.plot(qhc[0],qhc[1],'ro')
m = best[0] / 4
M = best[1] * 4
for _ in range(10000):
    toutk = randk(m,M,True)
    phc = (tink-toutk)/rth + (tinkp1 - tink) * s / deltat
    d = k.dist(phc,qhc)
    if (d < D):
        #plt.plot([toutk[0],phc[0]],[toutk[1],phc[1]],'-')
        plt.plot([aim[0],phc[0]],[aim[1],phc[1]],'-')
        plt.text(phc[0],phc[1],str(_))
        print(round(D,2),round(toutk),round(phc))
        best = toutk
        aim = phc
        D = d
print('best toutk',best)
print('achieves ',aim)
print('it should be',qhc)   # k(26300, 24100) W
print('a distance of',D)
plt.show()
print('\nIt looks like toutk should be about '+best.__round__().__str__()+'.')

###############################################################################
# %% One more time
sinput('\nTighten one more time. [Press Enter]')
plt.plot(qhc[0],qhc[1],'ro')
m = best[0] / 4
M = best[1] * 4
for _ in range(10000):
    toutk = randk(m,M,True)
    phc = (tink-toutk)/rth + (tinkp1 - tink) * s / deltat
    d = k.dist(phc,qhc)
    if (d < D):
        #plt.plot([toutk[0],phc[0]],[toutk[1],phc[1]],'-')
        plt.plot([aim[0],phc[0]],[aim[1],phc[1]],'-')
        plt.text(phc[0],phc[1],str(_))
        print(round(D,2),round(toutk),round(phc))
        best = toutk
        aim = phc
        D = d
print('best toutk',best)
print('achieves ',aim)
print('it should be',qhc)   # k(26300, 24100) W
print('a distance of',D)
plt.show()
print('\nMaraschin et al. do not specify the value of the (Moore)\ninterval toutk, but our stochastic search for its value\nsuggests it should be about '+best.__round__().__str__()+'.')

toutk = k(4,5)
phc = (tink-toutk)/rth + (tinkp1 - tink) * s / deltat
print('\nHow well does toutk=[4,5] fit?  It yields a value for phc of') 
print(phc)
sinput('which is a distance of '+str(k.dist(phc,qhc))+' from the target.')

##############################################################################
# %% Infrastructure consistency checks (should make no output)
print('\n\nInfrastructure consistency checks (should make no output)\n')

def out(w,wide=9, L=True) :
    if isinstance(w,(float,int)) : return ('{0: <'+str(wide)+'}').format(w)    
    if L : s = ('{0: <'+str(wide)+'}').format(w.colorless())   
    else : s = ('{0: >'+str(wide)+'}').format(w.colorless())   
    if Kaucher.colorized and (not Kaucher.is_proper(w)) : s = Kaucher.color + s + Kaucher.colorend
    return s 

def seq(start,stop,many=101) :
    return [start + i*(stop-start)/(many-1) for i in range(many)]

def kaxes(x1=-100,y1=-100,x2=100,y2=100, diag=':',c='xkcd:light grey'):
    plt.plot([x1,x2,0,0,0], [0,0,0,y1,y2], 'k-')
    #plt.plot([x1,x2], [y1,y2], diag, c=c)
    m = max(x1,y1);  M = min(x2,y2)
    plt.plot([m,M], [m,M], diag, c=c)
    
def kpoint(c,par='o',lab=''):
    c = Kaucher(c)     # might be: if not isinstance(c,Kaucher): c = Kaucher(c)
    plt.plot(c[0],c[1],par)
    if not lab=='' : plt.text(c[0],c[1],lab)
    
def ktriangle(a,b,c,part='-',parc='o',al='',bl='',cl=''): # not a-one, but a-el
    x = [a[0],b[0],c[0],a[0]]
    y = [a[1],b[1],c[1],a[1]]
    plt.plot(x,y,part)
    plt.plot(c[0],c[1],parc)
    if not al=='' : plt.text(a[0],a[1],al)
    if not bl=='' : plt.text(b[0],b[1],bl)
    if not cl=='' : plt.text(c[0],c[1],cl)

def spot(K):   
    x, X = K.a, K.b
    xP = (0 <= x) and (0 <= X)
#    xZ = (x <= 0) and (0 <= X)     #####################################
#    xN = (0 <= -X) and (0 <= -x)   #####################################
#    xD = (X <= 0) and (0 <= x)     #####################################
    xZ = (x < 0) and (0 <= X)
    xN = (0 < -X) and (0 < -x)
    xD = (X < 0) and (0 <= x) 
    P = ['','P']
    Z = ['','Z']
    N = ['','N']
    D = ['','D']
    ##xD = not xD       # the trap works
    s = P[xP] + Z[xZ] + N[xN] + D[xD]; s = s.strip()
    if (1 < len(s)): print(K,'is',s)
    return(s)
# under the commented definitions above,
#   k(0,-13) was both ND
#   k(0, 12) was both PZ
#   k(-12, 0) was both ZN
#   k(23, 0) was both PD
s = spot(k(0,-13))
s = spot(k(0,12))
s = spot(k(-12,0))
s = spot(k(23, 0)) 
for _ in range(10000): s = spot(randintk(-100))   # should not print any errors
sinput('Checks are all successful if no errors have been displayed.')

###############################################################################
# %% Directed rounding
print('\n\nDirected rounding')

def directrounds(a,b,prec=8) :
    K = k(a,b)
    Ki = K.rin(prec)
    Ko = K.rout(prec)
    print('\tinput', K)          
    print('\touter', Ko)   
    print('\tinner', Ki)
    print('Oops...inner is not inside outer!' if not Ko.contains(Ki) else '')
    K = k(b,a) # now do the dual Kaucher interval
    Ki = K.rin(prec)
    Ko = K.rout(prec)
    print('\tinput', K)          
    print('\touter', Ko)   
    print('\tinner', Ki)
    print('Oops...inner is not inside outer!' if not Ko.contains(Ki) else '')

a =   1/3;  b =  2/3;  directrounds(a,b) # 333bar, 666bar [ending of the Beast]
a =   2/3;  b = 16/3;  directrounds(a,b) # swap 333bar and 666bar endings
a =  -1/3;  b =  2/3;  directrounds(a,b) # straddle zero
a =  -2/3;  b =  1/3;  directrounds(a,b) 
a = -10/3;  b = -2/3;  directrounds(a,b) # negative
a =  -2/3;  b = -1/3;  directrounds(a,b) 

sinput('Keep in mind that inward-directed rounding is normally \nonly needed for backcalculations.')

# # directed rounding for interval endpoints specified as scalars
#
# from decimal import localcontext, Decimal, ROUND_FLOOR, ROUND_CEILING
#
# def rout(a,b,prec=None) : 
#     with localcontext() as ctx:
#         if not prec is None : ctx.prec = prec
#         ctx.rounding = ROUND_FLOOR          # round towards -Inf
#         c0 = +Decimal(a)                    # the + is required
#         ctx.rounding = ROUND_CEILING        # round towards Inf
#         c1 = +Decimal(b)                    # the + is required
#     return [float(str(c0)),float(str(c1))]
#        
# def rin(a,b,prec=None) :    
#     with localcontext() as ctx:
#         if not prec is None : ctx.prec = prec
#         ctx.rounding = ROUND_CEILING        # round towards Inf
#         c0 = +Decimal(a)                    # the + is required
#         ctx.rounding = ROUND_FLOOR          # round towards -Inf
#         c1 = +Decimal(b)                    # the + is required
#     return [float(str(c0)),float(str(c1))]      
#        
# a = 2/3 
# b = 16/3 
# print('\ninput', [a,b])     # input [0.6666666666666666, 5.333333333333333]
# print('outer', rout(a,b))   # outer [0.666666666, 5.33333334]
# print('inner', rin(a,b))    # inner [0.666666667, 5.33333333]
#
# a = 1/3
# b = 2/3 
# print('\ninput', [a,b])     # input [0.3333333333333333, 0.6666666666666666]
# print('outer', rout(a,b))   # outer [0.333333333, 0.666666667]
# print('inner', rin(a,b))    # inner [0.333333334, 0.666666666]

# N.B. these are only print-time rounding functions.  By themselves they cannot 
# ensure that no deep rounding errors can affect the calculations.  Python will 
# still stupidly evaluate .3 + .3 + .3 as 0.8999999999999999 rather than 0.9, 
# and it will evaluate the modulo function 10 % .1 as 0.09999999999999945 even 
# though mathematically it should be zero!  Interval analysis was originally 
# conceived as a way to rigorously handle machine roundoff error, although it 
# is rarely used for this today.  It should be possible to avoid roundoff error
# by scrupulously and directly controlling the computer processor's rounding 
# flags throughout the calculations.  This would likely require redefining all 
# of the functions in the class along the lines of this model:
#
#    def add(self,other):
#        ROUNDING = ROUND_TOWARD_NEGATIVE_INFINITY
#        a = self.a + other.a
#        ROUNDING = ROUND_TOWARD_POSITIVE_INFINITY
#        b = self.b + other.b
#        ROUNDING = DEFAULT_ROUNDING
#        return Kaucher(a,b)
#
# See https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html.

##############################################################################
# %% Semantic interpretation of interval calculations
print('\n\nSemantic interpretation of interval calculations')

sinput("""
Calculations involving Kaucher intervals have various
semantic interpretations.  For instance, when proper 
intervals A and B are added together to compute C: 

    A + B = C

as in the calculation     

    [2,3] + [5,7] = [7,10]

the interpretation of this equation is
    
    For all possible A values in their specified range, 
    and for all B values in their specified range, the 
    C-value given by A+B in somewhere in C's specified 
    range.

Using mathematical notation, we can symbolize this as  

    ∀A, ∀B, ∃C
    
It might be helpful to think of ∀ as meaning 'for all',
'for every', or perhaps 'everywhere in', and think of 
∃ as meaning 'there is a', 'for some' or 'somewhere in'.""")

##############################################################################
# %% Semantics with inverted intervals
print('\n\nSemantics with inverted intervals')

sinput("""
If B is replaced by an improper interval, say its dual, 
the addition yields a different result, and the semantic
interpretation of the equation changes.

    A + B = C
    
evaluates to    
    
    [2,3] + """+str(k([7,5]))+' = '+str(k([9, 8]))+"""
    
Note that the calculated C is now an improper interval.
In this case, the equation means

    For all possible A values, there is some value B 
    between the two endpoints given for B, that will
    yield every possible value of C within its range.
    
Symbolically, this is
    
    ∀A, ∃B, ∀C
""")
    
##############################################################################
# %% Semantics depends on the values 
sinput("""    
If, instead, the (tighter) addend A is replaced by  
an improper interval that is its dual, the numerical 
result and semantics of the equation change again.

    A + B = C
    
now becomes
    
    """+str(k([3,2]))+""" + [2,7] = [5, 9]
    
yielding a proper interval with the interpretation

    For every possible B value within its range, 
    there is some A value and some C value within 
    their respective ranges, for which A + B = C.

Symbolically, this is
    
    ∃A, ∀B, ∃C
""")

if not k(2,3) + k(5,7) == k(7, 10) : print('Problem ~~~~~~~~~~')
if not k(2,3) + k(7,5) == k(9, 8) : print('Problem @@@@@@@@@@@@')
if not k(3,2) + k(2,7) == k(5, 9) : print('Problem %%%%%%%%%%%%')

###############################################################################
# %% Interpretations of Kaucher equations
print('\n\nInterpretations of Kaucher equations')

print("""
The semantic interpretations of equations with Kaucher 
intervals can be demonstrated in Monte Carlo simulations.""")

import random

many = 10000
def runif(many,m=0,M=1) :
    return [random.random() * (M-m) + m for _ in range(many)]

def pr(A,B,C,msg='',op='+',eq='=') : print('\n',A,op,B,eq,C,'     ',msg)

# Wang's four equations, plus two extra if the operation is not commutative
#
#     A   +    B   =   C
#  [2, 3] + [2, 4] = [4, 7]       # ∀A ∀B ∃C   W1    (forward tolerance)
#  [2, 3] + [4, 2] = [6, 5]       # ∀A ∃B ∀C   W2    (control B to paint C)
#  [3, 2] + [2, 4] = [5, 6]       # ∃A ∀B ∃C   W3    (control A to respect C)
#  [3, 2] + [4, 2] = [7, 4]       # ∃A ∃B ∀C   W4    (control A&B to paint C)
#  [4, 1] + [4, 6] = [8, 7]       # ∃A ∀B ∀C   W5 22 (control A to paint C)
#  [2, 5] + [2, 1] = [4, 6]       # ∀A ∃B ∃C   W6 33 (control B to respect C)
 
# W1:  forward calculation with proper intervals
A=k(2,3); B=k(2,4); C=A + B;     pr(A,B,C,'# ∀A ∀B ∃C \t(W1)')   # [2,3] + [2,4] = [4,7]  
# ∀A  ∀B  ∃C
aa = runif(many,A[0],A[1])
bb = runif(many,B[0],B[1])
c = [a + b for a,b in zip(aa,bb)]
print('Check that C =',C,'∋',k(min(c), max(c)))    # [4,7]

# W2:  what should we call this calculation?
A=k(2,3); B = k(4,2); C=k(6,5);   pr(A,B,C,'# ∀A ∃B ∀C \t(W2) [see next example]') 
# ∀A  ∃B  ∀C 
aa = runif(many,A[0],A[1]); 
cc = runif(many,C[0],C[1]); 
b = [c - a for a,c in zip(aa,cc)]
print('Check that B =',B,'∋',k(min(b), max(b)))    # [2.1, 3.6]
# are there (c,a) pairs that give 2 and 4?  Yes, 5-3 is 2, and 6-2 is 4

# W6 (33):  same as previous, but C is proper because A is wider than B
A=k(1,4); B=k(6,4); C=k(7,8);   pr(A,B,C,'# ∀A ∃B ∀C  \t(W6 33)') 
# ∀A  ∃B  ∃C      # does this seem right?  ...because C is proper
aa = runif(many,A[0],A[1])
c1 = C[1];  c0 = C[0]        
# need any b such that c0 <= a + b <= c1
# c0-a <= b <= c1-a
c0a = [c0 - a for a in aa]
c1a = [c1 - a for a in aa]
b0 = max([min(_) for _ in zip(c0a,c1a)])
b1 = min([max(_) for _ in zip(c0a,c1a)])
print('Check that B =',B,'∋',k(b0,b1))    # [6,4]

# W3:  this is, I think, exactly the same as the previous, because of the commutativity of addition (i.e., swap A and B)
A=k(3,2); B=k(2,4); C=k(5,6);    pr(A,B,C,'# ∃A ∀B ∃C  \t(W3)') 
# ∀A  ∃B  ∃C      # does this seem right?  ...because C is proper
bb = runif(many,B[0],B[1])
c1 = C[1];  c0 = C[0]        
# need any a such that c0 <= a + b <= c1
# c0-b <= a <= c1-b
c0b = [c0 - b for b in bb]
c1b = [c1 - b for b in bb]
a0 = max([min(_) for _ in zip(c0b,c1b)])
a1 = min([max(_) for _ in zip(c0b,c1b)])
print('Check that A =',A,'∋',k(a0,a1))    # [3,2]

# W4:  all three intervals are inverted, so is it dual to equation W1?
A=k(3,2); B=k(4,2); C=k(7,4);    pr(A,B,C,'# ∃A ∃B ∀C  \t(W4)') 
# ∃A  ∃B  ∀C  
cc = runif(many,C[0],C[1])
a1 = A[1];  a0 = A[0]        
b1 = B[1];  b0 = B[0]        
# need any pair a,b such that c0 <= a + b <= c1
# c0-a <= b <= c1-a
#########################################
# Not sure how to simulate this problem.
# Maybe just do tests on A and B in turn?
#########################################
ca0 = [c - a0 for c in cc]
ca1 = [c - a1 for c in cc]
b0 = max([min(_) for _ in zip(ca0,ca1)])
b1 = min([max(_) for _ in zip(ca0,ca1)])
#
cb0 = [c - b0 for c in cc]
cb1 = [c - b1 for c in cc]
a0 = max([min(_) for _ in zip(cb0,cb1)])
a1 = min([max(_) for _ in zip(cb0,cb1)])
#########################################
#########################################
# I think both A and B need to be checked, don't they?
print('Check that A =',A,'∋',k(a0,a1))    # [3, 2]
print('Check that B =',B,'∋',k(b0,b1))    # [3.999999, 2.00000]

# W5 (22):  can we call this calculation 'painting C'?
A=k(4,2); B = k(2,3); C=k(6,5);   pr(A,B,C,'# ∃A ∀B ∀C \t(W5 22)') 
# ∃A  ∀B  ∀C 
bb = runif(many,B[0],B[1]); 
cc = runif(many,C[0],C[1]); 
a = [c - b for b,c in zip(bb,cc)]
print('Check that A =',A,'∋',k(min(a), max(a)))    # 
# are there (c,b) pairs that give 2 and 4?  Yes, 5-3 is 2, and 6-2 is 4

# analogous simulations for the tolerance and control solutions

# W1:  tolerance is just the same as the first example
# # tolerance backcalculation (backcalculation yielding a proper solution)
# A=k(2,3); C=k(4,7); B=C-dual(A); pr(A,B,C,'# ∀A ∀B ∃C \t(W1)') # [2,3] + [2,4] = [4,7]  # tolerance
# # ∀A  ∀B  ∃C     
# a = runif(many,A[0],A[1])
# b = runif(many,B[0],B[1])
# c = a + b
# print('Check that C =',C,'=',k(min(c), max(c)))    # [2,4]

# W6 (33):  control is the same as another equation (but B rather than A is inverted)
# control backcalculation (backcalculation yielding an improper solution)
A=k(2,5); C=k(4,6); B=C-dual(A); pr(A,B,C,'# ∀A ∃B ∃C \t(W6 (33))')   # [2,1] + [2,5] = [4,6]
# ∀A  ∃B  ∃C
aa = runif(many,A[0],A[1])
c1 = C[1];  c0 = C[0]       
# need any b such that c0 <= a + b <= c1
# c0-a <= b <= c1-a
c0a = [c0 - a for a in aa]
c1a = [c1 - a for a in aa]
b0 = max([min(_) for _ in zip(c0a,c1a)])
b1 = min([max(_) for _ in zip(c0a,c1a)])
print('Check that B =',B,'∋',k(b0,b1))    # [1.9999, 1.000]

# Each triplet must have at least one of the two existential quantifiers.  
sinput("""
You cannot have ∃∃∃ or ∀∀∀, but otherwise all combinations 
are possible. Thus, there are six possible assemblies:
            ∀∃∃      ∃∀∃      ∃∃∀  
            ∃∀∀      ∀∃∀      ∀∀∃  """)
    
# I guess there are six of them in general, but ∀∃∃ 
# is the same as ∃∀∃, and ∃∀∀ is the same as ∀∃∀,
# because of the commutativity of addition.  So there 
# are just four for commutative operations such as 
# addition, multiplication, conjunction, disjunction, 
# minimum, maximum, etc.

###############################################################################
# %% Backcalculations
print('\n\nBackcalculations')

sinput("""
If the equation A + B = C relates intervals A, B and 
C, we can quantitatively estimate the interval B from 
information about A and C in several different ways.  
One important way is asking what are the permissible 
values of B that will ensure that, when added to 
uncertain values A, the resulting C values are within 
the prescribed bounds for C.  Computing these limits 
on B is called a backcalculation, and the formula 

    [A0, A1] + [B0, B1] = [C0, C1] 

(where 0 and 1 denote the left and right endpoints of  
an interval) implies the backcalculation

    [B0, B1] = [C0-A0, C1-A1]           

which is completely different from the traditional 
interval subtraction 

    C - A = [C0-A1, C1-A0]           

which will always be wider.  Backcalculation guarantees

    [A0, A1] + [B0, B1] ∈ [C0, C1] 

meaning that, whatever the value of A might be between 
A0 and A1, and whatever the value of B might be between 
B0 and B1, the sum C = A + B will surely fall within 
C0 and C1.""")

###############################################################################
# %% Computing a backcalculations with the Kaucher library

print("""
To backcalculate B using the Kaucher library, use 

    C - dual(A)

This Kaucher library also allows you to write the 
calculation as C - A.dual() or even C - ~A. For example, 

    A = k(4,5)               
    C = k(10,15)               
    B = C - dual(A)   # k(6, 10)

Check it by putting the result B back into the original 
equation.  In this case

    A + B

evaluates to [10, 15], as required.""")

sinput('\nThe next examples expand on backcalculations.')

###############################################################################
# %% Rigorous backcalculations
print('\n\nRigorous backcalculations')

print("""
If you want the computed result to be mathematically 
rigorous, be sure to use inward-directed rounding on 
the result such as with an expression

    (C - dual(A)).rin()

For example, suppose

    A = k(4/3, 5/3)
    C = k(2, 7)
    
then     
    
    B = (C - dual(A)).rin()  # inward, NOT outward

yields k(0.666666667, 5.33333333), and A+B evaluates 
to k(2.0000000003333334, 6.999999996666667) which is 
inside the constraints on C.

In contrast, the wrong approach of outward rounding

    B = (C - dual(A)).rout()

yields B = k(0.666666666, 5.33333334) which, used 
inside A+B, evaluates to k(1.9999999993333333, 
7.000000006666667) which is outside the bounds on C.""")
    
sinput('\nTwo kinds of outputs can come from backcalculations.')

needswork = """
# Leslie confirms that Maraschin et al. are applying outward-directed rounding 
# universally in their KaucherPy library.  This is a mistake.  Backcalculation 
# requires inward-directed rounding.  Maraschin et al. cryptically say
# 
#      "The rounded operation about two interval-values [x] =[x0, x1] 
#      and [y] = [y0, y1] is [x0, x1] ◇ [y0, y1] => ◇([x, x] ∘ [y, y]), 
#      for ∘ in {+,-,,*, /}, with 0 not in [y0, y0] for ∘ = /.  This 
#      maintains the system integrity, but also conforms to the arithmetic 
#      interval definition over space □ℝ."
# 

a = [4/3, 5/3];              a0 = a[0]; a1 = a[1]
c = [2, 7];                  c0 = c[0]; c1 = c[1]
b = [c0-a0, c1-a1]           # [2−4/3, 7−5/3] = [ 2/3, 16/3]
print(b)                     # [0.66666666, 5.33333333] infintely many decimals
print([a[0]+b[0],a[1]+b[1]]) # [2, 7] is correct

# the wrong way to round
[A+B for A,B in zip(a,b)]    # a + b = [ 2, 7] 
B = rout(b[0],b[1])          # outward-directed rounding
print(B,'@@@@@@@@@@')        # [ 0.6666, 5.3334] is wrong because
print([a[0]+B[0],a[1]+B[1]]) # [ 1.9999, 7.0001] is too fat

# the way it's handled in Maraschin et al.'s KaucherPy (which is the SAME way!)
# b = c - dual(a)
da = [a1, a0]                # [1.6666666666666667, 1.3333333333333333]
b0 = c0 - da[1]              # 0.6666666666666667
b1 = c1 - da[0]              # 5.333333333333333
b = rout(b0,b1)              # [0.666666666, 5.33333334]
print(b,'#########')         # [0.666666666, 5.33333334] is wrong because
print([a0+b[0],a1+b[1]])     # [1.9999999993333333, 7.000000006666667] too fat

# Scott's Kaucher class *appears* to work, but it's using default rounding 
# without any direction at all which would be wrong when applied to problems 
# that swap the 333bar and 666bar endpoints
a = Kaucher(a)               # k(1.3333333333333333, 1.6666666666666667)
c = Kaucher(c)               # k(2, 7)
b = c - dual(a)              # k(0.6666666666666667, 5.333333333333333)
print(b)                     # [0.6666666666666667, 5.333333333333333]
print(a + b)                 # [2.0, 7.0]

# For example, we'll change the interval a so it's of the form [666bar, 333bar]

a = [2/3, 4/3];              # [0.6666666666666666, 1.3333333333333333]

# WTF?  Well, maybe Python's unique, but most computer systesms say that 2/3 is
# 0.666...6667.  This fraction of the Beast rounds to end in the digit 7!
# https://www.reddit.com/r/NoStupidQuestions/comments/ilr955/why_is_23_get_rounded_up_to_667_when_decimal_but/#:~:text=Depends%20on%20how%20many%20significant,the%20last%20digit%20is%207.
# When asked "what is 2/3" Google says it's 0.66666666666. Am I on crazy pills?

# Let's try to force Python to do the right thing
a = [2.000000000000001/3,4/3]# [0.666666666666667, 1.3333333333333333]

c = [2, 7];                  
a = Kaucher(a)               # k(0.6666666666666667, 1.3333333333333333)
c = Kaucher(c)               # k(2, 7)
b = c - dual(a)              # k(1.3333333333333333, 5.666666666666667)
print(b)                     # [1.3333333333333333, 5.666666666666667]
print(a + b)                 # [2.0, 7.0]

# Dammit!  It still *seems* to work, but it isn't really, is it?  This can't
# generally work to just ignore 

dp = 8

a = [round(2/3,dp), round(4/3,dp)];              # [0.66666667, 1.33333333]
c = [2, 7];                  
a = Kaucher(a)               # k(0.66666667, 1.33333333)
c = Kaucher(c)               # k(2, 7)
b = c - dual(a)              # k(1.3333333333333333, 5.666666666666667)
print(b)                     # k(1.3333333299999999, 5.66666667)
print(a + b)                 # [2.0, 7.0]

# I DON'T KNOW WHAT TO TELL YOU! I feel sure that not using any rounding is not 
# the correct strategy, but I don't currently know a numerical example using 
# this Kaucher library that shows this to be so.
# 
# I can't believe this is an issue, but Python is definitely not serving us
# floating-point realness here.  You can see the weirdness by evaluating 
# 
#     for i in range(20) : print(round(2/3,i))
# 
# Evaluating 2/3 in Python yields 0.6666666666666666, and I think I know why 
# we get the final 6.  Rounding interacts with the precision of the internal 
# floating point representation.  If you evaluate
# 
#     print(format(Decimal(2/3),'.20f'))
#     
# you'll get the result
#     __________________ ___
#     0.66666666666666662966
# 
# It's rounding correctly, it's just that the internal 64-bit representation 
# says there's a 2 or 3 there and not a 6.
"""

##############################################################################
# %% Tolerance versus control backcalculations
print('\n\nTolerance versus control backcalculations')

def ac(A,C) : 
    print('\nWhen A =',A,'and C = '+str(C)+', the backcalculation \nB = C - dual(A) yields',C-~A)
    if not C == A+(C-~A) : print('  Error: the sum',A+(C-~A), 'does not equal C')

ac(k(10,20), k(30,46))  # [20, 26]
ac(k(10,25), k(30,44))  # [20, 19]

sinput("""
If the computed interval for B is proper, it means that, 
so long as the actual B value is within this interval, 
constraints on the sum specified by C will be satisfied.
Analysts call such a result a "tolerance solution" 
because we can tolerate any values of B in this range 
without violating the constraints.

If B is improper (and shown in purple), it means that 
there are no automatically permissible values of B that 
can be tolerated. The endpoints computed for B describe 
the range of B values that would need to engineered as 
a function of the value of A that might arise.  Such a 
result is called a "control solution". So long as a 
control system can be engineered that (i) measures the 
value of A at any moment, and (ii) sets a value of B 
to be some value within the specified range so that 
A+B is inside C, this system can ensure that the 
constraints of C are never violated.

Every backcalculation of an interval equation with
proper intervals will yield either a tolerance 
solution or a control solution.""")

###############################################################################
# %% Semantic interpretation of backcalculations
print('\n\nSemantic interpretation of backcalculations')

sinput("""
The interpretation of the tolerance backcalculation is 
    
    For all A values in their specified range, and for 
    all B values in their specified range, there is a 
    C value in its specified range.

Using mathematical notation, we can symbolize this as  

    ∀A, ∀B, ∃C

where the three values are in their respective ranges.

In contrast, control solutions have the interpretation 

    ∀A, ∃B, ∃C

That is, given any value of A, there's some B that'll 
put the sum A+B at some value C inside the constraints.""")

##############################################################################
# %% Other kinds of backcalculations
print('\n\nOther kinds of backcalculations')

# starting with improper intervals
ac(~k(10,20),  k(30,46))  # B = [10,36]
ac( k(10,20), ~k(30,46))  # B = [36,10]
ac(~k(10,20), ~k(30,46))  # B = [26,20]

ac(~k(10,25),  k(30,44))  # B = [5,34]
ac( k(10,25), ~k(30,44))  # B = [34,5]
ac(~k(10,25), ~k(30,44))  # B = [19,20]

sinput("""
The Kaucher arithmetic is closed with respect to back-
calculation, so we can use backcalculation when one or 
both of the inputs A and C are improper. Of course these 
calculations have different semantic interpretations [see
below].""")

###############################################################################
# %% Interpretation of other backcalculations
print('\n\nInterpretation of other backcalculations')

print("""
The tolerance backcalculation that solves for B given 
A + B = C has the interpretation ∀A,∀B,∃C, and 
Control solutions have the interpretation ∀A,∃B,∃C.

We can also interpret various other backcalculations 
that arise in combining proper and improper intervals
using the ordinary semantic interpretations of Kaucher 
equations:
""")

def AC(A,C,msg) : 
    def lhs(x) : 
        if x.is_proper() : return '∀'
        else : return '∃'
    B = C - dual(A)
    print(A,'+',B,'=',C,'     ', lhs(A)+'A', lhs(B)+'B', lhs(dual(C))+'C  \t',msg)

AC( k(10,20),  k(30,46),'W1') # [10,20] + [20,26] = [30,46]  ∀A ∀B ∃C    W1 
AC( k(10,25),  k(30,44),'W33')# [10,25] + [20,19] = [30,44]  ∀A ∃B ∃C    W6 33

AC(~k(10,20),  k(30,46),'W3') # [20,10] + [10,36] = [30,46]  ∃A ∀B ∃C    W3
AC( k(10,20), ~k(30,46),'W2') # [10,20] + [36,10] = [46,30]  ∀A ∃B ∀C    W2
AC(~k(10,20), ~k(30,46),'W4') # [20,10] + [26,20] = [46,30]  ∃A ∃B ∀C    W4

AC(~k(10,35),  k(30,44),'W3') # [35,10] + [-5,34] = [30,44]  ∃A ∀B ∃C    W3
AC( k(10,35), ~k(30,44),'W2') # [10,25] + [34, 5] = [44,30]  ∀A ∃B ∀C    W2
AC(~k(10,25), ~k(30,44),'W22')# [25,10] + [19,20] = [44,30]  ∃A ∀B ∀C    W5 22

sinput('')

##############################################################################
# %% The six kinds of binary calculations
print('\n\nThe six kinds of binary calculations')

sinput('''
These are the four equation forms that Wang recognizes, 
plus two extra that would be different if the operation 
were not commutative.

    A   +    B   =   C
 [2, 3] + [2, 4] = [4, 7]       # ∀A ∀B ∃C   W1   (forward OR tolerance)
 [2, 3] + '''+str(k(4, 2))+' = '+str(k(6, 5))+'''       # ∀A ∃B ∀C   W2   (control B to paint C)
 '''+str(k(3, 2))+''' + [2, 4] = [5, 6]       # ∃A ∀B ∃C   W3   (control A to constrain C)
 '''+str(k(3, 2))+' + '+str(k(4, 2))+' = '+str(k(7, 4))+'''       # ∃A ∃B ∀C   W4   (control A&B to paint C)
 '''+str(k(4, 1))+' + [4, 6] = '+str(k(8, 7))+'''       # ∃A ∀B ∀C   W22  (control A to paint C)
 [2, 5] + '''+str(k(2, 1))+''' = [4, 6]       # ∀A ∃B ∃C   W33  (control B to constrain C)

For example, the meaning of the 'painting' calculation 
W2, which is ∀A ∃B ∀C, is 
   
    Whatever the value of A in its specified range, 
    we need at least the flexibility to make B have 
    any value in its range in order to be able to 
    make the sum to be any of the values specified 
    within the range of C.
''')


def backcalc(A,C) :
    return k(C[0]-A[0], C[1]-A[1])
def factor(A,C) :
    return k(C[0]/A[0], C[1]/A[1])

##############################################################################
# %% Backcalculations with other operations
print('\n\nBackcalculations with other operations')

sinput("""
The previous examples have all been defined in terms of
an addition A + B = C.  Analogous backcalculations are
possible for other models as well.  For instance, if 
we are looking for B given A * B = C, we could use

    B = C / dual(A) = [C0/A0, C1/A1] = factor(A,C)

where factor() is used in Risk Calc. For example

    # tolerance
    C=k(10,125);  A=k(2,8);  C/dual(A) == factor(A,C) == k(5.0, 15.625)

    # control
    C=k(10, 25);  A=k(2,8);  C/dual(A) == factor(A,C) == k(5.0, 3.125)    

(Because Risk Calc does not allow inverted intervals, 
its calculation of the control solution would actually 
be 1/factor(C,A) = [3.125, 5] which is the dual of the 
inverted control solution within Kaucher arithmetic.)

Because multiplication is commutative, the same strategy
can be used to find A from known C and B.  This is also
true for other commutative operations such as 

    A and B = C
    A or B = C
    minimum(A, B) = C
    maximum(A, B) = C
    env(A,B) = C          """)
    
    
# tolerance
C=k(10,125);  A=k(2,8);  
if not (C/dual(A) == factor(A,C) == k(5.0, 15.625)) :
    print('Oops, the tolerance calculation is wrong!')

# control
C=k(10, 25);  A=k(2,8);  
if not (C/dual(A) == factor(A,C) == k(5.0, 3.125)) :
    print('Oops, the control solution is wrong!')
    

##############################################################################
# %% Noncommutative backcalculations 
print('\n\nNoncommutative backcalculations')

sinput("""
Noncommutative operations such as subtraction, division,
and powers will have different formulas for finding A
and for finding B.  

    Given A - B = C
                        A = C + dual(B)      = backcalc(-B,C)
                        B = -(C-dual(A))     = -backcalc(A,C)

    Given A / B = C
                        A = C * dual(B)      = factor(1/B,C)
                        B = 1/(C/dual(A))    = 1/factor(A,C)

    Given A ^ B = C
                        A = k.exp(k.log(C)/dual(B)) = k.exp(factor(B,k.log(C)))
                        B = k.log(C)/dual(k.log(A)) = factor(k.log(A),k.log(C))

The pattern here seems to be that, if you have to move 
any variable to the other side of an equal sign, you 
must also wrap it in the dual function.

In all cases, if you are looking for C, you would simply 
evaluate the forward expression.
""")

# It might be useful to have an explicit table such as the following.
#
#                 A = C - dual(B)
# A + B = C       B = C - dual(A)
#                 C = A + B
                
#                 A = C / dual(B)                
# A * B = C       B = C / dual(A)                
#                 C = A * B
                
#                 A = C + dual(B)
# A - B = C       B = -(C-dual(A))  
#                 C = A - B
                
#                 A = C * dual(B)      
# A / B = C       B = 1/(C/dual(A)) 
#                 C = A / B

#                 A = k.exp(k.log(C) / dual(B)) 
# A ^ B = C       B = k.log(C) / dual(k.log(A))
#                 C = k.exp(k.log(A) / B) 

#                 A = ?
# minimum(A,B)=C  B = ?
#                 C = minimum(A,B)

#                 A = ?
# maximum(A,B)=C  B = ?
#                 C = maximum(A,B)
#
# This simplifies the TWO tables that were required by Risk Calc:
#
# ###############################################
# # Risk Calc table of TOLERANCE backcalculations
# A + B = C 
#                 A = backcalc(B,C)
#                 B = backcalc(A,C)      
#                 C = A + B
# A * B = C              
#                 A = factor(B,C)
#                 B = factor(A,C)
#                 C = A * B
# A - B = C                
#                 A = backcalc(-B,C)
#                 B = -backcalc(A,C)
#                 C = A - B
# A / B = C                
#                 A = factor(1/B, C)
#                 B = 1/factor(A,C)
#                 C = A / B
# A ^ B = C
#                 A = k.exp(factor(B, k.log(C)))
#                 B = factor(k.log(A), k.log(C))
#                 C = k.exp(k.log(A) * B)               
#               
# minimum(A,B)=C
#                 ?
#                 ?
#                 C = minimum(A,B)
# maximum(A,B)=C 
#                 ?
#                 ?
#                 C = maximum(A,B)
#
# #######################################################################
# # Risk Calc table of CONTROL solutions producing non-inverted intervals
# A + B = C
#                 A = -backcalc(C,B)
#                 B = -backcalc(C,A)      
#                 C = A + B
# A * B = C                
#                 A = 1/factor(C,B)
#                 B = 1/factor(C,A)
#                 C = A * B
# A - B = C                
#                 A = -backcalc(C, -B)
#                 B = backcalc(C,A)
#                 C = A - B
# A / B = C                
#                 A = 1/factor(C, 1/B)
#                 B = factor(C,A)
#                 C = A / B
# A ^ B = C 
#                 A = 1/exp(factor(B, log(C)))
#                 B = 1/factor(log(A), log(C))
#                 C = exp(log(A) * B)
# minimum(A,B)=C
#                 ?
#                 ?
#                 C = minimum(A,B)
# maximum(A,B)=C
#                 ?
#                 ?
#                 C = maximum(A,B)
#
# // I feel sure that I've worked out a backmin() function; maybe I called it invmin()
# // but NONE of the following functions seem to work!
#
# _func backmincore() _if ((_left($2)<=_left($1))&(_right($2)<=_right($1))) if (_right($1)===_right($2)) _return _env(_left($2),infinity) _else _return $2;
# _func backmaxcore() _if ((_left($1)<=_left($2))&(_right($1)<=_right($2))) if (_left($1)===_left($2)) _return _env(-infinity,_right($2)) _else _return $2;
#
# _func backminLcore() _if ((_left($2)<=_left($1))&(_right($2)<=_right($1))) if (_right($1)===_right($2)) _return _env(_left($2),1) _else _return $2;
# _func backmaxLcore() _if ((_left($1)<=_left($2))&(_right($1)<=_right($2))) if (_left($1)===_left($2)) _return _env(0,_right($2)) _else _return $2;
#
# _func backminshell() _if ((_left($2)<=_left($1))&(_right($2)<=_right($1))) if (_left($1)<_right($2)) _return _env(_left($2),infinity) _else _return $2;
# //_func backmaxshell() _if ((_left($1)<=_left($2))&(_right($1)<=_right($2))) if (_($)   _($)) _return _env(-infinity,_right($2)) _else _return $2;
#
# _func backminLshell() _if ((_left($2)<=_left($1))&(_right($2)<=_right($1))) if ($1=$2) begin; say 'yo'; _return _env(_left($2),1); end _else begin; say 'oy'; _return $2; end;
# //_func backmaxLshell() _if ((_left($1)<=_left($2))&(_right($1)<=_right($2))) if (_($)   _($)) _return _env(0,_right($2)) _else _return $2;
#
# // unand(A, C) returns bounds on an uncertain number B such that A & B could be in C
# _func unand() _if (($1 < $2)===1) _return [0,1] else _if _min($1,$2) < 1 - $1 + $2 _then _return _env(_min($1,$2), _min(1,1-$1+$2)) _else return _env(0,_min($1,$2)); 
#
# // the following test shows this formulation of unand() NEVER works!
# for i = 1 to 20 do begin
#   a = env(random, random)
#   c = env(random, random)
#   b = unand(a,c)
#   d = a & b
#   say contains(c,d), tab, a, b, d, c
#   end
# 0 	 [ 0.4027099, 0.5099488] [ 0.02441406, 1] [ 0, 0.5099488] [ 0.02441406, 0.6127625]
# 0 	 [ 0.6174621, 0.7423096] [ 0.1205749, 0.6994629] [ 0, 0.6994629] [ 0.1205749, 0.3169251]
# 0 	 [ 0.1930847, 0.3804932] [ 0.1930847, 1] [ 0, 0.3804932] [ 0.3644409, 0.6970521]
# 0 	 [ 0.9467468, 0.9555665] [ 0.1196289, 0.2547608] [ 0.06637573, 0.2547608] [ 0.1196289, 0.2015076]
# ...





# # isn't this unand
# a = randk().round(2)
# b = randk().round(2)
# c = a * b               # conjunction under independence
# bb = c / dual(a)
# cc = a * bb
# print(b,'\t\t', c)
# print(bb,'\t\t', cc)



# def unmin(a,c) :
#     if c < a : return k(c,a)
#     return k(a,math.inf)
# a = random.random()
# b = random.random()
# c = min(a,b)
# print('min(', a,',',tab,b,') =',tab,c)
# bb = unmin(a,c)
# cc = min(a,bb)
# print(b,'\t\t', c)
# print(bb,'\t\t', cc)






##############################################################################
# %% Space of Kaucher intervals
print('\n\nKaucher space of intervals')

cc = {'P':'b','D':'r','N':'g','Z':'k'}

plt.title('Kaucher space of intervals')   
kaxes(c='k')
#plt.plot([-100,100,0,0,0], [0,0,0,-100,100], 'k-')

kk = [k(0,0), k(100,0), k(0,100), k(-100,0), k(0,-100)]
for _ in range(100):
    a = randintk(-100); 
    c = cc[spot(a)]
    plt.plot(a[0],a[1],c+',')
    plt.text(a[0],a[1],spot(a),c=c)
for a in kk:
    c = cc[spot(a)]
    plt.plot(a[0],a[1],c+'.')
    plt.text(a[0],a[1],spot(a),c=c)
plt.show()

print("""
The full Kaucher space is plotted, in which each point
represents a Kaucher interval. Its x-value is the left
interval value and y-value is the right interval value.""")

sinput("""
Some intervals are labeled with a letter: P means both 
endpoints are positive. N means both are negative. 
Z means the left endpoint is negative and the right is 
positive. And D (for dual) means the left endpoint is 
positive and the right is negative. Traditional proper 
intervals are above the dotted 45-degree line; all the 
improper intervals are below the line. Scalars, which 
are degenerate intervals, are all on the 45-degree line.""")

##############################################################################
# %% Half-plane of traditinal Moore intervals
print('\n\nHalf-plane of traditional Moore intervals')
 
plt.title('Space of Moore intervals is half of the Kaucher space')
plt.plot([-100,100,0,0,0], [0,0,0,-100,100], 'k-')
kk = [k(0,0), k(100,0), k(0,100), k(-100,0), k(0,-100)]
for _ in range(100):
    a = randintk(-100,prop=True); 
    c = cc[spot(a)]
    plt.plot(a[0],a[1],c+',')
    plt.text(a[0],a[1],spot(a),c=c)
plt.show()
sinput('\nThe corresponding space of Moore intervals is a half-plane\nof the Kaucher space, with its lower bound on the diagonal \nbeing the real line.')

#############################################################################
# %% When does the semantic interpretation change 
print('\nWhen does the semantic interpretation change')

def AB(A,B,msg='') : 
    def lhs(x) : 
        if x.is_proper() : return '∀'
        else : return '∃'
    C = A + B
    if msg == '@' : msg = '(breadth of '+str(B)+' is '+str(B.breadth())+')'
    print(A,'+',B,'=','{:>6}'.format(str(C)),'   \t', lhs(A) + lhs(B) + lhs(dual(C))+'\t',msg)

print('''
The W1 and W4 paradigms are determined only by the 
propriety of the input intervals, that is, whether
they are proper or improper.
''')

print('Proper and proper always yield proper (W1: ∀∀∃)')
AB(k(1,4), k(2,3))  # k(3, 7)  ∀A ∀B ∃C
AB(k(1,4), k(2,4))  # k(3, 8)  ∀A ∀B ∃C
AB(k(1,4), k(1,4))  # k(2, 8)  ∀A ∀B ∃C
AB(k(1,4), k(0,5))  # k(1, 9)  ∀A ∀B ∃C
AB(k(1,4), k(-1,0)) # k(0, 4)  ∀A ∀B ∃C
AB(k(1,4), k(5,6))  # k(6, 10) ∀A ∀B ∃C

print('\nImproper and improper always yield improper (W4: ∃∃∀)')
AB(k(4,1), k(3,2))  # k(7, 3)  ∃A ∃B ∀C
AB(k(4,1), k(4,2))  # k(8, 3)  ∃A ∃B ∀C
AB(k(4,1), k(4,1))  # k(8, 2)  ∃A ∃B ∀C
AB(k(4,1), k(5,0))  # k(9, 1)  ∃A ∃B ∀C
AB(k(4,1), k(0,-1)) # k(4, 0)  ∃A ∃B ∀C
AB(k(4,1), k(6,5))  # k(10, 6) ∃A ∃B ∀C
sinput('')

# despite ChatGPT's assertions to the contrary, this pattern is also true for 
# multiplication

#############################################################################
# %% Interpretation can depend on numerical values
print('\nInterpretation can depend on numerical values')

print('''
For the other paradigms, the relative breadths of the 
intervals determine the interpretation of the calculation.
These examples show how the semantics shifts between W6 
and W2 (that is, from ∀∃∃ to ∀∃∀) by changing the 
breadth of one of the intervals.
''')

AB(k(1,4), k(3,2),'@')   # k(4, 6)  ∀A ∃B ∃C    W6 (33)
AB(k(1,4), k(4,2),'@')   # k(5, 6)
AB(k(1,4), k(4,1),'@')   # 5
AB(k(1,4), k(5,0),'@')   # k(6, 4)
print('')
AB(k(1,4), k(6,5),'@')   # k(7, 9)
AB(k(1,4), k(7,4),'@')   # 8        ∀A ∃B ∀C    W2
AB(k(1,4), k(7,3),'@')   # k(8, 7)
print('')
AB(k(1,4), k(-3,-4),'@') # [k(-2, 0)
AB(k(1,4), k(-1,-4),'@') # 0
AB(k(1,4), k(0,-4),'@')  # k(1, 0)
sinput('')

# is this pattern also true for multiplication?  ...yes

#############################################################################
# %% What about multiplication?
print('\nWhat about multiplication?')

def AB(A,B,msg='') : 
    def lhs(x) : 
        if x.is_proper() : return '∀'
        else : return '∃'
    C = A * B
    if msg == '@' : msg = '(breadth of '+str(B)+' is '+str(B.breadth())+')'
    print(A,'*',B,'=','{:>6}'.format(str(C)),'   \t', lhs(A) + lhs(B) + lhs(dual(C))+'\t',msg)

print('\nThe same patterns are true for multiplication.\n')

print('Proper and proper always yield proper (W1: ∀∀∃)')
AB(k(1,4), k(2,3))  # k(3, 7)  ∀A ∀B ∃C
AB(k(1,4), k(2,4))  # k(3, 8)  ∀A ∀B ∃C
AB(k(1,4), k(1,4))  # k(2, 8)  ∀A ∀B ∃C
AB(k(1,4), k(0,5))  # k(1, 9)  ∀A ∀B ∃C
AB(k(1,4), k(-1,0)) # k(0, 4)  ∀A ∀B ∃C
AB(k(1,4), k(5,6))  # k(6, 10) ∀A ∀B ∃C

print('\nImproper and improper always yield improper (W4: ∃∃∀)')
AB(k(4,1), k(3,2))  # k(7, 3)  ∃A ∃B ∀C
AB(k(4,1), k(4,2))  # k(8, 3)  ∃A ∃B ∀C
AB(k(4,1), k(4,1))  # k(8, 2)  ∃A ∃B ∀C
AB(k(4,1), k(5,0))  # k(9, 1)  ∃A ∃B ∀C
AB(k(4,1), k(0,-1)) # k(4, 0)  ∃A ∃B ∀C
AB(k(4,1), k(6,5))  # k(10, 6) ∃A ∃B ∀C

# At the prompt "is the product of two improper intervals always improper?"
# ChatGPT thinks the product k(-2,-4)*k(-3,-6) is proper.  This is not true
# using the Kaucher definition for multiplication.

for _ in range(500) :
    A = ~randintk(-100,100,True)
    B = ~randintk(-100,100,True)
    C = A * B
    if C.is_proper() : print('The product of',A,'and',B,'is the proper interval', C)

# The only exceptions found are degenerate cases such as
# "The product of [-24, -88] and 0 is the proper interval 0"
sinput('')

#############################################################################
# %% And mixed factors?
print('\nAnd mixed factors?')

def lhs(x) : 
    # if x.is_scalar() : return '∃!'
    if x.is_proper() : return '∀'
    else : return '∃'
def whichequation(A,B,C) :
    abc = lhs(A) + lhs(B) + lhs(~C)
    if   abc == '∀∀∃' : return 1, abc  #  W1      (forward tolerance)
    elif abc == '∀∃∀' : return 2, abc  #  W2      (control B to paint C)
    elif abc == '∃∀∃' : return 3, abc  #  W3      (control A to respect C)
    elif abc == '∃∃∀' : return 4, abc  #  W4      (control A&B to paint C)
    elif abc == '∃∀∀' : return 5, abc  #  W5 (22) (control A to paint C)
    elif abc == '∀∃∃' : return 6, abc  #  W6 (33) (control B to respect C)
    else : 
        # this happens when B=0; print(str(A) + ',' + str(B) + '=' + str(C) + '\t' + abc)
        return 0, abc

A = k(2,5)
kaxes(-12,-12,12,12)
plt.title('Equations arising from '+A.colorless()+'*'+'B, for various Kaucher intervals B')
for _ in range(400) :
    B = randintk(-12,12)
    C = A * B
    w, abc = whichequation(A,B,C)
    plt.text(B[0],B[1],str(w))
plt.show()
      
A = ~k(2,5)
kaxes(-12,-12,12,12)
plt.title('Equations arising from '+A.colorless()+'*'+'B, for various Kaucher intervals B')
for _ in range(400) :
    B = randintk(-12,12)
    C = A * B
    w, abc = whichequation(A,B,C)
    plt.text(B[0],B[1],str(w))
plt.show()
    
sinput('''
In multiplication (as for addition), the relative 
breadths of the intervals determine the interpretation 
of the calculation.  If A and B are both proper, 
their product is also proper of course, which 
represents the equation W1.  As the radius of B 
decreases, the interval eventually becomes a scalar, 
and thereafter becomes improper.  This is equation 
W6 so long as the product is proper.  When the radius 
of B continues to decrease to become so negative that 
the product also becomes improper, then the equation 
shifts to W2.  If A straddles zero, when B's radius 
is so negative that it also straddles zero, then the
product is zero.

There is a similar story for improper A.  As B's 
radius decreases (becomes more improper), equations 
W3 become W5 and eventually become W4.
''')

# # For proper A...
# # As B's radius decreases (becomes more improper), equations W1 -> W6(33) -> W2

# kaxes(-10,-10,10,10)
# for _ in range(5) :
#     A = randintk(-10,10,True) # proper 
#     print('')
#     #plt.pause(0.01)
#     for RB in range(120) :
#         B = midrad(2,3-RB/10)
#         C = A * B
#         bc = lhs(B) + lhs(~C)
#         lab = ''
#         if bc == '∃∃' : lab = '6' # aka W33
#         elif bc == '∀∃' : lab = '1'
#         elif bc == '∃∀' : lab = '2'
#         else : print(bc,'!!!!!!!!!!!!!')
#         print(bc,lab,'\t',A.breadth(),B.breadth(),'\t',C.breadth(), '\t', A, '*', B, '=', C)
#         plt.text(B[0],B[1],lab,ha='center',va='center')

# # For improper A...
# # As B's radius decreases (becomes more improper), equations W3 -> W5 (22) -> W4

# kaxes(-10,-10,10,10)
# for _ in range(5) :
#     A = ~randintk(-10,10,True) # proper 
#     print('')
#     #plt.pause(0.01)
#     for RB in range(120) :
#         B = midrad(2,3-RB/10)
#         C = A * B
#         bc = lhs(B) + lhs(~C)
#         lab = ''
#         if bc == '∃∃' : lab = '6' # cannot happen
#         elif bc == '∀∃' : lab = '3'
#         elif bc == '∃∀' : lab = '4'
#         elif bc == '∀∀' : lab = '22'
#         else : print(bc,'!!!!!!!!!!!!!')
#         print(bc,lab,'\t',A.breadth(),B.breadth(),'\t',C.breadth(), '\t', A, '*', B, '=', C)
#         plt.text(B[0],B[1],lab,ha='center',va='center')

##############################################################################
# %% Twelve representative Kaucher intervals 
print('\n\nTwelve representative Kaucher intervals\n')
 
Sa = k(3,5) # the first one is a Moore interval
Sb = k(0,6)
Sc = k(-3,5)
Sd = k(-5,3)
Se = k(-6,0)
Sf = k(-5,-3)
Sg = k(-3,-5)
Sh = k(0,-6)
Si = k(3,-5)
Sj = k(5,-3)
Sk = k(6,0)
Sl = k(5,3)
specialkk = [Sa,Sb,Sc,Sd,Se,Sf,Sg,Sh,Si,Sj,Sk,Sl]  
nkk = len(specialkk)

kaxes(-8,-8,8,8)
#for _ in specialkk : print(_)
for _ in specialkk : kpoint(_)
for _ in specialkk : print(_,spot(_))
plt.show()
sinput('\nConsider these '+str(nkk)+' representative Kaucher intervals\nthat span the Kaucher space.  The diagonal gray line\nis the real line of scalar (degenerate intervals).')

###############################################################################
# %% Unions (env) 
print('\n\nUnions (env)')

# ChatGPT suggested that Kaucher union could be defined as the "smallest 
# interval containing [all the scalar] endpoints, proper or improper".  It's 
# not a very interesting definition--in all the examples below it yields the 
# interval [1,7].  The examples show how the Kaucher.union function contrasts
# with this range.

def unionc(self, other):  # ChatGPT
         all_bounds = [self.a, self.b, other.a, other.b]
         return Kaucher(min(all_bounds), max(all_bounds))
     
def showunions(endpts) :
    def pair(ab,cd) : return (str(ab).replace(' ','')+' U '+str(cd).replace(' ',''))
    tb = '\t'
    for pts in endpts :
        a,b,c,d = pts
        ab = k(a,b); cd = k(c,d)
        print(tb,pair(ab,cd),tb,pair(~ab,cd),tb,pair(ab,~cd),tb,pair(~ab,~cd))
        print(tb,'   ',k.union(ab,cd),tb,tb,k.union(~ab,cd),tb,tb,k.union(ab,~cd),tb,tb,k.union(~ab,~cd))
        print(tb,'   ',unionc(ab,cd),tb,tb,unionc(~ab,cd),tb,tb,unionc(ab,~cd),tb,tb,unionc(~ab,~cd),'\n')        
    
showunions([(1,3,5,7), (1,3,2,7), (3,4,1,7)])

sinput('These are union (env) operations on some exemplar interval pairs.\nTwo answers are given for each combination.  The upper interval \nis the union as defined in the Kaucher library.  The lower interval \nis just the range of all the scalar endpoints (suggested by ChatGPT).')

###############################################################################
# %% Some more unions 
print('\n\nSome more unions (env)')

for i in specialkk:
    for j in specialkk:
        u = i.union(j) 
        print(out(i),'U',out(j), 'is', out(u),kind(u))
        if not u == i.env(j) : print('NOT THE SAME AS env() =',i.env(j))

sinput('\nThe above calculations are pairwise unions of the '+str(nkk)+'\nrepresentative intervals.\n')

# graphical depiction of unions
some = 5
for i in range(some) : 
    u = randintk(-20,20)
    w = randintk(-20,20)
    z = u.union(w)
    #z = u.intersection(w)
    ktriangle(u,w,z)
    print(out(u),'U', out(w),'=', out(z), '     ('+kind(z)+')')
plt.show()
sinput('\nThese '+str(some)+' unions are graphically depicted as triangles in \nthe Kaucher space.  The highlighted point is the union\nof the intervals at the other vertices of the triangle.')

###############################################################################
# %% Intersections (imp)
print('\n\nIntersections (imp)')

for i in specialkk:
    for j in specialkk:
        u = i.intersection(j) 
        print(out(i),'∩',out(j),'is', out(u), kind(u))
        if not u.equiv(i.imp(j)) : print('NOT THE SAME AS imp() =',i.imp(j))

sinput('\nThe above calculations are intersections of the '+str(nkk)+'\nrepresentative intervals.\n')

# graphical depictions of intersections

some = 5
for i in range(some) : 
    u = randintk(-20,20)
    w = randintk(-20,20)
    #z = u.union(w)
    z = u.intersection(w)
    ktriangle(u,w,z)
    print(out(u),'∩', out(w),'=', out(z), '     ('+kind(z)+')')
plt.show()
sinput('\nThese '+str(some)+' intersections are graphically depicted as triangles \nin the Kaucher space.  The highlighted point is the union of \nthe intervals at the other vertices of the triangle.')

#############################################################################
# %% Let's try to understand intersections and unions
print("\n\nLet's try to understand intersections and unions")

def iplot(x,  PLT=None) :
    if PLT is None : PLT = plt
    fmt = ['m-','-'][x.is_proper()]
    PLT.plot([x[0],x[0],x[1],x[1]], [0,1,1,0], fmt)

thr = 3
AA = [k(1,2), k(1,3), k(1,4)]
BB = [k(3,4), k(2,4), k(2,3)]
figure, W = plt.subplots(thr*2, thr*2, sharex=True, sharey=True)
for l in [0,1] :
    lt = l * thr    
    for j in [0,1] :
        jt = j * thr
        for i in range(thr) : 
            A = [AA[i], ~AA[i]][j % 2]
            B = [BB[i], ~BB[i]][l % 2]
            iplot(A,          PLT=W[0+lt,i+jt])
            iplot(B,          PLT=W[0+lt,i+jt])
            iplot(k.imp(A,B), PLT=W[1+lt,i+jt])
            iplot(k.env(A,B), PLT=W[2+lt,i+jt])

sinput("""\nSome examples of arithmetic intersection (imp) and union (env) operators.
Improper intervals are always shown in purple.  Inputs (A and B) are shown in 
the top row and in the fourth row.  The corresponding intersections imp(A,B) 
are show in the second and fifth rows.  The unions env(A,B) are shown below
them in the third and sixth rows.""")

#############################################################################
# %% Subsethood and containment
print('\n\nSubsethood and containment')
    
# Subsethood and its derivative properties straddles() and contains() 
# are quite interesting, and I don't have good intuition about them yet.

# Yan Wang defined subsethood in a way that makes me think that zero is in the 
# traditional proper interval [-1,1], but that zero is NOT in the improper 
# interval [1,-1].  His definition also implies that no scalar value is inside 
# any improper interval, and only improper intervals are subsets of an improper 
# interval. When I asked Yan to confirm, he said "This is an important question 
# answered in modal interval analysis. I would need to go back to read the 
# original modal interval book and papers. A simple answer I still remember now 
# is that the classical concept of *subset* is not in modal interval any more. 
# The use of subset symbols "⊂" and "⊆" is purely algebric in the lattice 
# structures, and they are not classical concepts of subsets particularly if 
# improper intervals are involved. We would need to convert them to proper 
# intervals before using the classical concepts of subsets."

def cons(s):
    ss = '{:<24}'.format(s)
    b = k(3,5);  ss += '{:>13}'.format(str(eval(s))) # proper
    b = k(5,3);  ss += '{:>13}'.format(str(eval(s))) # improper
    b = k(0,5);  ss += '{:>13}'.format(str(eval(s))) # proper
    b = k(5,0);  ss += '{:>13}'.format(str(eval(s))) # improper
    print(ss)

print('                              b='+str(k(3,5))+'     b=' + str(k(5,3))+'     b='+str(k(0,5))+'     b=' + str(k(5,0)))
cons('k.subsetof(b,k(1,9))')      # True  True
cons('b.subsetof(k(1,9))')        # True  True
cons('b.subsetof(k(-1,2))')       # False False
cons('b.subsetof(k(-1,4))')       # False True
cons('b.subsetof(k(3.5,4.5))')    # False True  # this is certainly interesting     
cons('b.subsetof(k(4,9))')        # False True
cons('b.subsetof(k(7,9))')        # False False
cons('b.subsetof(~k(1,9))')       # False False
cons('b.subsetof(~k(-1,2))')      # False False
cons('b.subsetof(~k(-1,4))')      # False False
cons('b.subsetof(~k(3.5,4.5))')   # False True     
cons('b.subsetof(~k(4,9))')       # False False
cons('b.subsetof(~k(7,9))')       # False False

cons('k.contains(b,k(0,0))')      # True
cons('b.contains(k(-1,0))')       # False
cons('b.contains(-1)')            # False
cons('b.contains(0)')             # True
cons('b.contains(1)')             # True
cons('b.contains(k(0,1))')        # True
cons('b.contains(k(1,5))')        # True
cons('b.contains(k(1,15))')       # False
cons('b.contains(~k(1,15))')      # True
cons('b.contains(~k(-2,-1))')     # False
cons('b.contains(~k(-2,4))')      # True
cons('b.contains(~k(2,3))')       # True    
cons('b.contains(~k(4,6))')       # True
cons('b.contains(~k(9,15))')      # False       
        
sinput("")

# same calculations as above, just splayed out for F9
b = k(3,5)
k.subsetof(b,k(1,9))      # True  
b.subsetof(k(1,9))        # True  
b.subsetof(k(-1,2))       # False 
b.subsetof(k(-1,4))       # False 
b.subsetof(k(3.5,4.5))    # False 
b.subsetof(k(4,9))        # False 
b.subsetof(k(7,9))        # False 
b.subsetof(~k(1,9))       # False 
b.subsetof(~k(-1,2))      # False 
b.subsetof(~k(-1,4))      # False 
b.subsetof(~k(3.5,4.5))   # False 
b.subsetof(~k(4,9))       # False 
b.subsetof(~k(7,9))       # False 

b = k(5,3)                # inverted interval
b.subsetof(k(1,9))        # True
b.subsetof(k(-1,2))       # False
b.subsetof(k(-1,4))       # True
b.subsetof(k(3.5,4.5))    # True        # this is certainly interesting
b.subsetof(k(4,9))        # True
b.subsetof(k(7,9))        # False
b.subsetof(~k(1,9))       # False
b.subsetof(~k(-1,2))      # False
b.subsetof(~k(-1,4))      # False
b.subsetof(~k(3.5,4.5))   # True       
b.subsetof(~k(4,9))       # False
b.subsetof(~k(7,9))       # False

# a.contains(x) = k.contains(a.x) = True iff x is a subset or element of a    
b = k(0,5)                # Moore interval
k.contains(b,k(0,0))      # True
b.contains(k(-1,0))       # False
b.contains(-1)            # False
b.contains(0)             # True
b.contains(1)             # True
b.contains(k(0,1))        # True
b.contains(k(1,5))        # True
b.contains(k(1,15))       # False       
b.contains(~k(1,15))      # True
b.contains(~k(-2,-1))     # False
b.contains(~k(-2,4))      # True
b.contains(~k(2,3))       # True    
b.contains(~k(4,6))       # True
b.contains(~k(9,15))      # False       
        
b = k(5,0)                # inverted interval
k.contains(b,k(0,0))      # False
b.contains(k(-1,0))       # False
b.contains(-1)            # False
b.contains(0)             # False
b.contains(1)             # False
b.contains(k(0,1))        # False
b.contains(k(1,5))        # False
b.contains(k(1,15))       # False
b.contains(~k(1,15))      # False
b.contains(~k(-2,-1))     # False
b.contains(~k(-2,4))      # False
b.contains(~k(2,3))       # False    
b.contains(~k(4,6))       # False
b.contains(~k(9,15))      # False
pass # so preceding lines don't print out much when evaluated together

###############################################################################
# %% Straddles zero
print('\n\nStraddles zero')
print("""
Equivalent ways to ask whether zero is inside interval A: 
    
   A.straddles(0) = k.straddles(A,0) = A.straddles() = k.straddles(A)
    
These variants are alternate expressions in Python.  They are
true if 0 is an element of a, and False otherwise.  Note that
being an element (or subset) of a Kaucher interval is not the 
same as being an element (or subset) of its range k.proper(a).
""") 
a = k(-2,2);print('For a =',a,'\tthey are True:  ', outs(a.straddles(0)), outs(k.straddles(a,0)), outs(a.straddles()), outs(k.straddles(a))) 
a = k(2,4); print('For a =',a,' \tthey are False: ', outs(a.straddles(0)), outs(k.straddles(a,0)), outs(a.straddles()), outs(k.straddles(a))) 
a = k(2,-2);print('For a =',a,'\tthey are False: ', outs(a.straddles(0)), outs(k.straddles(a,0)), outs(a.straddles()), outs(k.straddles(a))) 
a = k(4,2); print('For a =',a,' \tthey are False: ', outs(a.straddles(0)), outs(k.straddles(a,0)), outs(a.straddles()), outs(k.straddles(a))) 
        
sinput('')


# %% Python's 'in' operator
print("\n\nPython's 'in' operator serves as both ∈ and ⊆.\n")

# Python's in operator is attached to the function __contains__()

def ins(s):
    ss = '{:>24}'.format(s)
    A = k(3,7);  ss += '{:>13}'.format(str(eval(s))) # proper
    A = k(7,3);  ss += '{:>13}'.format(str(eval(s))) # improper
    print(ss)

print('                              A='+str(k(3,7))+'     A=' + str(k(7,3)))
ins('1 in A')                   # False      False
ins('2 in A')                   # False      False
ins('2.4 in A')                 # False      False
ins('2.9999 in A')              # False      False
ins('2.999999999999999 in A')   # False      False
ins('2.9999999999999999 in A')  # True       False
ins('3 in A')                   # True       False
ins('3.4 in A')                 # True       False
ins('5 in A')                   # True       False
ins('7 in A')                   # True       False
ins('7.0000000000000001 in A')  # True       False
ins('7.000000000000001 in A')   # False      False
        
ins('k(1,2) in A')
ins('k(2,4) in A')   
ins('k(2,8) in A')
ins('k(4,6) in A')
ins('~k(1,2) in A')
ins('~k(2,4) in A')   
ins('~k(2,8) in A')
ins('~k(4,6) in A')
sinput("""
These results illustrate the limit of representability and 
the peculiarities of Kaucher containment (notice the last 
couple of rows).""")

##############################################################################
# %% No scalar is inside an inverted interval
print('\n\nNo scalar is inside an inverted interval.')

def isin(b,a,t,c='',o='') :
    if b.is_scalar() : print(c+'{:>17}'.format(str(round(b,2)))+o, 'in', a, '\t', t, 9*'*' if t else '')
    else :             print(c+'{:>17}'.format(k.colorless(round(b,2)))+o, 'in', a, '\t', t, 9*'*' if t else '')

a = ~k(1,2)
for i in seq(-3,3,25) : isin(k(i), a, k(i) in a)
sinput('[Press Enter]')

##############################################################################
# %% No proper interval is inside an inverted interval

print('\nNo proper interval is inside an inverted interval.')
for i in seq(-3,3,16) :
    b = k(str(round(i,2)))
    isin(b,a, b in a)
sinput('[Press Enter]')

##############################################################################
# %% Some improper intervals are inside an inverted interval
print('\nBut some improper intervals are inside other improper intervals.')
for i in seq(-10,13,13) :
    b = ~round(randk(-20,20,True),2)
    isin(b,a, b in a, k.color, k.colorend)

print('\nAnd improper intervals are sometimes inside proper intervals.')
for i in seq(-10,13,13) :
    b = round(randk(-20,20,True),0)
    isin(a,b, a in b, k.color, k.colorend)

sinput("We will see why these facts are so in the 'shadow' graphs below.")
        
##############################################################################
# %% Every interval is in itself
print('\nEvery interval is inside itself\n')

tab = '\t';  tabs = tab + tab
A = k(1,2)
D = ~k(1,2)
print(tab,'   A =',A,'            D =',D)
print(tabs,outs('  A in A'), A in A, tabs, outs('  D in D'), D in D)  # True True
print(tabs,outs(' A in ~A'), A in ~A, tabs, outs(' D in ~D'), D in ~D)  # False True
print(tabs,outs(' ~A in A'), ~A in A, tabs, outs(' ~D in D'), ~D in D)  # True False
print(tabs,outs('~A in ~A'), ~A in ~A,tabs, outs('~D in ~D'), ~D in ~D)  # True True

sinput('\nEvery interval is inside itself, and improper ones are inside \ntheir own duals.                                 [Press Enter]')

##############################################################################
# %% Subsethood shadows
print('\n\nSubsethood shadows')

print('\nConsider the first of the',nkk,'intervals, which is \n',specialkk[0],"at the black dot. Because it's an interval, \nwe can ask what intervals it contains, and which have \nit as a subset.  We call these its subset shadows.")

def shadow(_) :
    kaxes(-20,-20,20,20)
    plt.title('Supersets (⊇) and subsets (⊆) of '+_.colorless())
    kpoint(_,'ko')
    for i in range(1000):
        w = randintk(-20,20)
        if _.contains(w) : plt.text(w[0],w[1],'⊆',c=cc[spot(w)])
        if w.contains(_) : plt.text(w[0],w[1],'⊇',c=cc[spot(w)])
    plt.show() 

print('\nThe symbol ⊆ marks intervals that are subsets of \nthe interval at the black dot.  The symbol ⊇ marks \nintervals that contain the interval at the \nblack dot.')

#cc = {'P':'b','D':'r','N':'g','Z':'k'}
for _ in specialkk : 
    shadow(_)
    if stopping : sinput('\nPress the Enter key to see the shadows of the other\nrepresentative Kaucher intervals.')
    if _ == Sh : print('\nWe can see that no proper interval (all of which \nlive above the diagonal line) is a subset of an \nimproper interval (which are all below the diagonal \nline).  Likewise, no scalar value (all of which \nlive on the diagonal line) is an element of an \nimproper interval.')

#plt.show()

shadow(k(5,5))  # a scalar (real value) and degenerate interval
sinput('\nInterestingly, scalar values on the dotted, gray\ndiagonal line cast similar shadows.  That is, they\nare subsets (actually, elements) of intervals whose \npoints in Kaucher space are above and to their left.\nAnd, intervals whose points are below and to their \nright are, within the Kaucher arithmentic, said to\nbe contained by the scalar point.')

shadow(k(0,0))  # even the scalar zero
sinput('\nEven zero k(0,0) = 0.')

##############################################################################
# %% Intersection shadows
print('\n\nIntersection shadows')

print('\nEvery pair of Kaucher intervals has an intersection, \nwhether proper or improper, but only some pairs have \na proper one.')
print('\nThe symbol ∩ marks intervals that form proper subsets \nwhen intersected with the interval at the black point.')

for i in specialkk :
    for j in specialkk :
        u = i.intersection(j)
        print(out(i),out(j), out(u), '  PROPER' if k.is_proper(u) else '')
        if not (u == j.intersection(i)) : print('*********** Not the same!')

# yielding a proper intersection
def intersecting_shadow(_) :
    kaxes(-20,-20,20,20)
    plt.title('Shadow of proper intersections with '+_.colorless())
    kpoint(_,'ko')
    for i in range(1000):
        w = randintk(-20,20)
        u = w.intersection(_)
        if u.is_proper() :
            plt.text(w[0],w[1], '∩', c=cc[spot(w)])
        #if _.intersects(w) : plt.text(w[0],w[1],'i',c=cc[s]) # should s be spot(w)
    plt.show() 

long = len(specialkk)
for i in range(long) :
    intersecting_shadow(specialkk[i])
    plt.show()
    if stopping and (i < long-1) : sinput('\nPress Enter for the next plot.')

intersecting_shadow(k(5,5))  # a scalar (real value) is a degenerate interval
sinput('\nInterestingly, scalar values on the dotted, gray\ndiagonal line cast similar shadows.')

intersecting_shadow(k(0,0))  # even the scalar zero
sinput('\nEven zero k(0,0) = 0.')

##############################################################################
# %% Testing multiplication
print('\n\nTesting multiplication\n')

for _ in range(50):
    a = randintk(-100); b = randintk(-100); 
    m0 = a * b
    m1 = k.mul(a,b)
    m2 = k.wang(a,b)
    m3 = k.mooremul(a,b)
    m4 = ~((~a)*(~b))    # this indentity can NOT be used to compute the product
    print(a,'\t*  ',b,'\t=  ',m0)
    if not (m0 == m1 == m2) :
        print(m0,'  infix operator'); 
        print(m1,'  Maraschin et al.');
        print(m2,'  Wang');
        print(m3,'  minmax of products'); 
        print(m4,'  ChatGPT'); # ChatGPT wrongly suggests using this to get product
sinput('\nThe multiplication formulas are tricky, so we implemented\nthem from different authorities.  We found discrepancies\narising from typos and resolved them. The above examples\nillustrate their agreement.')

plt.title('Discrepancies (if any) are shown as lines')
plt.plot([-100,100,0,0,0], [0,0,0,-100,100], 'k-')

for _ in range(1000):
    a = randintk(-100); b = randintk(-100); 
    m0 = a * b
    m1 = k.mul(a,b)
    m2 = k.wang(a,b)
    m3 = k.mooremul(a,b)
    m4 = ~((~a)*(~b))    # this indentity cannott be used to compute the product
    # print('\n',a,'*',b); 
    # print(m0,'  infix operator'); 
    # print(m1,'  Maraschin et al.');
    # print(m2,'  Wang');
    # print(m3,'  minmax of products'); 
    # print(m4,'  ChatGPT'); # ChatGPT wrongly suggests using this to get product
    if k.equiv(m0,m1) and k.equiv(m1,m2) and k.equiv(m2,m3) :
        # print('For',a,'*',b,'('+spot(a)+spot(b)+')','all approaches agree it is',m0)
        plt.plot(m0[0],m0[1],'b*')  # if both a and b are proper
    else: 
        if not k.equiv(m1,m2) : 
            # combining D (quadrant II) with N (quadrant III) is a problem
            print(spot(a),spot(b),a,'*',b,'yield',m2, '(Wang) but',m1,'Maraschin')
            print(spot(b),spot(a),b,'*',a,'yield',k.wang(b,a), '(Wang) and',k.mul(b,a),'Maraschin')
            plt.plot(a[0],a[1],'o')
            plt.plot([a[0],b[0]], [a[1],b[1]], '-')
        else:
            plt.plot(m0[0],m0[1], 'o', c='xkcd:gray')
            if (a.is_proper() and b.is_proper()) :
                print('***** For',a,'*',b,'('+spot(a)+spot(b)+')','Moore-multiplication cannot get',m0)
                plt.plot([a[0],b[0]], [a[1],b[1]], '-')
plt.show()
sinput('\nDifferent implementations of the multiplication formulas\nyield the same results without discrepancies. Results\nconsistent with Moore interval analysis are shown in blue.')

#############################################################################
# %% Exploring Kaucher multiplication
print('\n\nExploring Kaucher multiplication')
print('\nMultiplication can be shown as a triangle in Kaucher space. \nThe intervals at A and B are multiplied to get the product \ninterval at the other vertex of the triangle.')

kaxes(-1,-1,1,1)
A = randk(-1) 
B = randk(-1)
C = A * B
ktriangle(A,B,C,al='A',bl='B',cl='A*B')
#ktriangle(A,B,C,parc='')  # without point
plt.show()
print('\nA =',A.__round__(3))
print(  'B =',B.__round__(3))
print('A*B =',(A*B).__round__(4))
sinput('\nThis triangle graphically depicts the multiplication of\ntwo Kaucher intervals.\n')

examples = 5
for j in range(examples) :
    a = randk(-2,2)  
    b = randk(-2,2)  
    c = k.mul(a,b)
    ktriangle(a,b,c,al='A',bl='B')
    plt.title('A is '+spot(a)+', B is '+spot(b))
    plt.show()
    if j==0 : sinput("\nNow let's nudge the A and B values a bit to see how the\nmultiplication product changes.")
    
    d = random.choices([-0.05,0.05],k=4)
    plt.title('A is '+spot(a)+', B is '+spot(b))
    plt.text(a[0],a[1],'A')
    plt.text(b[0],b[1],'B')
    for _ in range(5):
        c = k.mul(a,b)
        ktriangle(a,b,c)
        a += k(d[0],d[1])
        b += k(d[2],d[3])
    plt.pause(0.75)
    if j < examples-1 : sinput("Here's another example.")

print('\nWe can step through several of the products from combining\nintervals from among the 12 representative Kaucher intervals.')

def kx40(a,b) : 
    kaxes(-40,-40,40,40)
    ktriangle(a,b,a*b)

# you can execute each line to see each multiplication, or let them all pile up

kx40(Sa,Sa)
kx40(Sa,Sb)
kx40(Sa,Sc)
kx40(Sa,Sd)
kx40(Sa,Se)
kx40(Sa,Sf)
kx40(Sa,Sg)
kx40(Sa,Sh)
kx40(Sa,Si)
kx40(Sa,Sj)
kx40(Sa,Sk)
kx40(Sa,Sl)
kx40(Sb,Sa) # b
kx40(Sb,Sb)
kx40(Sb,Sc)
kx40(Sb,Sd)
kx40(Sb,Se)
kx40(Sb,Sf)
kx40(Sb,Sg)
kx40(Sb,Sh)
kx40(Sb,Si)
kx40(Sb,Sj)
kx40(Sb,Sk)
kx40(Sb,Sl)
kx40(Sc,Sa) # c
kx40(Sc,Sb)
kx40(Sc,Sc)
kx40(Sc,Sd)
kx40(Sc,Se)
kx40(Sc,Sf)
kx40(Sc,Sg)
kx40(Sc,Sh)
kx40(Sc,Si)
kx40(Sc,Sj)
kx40(Sc,Sk)
kx40(Sc,Sl)
kx40(Sd,Sa) # d  okay, I'm getting bored
kx40(Sd,Sb)
kx40(Sd,Sc)
kx40(Sd,Sd)
kx40(Sd,Se)
kx40(Sd,Sf)
kx40(Sd,Sg)
kx40(Sd,Sh)
kx40(Sd,Si)
kx40(Sd,Sj)
kx40(Sd,Sk)
kx40(Sd,Sl)
plt.show()

# now just superimpose all of them
kaxes(-40,-40,40,40)
for _ in specialkk : 
    for __ in specialkk :
        ktriangle(_,__,_*__)
# kaxes(-1,-1,1,1)
# for _ in specialkk : 
#     for __ in specialkk :
#         ktriangle(_/10,__/10,(_/10)*(__/10))
plt.show()
sinput('''
This bouquet graphically depicts all of the pairwise
multiplications between the 12 representative Kaucher 
intervals.''')
              
#############################################################################
# %% Nontrivial zero products
print('\n\nNontrivial zero products')

# Shary (2022, page 9)
k1 = k(-1,1)
k2 = k(2,-3)
print('\nThe product of',k1,'and',k2,'is',str(k1*k2)+'.')
k.mul(k1,k2)    # k(0, 0)
k.wang(k1,k2)   # k(0, 0)

sinput('''
In fact, surprising zeros arise from multiplication 
whenever one factor is proper and the other improper 
and the ranges of both straddle zero.  Using the 
markers shown when depicting the space of intervals, 
this corresponds to multiplying a Z interval with 
a D interval.  [Press Enter]''')

# unreproducible bug:   k(-1,1) * k(2,-3)   # 'MUL FELL THROUGH!'

#############################################################################
# %% Animate multiplication
print('\n\nAnimate some of the multiplications')

radius = 4
xcirc = []
ycirc = []
steps = 360 // 5
s = 2*math.pi / steps 
kaxes(-20,-20,20,20)
for _ in range(steps) :
    t = _ * s
    xcirc += [radius*math.cos(t)]
    ycirc += [radius*math.sin(t)]
plt.plot(xcirc,ycirc,'-',c='xkcd:light grey')

somespecialkk = []
for _ in specialkk: kpoint(_)
plt.show()

print("\nLet's animate multiplication.  Consider a circle of")
print('points in the Kaucher plane around the origin. This ')
print('circle contains all the various kinds of possible')
print('Kaucher intervals.  For some of 12 particular colored ')
print('points in the Kaucher plane, trace out the transformed' )
print('circle obtained by multiplying that point by every ')
sinput('point on the circle.') 
      
cpaths = []
some = 3                 # set some to 12 to see all animations (takes ~2 mins)
print('\nThere will be '+str(some)+' animations, with a trace of the\nresulting transformed circle flashed briefly at the\nend of each animation.')
for a in specialkk[0:some] : 
    xcirc = []
    ycirc = []
    xcpath = []
    ycpath = []
    steps = 360 // 5
    s = 2*math.pi / steps 
    for _ in range(steps) :
        kaxes(-20,-20,20,20)
        plt.title('Products of the circle with '+a.colorless())
        t = _ * s
        b1 = radius*math.cos(t)
        b2 = radius*math.sin(t)
        xcirc = xcirc + [b1]
        ycirc = ycirc + [b2]
        b = k(b1,b2)
        plt.plot(xcirc,ycirc,'-',c='xkcd:light grey')
        c = a * b
        ktriangle(a,b,c)
        xcpath += [c[0]]
        ycpath += [c[1]]
        plt.pause(0.0001)
    plt.plot(xcpath,ycpath,'-')
    plt.title('Products of the circle with '+a.colorless())
    cpaths += [[xcpath,ycpath]]
    plt.pause(2.0)
plt.show()

# I'VE COMMENTED OUT THE SIMULATIONS TO SUPERIMPOSE THE TRANSFORMED CIRCLES AND
# SIMULATIONS TO CHECK THE TRANSFORMED CIRCLES ARE EDGES OF TOPOLOGICAL DISKS

# sinput('\nNow we can see the '+str(len(cpaths))+' graphs showing the products that\nwere traced out by multiplying each of the 12 colored\npoints by the circle.')

# for path,K in zip(cpaths,specialkk) :
#   plt.title('12 product circles (superimposed)')  
#   plt.plot(path[0],path[1],'-')
# plt.show()

# sinput('\nHere are all 12 transformed circles superimposed on \nthe same plot.')

# sinput('\nNow we can see the '+str(len(cpaths))+' graphs showing the products that\nwere traced out by multiplying each of the 12 colored\npoints by the circle. We will stop after each plot.')

# def showprods(i,t='Products of ') :
#     safe = Kaucher.colorized; Kaucher.colorized = False
#     plt.title(t+specialkk[i].__str__()+' '+spot(specialkk[i]))  
#     path = cpaths[i]
#     plt.plot(path[0],path[1],'-')
#     Kaucher.colorized = safe

# for _ in range(len(specialkk)) : 
#     kaxes(-20,-20,20,20)
#     c = cc[spot(specialkk[_])]    
#     kpoint(specialkk[_],par=c+'o')
#     plt.plot(xcirc,ycirc,'-',c='xkcd:light grey')
#     showprods(_)
#     plt.show()
#     if _ < len(specialkk)-1 : sinput('\nPress Enter for the next plot.')
# plt.show()

# sinput('\nAre they actually disks?  We can fill them in to check.')

# def showdisk(i,t='Products of ') :
#   plt.title(t+str(specialkk[i])+'  ('+spot(specialkk[i])+')')  
#   path = cpaths[i]
#   plt.plot(path[0],path[1],'-')
#   steps = 360 // 5
#   s = 2*math.pi / steps 
#   for t in range(steps) :
#       for r in range(radius*10):
#           c = specialkk[i] * k((r/10)*math.cos(t*s), (r/10)*math.sin(t*s))
#           kpoint(c,'b.')
# for _ in range(len(specialkk)) : 
#     kaxes(-20,-20,20,20)
#     s = spot(specialkk[_])
#     kpoint(specialkk[_],par='o')
#     plt.plot(xcirc,ycirc,'-',c='xkcd:light grey')
#     showdisk(_)
#     plt.show()
# plt.show()

# sinput('Yes, they are actually transformed disks.')

#############################################################################
# %% Transformed circles
print('\n\nTransformed circles for operations')

def unsafediv(b) : # same as zeroish
    return b.straddles() or (~b).straddles() 

def safediv(a,b) :
    if unsafediv(b):  return None
    else :            return a / b   

# I don't need to save the circles; these calculations without
# visualizations are extremely fast

#def RL(L,d=2) : # recursively round possibly compound list structures
#    if type(L) is float : return round(L,d)
#    if type(L) is list : return [RL(el,d) for el in L]
#print(RL(cpaths))

def showcircles(tt, viz = False) :
  print('\n\n' + tt)
  cpaths = []
  for a in specialkk : 
    xcpath = []
    ycpath = []
    steps = 360 // 5
    s = 2*math.pi / steps 
    for t in range(steps+1) :
        if viz : kaxes(-20,-20,20,20)
        b1 = radius*math.cos(t*s)
        b2 = radius*math.sin(t*s)
        #xcirc = xcirc + [b1]
        #ycirc = ycirc + [b2]
        b = k(b1,b2)
        if viz : plt.plot(xcirc,ycirc,'-',c='xkcd:light grey')
        if   tt == 'Addition':         c = a + b
        elif tt == 'Subtraction':      c = a - b
        elif tt == 'Subtraction b-a':  c = b - a
        elif tt == 'Multiplication':   c = a * b
        elif tt == 'Intersection':     c = a.intersection(b)
        elif tt == 'Union':            c = a.union(b)
        elif tt == 'Division':         c = safediv(a,b)
        elif tt == 'Division b/a':     c = safediv(b,a)
        else: print('FELL THROUGH showcircles')        
        if viz : ktriangle(a,b,c)     
        if not c is None :
            xcpath += [c[0]]
            ycpath += [c[1]]
        if viz : plt.pause(0.0001)
    if viz : plt.plot(xcpath,ycpath,'-')
    cpaths += [[xcpath,ycpath]]
    if viz : plt.pause(2.0)
  if viz : plt.show()
  many = len(cpaths)
  for i in range(many) :
      w = specialkk[i]
      kaxes(-20,-20,20,20)
      plt.title(tt+' of the circle and '+specialkk[i].colorless()+' '+spot(specialkk[i]))  
      path = cpaths[i]
      plt.plot(path[0],path[1],'-')
      plt.plot(xcirc,ycirc,'-',c='xkcd:light grey') # defined with radius above
      kpoint(w,par=cc[spot(w)]+'o')
      plt.show()
      if stopping and (i < many-1) : sinput('\nPress Enter for the next plot.')
  plt.show()

showcircles('Addition')
showcircles('Subtraction')
showcircles('Subtraction b-a')
showcircles('Multiplication')

# for intersection and union, the circles get flattened to line segments 
# i.e., all the intersections or unions that arise when combining the 
# intervals from the circle with the nominal point live on these line segments
showcircles('Intersection')
showcircles('Union')

# there are a lot of holes

###############################################################################
# %% Animate division
# animate division within a fixed window

#showcircles('Division')
#showcircles('Division b/a')

viz = False
T = 20
cpaths = []
print('\nThere will be '+str(nkk)+' animations.')
for a in specialkk : 
    xcirc = []
    ycirc = []
    xcpath = []
    ycpath = []
    steps = 360 // 2
    s = 2*math.pi / steps 
    for _ in range(steps) :
        if viz : kaxes(-T,-T,T,T)
        if viz : plt.title(a.colorless()+' divided by points on the circle')
        t = _ * s
        b1 = radius*math.cos(t)
        b2 = radius*math.sin(t)
        xcirc = xcirc + [b1]
        ycirc = ycirc + [b2]
        b = k(b1,b2)
        if viz : plt.plot(xcirc,ycirc,'-',c='xkcd:light grey')
        c = safediv(a,b)                              ####### DIVISION ########
        if not c is None :
         if c[0] < -T : c[0] = -T
         if c[1] < -T : c[1] = -T
         if T < c[0] : c[0] = T
         if T < c[1] : c[1] = T
         if viz : ktriangle(a,b,c)
         xcpath += [c[0]]
         ycpath += [c[1]]
        if viz : plt.pause(0.0001)
    cpaths += [[xcpath,ycpath]]
if viz : plt.show()

many = len(cpaths)
for i in range(many) :
     w = specialkk[i]
     kaxes(-T,-T,T,T)
     plt.title(specialkk[i].colorless()+' divided by points on the circle')
     path = cpaths[i]
     plt.plot(path[0],path[1],'o')
     plt.plot(xcirc,ycirc,'-',c='xkcd:light grey') # defined with radius above
     kpoint(w,par=cc[spot(w)]+'o')
     plt.show()
     if stopping and (i < many-1) : sinput('\nPress Enter for the next plot.')
plt.show()

#############################################################################
# %% Distance functions
print('\n\nDistance functions\n')

def pr(a,b):
    def o(s) : return out(s) #'{:>7}\t'.format(str(s))
    print(o(a),o(b),':\t',o(a.dist(b)),o(a.dist0(b)),o(round(a.dist1(b),2)),o(a.dist2(b)),o(a.dist3(b)),o(a.dist4(b)),a.equiv(b))

print('                         Different distance measures')
print('   a        b            dist      dist0     dist1     dist2     dist3     dist4     equiv')
a =  k(1,2); b = k(3,5);  pr(a,b)
a =  k(1,2); b = a;       pr(a,b)
a =  k(1,2); b = ~a;      pr(a,b)
a =  k(1,2); b = ~k(3,5); pr(a,b)
a = ~k(1,2); b = ~k(3,5); pr(a,b)
a =  k(1,2); b = k(0);    pr(a,b)  # dist0 is mig?

sinput('\nThese are some of many possible definitions of distance between intervals.')

#############################################################################
# %% Absolute value, norm, and mig functions
print('\nAbsolute value, norm, and mig functions\n')

def size(a,m=1.8) :
    d = ~a
    return max([abs(min(a)),abs(min(d)),abs(max(a)),abs(max(d))]) * m

def knorm(a,many=100001) : # see Kaucher (1980, p. 37)
    M = size(a)
    for T in range(many) :
        t = 2 * M * T / many
        e = t * k(-1,1)
        d = ~e
        if (d.subsetof(a) and a.subsetof(e)) or (e.subsetof(a) and a.subsetof(d)) : break
        #    print(a, '\t', t, '\t', 'inside')
        #else : print('\t\t',t)
    return t

def bow(a) : # the set of intervals in the box defined by interval a and dual(a)
    d = ~a
    M = size(a)
    kaxes(-M,-M,M,M)
    plt.title('Bow of '+a.colorless())
    kpoint(a,'ko')
    #kpoint(d,'mo')
    for i in range(1000):
        w = randk(-M,M)
        if (d.subsetof(w) and w.subsetof(a)) or (a.subsetof(w) and w.subsetof(d)) :         
            kpoint(w,'r.')
    plt.show() 

# for _ in specialkk : 
#     bow(_)
#     plt.pause(0.5)

def o(w,wide=12, L=False, LR = '<>') :
    if isinstance(w,(float,int,str)) : return ('{0: <'+str(wide)+'}').format(w)    
    if L : s = ('{0: '+LR[L]+str(wide)+'}').format(w.colorless())   
    else : s = ('{0: '+LR[L]+str(wide)+'}').format(w.colorless())   
    if Kaucher.colorized and (not Kaucher.is_proper(w)) : s = Kaucher.color + s + Kaucher.colorend
    return s 

print('            ',o('abs'),o('norm'),o('size'),o('knorm'),o('mig'), o('shary_mig'), o('shary_abs'), o('maraschin_abs'))
for i in range(18) :
    a = randintk(-100) 
    n = round(knorm(a),3)
    s = size(a,1)
    h = a.shary_abs()
    if not h == s : print('Shary')
    if abs(n-s) > 0.01 : print('knorm')
    print(o(a),o(a.abs()),o(a.norm()),o(size(a,1)),o(n),o(a.mig()), o(a.shary_mig()), o(a.shary_abs()), o(a.maraschin_abs()))

sinput('''
The functions norm and shary_abs, and the throw-away functions size 
and knorm, are all the same.  Shary calls his definition of |x| by
the name 'absolute value', but it's really a norm function, and he
does not define an absolute-value transformation.  The definition 
of abs given by Maraschin et al. is different from our abs function
for intervals that straddle zero.  It says abs([-39,34]) is [39,34], 
but Scott believes it should be [0,39].  It is not clear, however, 
what the abs transformation should return for improper intervals.
''')

#############################################################################
# %% The bow of a Kaucher interval
print('\nThe bow of a Kaucher interval')

print('''
Kaucher (1980) defines (but does not give a name to) a special 
neighborhood of an interval A.  This neighborhood consists of all 
the intervals B such that either (1) B is a subset of A and dual(A) 
is a subset of B, or (2) A is a subset of B and B is a subset of 
dual(A).  It's easiest to understand geometrically.
''')

def krectangle(a,b,fmt='-') :
    plt.plot([a[0],a[0],b[0],b[0],a[0]], [a[1],b[1],b[1],a[1],a[1]],fmt)
             
def kpole(a,lab) :
    if a.is_proper() : fmt = 'co' 
    else : fmt ='ro'
    plt.plot(a[0],a[1],fmt,markersize=18)
    plt.text(a[0],a[1],lab,va='center',ha='center')

def showinbow(a,b, fmtT='co', fmtF='kx') :
    if a.inbow(b) : 
        kpoint(b, fmtT)
        print('The bow of',a,'contains',b)
    else : 
        kpoint(b,fmtF)
        print('The bow of',a,'does not contain',b)

a = randintk(-10,10)
krectangle(a,~a)
kpole(a,'A')
kpole(~a,'~A')
plt.title('The bow of '+k.colorless(a))
w = a.rad()
for _ in range(30) : showinbow(a,randintk(a.left()-w, a.right()+w))
plt.show()
sinput("\nBoth A and ~A are in the bow of A (and the bow of ~A too).")

#############################################################################
# %% Trigonometric functions (useful for tricks that reduce repeated variables)
print('\nTrigonometric functions (useful for tricks that reduce repeated variables)\n')

def o(w,wide=14, L=False, LR = '<>') :
    if isinstance(w,(float,int,str)) : return ('{0: <'+str(wide)+'}').format(w)  
    w = w.round(2)
    if L : s = ('{0: '+LR[L]+str(wide)+'}').format(w.colorless())   
    else : s = ('{0: '+LR[L]+str(wide)+'}').format(w.colorless())   
    #if L : s = ('{0:'+LR[L]+str(wide)+'}').format(f"[{w.a:7.2e}, {w.b:7.2e}]")   
    #else : s = ('{0:'+LR[L]+str(wide)+'}').format(f"[{w.a:7.2e}, {w.b:7.2e}]")     
    if Kaucher.colorized and (not Kaucher.is_proper(w)) : s = Kaucher.color + s + Kaucher.colorend
    return s 

A = randintk(0,4).round(3)
#A = k(0.5, 2)
print(o(A),o('sin'),o('cos'),o('tan'),o('sec'),o('csc'),o('cot'))
print(o('trigometric'),o(A.sin()),o(A.cos()),o(A.tan()),o(A.sec()),o(A.csc()),o(A.cot()))
print(o('arc (inverse)'),o(A.asin()),o(A.acos()),o(A.atan()),o(A.asec()),o(A.acsc()),o(A.acot()))
print(o('hyperbolic'), o(A.sinh()),o(A.cosh()),o(A.tanh()))
print('')
A = ~A
print(o(A),o('sin'),o('cos'),o('tan'),o('sec'),o('csc'),o('cot'))
print(o('trigometric'),o(A.sin()),o(A.cos()),o(A.tan()),o(A.sec()),o(A.csc()),o(A.cot()))
print(o('arc (inverse)'),o(A.asin()),o(A.acos()),o(A.atan()),o(A.asec()),o(A.acsc()),o(A.acot()))
print(o('hyperbolic'), o(A.sinh()),o(A.cosh()),o(A.tanh()))

#############################################################################
# %% Powers
print('\nPowers')

print(o(''), o('b**2'), o('b**k(2,2)'), o('b*b'), o('b*dual(b)'))
b = k(2,4);  print(o('b ='+str(b)+'     '),o(b ** 2), o(b**k(2,2)), o(b*b), o(b * dual(b)))
b = k(4,2);  print(o('b ='+str(b)+'     '),o(b ** 2), o(b**k(2,2)), o(b*b), o(b * dual(b)))
print('')

tab = '\t\t\t'
b = k(2,4)
a = k(2,3)
print('b =',b)
print('a =',a)
print(tab,o('b ** a',L=False),o(b ** a))
print(tab,o('exp(log(b)*a)',L=False),o(k.exp(k.log(b)*a)))
print(tab,o('~b ** a',L=False),o(~b ** a))
print(tab,o('(~b)**a',L=False),o((~b)**a), '** has higher precedence than ~!')  
print(tab,o('b ** ~a',L=False),o(b ** ~a))
print(tab,o('b ** (~a)',L=False),o(b ** (~a)))
print(tab,o('~b ** ~a',L=False),o(~b ** ~a))
print(tab,o('(~b) ** (~a)',L=False),o((~b) ** (~a)))
print('')

b = k(2,4)
a = k(-2,3)
print('b =',b)
print('a =',a)
print(tab,o('b ** a',L=False),o(b ** a))
print(tab,o('exp(log(b)*a)',L=False),o(k.exp(k.log(b)*a)))
print(tab,o('~b ** a',L=False),o(~b ** a))
print(tab,o('(~b)**a',L=False),o((~b)**a))
print(tab,o('b ** ~a',L=False),o(b ** ~a))
print(tab,o('b ** (~a)',L=False),o(b ** (~a)))
print(tab,o('~b ** ~a',L=False),o(~b ** ~a))
print(tab,o('(~b) ** (~a)',L=False),o((~b) ** (~a)))

'''
ChatGPT insisted that 
    k(1,50) ** k(2.1,1.9) = k(3696.894, 1.0)
    k(50,1) ** k(1.9,2.1) = k(3696.894, 1.0)  
which are both incorrect.

I believe the following are correct:
'''
k(1,50) ** k(1.9,2.1)              #  k(1.0, 3696.894091570786)
k.exp(k.log(k(1,50))* k(1.9,2.1))  #  k(1.0, 3696.894091570786)

k(50,1) ** k(2.1,1.9)              # k(3696.894091570786, 1.0)  
k.exp(k.log(k(50,1))* k(2.1,1.9))  # k(3696.894091570783, 1.0)

k(1,50) ** k(2.1,1.9)              # k(1.0, 1690.6083445156019)
k.exp(k.log(k(1,50))* k(2.1,1.9))  # k(1.0, 1690.6083445156019)

k(50,1) ** k(1.9,2.1)              # k(1690.6083445156019, 1.0)
k.exp(k.log(k(50,1))* k(1.9,2.1))  # k(1690.6083445156019, 1.0)
sinput('')

#############################################################################
# %% Power analogs of W1, W2, W3 and W4, and W5 (22) and W6 (33)
print('\nPower analogs of the semantic paradigms')

def AB(A,B,msg='') : 
    def lhs(x) : 
        if x.is_proper() : return '∀'
        else : return '∃'
    C = A ** B
    if msg == '@' : msg = '(breadth of '+str(B)+' is '+str(B.breadth())+')'
    print(A,'**',B,'=','{:>6}'.format(str(C)),'   \t', lhs(A) + lhs(B) + lhs(dual(C))+'\t',msg)

print('''
The W1 and W4 paradigms are determined only by the 
propriety of the input intervals, that is, whether
they are proper or improper.
''')

print('Proper and proper always yield proper (W1: ∀∀∃)')
AB(k(1,4), k(2,3))  # k(1, 64)   ∀A ∀B ∃C
AB(k(1,4), k(2,4))  # k(1, 256)  ∀A ∀B ∃C
AB(k(1,4), k(1,4))  # k(1, 256)  ∀A ∀B ∃C
AB(k(1,4), k(0,5))  # k(1, 1024) ∀A ∀B ∃C
AB(k(1,4), k(-1,0)) # k(0.25, 1) ∀A ∀B ∃C
AB(k(1,4), k(5,6))  # k(1, 4096) ∀A ∀B ∃C

# the calculations below are clearly wrong, aren't they?

print('\nImproper and improper always yield improper (W4: ∃∃∀)')
AB(k(4,1), k(3,2))  # k(64, 1)   ∃A ∃B ∀C
AB(k(4,1), k(4,2))  # k(256, 1)  ∃A ∃B ∀C
AB(k(4,1), k(4,1))  # k(256, 1)  ∃A ∃B ∀C
AB(k(4,1), k(5,0))  # k(1025, 1) ∃A ∃B ∀C
AB(k(4,1), k(0,-1)) # k(1, 0.25) ∃A ∃B ∀C
AB(k(4,1), k(6,5))  # k(4096, 1) ∃A ∃B ∀C
sinput('')

#############################################################################
# %% Interpretation can depend on numerical values
print('\nInterpretation can depend on numerical values')

print('''      
For the other paradigms, the relative breadths of the 
intervals determine the interpretation of the calculation.
We saw the same thing with addition and multiplication.
The examples below show how the semantics shift between  
W33 and W2 (that is, from ∀∃∃ to ∀∃∀) by changing the 
breadth of one of the intervals.
''')


AB(k(2,4), k(4,3),'@')   # k(4, 6)  ∀A ∃B ∃C    W33
AB(k(2,4), k(4,2.5),'@')   # k(5, 6)
AB(k(2,4), k(4,1),'@')   # 5
AB(k(2,4), k(4,0),'@')   # k(6, 4)
print('')
AB(k(2,4), k(6,5),'@')   # k(7, 9)
AB(k(2,4), k(7,4),'@')   # 8        ∀A ∃B ∀C    W2
AB(k(2,4), k(7,3),'@')   # k(8, 7)
print('')
AB(k(2,4), k(-3,-4),'@') # [k(-2, 0)
AB(k(2,4), k(-1,-4),'@') # 0
AB(k(2,4), k(0,-4),'@')  # k(1, 0)

# wiggle A too?

sinput('')

#############################################################################
# %% Six equations for exponentiation
print('\nSix equations for exponentiation')

def lhs(x) : 
    if x.is_proper() : return '∀'
    else : return '∃'
def whichequation(A,B,C) :
    abc = lhs(A) + lhs(B) + lhs(~C)
    if   abc == '∀∀∃' : return 1, abc  #  W1      (forward tolerance)
    elif abc == '∀∃∀' : return 2, abc  #  W2      (control B to paint C)
    elif abc == '∃∀∃' : return 3, abc  #  W3      (control A to respect C)
    elif abc == '∃∃∀' : return 4, abc  #  W4      (control A&B to paint C)
    elif abc == '∃∀∀' : return 5, abc  #  W5 (22) (control A to paint C)
    elif abc == '∀∃∃' : return 6, abc  #  W6 (33) (control B to respect C)
    else : 
        # this happens when B=0; print(str(A) + ',' + str(B) + '=' + str(C) + '\t' + abc)
        return 0, abc

A = k(2,5)
kaxes(-6,-6,6,6)
plt.title('Equations arising from '+A.colorless()+'*'+'B, for various Kaucher intervals B')
for _ in range(400) :
    B = randk(-6,6)
    C = k.exp(k.log(A) * B)
    w, abc = whichequation(A,B,C)
    plt.text(B[0],B[1],str(w))
plt.show()
      
A = ~A
kaxes(-6,-6,6,6)
plt.title('Equations arising from '+A.colorless()+'*'+'B, for various Kaucher intervals B')
for _ in range(400) :
    B = randk(-6,6)
    C = k.exp(k.log(A) * B)
    w, abc = whichequation(A,B,C)
    plt.text(B[0],B[1],str(w))
plt.show()
       
sinput('''
As for multiplication and addition, the interpretation 
of an exponentiation depends on the inputs.  If A and 
B are both proper, their power A**B is also proper of 
course, which represents the equation W1. As B's radius 
decreases, the interval eventually becomes a scalar, 
and thereafter becomes improper.  This is equation 
W6 so long as the power is proper.  When the radius 
of B continues to decrease to become so negative that 
the power also becomes improper, then the equation 
shifts to W2.  If A straddles one, when B's radius 
is so negative (i.e., so improper) that it straddles 
zero, then the the power A**B is the scalar one.  
For example, 

    k(5, 1) ** k(-0.19, 4.1) = 1.0

There is a similar story for improper A.  As B's 
radius decreases, equations W3 become W5 and, once 
the the radius of B is negative, the become W4.
''')

#############################################################################
# %% Monte Carlo checking for the power calculations
print('\nMonte Carlo checking for the power calculations')

import random

many = 10000

def lhs(x) : 
    # if x.is_scalar() : return '∃!'
    if x.is_proper() : return '∀'
    else : return '∃'

def whichequation(A,B,C) :
    abc = lhs(A) + lhs(B) + lhs(~C)
    if   abc == '∀∀∃' : return 1, abc  #  W1      (forward tolerance)
    elif abc == '∀∃∀' : return 2, abc  #  W2      (control B to paint C)
    elif abc == '∃∀∃' : return 3, abc  #  W3      (control A to respect C)
    elif abc == '∃∃∀' : return 4, abc  #  W4      (control A&B to paint C)
    elif abc == '∃∀∀' : return 5, abc  #  W5 (22) (control A to paint C)
    elif abc == '∀∃∃' : return 6, abc  #  W6 (33) (control B to respect C)
    else : return 0, abc # print(A,',',B,'=',C,'\t',abc)  

def runif(many,m=0,M=1) :
    return [random.random() * (M-m) + m for _ in range(many)]

def say(who,x,X,A,B,C,W,abc) :        
    tf = ('F','T')
    if X.is_proper() : xX = x in X
    else : 
        xX = X in x
        if not xX :
            xx = k(math.nextafter(x[0],-math.inf), math.nextafter(x[1],math.inf))
            xX = X in xx    
    print(tf[xX],round(k.dist3(x,X),3),'  '+who+'='+str(round(x,3))+' ∈',X,'from',str(A)+'**'+str(B)+'='+str(C),'\t',abc,W)
    kpoint(x,'bo')
    kpoint(X,'ro')
    plt.plot([x[0],X[0]],[x[1],X[1]],'-')

def MCcheck(A,B,C,W,abc,fab,fca,fcb) :
    if W == 1 :                                            # W1:  ∀A  ∀B  ∃C
        aa = runif(many,A[0],A[1])
        bb = runif(many,B[0],B[1])
        cc = [fab(a,b) for a,b in zip(aa,bb)]
        c = k(min(cc), max(cc))
        say('c',c,C,A,B,C,W,abc)
        return
    if W == 2 :                                            # W2:  ∀A  ∃B  ∀C
        aa = runif(many,A[0],A[1])
        cc = runif(many,C[0],C[1]) 
        bb = [fca(c,a) for a,c in zip(aa,cc)]
        b = k(min(bb), max(bb))
        say('b',b,B,A,B,C,W,abc)
        return
    if W == 3 :                                            # W3:  ∀A  ∃B  ∃C
        bb = runif(many,B[0],B[1])
        c1 = C[1];  c0 = C[0]        
        # need any a such that c0 <= a**b <= c1
        # exp(log(c0) / b) <= a <= exp(log(c1) / b)
        c0b = [fcb(c0,b) for b in bb]
        c1b = [fcb(c1,b) for b in bb]
        a0 = max([min(_) for _ in zip(c0b,c1b)])
        a1 = min([max(_) for _ in zip(c0b,c1b)])
        a = k(a0,a1)
        say('a',a,A,A,B,C,W,abc)
        return
    if W == 4 :                                            # W4:  ∃A  ∃B  ∀C  
        cc = runif(many,C[0],C[1])
        a1 = A[1];  a0 = A[0]        
        b1 = B[1];  b0 = B[0]        
        # need any pair a,b such that c0 <= a**b <= c1
        # log(c0) / log(a) <= b <= log(c1) / log(a)
        ca0 = [fca(c,a0) for c in cc]
        ca1 = [fca(c,a1) for c in cc]
        b0 = max([min(_) for _ in zip(ca0,ca1)])
        b1 = min([max(_) for _ in zip(ca0,ca1)])
        cb0 = [fcb(c,b0) for c in cc]
        cb1 = [fcb(c,b1) for c in cc]
        a0 = max([min(_) for _ in zip(cb0,cb1)])
        a1 = min([max(_) for _ in zip(cb0,cb1)])
        a = k(a0,a1)
        b = k(b0,b1)
        say('a',a,A,A,B,C,W,abc)
        say('b',b,B,A,B,C,W,abc)
        return
    if  W == 5 :                                           # W5:  ∃A  ∀B  ∀C 
        bb = runif(many,B[0],B[1]); 
        cc = runif(many,C[0],C[1]); 
        aa = [fcb(c,b) for b,c in zip(bb,cc)]
        a = k(min(aa), max(aa))
        say('a',a,A,A,B,C,W,abc)
        return
    if W == 6 :                                            # W6:  ∀A  ∃B  ∃C      
        aa = runif(many,A[0],A[1])
        c1 = C[1];  c0 = C[0]        
        # need any b such that c0 <= a ** b <= c1
        # log(c0)/log(a) <= b <= log(c1)/log(a)
        c0a = [fca(c0,a) for a in aa]
        c1a = [fca(c1,a) for a in aa]
        b0 = max([min(_) for _ in zip(c0a,c1a)])
        b1 = min([max(_) for _ in zip(c0a,c1a)])
        b = k(b0,b1)
        say('b',b,B,A,B,C,W,abc)
        return
    if W == 0 :
        print('Zero: ',A,'**',B,'=',C,'\t',abc)

def fab(a,b) : return a ** b
def fca(c,a) : return math.log(c) / math.log(a)
def fcb(c,b) : 
    if abs(b) < 0.01 : return 100
    return math.exp(math.log(c) / b)

def powpow(A,B) :         
    try :
        C = A ** B
        if not C is None : 
            L = k.exp(k.log(A)*B)
            C = round(C,3)
            if 0.01 < C.dist(L) : print('****',C,L, C.dist(L))
            W,abc = whichequation(A,B,C)
            # print(A, '**', B, '=', C, '\t', abc)
            # checked against Risk Calc:  print(A, '^', B, '===', C)
            MCcheck(A,B,C,W,abc,fab,fca,fcb)
    except ValueError :
        pass # print('\t\t\t', A, '**', B, 'cannot be computed')            
    
powerkk = [k(2,3), k(0.5,1.5), k(0.25,0.5), k(-0.5,0.5), k(-0.5,-0.25), k(-1.5,-0.5), k(-3,-2) ]#, 2, 3]
for A in powerkk:  # both A and B are proper
    for B in powerkk : 
        powpow(A,B)
plt.show()
print('\nLet the exponent B be improper')
for A in powerkk:
    for _ in powerkk :   # inverted B
        B = ~_
        powpow(A,B)
plt.show()
print('\nLet the base A be improper')
for _ in powerkk:  # inverted A
    A = ~_
    for B in powerkk : 
        powpow(A,B)
plt.show()
print('\nLet both the base and exponent be improper')
for _ in powerkk:
    A = ~_
    for __ in powerkk :   # both A and B are inverted
        B = ~__
        powpow(A,B)
plt.show()

#############################################################################
# %% Append constants to the list of arguments

powerkk = [k(2,3), k(0.5,1.5), k(0.25,0.5), k(-0.5,0.5), k(-0.5,-0.25), k(-1.5,-0.5), k(-3,-2) , 2, 3]


#############################################################################
# %% Animating exponentiation 
print('\nAnimating exponentiation\n')

print('''
These animations will transform the same circle of Kaucher intervals 
by treating points on the circle as based raised to different kinds 
of exponents.
''')

def exponentianimation(aa,mask) : # ...alidocious
    cpaths = []
    for a in aa :
        print('\nAnimating the circle raised to the power of',a)
        xcirc = []
        ycirc = []
        xcpath = []
        ycpath = []
        steps = 360 // 5
        s = 2*math.pi / steps 
        for _ in range(steps) :
            #kaxes(-20,-20,20,20)
            #plt.title('Powers of the circle with exponent '+a.colorless())
            t = _ * s
            b1 = radius*math.cos(t)
            b2 = radius*math.sin(t)
            xcirc = xcirc + [b1]
            ycirc = ycirc + [b2]
            b = k(b1,b2)
            #plt.plot(xcirc,ycirc,'-',c='xkcd:light grey')
            c = b.POW(a)
            print('POW:  ', b, '**', a, '=', c)
            c = b ** a
            print('pow:  ', b, '**', a, '=', c)
            if not c is None :
                if mask < c.norm() : c = None
            #print(b,'**',a,'\t',c)
            #ktriangle(a,b,c)
            if not c is None : 
                plt.plot([b1,c[0]],[b2,c[1]])# comment me to hasten calculations
                xcpath += [c[0]]
                ycpath += [c[1]]
            #plt.pause(0.0001)
        plt.plot(xcirc,ycirc,'-',c='xkcd:light grey')
        plt.plot(xcpath,ycpath,'o',lw=4)
        plt.title('Powers of the circle with exponent '+a.colorless())
        cpaths += [[xcpath,ycpath]]
        plt.pause(2.0)
    plt.show()

# positive scalar exponents from 0.5 to 5
aa = [k(0.5),k(0.75),k(0.9),k(1),k(1.2),k(1.4),k(1.6),k(1.8),k(2),k(2.5),k(3),k(3.5),k(4),k(4.5),k(5)] 
exponentianimation(aa,math.inf)

# negative scalar exponents from -0.5 to -5
aa = [k(-0.5),k(-0.75),k(-0.9),k(-1),k(-1.2),k(-1.4),k(-1.6),k(-1.8),k(-2),k(-2.5),k(-3),k(-3.5),k(-4),k(-4.5),k(-5)] 
exponentianimation(aa, 30)  # check the mask

# proper interval exponents with positive ranges
aa = [k('0.5'),k('0.75'),k('0.9'),k('1'),k('1.2'),k('1.4'),k('1.6'),k('1.8'),k('2'),k('2.5'),k('3'),k('3.5'),k('4'),k('4.5'),k('5')]
exponentianimation(aa,math.inf)

# improper interval exponents with positive ranges
aa = [~a for a in aa]
exponentianimation(aa,math.inf)

# proper interval exponents with negative ranges      
aa = [k('-0.5'),k('-0.75'),k('-0.9'),k('-1'),k('-1.2'),k('-1.4'),k('-1.6'),k('-1.8'),k('-2'),k('-2.5'),k('-3'),k('-3.5'),k('-4'),k('-4.5'),k('-5')] 
exponentianimation(aa,30)  # check the mask

# improper interval exponents with negative ranges      
aa = [~a for a in aa]
exponentianimation(aa,30)  # check the mask

# proper but zeroish exponents (that straddle zero, or their dual does)
aa = [k(5,10),k(4.5,5.5),k('5.5'),k('5.55'),k('5.555')] 
aa = [a - a.mid() for a in aa]
exponentianimation(aa,30)  # check the mask

# improper and zeroish exponents 
aa = [~a for a in aa]
exponentianimation(aa,30)  # check the mask

#############################################################################
# %% Elementary self-combinations
print('\nElementary self-combinations (widen the console!)\n')

print('Expression       yields')
print(' A + A  		 2 * A')
print(' A - A  		 contains 0')
print(' A * A  		 A ** 2')
print(' A / A  		 contains 1 if A does not contain 0')
print(' A + dual(A) 	 sum(A)')
print(' A - dual(A) 	 0')
print(' A * dual(A) 	 prod(A), or 0 if A contains 0 !')
print(' A / dual(A) 	 1\n')

def st(self,wide=13):
    if type(self)==str : return self.rjust(wide, ' ')
    if Kaucher.colorized : 
        if not Kaucher.is_proper(self) : return Kaucher.color + f"[{self.a},{self.b}]".rjust(wide, ' ') + Kaucher.colorend
    return f"[{self.a},{self.b}]".rjust(wide, ' ')
    
def selfexpr(a) :
    if a.straddles() or (~a).straddles() : aa = ada = 'ERROR'
    else: 
        aa = round(a/a,2)
        ada = round(a/Kaucher.dual(a),2)
    return st(a)+st(a+a)+st(a-a)+st(a*a)+st(aa)+st(a+Kaucher.dual(a))+st(a-Kaucher.dual(a))+st(a*Kaucher.dual(a))+st(ada)+'\n'

t = st('A')+st('A+A')+st('A-A')+st('A*A')+st('A/A')+st('A+dualA')+st('A-dualA')+st('A*dualA')+st('A/dualA')+'\n'    
t+=selfexpr(k(11,21))   # proper interval
t+=selfexpr(k(-21,-11)) # proper interval with negatives
t+=selfexpr(k(21,11))   # improper (inverted) Kaucher interval
t+=selfexpr(k(-11,-21)) # improper (inverted) Kaucher interval with negatives
t+=selfexpr(k(-11,21))  # proper interval straddling zero
t+=selfexpr(k(21,-11))  # improper (inverted) Kaucher interval straddling (?) zero
print(t)

sinput('These calculations may be the most surprising')

#############################################################################
# %% END of kexercise

###############################################################################
###############################################################################
###############################################################################
###############################################################################

needswork = """

for _ in range(200) : 
    A = randintk()
    B = randintk()
    if not(B[0] <= 0 <= B[1]) and not(B[1] <= 0 <= B[0]) :
        K1 = A/B 
        K2 = k.wangdiv(A,B)
        if not K1 == K2 :
            d = k.dist(K1,K2)
            if 1e-4 < abs(d) : print('##############')
            print(d,'   ',A,B,k.round(K1,4),k.round(K2,4))
    else: print(k.wangdiv(A,B),A,B)
    #else: print(A/B,A,B)
        """
    
needswork = """
The instructions

    a = k(2,13) 
    for i in a: print(i)  

creates an infinite loop printing 2 and then 13 over and over.
    j = 0
    a = k(2,13) 
    for i in a: 
        j = j + 1
        print(i)  
        if 10 < j : break
"""


"""
Logical calculations

Python's boolean operations 'and', 'or' and 'not' cannot be hijacked, although
you can define a function __bool__ that specifies what's returned when an
object is asked for its truth value.

The expression "x and y" first evaluates x.  If x is false, its value is 
returned; otherwise, y is evaluated and the resulting value is returned.  
This value may not be a boolean.  Likewise, the expression x or y first 
evaluates x.  If x is true, its value is returned; otherwise, y is evaluated 
and its value is returned, even if it's not boolean.  The operator not however 
always yields a boolean, True if its argument is false, False otherwise.

The constants None, False, all empty sequences and collections such as '',  
(), [], {}, set(), range(0), and zero of any numeric type such as 0, 0.0, 
0j, Decimal(0), Fraction(0, 1) are considered False.  All other objects are 
considered True, inlcuding even the strings '0' and 'False'.  The function
bool() can be used to explicitly convert objects to bool type, i.e., eother 
True or False.

See https://docs.python.org/3/reference/expressions.html#boolean-operations.


x & y       uses        x.__and__(y)
            or          y.__rand__(x)
            
x | y       uses        x.__or__(y)
            or          y.__ror__(x)
            
x ^ y       uses        x.__xor__(y)
            or          y.__rxor__(x)
            
x &= y	    uses        x.__iand__(y)
x |= y	    uses        x.__ior__(y)	
x ^= y	    uses        x.__ixor__(y)	
"""


"""
# probabilities of two events
p1 = k(0.1,0.2)
p2 = k(0.3,0.4)

# probability of their conjunction
p1 * p2                   #   k(0.03, 0.08)

# Yan Wang says the the formula for the independent disjunction is
p1 + p2 - ~(p1 * p2)      #   k(0.37, 0.52)

# Risk Calc says p1 ||| p2 is [ 0.37, 0.52] 
1-(1-p1)*(1-p2)           #   [ 0.37, 0.52] 

# which avoids the repeated variables in 
p1 + p2 - p1*p2           #   [ 0.32, 0.5700001] 



# Frechet
p1 or p2
    [ 0.3, 0.6000001] 
"""


"""
# ChatGPT seems to be wrong about everything.  When prompted by "what are the 
formulas for multiplication in Kaucher arithmetic", it says this:

Kaucher arithmetic is an extension of classical interval arithmetic that 
supports **improper intervals**—intervals where the lower bound can be greater 
than the upper bound. This allows handling **quantified statements** (like 
universal and existential quantifiers) within interval arithmetic and is used 
in **modal interval analysis**.

In Kaucher arithmetic, the multiplication operation is extended from classical 
interval arithmetic and must handle **four types of interval products**, 
depending on whether intervals are **proper** (lower bound ≤ upper bound) or 
**improper**.

...

### 📌 **General Rule for Kaucher Multiplication:**

Let $[a] = [a^-, a^+]$, $[b] = [b^-, b^+]$.

Then the **Kaucher product** $[a] \odot [b]$ is:

$$
[a] \odot [b] = [\min(a^- \ast b^-, a^- \ast b^+, a^+ \ast b^-, a^+ \ast b^+), \max(a^- \ast b^-, a^- \ast b^+, a^+ \ast b^-, a^+ \ast b^+)]
$$

...but with **signed interval endpoints**, and adjusted based on the **sign patterns** and **improperness** of the intervals.

For a complete, rigorous Kaucher multiplication, it is usually defined via the **dual** and **conjugate** of intervals. This is formalized by:

---

### 🔁 **Using Duals:**

For any interval $[a]$, the **dual** is:

$$
\text{dual}([a]) = [a^+, a^-]
$$

And the **Kaucher product** satisfies:

$$
[a] \odot [b] = \text{dual}(\text{dual}([a]) \cdot \text{dual}([b]))
$$

So, **Kaucher multiplication** is defined as:

$$
[a] \odot [b] = \text{dual}(\text{dual}([a]) \cdot \text{dual}([b]))
$$

This definition allows you to compute multiplication even for **improper intervals**, where $a^- > a^+$ or $b^- > b^+$.

---

### 🔧 Summary:

* **Classical formula** (for proper intervals): take the min and max of all 4 endpoint products.
* **Kaucher multiplication**: extend classical formula using the **dual operator** to allow improper intervals.
* Use:

  $$
  [a] \odot [b] = \text{dual}(\text{dual}([a]) \cdot \text{dual}([b]))
  $$

Would you like a worked example to see how this operates in practice?


# a = randintk(-100); b = randintk(-100); 

# a = k(-52.973180936450625, 86.11466740147057)
# b = k(4.522278835098859, 20.5315397856795)

# print(k.Mult(a,b)); print(~((~a)*(~b)))
# [-1087.6209719707347, 1768.0667198838503]
# [1768.0667198838503, -1087.6209719707347]
"""


'''
def lhs(x) : 
    if x.is_proper() : return '∀'
    else : return '∃'

def whichequation(A,B,C) :
    abc = lhs(A) + lhs(B) + lhs(~C)
    if   abc == '∀∀∃' : return 1, abc  #  W1      (forward tolerance)
    elif abc == '∀∃∀' : return 2, abc  #  W2      (control B to paint C)
    elif abc == '∃∀∃' : return 3, abc  #  W3      (control A to respect C)
    elif abc == '∃∃∀' : return 4, abc  #  W4      (control A&B to paint C)
    elif abc == '∃∀∀' : return 5, abc  #  W5 (22) (control A to paint C)
    elif abc == '∀∃∃' : return 6, abc  #  W6 (33) (control B to respect C)
    else : return 0, abc # print(A,',',B,'=',C,'\t',abc)  

def runif(many,m=0,M=1) :
    return [random.random() * (M-m) + m for _ in range(many)]

def say(who,x,X,A,B,C,W,abc) :        
    tf = ('F','T')
    print(tf[x in X],round(k.dist3(x,X),3),'  '+who+'='+str(round(x,3))+' ∈',X,'from',str(A)+'**'+str(B)+'='+str(C),'\t',abc,W)
    #kpoint(x)
    #kpoint(X)
    plt.plot([x[0],X[0]],[x[1],X[1]],'-')

def MCcheck(W,A,B,C,fab,fca,fcb) :
    if W == 1 :                                            # W1:  ∀A  ∀B  ∃C
        aa = runif(many,A[0],A[1])
        bb = runif(many,B[0],B[1])
        cc = [fab(a,b) for a,b in zip(aa,bb)]
        c = k(min(cc), max(cc))
        say('c',c,C,A,B,C,W,abc)
        return
    if W == 2 :                                            # W2:  ∀A  ∃B  ∀C
        aa = runif(many,A[0],A[1])
        cc = runif(many,C[0],C[1]) 
        bb = [fca(c,a) for a,c in zip(aa,cc)]
        b = k(min(bb), max(bb))
        say('b',b,B,A,B,C,W,abc)
        return
    if W == 3 :                                            # W3:  ∀A  ∃B  ∃C
        bb = runif(many,B[0],B[1])
        c1 = C[1];  c0 = C[0]        
        # need any a such that c0 <= a**b <= c1
        # exp(log(c0) / b) <= a <= exp(log(c1) / b)
        c0b = [fcb(c0,b) for b in bb]
        c1b = [fcb(c1,b) for b in bb]
        a0 = max([min(_) for _ in zip(c0b,c1b)])
        a1 = min([max(_) for _ in zip(c0b,c1b)])
        a = k(a0,a1)
        say('a',a,A,A,B,C,W,abc)
        return
    if W == 4 :                                            # W4:  ∃A  ∃B  ∀C  
        cc = runif(many,C[0],C[1])
        a1 = A[1];  a0 = A[0]        
        b1 = B[1];  b0 = B[0]        
        # need any pair a,b such that c0 <= a**b <= c1
        # log(c0) / log(a) <= b <= log(c1) / log(a)
        ca0 = [fca(c,a0) for c in cc]
        ca1 = [fca(c,a1) for c in cc]
        b0 = max([min(_) for _ in zip(ca0,ca1)])
        b1 = min([max(_) for _ in zip(ca0,ca1)])
        cb0 = [fcb(c,b0) for c in cc]
        cb1 = [fcb(c,b1) for c in cc]
        a0 = max([min(_) for _ in zip(cb0,cb1)])
        a1 = min([max(_) for _ in zip(cb0,cb1)])
        a = k(a0,a1)
        b = k(b0,b1)
        say('a',a,A,A,B,C,W,abc)
        say('b',b,B,A,B,C,W,abc)
        return
    if  W == 5 :                                           # W5:  ∃A  ∀B  ∀C 
        bb = runif(many,B[0],B[1]); 
        cc = runif(many,C[0],C[1]); 
        aa = [fcb(c,b) for b,c in zip(bb,cc)]
        a = k(min(aa), max(aa))
        say('a',a,A,A,B,C,W,abc)
        return
    if W == 6 :                                            # W6:  ∀A  ∃B  ∃C      
        aa = runif(many,A[0],A[1])
        c1 = C[1];  c0 = C[0]        
        # need any b such that c0 <= a ** b <= c1
        # log(c0)/log(a) <= b <= log(c1)/log(a)
        c0a = [fca(c0,a) for a in aa]
        c1a = [fca(c1,a) for a in aa]
        b0 = max([min(_) for _ in zip(c0a,c1a)])
        b1 = min([max(_) for _ in zip(c0a,c1a)])
        b = k(b0,b1)
        say('b',b,B,A,B,C,W,abc)
        return
    if W == 0 :
        print('Zero: ',A,'**',B,'=',C,'\t',abc)

def fab(a,b) : return a ** b
def fca(c,a) : return math.log(c) / math.log(a)
def fcb(c,b) : 
    if abs(b) < 0.01 : return 100
    return math.exp(math.log(c) / b)

def powpow(A,B) :         
    try :
        C = A ** B
        if not C is None : 
            L = k.exp(k.log(A)*B)
            C = round(C,3)
            if 0.01 < C.dist(L) : print('****',C,L, C.dist(L))
            W,abc = whichequation(A,B,C)
            # print(A, '**', B, '=', C, '\t', abc)
            # checked against Risk Calc:  print(A, '^', B, '===', C)
            MCcheck(W,A,B,C,fab,fca,fcb)
    except ValueError :
        pass # print('\t\t\t', A, '**', B, 'cannot be computed')            
    
powerkk = [k(2,3), k(0.5,1.5), k(0.25,0.5), k(-0.5,0.5), k(-0.5,-0.25), k(-1.5,-0.5), k(-3,-2) ]#, 2, 3]
for A in powerkk:  # both A and B are proper
    for B in powerkk : 
        powpow(A,B)
plt.show()
print('\nLet the exponent B be improper')
for A in powerkk:
    for _ in powerkk :   # inverted B
        B = ~_
        powpow(A,B)
plt.show()
print('\nLet the base A be improper')
for _ in powerkk:  # inverted A
    A = ~_
    for B in powerkk : 
        powpow(A,B)
plt.show()
print('\nLet both the base and exponent be improper')
for _ in powerkk:
    A = ~_
    for __ in powerkk :   # both A and B are inverted
        B = ~_
        powpow(A,B)
plt.show()
'''

"""

    def tan(self) : 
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

    #def sec(self) : return Kaucher.RMap(self,math.cos)      # secant (radians)    
    def sec(self) : 
        low, high = min(self.a, self.b), max(self.a, self.b)
        k_start = math.ceil((low/math.pi - 0.5))
        k_end = math.floor((high/math.pi - 0.5))
        if k_end >= k_start:
            min_ = -math.inf 
            max_ = math.inf
        else : 
            _low = 1/math.cos(low)
            _high = 1/math.cos(high)    
            min_ = min(_low, _high)
            max_ = max(_low, _high)
        if self.is_proper(): return Kaucher(min_, max_)
        else:                return Kaucher(max_, min_)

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

    def asin(self) : 
        if not self.norm() <= 1 : return 'error'
        return Kaucher.Map(self,math.asin)   # arcsine, in radians        
    def acos(self) :                                    # arccosine, in radians
        if not self.norm() <= 1 : return 'error'
        return ~Kaucher.Map(self,math.acos) 
    def atan(self) : return Kaucher.Map(self,math.atan)    # arctan, in radians
    def asec(self) : 
        if abs(self.a) < 1 or abs(self.b) < 1:
            return 'error' # raise ValueError(
        return ~Kaucher.Map(1/self,math.acos) # arcsecant, in radians
    def acot(self) : return math.pi/2 - Kaucher.Map(self,math.atan) # arc cotangent, in radians
    def sinh(self) : return Kaucher.Map(self,math.sinh)       # hyperbolic sine
    def tanh(self) : return Kaucher.Map(self,math.tanh)    # hyperbolic tangent
    
    def cosh(self) :                                        # hyperbolic cosine
        low, high = min(self.a, self.b), max(self.a, self.b)
        cosh_a = math.cosh(self.a)
        cosh_b = math.cosh(self.b)
        cosh_0 = math.cosh(0) if low <= 0 <= high else float('inf')
        min_cosh = min(cosh_a, cosh_b, cosh_0)
        max_cosh = max(cosh_a, cosh_b, cosh_0)
        if self.is_proper(): return Kaucher(min_cosh, max_cosh)
        else:                return Kaucher(max_cosh, min_cosh)    
    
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

    def sin(self) :
        s = self.range()
        _low = math.sin(s.a)
        _high = math.sin(s.b)
        min_ = min(_low, _high)
        max_ = max(_low, _high)
        r = k(math.sin(s.a),math.sin(s.b)).range()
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


    # def csc(self) : return Kaucher.RMap(self,math.sin)
    # def csc(self) :                                        # cosecant (radians)
    #     low, high = min(self.a, self.b), max(self.a, self.b)
    #     k_start = math.ceil((low/math.pi))
    #     k_end = math.floor((high/math.pi))
    #     if k_end >= k_start : r = k(-math.inf, math.inf)
    #         min_ = -math.inf 
    #         max_ = math.inf
    #     else : 
    #         _low = 1/math.sin(low)
    #         _high = 1/math.sin(high)    
    #         min_ = min(_low, _high)
    #         max_ = max(_low, _high)
    #     if self.is_proper(): return Kaucher(min_, max_)
    #     else:                return Kaucher(max_, min_)
    #def cot(self) : return Kaucher.RMap(self,math.tan)   # cotangent (radians)
    # def cot(self) :                                       # cotangent (radians)
    #     low, high = min(self.a, self.b), max(self.a, self.b)
    #     k_start = math.ceil((low/math.pi))
    #     k_end = math.floor((high/math.pi))
    #     if k_end >= k_start:
    #         min_ = -math.inf 
    #         max_ = math.inf
    #     else : 
    #         _low = 1/math.tan(low)
    #         _high = 1/math.tan(high)    
    #         min_ = min(_low, _high)
    #         max_ = max(_low, _high)
    #     if self.is_proper(): return Kaucher(min_, max_)
    #     else:                return Kaucher(max_, min_)
"""