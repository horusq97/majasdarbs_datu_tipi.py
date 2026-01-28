# 1. Numbers & Strings


# Definējam skaitļu mainīgos
skaitlis_int = 10          # int tips
skaitlis_float = 3.5       # float tips

# Aprēķinām summu
summa = skaitlis_int + skaitlis_float

# Izvadām rezultātu
print(summa)
print("Skaitlu summa ir:", summa)

# Definējam teksta mainīgo
teksts = "es macos vilanos"

# Izvadām teksta garumu
print("Teksta garums:", len(teksts))

# Izvadām pirmo simbolu
print("Pirmais simbols:", teksts[0])

# Izvadām tekstu apgrieztā secībā
print("Apgriezts teksts:", teksts[::-1])


# 2. Lists


# Izveidojam sarakstu ar dažādiem datu tipiem
saraksts = [1, "Python", 3.14, True, 50]

# Izvadām visu sarakstu
print("Saraksts:", saraksts)

# Izvadām pirmo elementu
print("Pirmais elements:", saraksts[0])

# Izvadām pēdējo elementu
print("Pedejais elements:", saraksts[-1])

# Pievienojam jaunu elementu
saraksts.append("Jauns elements")

# Nomainām vienu esošu elementu
saraksts[1] = "Programmesana"

# Izvadām elementu skaitu
print("Elementu skaits saraksta:", len(saraksts))



# 3. Dictionary


# Izveidojam vārdnīcu ar informāciju par sevi
persona = {
    "vards": "Viktors",
    "vecums": 17,
    "pilseta": "Vilani"
}

# Izvadām vērtības izmantojot atslēgas
print("Vards:", persona["vards"])
print("Vecums:", persona["vecums"])
print("Pilseta:", persona["pilseta"])


# Izveidojam sarakstu ar dažādiem datu tipiem
dati = [5, "Python", ["kurss": "Programmesana"]]

# Izvadām visu sarakstu
print("Datu saraksts:", dati)

# Izvadām katru elementu atsevišķi
print(dati[0])
print(dati[1])
print(dati[2])

# Darbs ar vārdnīcu sarakstā
print("Kurss:", dati[2]["kurss"])


dati[2]["skola"] = "Vidusskola"

# Teksta apstrāde
teksts_no_saraksta = dati[1]

print("Teksta garums:", len(teksts_no_saraksta))
print("Lielie burti:", teksts_no_saraksta.upper())
print("Apgriezts teksts:", teksts_no_saraksta[::-1])
