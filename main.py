from class_plateau import *
from class_point import *
from class_tetramino import *
from affichage import *

# Algorithme principale du tetris :
def jeux():
    """porgramme principale mettant en relation les differentes fonctions afin de lancer une partie et de jouer"""
    plateau= Plateau()
    ecran = Interface(30,22 , "Tetris")
    temporisation = 5
    t = creer_tetramino(numero_aleatoire())
    plateau.dessiner(t)
    affichage(ecran,plateau,t)
    while not(game_over(plateau, t, ecran)):
        t_suivant = creer_tetramino(numero_aleatoire())
        affichage_tetramino_suivant(ecran, t_suivant)
        affichage_score(ecran,plateau)
        affichage(ecran,plateau,t)        
        while plateau.test_piece_translation(t,Point(0,1)):
            t.translater(Point(0,1))
            plateau.dessiner(t)
            ecran.utilisation_touche(t,plateau)
            plateau.dessiner(t)
            affichage(ecran, plateau, t)
            ecran.pause(temporisation)
        plateau.dessiner(t)
        plateau.supression_total()
        t = t_suivant
        temporisation += 0.001*temporisation
        supprimer_affichage_tetra(ecran)    
    print("PERDUE")

def affichage(ecran, plateau, t):
    """affiche le plateau sur un ecran, en prenant en parametre le tetramino en mouvement"""
    for y in range(20):
        for x in range(10):
            ecran.curseur(x+5,y+1)
            if plateau.liste[y][x] == " ":
                ecran.write( "p", fgcolor=ecran.COULEUR['plateau_jeu'],
                bgcolor=ecran.COULEUR['plateau_jeu'])
            else:
                ecran.write("t", fgcolor=ecran.COULEUR[plateau.liste[y][x]],
                bgcolor=ecran.COULEUR[plateau.liste[y][x]])
        contour_plateau(ecran,plateau)
    ecran.mise_a_jour()

def affichage_tetramino_suivant(ecran, tetra_suivant):
    """affiche le tetramino suivant sur la droite de l'ecran"""
    ecran.curseur(16,7)
    ecran.write( "Piece suivante : ", fgcolor=ecran.COULEUR['noir'],
                bgcolor=ecran.COULEUR['fond_jeu'])
    x=20
    y=10
    ecran.curseur(x,y)
    for p in range(len(tetra_suivant.points)):       
        x = tetra_suivant.points[p].x
        y = tetra_suivant.points[p].y
        ecran.curseur(x+19,y+10)
        ecran.write( " ", fgcolor=ecran.COULEUR[tetra_suivant.couleurs()],
                bgcolor=ecran.COULEUR[tetra_suivant.couleurs()])
    ecran.mise_a_jour()

def supprimer_affichage_tetra(ecran):
    """supprime l'affcihage du tetramino suivant a droite de l'ecran"""
    for y in range(10):
        for x in range(20):
            ecran.curseur(15+x, 5+y)
            ecran.write( ".", fgcolor=ecran.COULEUR['fond_jeu'],
                    bgcolor=ecran.COULEUR['fond_jeu'])
    
def affichage_score(ecran,plateau):
    """affiche le score en direct"""
    ecran.curseur(22,20)
    ecran.write( str(plateau.score), fgcolor=ecran.COULEUR['noir'],
                bgcolor=ecran.COULEUR['fond_jeu'])
    ecran.curseur(20,18)
    ecran.write("Score", fgcolor=ecran.COULEUR['noir'],
                bgcolor=ecran.COULEUR['fond_jeu'])
    ecran.mise_a_jour()
    
def affichage_score_fin(ecran,plateau):
    """affiche le score final sur l'ecran de fin"""
    ecran.curseur(10,12)
    ecran.write("Score final :"+str(plateau.score), fgcolor=ecran.COULEUR['r'],
                bgcolor=ecran.COULEUR['noir'])
    ecran.mise_a_jour()
    
def contour_plateau(ecran,plateau):
    """affiche un contour sur l'ecran, autour du plateau de jeu"""
    x = 0
    y = 0
    while x < plateau.largeur+2:
        ecran.curseur(x+4,y)
        ecran.write( "p", fgcolor=ecran.COULEUR['noir'],
                        bgcolor=ecran.COULEUR['noir'])
        x+=1
    while y<plateau.longueur+2:
        ecran.curseur(x+3,y)
        ecran.write( "p", fgcolor=ecran.COULEUR['noir'],
                        bgcolor=ecran.COULEUR['noir'])
        y+=1
    x = 0
    while x<plateau.largeur:
        ecran.curseur(x+4,y)
        ecran.write( "p", fgcolor=ecran.COULEUR['noir'],
                        bgcolor=ecran.COULEUR['noir'])
        x+=1
    y=0
    x=0
    while y <plateau.longueur+1:
        ecran.curseur(x+4,y)
        ecran.write( "p", fgcolor=ecran.COULEUR['noir'],
                        bgcolor=ecran.COULEUR['noir'])
        y+=1
    ecran.mise_a_jour()
    

def game_over(plateau, tetramino,ecran):
    """affiche un ecran de fin, indiquant la fin de patie"""
    if not(plateau.premiere_position_possible(tetramino)):
        for y in range(24):
            for x in range(30):
                ecran.curseur(x,y)
                ecran.write( "G", fgcolor=ecran.COULEUR['noir'],
        bgcolor=ecran.COULEUR['noir'])
        affichage_score_fin(ecran,plateau)
        ecran.curseur(10,15)
        ecran.write( "Game Over", fgcolor=ecran.COULEUR['r'],
        bgcolor=ecran.COULEUR['noir'])
        ecran.mise_a_jour()
        return True
    return False

jeux()
        
        
    
    