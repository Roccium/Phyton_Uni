def main():
    f= open("input.txt","r")
    try:
        line = f.readline()
        while line!="":
            frase = line.split(";")
            if(len(frase)!=4):
                raise ValueError
            for x in range(4):
                if(x==2):
                    v= float(frase[x])
                else:
                    v= str(frase[x])
            line= f.readline()
    except ValueError:
        print("Errrori nella formattazzione")
    finally:
        print("completato")
    f.close()
main()