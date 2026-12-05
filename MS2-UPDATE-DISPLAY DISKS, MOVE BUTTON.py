# UPDATE HANOI TOWER GAME MS-2

'''
----- What is new -----
1. Displaying Disks
2. Move Button
3. New stacks: disk_stack, tower_stack (to be used for... something...)

'''

# Group Members: McColl Skylar, Parungao Alexander Parungao
# Project: Milestone 2

from graphics import *
win = None

class Tower():
    
    '''
    Purpose: Stores information crutial for Tower Of Hanoi, aswell as the current game state.
    Attributes: (__init__(self, game_state)): _tower_num = ["pegs"], _disk_num = ["num_disks"], _target_tower = ["goal_tower"], _game_state = game_state
    '''    
    
    def __init__(self, game_state):
        
        '''
        Purpose: To initialize the data stored currently inside the Tower class, and the data that may or may not be in game_state yet.
        Parameters: self, game_state
        Returns: None (but will hand off a initialized list version of _game_state["board"] to self if there isn't one.)
        '''        
        
        # for unpacking the current game_state dict. into the Tower class.
        self._tower_num = int(game_state["pegs"])
        self._disk_num = int(game_state["num_disks"])
        self._target_tower = int(game_state["goal_tower"])
        self._game_state = game_state
        
        # creating a starting run if one doesn't currently exist.
        if "board" not in self._game_state:
            
            # board state if starting new game is first tower with all the disks + empty towers for each tower in the number selected.
            self._game_state["board"] = [list(range(self._disk_num, 0, -1))] + [[] for tower in range(self._tower_num - 1)] 
            # changed to subtract one here to remove the extra empty tower @for tower in range(self._tower_num - 1).
            
    
    def move_disk(self, source_tower, dest_tower):
        
        '''
        Purpose: To manipulate disks and to ensure that the moves being requested by the user are valid with error checking.
        Parameters: self, source_tower, dest_tower
        Returns: Either Invalid move: xyz, or self.victory_check()
        '''        
        
        # converting between tower numbers (1,2,3,..) into indexes (0,1,2,..).
        board = self._game_state["board"]
        source_idx = source_tower - 1
        dest_idx = dest_tower - 1
        
        # Prevents moving when the tower is empty.
        if not board[source_idx]:
            return False, f"Invalid move: Tower {source_tower} is empty."
        
        # Prevents the user from placing a larger disk on a smaller disk.
        disk = board[source_idx][-1]
        if board[dest_idx] and board[dest_idx][-1] < disk:
            return False, "Invalid move: Can't put a bigger disk on a smaller one"
            
        # For moving the top disk, also adding 1 to moves inside of game_state, then redrawing the towers
        board[source_idx].pop()
        board[dest_idx].append(disk)
        self._game_state["moves"] += 1
        return self.victory_check()


    def victory_check(self):
        
        '''
        Purpose: A function that after every valid game move, will check to see if the game has been solved based on the selected victory tower and the total number of disks.
        Parameters: self
        Returns: victory_state
        '''
        victory_state = False
        
        board = self._game_state["board"]
        target_idx = self._target_tower - 1
        winning_tower = list(range(self._disk_num, 0, -1))
        
        if board[target_idx] == winning_tower:
            victory_state = True
            return victory_state
        return victory_state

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
    
    # Setting up input texts:
    input_txt(win, 100, 30)
    num_disks_box, tgt_tower_box = input_entry(win, 150, 30)
    num_disks = num_disks_box.getText()
    tgt_tower = tgt_tower_box.getText()
    
    # Setting up tower display and storing button rectangles:
    tower_stack = tower_display(win)
    disk_stack = disk_display(win, num_disks)
    print(tower_stack)
    print(disk_stack)
    
    reset_btn = reset_button(win)
    quit_btn = quit_button(win)
    save_btn = save_button(win)
    load_btn = load_button(win)
    move_btn = move_button(win)
            
    # Setting up move disk texts:
    move_txt(win, 75, 470)
    source_tower, dest_tower = move_entry(win, 100, 470)
                
    # Displaying message:
    message = Text(Point(375, 150), 'Disks = 3. Target Tower = 3')
    message.setSize(25)
        
    message.setFill('green')
    message.draw(win)    
    
    # Access points for main window:
    while True:
        click = win.getMouse()
                
        if is_clicked(click, quit_btn):
            win.close()
            break
                
        elif is_clicked(click, reset_btn):
            for disk in disk_stack:
                disk.undraw()
            
            num_disks = num_disks_box.getText()
            target = tgt_tower_box.getText()
            message.setText(f'Disks = {num_disks}. Target Tower = {target}')
            
            disk_stack = disk_display(win, num_disks)
            print(disk_stack)
            
            pass
                
        elif is_clicked(click, save_btn):
            # call saved game
            pass
                
        elif is_clicked(click, load_btn):
            # call load game
            pass
        
        elif is_clicked(click, move_btn):
            # call move disk
            pass

