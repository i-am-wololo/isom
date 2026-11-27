import io
from os import system

"""Ce Programme sert a diviser le fichier rgb.txt en un dictionnaire
contenant les clés nom de couleurs et les valeurs RVB"""

def file_open(file_name : str, mode : str) -> io.TextIOWrapper :
    try :
        file = open(file_name, mode)
    except FileNotFoundError as e :
        print("Error :", e)
        file = None
    except PermissionError as p:
        print("Error :", p)
        file = None
    return file

# La fonction file_open ouvre un fichier et affiche
# le descripteur si le fichier est ouvert avec succes
# sinon affiche le type d'erreur.  

def content(file_name : str) -> None :
    system(f"cat -n {file_name}")
    return None

# Affiche das le terminal le contenu du fichier 
# avec les lignes numérotées

def parse_normalize(line : str) -> tuple :
    line = line.strip()
    line = line.split()
    rvb = (int(line[0]), int(line[1]), int(line[2]))
    name = line[3][0]
    dcount = 0
    for i in range(1, len(line[3])):
        if line[3][i].isdigit():
            dcount += 1
        if line[3][i].isdigit() and not line[3][i-1].isdigit():
            name += "_" + line[3][i]
        elif line[3][i] == line[3][i].upper() and not line[3][i-1].isdigit():
            name += "_" + line[3][i]
        else : 
            name += line[3][i]

    if dcount != 0:
        name = name[:-dcount] + (3-dcount) * "0" + name[-dcount:]

    name = name.lower()
    return rvb, name

# Reçoit une ligne du fichier en parametre, la normalize
# et la sépare en valeurs rvb et son nom 

def dict_create(file : io.TextIOWrapper) -> dict :
    colors_temp = dict()
    colors = dict()
    line = file.readline()
    while line != "":
        line = file.readline()
        if line == "":
            break
        l = parse_normalize(line)
        colors_temp[l[0]] = l[1]
    for key in colors_temp.keys() :
        colors[colors_temp[key]] = key
    return colors

# Lit le fichier ligne par ligne et a chaque ligne lue, elle
# récupere son nom en clé et ses valeurs RVB dans un dictionnaire

def sort_colors(colors : dict) -> list :
    sorted_colors = [key for key in colors.keys()]
    sorted_colors = sorted(sorted_colors)
    for name in range(len(sorted_colors)):
        temp = sorted_colors[name].split("_")
        new_name = ""
        for sep in temp:
            new_name += sep[0].upper() + sep[1:] + " "
        sorted_colors[name] = [new_name[:-1], sorted_colors[name]]

    if __name__ == "__main__":
        for name in sorted_colors:
            chain = f"{name[0] + (25 - len(name[0])) * " "}|      {colors[name[1]][0]}-{colors[name[1]][1]}-{colors[name[1]][2]}"
            print(chain)

    return sorted_colors

if __name__ == "__main__":    
    file_name = "rgb.txt"
    file = file_open(file_name, "r")
    colors_dico = dict_create(file)
    sorted_colors = sort_colors(colors_dico)
    print(len(sorted_colors))

# Trie les couleurs par ordre alphabétque dans une liste puis
# les affiche avec le code RVB