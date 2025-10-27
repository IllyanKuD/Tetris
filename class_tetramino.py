from class_point import*
import numpy as np
from math import*
from random import*
from class_plateau import*

class Tetramino:
    
    def __init__(self, centre, point2, point3, point4, position, rotation, couleur):
        self.points = np.array([Point(0,0), point2, point3, point4],dtype= object)
        self.position = position
        self.rotation = rotation
        self.couleur = couleur
    
    def translater(self, vecteur):
        """ajoute un vecteur déplacement au vecteur position"""
        self.position += vecteur
        
    def tourner(self):
        """augmente la rotation de 90° dans le sens des aiguilles d’une montre"""
        self.rotation += 90
        if self.rotation == 360:
            self.rotation = 0
        
    def image(self):
        """renvoie l'image d'un tetramino dont les coordonnées sont celles du tetramino ris en parametre zjouté a son vecteur position et son angle de rotation"""
        tetra_bis = self.clonage()
        Liste = self.vecteur_rotation()
        for indice in range(4):
            Liste[indice] += self.position
        for indice2 in range(4):
            tetra_bis.points[indice2] = Liste[indice2]
        return tetra_bis
    
    def couleurs(self):
        """renvoie la premiere lettre du tetramino (afin de le mettre dans le plateau de jeu par la suite)"""
        return self.couleur[0]
    
    def clonage(self):
        """renvoie le clone d'un tetramino"""
        return Tetramino(self.points[0], self.points[1],  self.points[2], self.points[3], self.position, self.rotation, self.couleur)
        
    def vecteur_rotation(self):
        """renvoie une liste composé des points du tetramino aprés sa rotation"""
        liste  =[] 
        liste_bis = []
        angle = conversion(360-self.rotation)
        matrice_rota = np.array( [[cos(angle),-sin(angle)],
                                  [sin(angle),cos(angle)]], dtype = float)
        for indice in range(len(self.points)):
            point_bis= np.array([self.points[indice].x,self.points[indice].y])
            liste.append(multiplication_matricielle(point_bis, matrice_rota))
        for i in range(len(liste)):
            p = Point(liste[i][0], liste[i][1])
            liste_bis.append(p)    
        return liste_bis
       

    
def conversion(angle):
    """convertis un angle en degres en un angle en radian"""
    angle = (angle*pi)/180
    return angle
    
def creer_tetramino(numero):
    """creer un nouveau tetramino avec ces caracteristiques"""
    if numero == 1:
        return Tetramino(Point(0,0), Point(-1,0), Point(1,0), Point(2,0), Point(4,0), 0, "ciel")
    elif numero == 2:
        return Tetramino(Point(0,0), Point(-1,-1), Point(-1,0), Point(1,0), Point(4,1), 0, "bleu")
    elif numero == 3:
        return Tetramino(Point(0,0), Point(-1,0), Point(1,0), Point(1,-1), Point(4,1), 0, "orange")
    elif numero == 4:
        return Tetramino(Point(0,0), Point(-1,-1), Point(-1,0), Point(0,-1), Point(4,1), 0, "jaune")
    elif numero == 5:
        return Tetramino(Point(0,0), Point(-1,0), Point(0,-1), Point(1,-1), Point(4,1), 0, "green")
    elif numero == 6:
        return Tetramino(Point(0,0), Point(-1,0), Point(0,-1), Point(1,0), Point(4,1), 0, "violet")
    else:
        return Tetramino(Point(0,0), Point(-1,-1), Point(0,-1), Point(1,0), Point(4,1), 0, "rouge")

def multiplication_matricielle(vecteur,matrice):
    """renvoie une matrice etant le resultat d'un vecteur (1x2) avec une matrice (2x2)"""
    new_x = vecteur[0]*matrice[0,0] + vecteur[1]*matrice[1,0]
    new_y = vecteur[0]*matrice[0,1] + vecteur[1]*matrice[1,1]
    return np.array([round(new_x),round(new_y)])

def numero_aleatoire():
    """renvoie un numero aleatoire entre 1 et 7, utiliser pour creer un nouveau tetramino"""
    return randint(1,7)


def tourne(tetramino,plateau):
    """renvoie vers la méthode tourner si le tetramino peut tourner (utiliser lors de l'utilsation des touches)"""
    if plateau.test_piece_rotation(tetramino):
        return tetramino.tourner()

def droite(tetramino,plateau):
    """renvoie vers la methode translater si le tetramino peut translater de une case vers la droite"""
    if plateau.test_piece_translation(tetramino,Point(1,0)):
        return tetramino.translater(Point(1,0))

def bas(tetramino,plateau):
    """renvoie vers la methode translater si le tetramino peut translater de une case vers le bas"""
    if plateau.test_piece_translation(tetramino,Point(0,1)):
        return tetramino.translater(Point(0,1))

def gauche(tetramino,plateau):
    """renvoie vers la methode translater si le tetramino peut translater de une case vers la gauche"""
    if plateau.test_piece_translation(tetramino,Point(-1,0)):
        return tetramino.translater( Point(-1,0))

                
