# ----- KEY NOTES -----
'''
'''

# ----------
# Group Members: McColl Skylar, Parungao Emanuel Alexander
# Milestone Project 2
# ----------

from graphics import *
win = None

# ----- Tower Class -----
class Tower:
    '''
    Purpose: Defining a tower class to be implemented within the game.
    Parameters: -> (__init__)
    Returns: -> None.
    '''
    def __init__(self, game_state):
        '''
        Purpose: Attributes associated with a Tower object.
        Parameters: -> self, game_state
        Returns: -> None.
        '''
        self._num_disks = game_state['towers']
        self._tgt_tower = game_state['target']
        self._steps = game_state['steps']
        self._board = game_state['board']
        
    #def set_up(self):
        #'''
        #Purpose:
        #Parameters: ->
        #Returns: ->
        #'''
    
    #def move_disk(self):
        #'''
        #Purpose:
        #Parameters: ->
        #Returns: ->
        #'''        
    
# ----- Manager Function -----
def main():
    '''
    Purpose: Launches the game.
    Parameters: -> None.
    Returns: -> None.
    '''
    # Declaring win. global:
    global win
    
    # Setting up the main window for the game:
    win = GraphWin('Hanoi Towers Game', 750, 500)
    win.setBackground('light gray')
    
    # Setting up tower display:
    tower_display(win)
    
    # Setting up input texts:
    input_txt(win, 100, 30)
    num_tower, tgt_tower = input_entry(win, 150, 30)
    
    # Setting up move disk texts:
    move_txt(win, 75, 470)
    source_tower, dest_tower = move_entry(win, 100, 470)
    
    # Button Functions:
    reset_button(win)
    quit_button(win)
    save_button(win)
    load_button(win)
    
    # Disk Moving Mechanism:
    # move_button()
    # move_mechanism()
    
    # Access points for main window:
    win.getMouse()
    win.close()
    
# ----- Helper Function 3 -----
def tower_display(window):
    '''
    Purpose: Displays the towers.
    Parameters: -> window
    Returns: -> None.
    '''
    # Base:
    base = Line(Point(50, 400), Point(700, 400))
    base.draw(window)
    
    # Tower:
    tower1 = Rectangle(Point(375, 225), Point(380, 400))
    tower1.setFill('red')
    tower1.draw(window)
    
    tower2 = Rectangle(Point(175, 225), Point(180, 400))
    tower2.setFill('red')
    tower2.draw(window)
    
    tower3 = Rectangle(Point(575, 225), Point(580, 400))
    tower3.setFill('red')
    tower3.draw(window)
    
    return
    
# ----- Helper Function 4 -----
def input_txt(window, x, y):
    '''
    Purpose: Displays user inputs.
    Parameters: -> win, x-coord, y-coord
    Returns: -> None.
    '''
    # Printing text:
    num_tower_txt = Text(Point(x + 100, y), 'Number of Disks? (Enter a POSITIVE integer: 3 by default)')
    tgt_tower_txt = Text(Point(x + 90, y + 25), 'Target Tower? (Enter a POSITIVE integer: 3 by default)')
    
    # Setting text parameters:
    num_tower_txt.setSize(10)
    tgt_tower_txt.setSize(10)
    
    num_tower_txt.setFill('black')
    tgt_tower_txt.setFill('black')
    
    num_tower_txt.draw(window)
    tgt_tower_txt.draw(window)
    
    return

# ----- Helper Function 5 -----
def input_entry(window, x, y):
    '''
    Purpose: Sets an entry point for user inputs.
    Parameters: -> win, x-coord, y-coord
    Returns: -> num_disks, tgt_tower
    '''
    # Creating input entries:
    num_tower_box = Entry(Point(x + 250, y), 3)
    tgt_tower_box = Entry(Point(x + 250, y + 25), 3)
    num_tower_box.setText('3')
    tgt_tower_box.setText('3')
    
    # Displaying message:
    message = Text(Point(375, 150), '')
    message.setSize(25)
    
    message.setFill('green')
    message.draw(window)

    # Access point for the entries:
    num_tower_box.draw(window)
    tgt_tower_box.draw(window)
    
    # Accessing entry to use within code:
    num_tower = num_tower_box.getText()
    tgt_tower = tgt_tower_box.getText()
    message.setText(f'Disks = {num_tower}. Target Tower = {tgt_tower}')
    win.getMouse()
    
    return num_tower, tgt_tower

