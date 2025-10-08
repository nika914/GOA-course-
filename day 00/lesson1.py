from turtle import * 


 #we want to paint a house  

 #step 1: draw a square 
speed(30)
width(7)
color("purple")
forward(200)
left(90)
forward(200) 

left(90)
forward(200)

left(90)
forward(200)

left(90)
#end of square 

#drawing a door 

forward(70)
begin_fill ()
color("yellow")
left(90)

forward(120) #height of the door  
right(90)
forward(60)
right(90)
forward(120)
end_fill ()

penup()
goto(200, 200)
pendown()

color("red")
begin_fill ()
right(150)
forward(200)
left(120)
forward(200)
end_fill()


color("red")

penup()
goto(50, 50)
right(120)
forward(50)
left(60)
pendown ()
forward(5)
begin_fill ()
right(90)
forward(40)
right(90)
forward(30)
right(90)
forward(40)
right(90)
forward(30)
forward (2)
end_fill ()

penup ()
goto(150, 150)
pendown ()
left (90)
penup ()
begin_fill ()
forward (55)
pendown ()
left (90)
forward (30)
left(90)
forward (40)
left (90)
forward (30)
left (90)
forward (40)
end_fill ()

color("green")

penup ()
goto(20, 20)
forward (30)
left (90)
pendown ()
begin_fill ()
forward (200)
right (90)
forward (150)
right(90)
forward(240)
right(90)
forward(150)
right(90)
forward (50)
end_fill ()



















exitonclick()
