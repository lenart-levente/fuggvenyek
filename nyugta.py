hossz=30
""" globális változó, az eljárásokon kívül van def"""
def nyugta():
    disz_sor("*")
    szoveg_kozepre("NYUGTA")
    disz_sor("*")
    tetel_ar('tetel1',1234.20,'Ft')
    tetel_ar('tetel2',45.12,'Ft')
    tetel_ar('tetel2',232.35,'Ft')
    disz_sor("=")
    osszeg(1234.20,45.12,232.35)
    disz_sor("*")
    szoveg_kozepre("CÉG")
    disz_sor("*")

def disz_sor(kar:str="*"):
    """ kar - lokális váltzó, csak ebben az eljárásban látszik """
    print(kar*hossz)

def szoveg_kozepre(felirat:str):
    """ felirat - lokális változó, csak ebben az eljárásban látszik """
    print(f"*{felirat:^{hossz-2}}*")



def tetel_ar(tetel:str,ar:float,penznem:str='Ft'):
    """ tetel, ar - lokális változó, csak ebben az eljárásban látszik """
    hossz2=hossz-len(tetel)-1-len(penznem)
    print(f"{tetel}{ar:>{hossz2}.2f}{penznem}")

def osszeg(ar1:float,ar2:float,ar3:float):
    eredmeny=ar1+ar2+ar3
    """ függvény - van visszatérési értéke """
    return eredmeny




