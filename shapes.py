import pgzrun
WIDTH=800
HEIGHT=800
def draw():
        screen.clear()
        screen.draw.filled_circle((400,300),50,'blue')
        rectangle=Rect((100,100),(200,150))
        screen.draw.filled_rect(rectangle,'red')
        screen.draw.line((50,50),(400,100),'yellow')
        screen.draw.text('hello',(500,500),color="yellow")

pgzrun.go()











