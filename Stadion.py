class Stadion:
    def __init__(self,nev:str,varos:str,csap:int,elso:str,utol:str):
        self.nev=nev
        self.varos=varos
        self.csap=csap
        self.elso=elso
        self.utol=utol

    def __str__(self):
        txt= f"{self.nev} {self.varos} {self.csap} {self.elso} {self.utol}"
        return txt
    
      
    