#1. Sukurkite 4 kintamuosius, kurie saugotų jūsų vardą, pavardę, gimimo metus ir šiuos metus (nebūtinai tikrus).
# Parašykite kodą, kuris pagal gimimo metus paskaičiuotų jūsų amžių ir naudodamas vardo ir pavardės kintamuosius
# atspausdintų tokį sakinį :
#"Aš esu Vardenis Pavardenis. Man yra XX metai(ų)".
import random

firstname = "Egidijus"
lastname = "G"
bornyear = 1979
nowyear = 2026
age = nowyear - bornyear
print("As esu", firstname, lastname, "Man yra", age, "metai(u).")


#2. Sukurkite du kintamuosius ir naudodamiesi funkcija random.randint(x,x)
# jiems priskirkite atsitiktines reikšmes nuo 0 iki 4.
# Didesnę reikšmę padalinkite iš mažesnės.
# Atspausdinkite rezultatą jį suapvalinę iki 2 skaičių po kablelio.

random1=random.randint(0,4)
random2=random.randint(0,4)
print("2 uzduotis. Sugeneruoti skaiciai:",random1, random2)
if random1 > random2 and random2 != 0:
    print(round(random1 / random2,2))
elif random2 > random1 and random1 != 0:
    print(round(random2 / random1,2))
elif random2 == 0 or random1 == 0:
    print ("vienas is ksaiciu yra lygus 0")
elif random2 == random1:
    print ("skaiciai lygus")

# Destytojas:
#if r1 != 0 and r2 != 0:
#   if r1>r2:
#        print(round(r1/r2, 2))
#   else:
#       print(round(r2/r1, 2))
#else:
#print("dalyba is nulio negalima")

#irenos o sprendimas
#score = random.randint(0,4)
#score2 = random.randint(0,4)

#big = max(score, score2)
#small = min(score, score2)

#if small == 0:
#    print("Division by zero is not possible")
#else:
#    print(f"{big / small:.2f}")


#print(f"turime skaicius {r1} ir {r2}")
#print(f"turime skaicius {r1:10} ir {r2:10}") # tarpas vieta skirta skaiciams ^centruoja, <> nurodo nuo kurios puses raso skaicius



#3. Sukurkite tris kintamuosius ir naudodamiesi funkcija random.randint(x,x)
# jiems priskirkite atsitiktines reikšmes nuo 0 iki 25.
# Raskite ir atspausdinkite kintąmąjį turintį vidurinę reikšmę.

sk1=random.randint(0,25)
sk2=random.randint(0,25)
sk3=random.randint(0,25)
print("3 uzduotis. Sugeneruoti skaiciai:",sk1,sk2, sk3)
print("vidurinis skaicius")
if sk1<sk2 and sk2<sk3:
    print(sk2)
if sk2<sk3 and sk3<sk1:
    print(sk3)
if sk3<sk1 and sk1<sk2:
    print(sk1)
if sk1>sk2 and sk2>sk3:
    print(sk2)
if sk2>sk3 and sk3>sk1:
    print(sk3)
if sk3>sk1 and sk1>sk2:
    print(sk1)
if sk3 == sk1:
    print(sk1)
if sk1 == sk2:
    print(sk2)
if sk3 == sk2:
    print(sk3)
if sk3 == sk2 == sk1:
    print(sk3)

#destytojo sprendimas
#if r1 < r2 < r3 or 1 > r2 > r3:
#   print(r2)
#elif r2 < r3 < r1 or r2 > r3 > r1:
#   print(r3)
#elif r3 < r1 < r2 or r3 > r1 > r2:
#   print(r1)
#else:
# print("neatitinka salygos")
#
#sum=r1+r2+r3
#print(sum - min(r1,r2,r3) - max(r1,r2,r3))



#4. Įvedami skaičiai - a, b, c –kraštinių ilgiai, trys kintamieji (naudokite random.randint(x,x) funkciją nuo 1 iki 10).
# Parašykite Python programą, kuri nustatytų, ar galima sudaryti trikampį ir atsakymą atspausdintų.

leght1 = random.randint(1,10)
leght2 = random.randint(1,10)
leght3 = random.randint(1,10)


print("4 uzduotis. Krastiniu ilgiai:", leght1, leght2,leght3)

if (leght1+leght2>leght3 and leght2+leght3>leght1 and leght1+leght3>leght2):
    print("trikampi galima sudaryti")
else:
    print("trikampio NEGALIMA sudaryti")

# 5. Sukurkite keturis kintamuosius ir random.randint(x,x) funkcija sugeneruokite jiems reikšmes nuo 0 iki 2.
# Suskaičiuokite kiek yra nulių, vienetų ir dvejetų. (sprendimui masyvo nenaudoti).

r1 = random.randint(0,2)
r2 = random.randint(0,2)
r3 = random.randint(0,2)
r4 = random.randint(0,2)

print("5 uzduotis random skaiciai", r1, r2, r3, r4)

zeros = 0
ones = 0
twos = 0

if r1 ==0:
    zeros += 1  #zeros = zeros + 1
if r2 ==0:
    zeros += 1
if r3 ==0:
    zeros += 1
if r4 ==0:
    zeros += 1

if r1 ==1:
    ones += 1
if r2 ==1:
    ones += 1
if r3 ==1:
    ones += 1
