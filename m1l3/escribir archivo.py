# Este fragmento nos permite escribir en un archivo de texto
f = open('text.txt', 'w', encoding='utf-8')
f.write('esta linea remplaza la anterior linea')
f.close()