# ----- Helper Function 6 -----
def move_txt(window, x, y):
    '''
    Purpose: Sets an entry point for user inputs.
    Parameters: -> win, x-coord, y-coord
    Returns: -> None.
    '''    
    # Printing Text:
    source_tower_txt = Text(Point(x, y), 'From Tower?')
    dest_tower_txt = Text(Point(x + 105, y), 'To Tower?')
    
    # Setting Text Parameters:
    source_tower_txt.setSize(10)
    dest_tower_txt.setSize(10)
    
    source_tower_txt.setFill('black')
    dest_tower_txt.setFill('black')
    
    source_tower_txt.draw(window)
    dest_tower_txt.draw(window)
    
    return

# ----- Helper Function 7 -----
def move_entry(window, x, y):
    '''
    Purpose: Sets an entry point to move disks.
    Parameters: -> win, x-coord, y-coord
    Returns: -> source_tower, dest_tower
    '''
    # Creating input entries:
    source_tower_box = Entry(Point(x + 30, y), 3)
    dest_tower_box = Entry(Point(x + 130, y), 3)
    
    # Access point for the entries:
    source_tower_box.draw(window)
    dest_tower_box.draw(window)
    
    # Accessing entry to use within code:
    source_tower = source_tower_box.getText()
    dest_tower = dest_tower_box.getText()
    
    return source_tower, dest_tower

# ----- Helper Function 8 -----
def reset_button(window):
    '''
    Purpose: An interactive button to reset game to default settings.
    Parameters: -> window
    Returns: -> button
    '''
    # Building the button:
    button = Rectangle(Point(30, 75), Point(80, 100))
    button.setFill('light gray')
    button.draw(window)
    
    # Labeling the button:
    label = Text(Point(55, 87), 'Reset')
    label.setSize(10)
    label.setFill('black')
    label.draw(window)
    
    return button
    
# ----- Helper Function 9 -----
def quit_button(window):
    '''
    Purpose: An interactive button to quit the game.
    Parameters: -> window
    Returns: -> button
    '''
    
    # Building the button:
    button = Rectangle(Point(650, 25), Point(700, 50))
    button.setFill('light gray')
    button.draw(window)
    
    # Labeling the button:
    label = Text(Point(675, 37), 'Quit')
    label.setSize(10)
    label.setFill('black')
    label.draw(window)
    
    # Cursor hit-box:
    
    
    return button    

# ----- Helper Function 10 -----
def save_button(window):
    '''
    Purpose: An interactive button to save game.
    Parameters: -> window
    Returns: -> button
    '''    
    # Building the button
    button = Rectangle(Point(650, 60), Point(700, 85))
    button.setFill('light gray')
    button.draw(window)
    
    # Labeling the button:
    label = Text(Point(675, 72), 'Save')
    label.setSize(10)
    label.setFill('black')
    label.draw(window)
    
    # Cursor hit-box:
    
    return button

# ----- Helper Function 11 -----
def load_button(window):
    '''
    Purpose: An interactive button to load a saved game.
    Parameters: -> window
    Returns: -> button
    '''        
    # Building the button
    button = Rectangle(Point(650, 95), Point(700, 120))
    button.setFill('light gray')
    button.draw(window)
    
    # Labeling the button:
    label = Text(Point(675, 107), 'Load')
    label.setSize(10)
    label.setFill('black')
    label.draw(window)
    
    # Cursor hit-box:
    
    return button    
    
## ----- Helper Function 12 -----
#def move_button(window, source_tower, dest_tower):
    #'''
    #Purpose: An interactive button that moves one disk to another tower from user inputs.
    #Parameters: ->
    #Returns: ->
    #'''

## ----- Helper Function 13 -----
#def move_mechanism(window, button, source_tower, dest_tower)

main()