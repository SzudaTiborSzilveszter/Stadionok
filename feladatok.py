from Stadion import Stadion

stadionok_lista=[]

def beolvas():
    f = open("stadionok.txt","r",encoding="UTF-8")
    f.readline()
    stadion_lista= f.readlines()
    print(stadion_lista)
    print(type(stadion_lista))
    f.close()
    i=0
    while i < len(stadion_lista):
        sor=stadion_lista[i].strip().split(";")
        stadion=Stadion(sor[0],sor[1],int(sor[2]),sor[3],sor[4])
        stadionok_lista.append(stadion)
        i+=1

i=0
while i<len(stadionok_lista):
    print(stadionok_lista[i])
    i+=1
    
def new_yorki_stadionok():
    db=0
    i=0
    while i<len(stadionok_lista):
        if stadionok_lista[i].varos=="New York":
            db+=1
        i+=1
    return db
    """return len(stadionok_lista)"""

def csapatok_szama():
    db=0
    i=0
    while i<len(stadionok_lista):
        db+=stadionok_lista[i].csap
        i+=1
    return db

def nagyon_regi():
    ezerkilenc=[]
    i=0
    while i<len(stadionok_lista):
        ev = int(stadionok_lista[i].elso.split("-")[0])
        if ev<1900:
            ezerkilenc.append(stadionok_lista[i].nev)
        i+=1
    return ezerkilenc

def nagyon_uj():
    ketezer=[]
    i=0
    while i<len(stadionok_lista):
        ev = int(stadionok_lista[i].utol.split("-")[0])
        if ev<2000:
            ketezer.append(stadionok_lista[i].nev)
        i+=1
    return ketezer

def buffalo():
    buff_varos=[]
    i=0
    while i<len(stadionok_lista):
        if stadionok_lista[i].varos=="Buffalo":
            buff_varos.append(stadionok_lista[i].nev)
        i+=1
    return buff_varos

beolvas()