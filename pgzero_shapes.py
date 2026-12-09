import pgzrun
WIDTH=300
HEIGHT=300
def draw():
    width=WIDTH
    height=HEIGHT-20
    for i in range(20):
        rectangle=Rect((0,0),(width,height))
        rectangle.center=(150,150)
        screen.draw.rect(rectangle,'red')
        width=width-10
        height=height+10
pgzrun.go()