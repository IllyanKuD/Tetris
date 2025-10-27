#BROUART LENNY & KUDERSKI ILLYAN CP1 TP1

from class_point import*
import numpy as np
from math import *
from random import *
from class_tetramino import*


class Plateau():
    def __init__(self):
        self.largeur= 10
        self.longueur=20
        self.score= 0
        plat=[[" " for i in range(self.largeur)]for k  in range (self.longueur)]
        self.liste=plat
    
    def __str__(self):
        ch = ""
        for k in range(self.longueur):
            ch += '\n' + str(self.liste[k])
        return ch
    
    def dessiner(self, tetramino):
        """permet d'ajouter un tetramino au plateau"""
        tetramino_bis=tetramino.image()
        for p in range(len(tetramino_bis.points)):
            x = tetramino_bis.points[p].x
            y = tetramino_bis.points[p].y
            self.liste[y][x] = tetramino_bis.couleurs()
        return self
    
    def suppression_piece(self,tetramino):
        """supprime le tetramino en parametre du plateau"""
        tetramino_bis=tetramino.image()
        for p in range(len(tetramino_bis.points)):            
            x = tetramino_bis.points[p].x
            y = tetramino_bis.points[p].y
            self.liste[y][x] = " "
            
    def premiere_position_possible(self, tetramino) :
        """verifie si le tetramino peut etre placé a sa position initiale"""
        tetra_bis = tetramino.clonage()
        tetra_bis.translater(Point(1,0))
        tetra_bis = tetra_bis.image()
        self.suppression_piece(tetramino)
        for p in range(len(tetra_bis.points)):
            x = tetra_bis.points[p].x
            y = tetra_bis.points[p].y
            if self.liste[y][x] != " ":
                return False
        return True                
        
        
    def test_piece_translation(self,tetramino,vecteur):
        """verifie si un tetramino peut translater par le vecteur pris en parametre dans le plateau et ajoute la nouvelle position du tetramino si le test est verifie"""
        t1= tetramino.clonage()
        self.suppression_piece(tetramino)
        t1.translater(vecteur)
        t2 = t1.image()
        if not(self.verification_bord(t2, vecteur)):
            return False        
        for p in range(len(t2.points)):
            x = t2.points[p].x
            y = t2.points[p].y
            if self.liste[y][x]!=" ":
                return False        
        return True
    
    def test_piece_rotation(self,tetramino):
        """verifie si le tetramino peut tourner de son angle de rotation dans le plateau et ajoute la nouvelle position du tetramino si le test est verifié"""
        self.suppression_piece(tetramino)
        t1= tetramino.clonage()
        t1.tourner()
        t2= t1.image()
        if not(self.verification_bord(t2, Point(0,0))):
            self.dessiner(tetramino)
            return False
        for p in range(len(t2.points)):
            x = t2.points[p].x
            y = t2.points[p].y
            if self.liste[y][x]!=" ":
                self.dessiner(tetramino)
                return False
        self.dessiner(t1)
        return True   
    
    
    def verification_bord(self,tetramino,vecteur):
        """verifie si l'image d'un tetramino par le vecteur pris en parametre est dans le plateau (renvoie faux si ce n'est pas le cas"""
        for p in range(len(tetramino.points)):
            x = tetramino.points[p].x
            y = tetramino.points[p].y
            if self.coordonnees_incorrectes(x,y):
                return False
        if vecteur.y == 1:
            if not(self.verification_bord_bas(tetramino)):
                return False
        if vecteur.x == 1:
            if not(self.verification_bord_droit(tetramino)):
                   return False
        if vecteur.x == -1:
            if not self.verification_bord_gauche(tetramino):
                   return False
        return True
    
    def coordonnees_incorrectes(self,x,y):
        """verifie si les coordonées x, y sont comprise dans le plateau"""
        return x<0 or x>self.largeur or y<=0 or y>self.longueur
        
        
    def verification_bord_gauche(self,tetramino):
        """verifie si un tetramino ne depasse pas le bord gauche du plateau"""
        for p in range(len(tetramino.points)):
            x = tetramino.points[p].x
            if x<0:
                return False
        else:
            return True
        
    def verification_bord_droit(self,tetramino):
        """verifie si un tetramino est ne depasse pas le bord droite du plateau"""
        for p in range(len(tetramino.points)):
            x = tetramino.points[p].x
            if x > 9:
                return False
        else:
            return True
    
    def verification_bord_bas(self,tetramino):
        """verifie si un tetramino est ne depasse pas le bord gauche du plateau"""
        for p in range(len(tetramino.points)):
            y = tetramino.points[p].y
            if y >= 20:
                return False
        else:
            return True
        
    def tests_ligne(self):
        """renvoie une liste composée des ordonées des lignes pleines """
        x = 0
        y = 0
        listes = []
        while y < self.longueur:
            if self.liste[y][x] != " ":
                x += 1
            else:
                x = 0
                y += 1
            if x == self.largeur :
                listes.append(y)
                x = 0
                y += 1
        return listes
    
    def supression_ligne(self, y):
        """supprime la ligne d'ordonée y, descend tout les lignes situées au dessus et ajoute un ligne vide tout en haut du plateau"""
        ligne_superieur = [" " for k in range(self.largeur)]
        ligne_actuel = []
        for indice in range(0, y+1):
            ligne_actuel = self.liste[indice] 
            self.liste[indice] = ligne_superieur
            ligne_superieur = ligne_actuel
        
    def supression_total(self):
        """supprime toute les lignse vides du plateau"""
        tab  =self.tests_ligne()
        self.changement_score(self.points())
        for element in range(len(tab)):
            self.supression_ligne(tab[element])
            
    def points(self):
        """compte les points en fonctions du nombre de lignes pleines"""
        tab  =self.tests_ligne()
        if len(tab)==1:
            return 40
        elif len(tab)==2:
            return 200
        elif len(tab)==3:
            return 300
        elif len(tab)==4:
            return 1200
        else:
            return 0
        
    def changement_score(self,points_marques):
        """modifie le score"""
        self.score += points_marques
