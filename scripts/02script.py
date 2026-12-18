lista = ['  backup.SQL', ' Foto.JPG', 'planilha.XLSX']

for i in range(len(lista)):
    lista[i] = lista[i].lower().strip()
    print(lista[i])