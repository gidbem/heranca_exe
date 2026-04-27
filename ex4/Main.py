from Smartphone import Smartphone
from Notebook import Notebook

#testando

#Smartphone
class DispositivoHibrido1(Smartphone, Notebook):
    pass

#Notebook
class DispositivoHibrido2(Notebook, Smartphone):
    pass


hibrido_1 = DispositivoHibrido1()
hibrido_1.conectar_internet()  #Conectando via 5G

hibrido_2 = DispositivoHibrido2()
hibrido_2.conectar_internet()  #Conectando via Wi-Fi