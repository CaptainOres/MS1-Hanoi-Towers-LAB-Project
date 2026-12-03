# ----- DUMMY PROGRAM FOR TESTING -----

# ----- Tabs -----

from graphics import *
win = None

def main():
    global win
    
    win = GraphWin('Dummy Program', 500, 500)
    
    # TESTING:
    function(win)
    
    win.getMouse()
    win.close()    
    
    return

def function(window):
    text = Text(Point(250,250), 'Hello')
    text.draw(window)
    
    while True:
        entry = Entry(Point(250,200), 5)
        entry.draw(window)
        win.getMouse()
        
        text.setText(entry.getText())
    
    return

main()