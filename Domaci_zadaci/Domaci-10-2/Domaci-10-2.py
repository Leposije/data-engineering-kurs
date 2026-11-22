import numpy as np



# 1. Broj aktivnih korisnika tokom 12 sati
users = np.array([120, 150, 180, 200, 250, 230,
                  210, 190, 170, 160, 140, 130])


print("Broj korisnika za peti sat:", users[4])
# Broj korisnika za peti sat:250



print("Korisnici za poslednja četiri sata:", users[-4:])
# Broj korisnika za poslednja četiri sata: [170 160 140 130]




print("Ukupan broj korisnika:", np.sum(users))
# Ukupan broj korisnika:2130




print("Prosečan broj korisnika:", np.mean(users))
# Prosečan broj korisnika po satu: 177.5


print("Najveći broj korisnika:", np.max(users))
# Najveći broj korisnika: 250

print("Sat sa najviše korisnika:", np.argmax(users) + 1)
# Sat sa najvećim brojem korisnika 5




# 2. CPU, RAM i disk usage za pet servera

servers = np.array([
    [45, 60, 70],
    [80, 75, 65],
    [30, 40, 50],
    [90, 85, 95],
    [60, 55, 45]
])


print("\nDimenzije matrice:", servers.shape)

print("Broj servera:", servers.shape[0])
print("Broj metrika:", servers.shape[1])

print("Prosek CPU, RAM i disk:",
      np.mean(servers, axis=0))

print("Prosečna potrošnja po serverima:",
      np.mean(servers, axis=1))

print("Server sa najvećom prosečnom potrošnjom:",
      np.argmax(np.mean(servers, axis=1)) + 1)

# Dimenzije matrice: (5, 3)
# Broj servera: 5
# Broj metrika: 3
# Prosek CPU, RAM i disk: [61. 63. 65.]
# Prosečna potrošnja po serverima: [58.33333333 73.33333333 40.         90.         53.33333333]
# Server sa najvećom prosečnom potrošnjom: 4






# 3. Vreme izvršavanja 15 procesa

processes = np.array([25, 45, 120, 80, 150,
                      35, 95, 110, 60, 40,
                      130, 75, 20, 105, 55])


print("\nProcesi duži od 100 sekundi:",
      processes[processes > 100])

print("Procesi između 40 i 100 sekundi:",
      processes[(processes >= 40) & (processes <= 100)])


print("Broj procesa kraćih od 50 sekundi:",
      np.sum(processes < 50))


print("Indeksi procesa dužih od 100 sekundi:",
      np.where(processes > 100)[0])


print("Prosečno vreme izvršavanja:",
      np.mean(processes))

# Procesi duži od 100 sekundi: [120 150 110 130 105]
# Procesi između 40 i 100 sekundi: [45 80 95 60 40 75 55]
# Broj procesa kraćih od 50 sekundi: 5
# Indeksi procesa dužih od 100 sekundi: [ 2  4  7 10 13]
# Prosečno vreme izvršavanja: 76.33333333333333
