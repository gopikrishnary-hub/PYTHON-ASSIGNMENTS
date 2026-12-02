#Hurdle - 3(https://reeborg.ca/reeborg.html?lang=en&mode=python&menu=worlds%2Fmenus%2Freeborg_intro_en.json&name=Hurdle%203&url=worlds%2Ftutorial_en%2Fhurdle3.json)
def turn_right():
    turn_left()
    turn_left()
    turn_left()
def step_1():
    turn_left()
    move()
    turn_left()
    move()
def step_2():
    turn_right()
    move()
    turn_right()
def step_3():
    move()
    turn_left()
    if not wall_in_front():
        move()
def Entire_step():
    step_1()
    step_2()
    step_3()
while not at_goal():
    if wall_in_front():
        Entire_step()
    else:
        move()
