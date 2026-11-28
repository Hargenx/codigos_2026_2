original = [1, 2, 3]
outra_lista = original # As duas lkistas apontam para o mesmo objeto na memória

outra_lista[0] = 99
print("Depois de outra_lista[0] = 99: ")
print("original:", original)
print("outra_lista:", outra_lista)

copia = original[:] #Nova lista: cópia rasa
copia[1] = 88
print("Depois de copia[1] = 88: ")
print("original:", original)
print("copia:", copia)

copia2 = original.copy() #Nova lista: cópia rasa
copia2[2] = 77
print("Depois de copia2[2] = 77: ")
print("original:", original)
print("copia2:", copia2)
