import random

print("--- GJETT TALLET 2.0 ---")
print("Vel vanskelegheitsgrad:")
print("1. Lett      (1-10)")
print("2. Middels   (1-100)")
print("3. Vanskeleg (1-1000)")


val = input("Skriv inn valget ditt (1, 2 eller 3): ")

ovre_grense = 100  
if val == "1":
    ovre_grense = 10
    print("Du valde LETT. Lukke til!")
elif val == "2":
    ovre_grense = 100
    print("Du valde MIDDELS. Lukke til!")
elif val == "3":
    ovre_grense = 1000
    print("Du valde VANSKELEG. Wow, tøft gjort!")
else:

    ovre_grense = 1000
    print("Eg forstod ikkje valet, så eg gav deg VANSKELEG nivå!")


fasit = random.randint(1, ovre_grense)
antall_forsok = 0

while True:
    try:
      
        svar = input(f"Gjett eit tal mellom 1 og {ovre_grense}: ")
        gjett = int(svar)
        antall_forsok = antall_forsok + 1

        if gjett < fasit:
            print("For lågt!")
        elif gjett > fasit:
            print("For høgt!")
        else:
            print(f"JAAA! Du klarte det! Talet var {fasit}.")
            print(f"Du brukte {antall_forsok} forsøk.")
            break 
            
    except ValueError:
       
        print("Hei, du må skrive eit TAL, ikkje tekst!")
