import string
import time
import itertools

zeit_start=time.perf_counter()

versuche = 0
#Damit die Versuche gezählt werden
passwort = "aaaa"
#Mein Passwort
Digits = string.ascii_lowercase +string.ascii_uppercase +string.punctuation +string.digits
for lengh in range(1, len(passwort)+1):
    for Kombi in itertools.product(Digits, repeat=lengh):
        versuch = "".join(Kombi)
        versuche += 1

        print("Test",versuche, versuch)

        if versuch == passwort:
            zeit_ende=time.perf_counter()
            print("Gefunden!")
            print("versuche:", versuche)
            print("Dein passowrt ist:", versuch)
            dauer= zeit_ende - zeit_start
            if dauer > 60:
                print("Zeit:",round(dauer / 60,1),"min")
            else:
                print("Zeit:",round(dauer,4))
            #Damit ich die Zeit sehe
            break
