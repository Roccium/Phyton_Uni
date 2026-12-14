def main():
    f=open("input.txt","r")
    new = open("output.txt","a")
    line = f.readline()
    l=[]
    counter=0
    while line !="":
        counter=counter+1
        l.append(line)
        line= f.readline()
    for x in range(counter):
        print([len(l)-(x+1)])
        new.write(l[len(l)-(x+1)])
    f.close()
    new.close()
main()