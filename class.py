class Point:
     def __init__(self,x,y):
         self.x = x
         self.y = y




     def move(self):
        print("move")

     def draw(self):
         print("draw")

# point1=Point()
# point1.draw()
# point1.x=10
# point1.y=20
# print(point1.x,point1.y)
# point1.draw()
#
#
# point2=Point()
# # point2.x=1
# print(point2.x)
# # each object is different instance of a point class it will show no attribute x unlike we give the valuee to point1 point2 is different
point= Point(10,20)
point.x=11
print(point.x,point.y)