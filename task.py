import numpy as np
import matplotlib.pyplot as plt
var=int(input("est ce que vous preferer que le graphe apparait a partir d une expresion ou un tab 1 ou 2 "))
if var==1:
    n=input("donner votre expression ")
    x=np.linspace(-10,10,1000) 
    y=eval(n)
    plt.plot(x,y,color="yellow")
    plt.axhline(0)
    plt.axvline(0)
    plt.show()
elif var==2:
    n=int(input("donner la taille du tab "))
    x=list()
    for i in range (n):
        val=int(input("donner la valeur"))
        x.append(val)
    plt.plot(x,color="red")
    plt.show()
else:
    var=int(input("est ce que vous preferer que le graphe apparait a partir d une expresion ou un tab 1 ou 2 "))
    