def is_clicked(click, button):
    '''
    Purpose: Checks if a mouse click point falls inside a button.
    Parameters: click (Point), button (Rectangle)
    Returns: bool variables x_in_bounds, y_in_bounds
    '''
    
    p1 = button.getP1()
    p2 = button.getP2()
        
    x_in_bounds = min(p1.getX(), p2.getX()) <= click.getX() <= max(p1.getX(), p2.getX())
    y_in_bounds = min(p1.getY(), p2.getY()) <= click.getY() <= max(p1.getY(), p2.getY())
        
    return x_in_bounds and y_in_bounds

def input_entry(window, x, y):
    '''
    Purpose: Sets an entry point for user inputs.
    Parameters: -> win, x-coord, y-coord
    Returns: -> num_tower_box, tgt_tower_box
    '''
    # Creating input entries:
    num_disks_box = Entry(Point(x + 250, y), 3)
    tgt_tower_box = Entry(Point(x + 250, y + 25), 3)
    num_disks_box.setText('3')
    tgt_tower_box.setText('3')
        
    # Access point for the entries:
    num_disks_box.draw(window)
    tgt_tower_box.draw(window)
    
    return num_disks_box, tgt_tower_box
    
def tower_display(window):
    '''
    Purpose: Displays the towers.
    Parameters: -> window
    Returns: -> None.
    '''
    # Stack for Towers:
    tower_stack = list()
    
    # Base:
    base = Line(Point(50, 400), Point(700, 400))
    base.draw(window)
        
    # Tower: 
    tower1 = Rectangle(Point(175, 225), Point(180, 400))
    tower1.setFill('red')
    tower1.draw(window)
    tower_stack.append(tower1)
    
    tower2 = Rectangle(Point(375, 225), Point(380, 400))
    tower2.setFill('red')
    tower2.draw(window)
    tower_stack.append(tower2)
        
    tower3 = Rectangle(Point(575, 225), Point(580, 400))
    tower3.setFill('red')
    tower3.draw(window)
    tower_stack.append(tower3)
    
    return tower_stack

def disk_display(window, num_disks):
    '''
    Purpose: Displays the disks.
    Parameters: -> window, num_disks
    Returns: -> disk_stack
    '''
    # Initialized Variables:
    y_inc = 0
    disk_stack = list()
    
    # Loop to display the disks:
    for num in range(int(num_disks), 0, -1):
        disk = Rectangle(Point(178 - num*15, 385 - y_inc), Point(178 + num*15, 400 - y_inc))
        disk_stack.append(disk)
        disk.setFill('Blue')
        disk.setOutline('Red')
        disk.draw(window)
        
        y_inc += 15
    
    return disk_stack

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
    
    return button    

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

    return button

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
    
    return button

def move_button(window):
    '''
    Purpose: An interactive button to load a saved game.
    Parameters: -> window
    Returns: -> button
    '''        
    # Building the button
    button = Rectangle(Point(270, 457), Point(320, 482))
    button.setFill('light gray')
    button.draw(window)
    
    # Labeling the button:
    label = Text(Point(295, 470), 'Move')
    label.setSize(10)
    label.setFill('black')
    label.draw(window)
    
    return button    

def input_txt(window, x, y):
    '''
    Purpose: Displays user inputs.
    Parameters: -> win, x-coord, y-coord
    Returns: -> None.
    '''
    # Printing text:
    num_disks_txt = Text(Point(x + 100, y), 'Number of Disks? (Enter a POSITIVE integer: 3 by default)')
    tgt_tower_txt = Text(Point(x + 90, y + 25), 'Target Tower? (Enter a POSITIVE integer: 3 by default)')
    
    # Setting text parameters:
    num_disks_txt.setSize(10)
    tgt_tower_txt.setSize(10)
    
    num_disks_txt.setFill('black')
    tgt_tower_txt.setFill('black')
    
    num_disks_txt.draw(window)
    tgt_tower_txt.draw(window)
    
    return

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

def move_entry(window, x, y):
    '''
    Purpose: Sets an entry point to move disks.
    Parameters: -> win, x-coord, y-coord
    Returns: -> source_tower_box, dest_tower_box
    '''
    # Creating input entries:
    source_tower_box = Entry(Point(x + 30, y), 3)
    dest_tower_box = Entry(Point(x + 130, y), 3)
    
    # Access point for the entries:
    source_tower_box.draw(window)
    dest_tower_box.draw(window)
    
    return source_tower_box, dest_tower_box

#def move_tower(window, disk_stack, tower_stack):
    #'''
    #Purpose: 
    #Parameters: 
    #Returns: 
    #'''
    #return

main()