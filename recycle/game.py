import pgzrun
import random
WIDTH=800
HEIGHT=700
items=["bag","bottle","chips","battery"]
level=1
max_level=6
gameover=False
gamecomplete=False
actors=[]
def draw():
    screen.clear()
    screen.fill("cyan")
    if gameover:
        screen.fill("red")
        screen.draw.text("GAME OVER",center=(400,350),fontsize=50,color="white")
    elif gamecomplete:
        screen.fill("green")
        screen.draw.text("YOU WİN",center=(400,350),fontsize=50,color="white")
    else:
        for a in actors:
            a.draw()
def createlevel():
    global actors
    actors=[]
    item=["paper"]
    for i in range(level):
        item.append(random.choice(items))
    random.shuffle(item)
    gap=WIDTH//(len(item)+1)
    for i,j in enumerate(item):
        a=Actor(j)
        a.x=(i+1)*gap
        a.y=0
        animate(a,y=HEIGHT,duration=8-level)
        actors.append(a)
def on_mouse_down(pos):
    global gameover,gamecomplete,level
    for a in actors:
        if a.collidepoint(pos):
            if a.image=="paper":
                if level==max_level:
                    gamecomplete=True
                else:
                    level+=1
                    createlevel()
            else:
                gameover=True
def update():
    if not actors and not gameover and not gamecomplete:
        createlevel()
pgzrun.go()