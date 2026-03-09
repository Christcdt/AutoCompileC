from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
import sys
from PyQt5.QtWidgets import QApplication, QWidget , QFileDialog 
from PyQt5.QtGui import QIcon
import subprocess
import keyboard

# Définition de l'application 
app = QApplication(sys.argv)

# Paramètre de la fenètre
window = QWidget()
window.setWindowIcon(QIcon('image/engrenages.ico'))
window.setGeometry(100, 100, 400, 400) # Définit la position et la taille de la fenêtre
window.setWindowTitle("Compilateur C")  
window.setMaximumSize(400,400)
file=[]
def open_file():
    # Demander à l'utilisateur de sélectionner un fichier
    filename, _ = QFileDialog.getOpenFileName(None, "Sélectionner un fichier", "", "Tous les fichiers (*)")
    a = str(filename).split("/")
    ghj=a[:-1]
    ghk="/".join(ghj)+"/"
    open_file_path=QLabel(filename,window)
    open_file_path.move(window.width() //2- open_file_btn.width()//2 - 35, window.height() //2 - open_file_btn.height()//2 -20)
    open_file_path.show()
    file.append(filename)
    file.append(ghk)
    return filename

def compiler():
    file_name=str(file[0])
    file_name_split=file_name.split("/")
    index=len(file_name_split)-1
    index_avec_ext=str(file_name_split[index])
    index_sans_ext=str(index_avec_ext).split(".")
    file.append(index_sans_ext)
    index_name_path_sans=file[1]
    subprocess.run(f'cd {index_name_path_sans} && gcc "{index_avec_ext}" -o main',shell=True)

def lancer():
    subprocess.run(f'cd {file[1]} && ./{file[2]}',shell=True)
# s=QPushButton("f",window)
# s.clicked.connect(compiler)
explanation='''
--------------------------------------------------------------------------------------------
|       Utilisation :                                                                      
|           1. Choisir le fichier .c a compiler
|           2. Sauvergarder le fichier (ctrl+s) 
|           3. Puis appuyer sur les touches (ctrl+alt+p) pour lancer la compilation
|           4. Depuis le Terminal lancer le script (.exe) comme ceci (./monscript.exe)
|
|           NB: Pour changer de programme c a compiler veuillez changer de dossier \n
|           et de relancer l'application
----------------------------------------------------------------------------------------------
'''
Explication=QLabel(explanation,window)
Explication.show()
open_file_btn=QPushButton("Ouvrir Fichier",window)
open_file_btn.clicked.connect(open_file)
open_file_btn.resize(100, 50)
open_file_btn.move(window.width() //2- open_file_btn.width()//2, window.height() //2 - open_file_btn.height()//2)
open_file_btn.show()

#keyboard.add_hotkey("ctrl+alt+p",compiler)
#keyboard.add_hotkey("ctrl+alt+r",lancer)


# Affichage de la fenetre   
window.show() 
sys.exit(app.exec_())


