#BROUART LENNY & KUDERSKI ILLYAN CP1 TP1

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __repr__(self):
        return "("+ "x = "+str(self.x)+", y = "+str(self.y) + ")"
    def __add__(self,vect):
        x=self.x + vect.x
        y=self.y + vect.y
        return Point(x,y)
    def __eq__(self,point2):
        test1= self.x==point2.x
        test2= self.y==point2.y
        return (test1 and test2)