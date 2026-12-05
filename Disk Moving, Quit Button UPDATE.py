# ----- Tower Building, Disk Moving, Quit Button -----

# ----- Notes -----
'''
1. Comparing Disk Logic:
    - To Compare disks, we want to compare the LENGTH of two disks.
    - To do this we implement the following:
    
        length = (lower_x_coord - upper_x_coord)
        
    - We take the difference of two disks then compare them:
    
        if length_1 > length_2:
            processing...

2. Moving Disk Logic:
    - To Move a disk, we use the ".move()" method, The parameter it takes are dx and dy, it will move by dx and dy, they are not new coordinates, just values that tell it to go a certain number of steps:
    
        object.move(5, 5)
        
        The object moves 5 to the right and 5 downwards, it will NOT move to point (5,5)
'''

from graphics import *
win = None

def main():
    global win
    
    win = GraphWin('Dummy Program', 500, 500)
    
    # TESTING:
    entry(win)
    peg(win)
    disk_stack = tower(win)
    move_disk(win, disk_stack)
    
    # Quit Function:
    button = quit_button(win)
    point = win.getMouse()
    quit_click(win, button, point)
    
    return

def entry(window):
    clicked = window.checkMouse()
    entry = Entry(Point(250, 100), 5)
    entry.draw(window)
    
    while clicked != False:
        text = Text(Point(250, 50), '')
        text.setText(entry.getText())
        text.draw(window)
        break
    
    return

def peg(window):
    peg_stack = list()
    
    # Origin of this peg is x = 250
    peg1 = Rectangle(Point(245, 125), Point(255, 270))
    peg1.setFill('Red')
    peg1.draw(window)
    
    # Origin of this peg is x = 383
    peg2 = Rectangle(Point(378, 125), Point(388, 270))
    peg2.setFill('Red')
    peg2.draw(window)
    
    # Origin of this peg is x = 117
    peg3 = Rectangle(Point(112, 125), Point(122, 270))
    peg3.setFill('Red')
    peg3.draw(window)
    
    # The distance between the pegs are 133
    # by dividing the length of the baseline by 3 gives each peg equal distance from each other!
    
    return

def tower(window):
    num_disks = 5
    y_inc = 0
    disk_stack = list()
    
    line = Line(Point(50, 270), Point(450, 270))
    line.draw(window)
    
    # Length of the line = 400
    # 400/3 = 133.333... Each peg is 133 spaces apart!
    
    for num in range(num_disks, 0, -1):
        disk = Rectangle(Point(117 - num*10, 250 - y_inc), Point(117 + num*10, 270 - y_inc))
        disk_stack.append(disk)
        disk.setFill('Blue')
        disk.draw(window)
        print(disk)
        
        y_inc += 20
    
    print(disk_stack)
    
    return disk_stack

def move_disk(window, disk_stack):
    to_move = disk_stack[-1]
    disk_stack.pop()
    to_move.move(133, 80) # We move it by 133 steps and move it down by multiplying by (n-1) then adding 5. This is if we move a disk to the next tower, not the last tower.
    
    to_move = disk_stack[-1]
    disk_stack.pop()
    to_move.move(266, 60) # if we want to move a disk to the third peg, we multiply the distance between of two pegs by two.
    
    return

# ----- QUIT BUTTON & FUNCTION -----
def quit_button(window):
    button = Rectangle(Point(50, 50), Point(150, 100))
    button.setFill('Gray')
    button.draw(window)
    
    label = Text(Point(100,75), 'Quit')
    label.setSize(25)
    label.draw(window)
    
    return button

def quit_click(window, button, point):
    while True:
        if (button.getP1().getX() <= point.getX() <= button.getP2().getX()) and (button.getP1().getY() <= point.getY() <= button.getP2().getY()):
            window.close()
        else:
            point = window.getMouse() # Reassigns point to a new value IF quit hit-box hasn't been clicked on.
            False # Will break loop IF hit-box hasn't been clicked on, Will not disturb other functions!
    
    return

main()