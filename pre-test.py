'''
La mappa dei posti a teatro è rappresentata da una tabella con i prezzi
dei biglietti
per ciascun posto, come questa.
10, 10, 10, 10, 10, 10, 10, 10, 10, 10
10, 10, 10, 10, 10, 10, 10, 10, 10, 10
10, 10, 10, 10, 10, 10, 10, 10, 10, 10
10, 10, 20, 20, 20, 20, 20, 20, 10, 10
10, 10, 20, 20, 20, 20, 20, 20, 10, 10
10, 10, 20, 20, 20, 20, 20, 20, 10, 10
20, 20, 30, 30, 40, 40, 30, 30, 20, 20
20, 30, 30, 40, 50, 50, 40, 30, 30, 20
30, 40, 50, 50, 50, 50, 50, 50, 40, 30
Scrivere un programma che chieda all’utente di scegliere o un posto
(fornendo riga e colonna), o un prezzo o l’uscita dal programma. Quando
l’utente specifica un posto, accertarsi che sia libero e che le coordinate
siano all’interno della tabella.
Quando, invece, specifica un prezzo, assegnare un posto qualsiasi tra
quelli disponibili a quel prezzo (se ve ne sono).
Contrassegnare con un prezzo uguale a 0 i posti già venduti. 

[10, 10, 10, 10, 10, 10, 10, 10, 10, 10]
[10, 10, 10, 10, 10, 10, 10, 10, 10, 10]
[10, 10, 10, 10, 10, 10, 10, 10, 10, 10]
[10, 10, 20, 20, 20, 20, 20, 20, 10, 10]
[10, 10, 20, 20, 20, 20, 20, 20, 10, 10]
[10, 10, 20, 20, 20, 20, 20, 20, 10, 10]
[20, 20, 30, 30, 40, 40, 30, 30, 20, 20]
[20, 30, 30, 40, 50, 50, 40, 30, 30, 20]
[30, 40, 50, 50, 50, 50, 50, 50, 40, 30]
'''
import random
rnd = random
l=[10, 10, 10, 10, 10, 10, 10, 10, 10, 10,
10, 10, 10, 10, 10, 10, 10, 10, 10, 10,
10, 10, 10, 10, 10, 10, 10, 10, 10, 10,
10, 10, 20, 20, 20, 20, 20, 20, 10, 10,
10, 10, 20, 20, 20, 20, 20, 20, 10, 10,
10, 10, 20, 20, 20, 20, 20, 20, 10, 10,
20, 20, 30, 30, 40, 40, 30, 30, 20, 20,
20, 30, 30, 40, 50, 50, 40, 30, 30, 20,
30, 40, 50, 50, 50, 50, 50, 50, 40, 30]
l2d=list(range(9))
index=0
for x in range(9):
    temp=[]
    for y in range(10):
        temp.append(l[(x*10)+index])
        index=(index+1)%10
    l2d[x]=temp

def posto_coordinate(x,y):
    if(l2d[x][y]!=0):
        print("costo per il posto:",l2d[x][y])
        l2d[x][y]=0
    else:
        print("il posto è gia occupato")    
    main()
def posto_prezzo(prezzo):
    check=False
    for x in range(len(l2d)):
        for t in range(10):
                check=check or l2d[x][t]==prezzo
    while check:
        x=rnd.randrange(0,9)
        y=rnd.randrange(0,10)
        if(l2d[x][y]==prezzo):
            print("posto a ",y,",",x)
            break
    if(not check):
        print("il posto che cerca al prezzo che vuole non c'è")
    main()

def main():
    start= int(input("inserire 1 per scegliere il posto, 2 per sceglierlo tramite costo e 0 per uscire dal programma: "))
    match(start):
        case 1:
            for x in range(len(l2d)):
                print(x,l2d[x])
            a=100
            b=100
            while a>=9 or b>=10:
                a,b = str(input("inserire le coordinate per il posto [x,y]")).split(",")
                a=int(a)
                b=int(b)
                if(a>=9 or b>=10):
                    print("out of index reinserire")
            posto_coordinate(a,b)
        case 2:
            lp=[10,20,30,40,50]
            p=0
            while p not in lp:
                p = int(input("inserire il prezzo desiderato[10,20,30,40,50]"))
            posto_prezzo(p)
        case _:
            print("uscita dal programma")

main()