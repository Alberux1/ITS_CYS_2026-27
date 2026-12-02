file_nomi = open("nomi_pokemon.txt", "r", encoding="utf-8")

nomi_html = open("nomi_pokemon.html", "w", encoding="utf-8")

nomi_html.write("<html>\n")
nomi_html.write("<head>\n")
nomi_html.write("<title>Elenco Pokemon</title>\n")
nomi_html.write("</head>\n")
nomi_html.write("<body>\n")

nomi_html.write("<h1>Elenco Pokemon</h1>\n")

for riga in file_nomi:
    nome = riga.strip()
    nomi_html.write(f"<p><a href='https://www.google.com/search?q={nome}'>{nome}</a></p>\n")

nomi_html.write("</body>\n")
nomi_html.write("</html>\n")

nomi_html.close()