if r4 ==1:
    ones += 1

if r1 ==2:
    twos += 1
if r2 ==2:
    twos += 1
if r3 ==2:
    twos += 1
if r4 ==2:
    twos += 1

print (zeros, ones, twos)

#6. Naudokite funkcija random.randint(x,x). Sukurkite ir atspausdinkite 3 skaičius nuo -10 iki 10.
# Skaičiai mažesni už 0 turi būti  laužtiniuose skliaustuose [], 0 -  (), didesni už 0 {}.   [-4],  (0)

r1 = random.randint(-10,10)
r2 = random.randint(-10,10)
r3 = random.randint(-10,10)

print("6. uzduotis. Sugeneruoti skaiciai:", r1, r2, r3)

if  r1 < 0:
    print("[", r1, "]")
if  r2 < 0:
    print("[", r2, "]")
if r3 < 0:
    print("[", r3, "]")

if  r1 > 0:
    print("{", r1, "}")
if  r2 > 0:
    print("{", r2, "}")
if r3 > 0:
    print("{", r3, "}")

if  r1 == 0:
    print("(", r1, ")")
if  r2 == 0:
    print("(", r2, ")")
if r3 == 0:
    print("(", r3, ")")

#7. Įmonė parduoda žvakes po 1 EUR. Perkant daugiau kaip 1000 vienetų taikoma 3 % nuolaida,
# daugiau kaip 2000 vienetų- 4 % nuolaida.
# Parašykite programą, kuri skaičiuos žvakių kainą ir atspausdintų atsakymą kiek žvakių ir kokia kaina perkama.
# Žvakių kiekį generuokite random.randint(x,x) funkcija nuo 5 iki 3000.

zv = random.randint(5,3000)
kaina = 1

print("7. uzduotis sugeneruotas kiekis zvakiu", zv)

if zv >= 1000 and zv < 2000:
    print("Zvakiu kaina:", (kaina * zv) - (kaina * zv)*0.03, "Perkama: ",zv, "Vieneto kaina: ", ((kaina * zv) - (kaina * zv)*0.03) / zv)
elif zv >= 2000:
    print("Zvakiu kaina:", (kaina * zv) - (kaina * zv)*0.04, "Perkama: ",zv, "Vieneto kaina: ", ((kaina * zv) - (kaina * zv)*0.04) / zv)
elif zv < 1000:
    print("Zvakiu kaina:", (kaina * zv), "Perkama: ",zv, "Vieneto kaina: ", (kaina * zv) / zv)


#8. Naudokite funkcija random.randint(x,x). Sukurkite tris kintamuosius su atsitiktinėm reikšmėm nuo 0 iki 100.
# Paskaičiuokite jų aritmetinį vidurkį. Ir aritmetinį vidurkį atmetus tas reikšmes, kurios yra mažesnės nei 10 arba didesnės nei 90.
# Abu vidurkius atspausdinkite. Rezultatus apvalinkite iki sveiko skaičiaus.

r1 = random.randint(0,100)
r2 = random.randint(0,100)
r3 = random.randint(0,100)

suma = r1 + r2 + r3
print(" 8. uzduotis. Sugeneruoti kintamieji:", r1, r2, r3)
print("Aritmetinis vidurkis:", round (suma / 3, 2))
sum = 0
count = 0
if r1 > 10 and r1 < 90:
    sum = sum + r1
    count = count + 1
if r2 > 10 and r2 < 90:
    sum = sum + r2
    count = count + 1
if r3 > 10 and r3 < 90:
    sum = sum + r3
    count = count + 1
if count == 0:
    print("Vidurkis be maziau nei 10 ir be daugiau nei 90: nera tinkamu skaiciu")
if count > 0:
    vidurkis2 = sum / count
    print("Vidurkis be maziau nei 10 ir be daugiau nei 90:", round(vidurkis2, 2))



# papildomos uzduotys
# 9. Padarykite skaitmeninį laikrodį, rodantį valandas, minutes ir sekundes.
# Valandom, minutėm ir sekundėm sugeneruoti panaudokite funkciją random.randint(x,x).
# Sugeneruokite skaičių nuo 0 iki 300. Tai papildomos sekundės. Skaičių pridėkite prie jau sugeneruoto laiko.
# Atspausdinkite laikrodį prieš ir po sekundžių pridėjimo ir pridedamų sekundžių skaičių.

#destytojo sprendimas:

h = random.randint(0,23)
m = random.randint(0,23)
s = random.randint(0,23)
s_add = random.randint(0,23)
print(h,m,s,s_add, sep=":")
print(s+s_add)
print((s+s_add) / 60)
print((s+s_add) // 60)
print((s+s_add) % 60)

print(f'{m} + {(s+s_add) // 60} = {m + (s+s_add) // 60}')

m += (s+s_add) // 60
s += (s+s_add) % 60
h +=  h +(m // 60) if h +m // 60 < 24 else (h+m // 60) - 24
m = m % 60

print(h,m,s, sep=":")

# 10. Naudokite funkcija random.randint(x,x). Sugeneruokite 6 kintamuosius su atsitiktinem reikšmėm nuo 1000 iki 9999.
# Atspausdinkite reikšmes viename stringe, išrūšiuotas nuo didžiausios iki mažiausios, atskirtas tarpais.
# Naudoti ciklų ir masyvų NEGALIMA.


