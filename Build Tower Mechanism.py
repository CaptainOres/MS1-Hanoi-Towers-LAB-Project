# ----- Tower Bulding Mechanism -----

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
    - To Move a disk, we want to move it by ADDING or SUBTRACTING from the distance of one peg to another:
    
        lower_x_coord +/- distance
        upper_x_coord +/- distance
        
    - Both MUST share the same sign.
    - To move it down, have a for-loop add it by 20*(n-1), where n = num_disks:
    
        lower_y_coord + 20*(n-1)
        upper_y_coord + 20*(n-1)
'''

from graphics import *
win = None

def main():
    global win
    
    win = GraphWin('Dummy Program', 500, 500)
    
    # TESTING:
    tower(win)
    
    win.getMouse()
    win.close()
    
    return

def tower(window):
    num_disks = 5
    y_inc = 0
    disk_stack = list()
    
    line = Line(Point(50, 270), Point(450, 270))
    line.draw(window)
    
    for num in range(num_disks, 0, -1):
        disk = Rectangle(Point(250 - num*10, 250 - y_inc), Point(250 + num*10, 270 - y_inc))
        
        print(disk)
        disk_stack.append(disk)
        
        disk.setFill('Blue')
        disk.draw(window)
        
        y_inc += 20
    
    print(disk_stack)
    
    return disk

main()