# --------------------
# HANOI TOWER GAME MS-2

# Group Members: McColl Skylar, Parungao Emanuel Alexander
# Programming Project - Milestone #2
# --------------------

from graphics import *
win = None

# ---------- Tower Class ----------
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
            self._game_state['board'] = []
            start_stack = []
            for disk in range(self._disk_num, 0, - 1):
                start_stack.append(disk)
            self._game_state['board'].append(start_stack)
            for tower in range(self._tower_num - 1):
                self._game_state['board'].append([])            
            
            
# ---------- Helper function for validating and moving disks, as well as managing victory_check() ----------            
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
            return False, f"ERROR: Tower {source_tower} is empty. Please try again!"
        
        # Prevents the user from placing a larger disk on a smaller disk.
        disk = board[source_idx][-1]
        if board[dest_idx] and board[dest_idx][-1] < disk:
            return False, "ERROR: Can't put a bigger disk on a smaller one. Please try again!"
            
        # For moving the top disk on the board, also adding 1 to moves inside of game_state.
        board[source_idx].pop()
        board[dest_idx].append(disk)
        self._game_state["moves"] += 1
        
        if self.victory_check():
            
            return True, f"Congratulations! All disks have been moved to tower {dest_tower} in {self._game_state["moves"]} steps!"
        return True, f"Moved disk {disk} from tower {source_tower} to tower {dest_tower}."


# ---------- Helper function for checking to see if a user is victorious in their game upon a successful move ----------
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


# ---------- Helper functions for converting the board from a loaded save, updating 'board', loading game, and saving game ----------
def convert_board(board_str):
    '''
    Purpose: Function for converting saved str values for each tower in board into ints and saving them in a new list.
    Parameters: board_str
    Returns: board
    '''
    # removing the outer [[ and ]]
    inner = board_str.strip()[2 : -2]
    
    # split the individual tower strings: ["3, 2", "", "1"]
    tower_strings = inner.split("], [")
    
    board = []
    for tower in tower_strings:
        if tower == "":
            board.append([]) # keeping empty towers empty
        else:
            # split by comma and convert each disk to an int
            disks = []
            for disk in tower.split(','):
                disks.append(int(disk.strip()))
            board.append(disks)            

    return board


# ---------- Helper function for loading, restoring, and managing the conversion of the game_state and board data from inside "game.p" ----------
def load_game(file_name):
    '''
    Purpose: To load a saved game by converting utf-8 file back into usable python objects and restoring the game_state for the game to use, except when the file isn't found. 
    Parameters: file_name
    Returns: restored_game_state, or None
    '''
    restored_game_state = {}
        
    try:
        with open(file_name, "r", encoding = "utf-8") as file:
            for line in file:
                
                # Splits the lines at "|" and strips away any spaces or single quotes.
                key, value = line.strip().split("|", 1)
                key = key.strip("'")
                value = value.strip("'")
                
                if key == "board":
                    restored_game_state[key] = convert_board(value)
                elif value.isdigit():
                    restored_game_state[key] = int(value)
                else:
                    restored_game_state[key] = value
                    
        if "pegs" not in restored_game_state:
            restored_game_state["pegs"] = 3

        return restored_game_state
        
    except FileNotFoundError:
        return None
    

# ---------- Helper function for saving the game_state in "game.p" ----------    
def save_game(game_state, file_name):
    '''
    Purpose: To save an existing game by convering the object data into utf-8 and writing it to a file.
    Parameters: game_state, file_name
    Returns: None (but will either overwrite data if the same name is used concurrently, or create a new file with the given name wherever this code is stored.)
    '''    
    # Saving game:
    with open(file_name, "w", encoding = "utf-8") as file:
        for key, value in game_state.items():
            file.write(f"{key}|{value}\n")
    
    return


# ---------- Manager Function ----------
def main():
    '''
    Purpose: Launches the game and handles the window, textboxes, game_state, tower and disk displays, messages and errors. As well as the main while loop for the games function.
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
    num_disks = int(num_disks_box.getText())
    target = int(tgt_tower_box.getText())
    
    # Setting up the default game state before drawing disks:
    game_state = init_game_state(num_disks, target)
    game = Tower(game_state)
    
    # Setting up tower display and storing button rectangles:
    tower_stack = tower_display(win)
    disk_stack = disk_display(win, game_state["board"])
                              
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
    message.setSize(18)
    message.setFill('green')
    message.draw(win)    
    
    # Displaying error message
    error_msg = Text(Point(375, 435), '')
    error_msg.setSize(10)
    error_msg.setFill('red')
    error_msg.draw(win) 
    
    # Access points for main window:
    while True:
        click = win.getMouse()
                
        if is_clicked(click, quit_btn):
            win.close()
            break
                
        elif is_clicked(click, reset_btn):
            # Processing user inputs/Error checking:
            num_disks = get_valid_input(num_disks_box, 3, 5, 3)
            target = get_valid_input(tgt_tower_box, 1, 3, 3)
            
            source_tower.setText('1')
            dest_tower.setText('3')
            source_tower.setFill('gray')
            dest_tower.setFill('gray')
            
            error_msg.setText('')
            message.setText(f'Disks = {num_disks}. Target Tower = {target}')
            game_state = init_game_state(num_disks, target)
            game = Tower(game_state)
            
            # Draws disks on peg based on user inputs:
            for disk in disk_stack:
                disk.undraw()
            disk_stack = disk_display(win, game_state["board"])                 
            
                
        elif is_clicked(click, save_btn):
            save_game(game_state, "game.p")
            error_msg.setText("Game saved.")
                
        elif is_clicked(click, load_btn):
            loaded = load_game("game.p")
            if loaded is not None:
                game_state = loaded
                game = Tower(game_state)
                
                num_disks_box.setText(str(game_state["num_disks"]))
                tgt_tower_box.setText(str(game_state["goal_tower"]))
                message.setText(f"Disks = {game_state['num_disks']}. Target Tower = {game_state['goal_tower']}")
                error_msg.setText("Game loaded.")
                
                for disk in disk_stack:
                    disk.undraw()
                disk_stack = disk_display(win, game_state["board"])
            else:
                error_msg.setText("Can't load a saved game or no game has been saved.")
        
        elif is_clicked(click, move_btn):
            src = num_disks = get_valid_input(source_tower, 1, 3, 1)
            dst = get_valid_input(dest_tower, 1, 3, 3)
                
            valid, status_msg = game.move_disk(src, dst)    
            if not valid:
                error_msg.setText(status_msg)
            else:
                error_msg.setText('')
                message.setText(status_msg)
                    
                for disk in disk_stack:
                    disk.undraw()
                disk_stack = disk_display(win, game_state["board"])
                    
                    
# ---------- Helper function for mouse click ----------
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


# ---------- Helpr function for number of disks and target tower text and info ----------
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


# ---------- Helper function for number of disks and target tower input boxes ----------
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
    num_disks_box.setFill('gray')
    tgt_tower_box.setFill('gray')
        
    # Access point for the entries:
    num_disks_box.draw(window)
    tgt_tower_box.draw(window)
    
    return num_disks_box, tgt_tower_box


# ---------- Helper functions to display the pegs and disks ----------
def init_game_state(num_disks, target):
    '''
    Purpose: Defines attributes within (__init__)
    Parameters: -> num_disks, target
    Returns: -> A dictionary containing game parameters.
    '''
    game_state = {"pegs": 3,
                  "num_disks": int(num_disks),
                  "goal_tower": int(target),
                  "moves": 0
                  }    
    
    return game_state


# ---------- Helper function for drawing and displaying the towers within the window ----------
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


# ---------- Helper function for drawing and displaying the disks within the window and on the towers properly ----------
def disk_display(window, board):
    '''
    Purpose: Displays the disks on all towers based on the current board state.
    Parameters: -> window, board
    Returns: -> disk_stack
    '''
    
    # Initialized Variables:
    tower_centers = [178, 378, 578]
    disk_stack = []
    
    # Loop to display the disks:
    for tower_idx in range(len(board)):
        center_x = tower_centers[tower_idx]
        y_inc = 0
        
        for disk_size in board[tower_idx]:
            half_width = disk_size * 15
            disk = Rectangle(
                Point(center_x - half_width, 385 - y_inc),
                Point(center_x + half_width, 400 - y_inc)
            )
            disk.setFill('Blue')
            disk.setOutline('Red')
            disk.draw(window)
            disk_stack.append(disk)
            
            y_inc += 15
    
    return disk_stack


# ---------- Helper functions for creating the buttons (reset, quit, save, load, and move) ----------
def reset_button(window):
    '''
    Purpose: An interactive button to reset game to default settings.
    Parameters: -> window
    Returns: -> button
    '''
    # Building the button:
    button = Rectangle(Point(30, 75), Point(80, 100))
    button.setFill('gray')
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
    button.setFill('gray')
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
    button.setFill('gray')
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
    button.setFill('gray')
    button.draw(window)
    
    # Labeling the button:
    label = Text(Point(675, 107), 'Load')
    label.setSize(10)
    label.setFill('black')
    label.draw(window)
    
    return button


def move_button(window):
    '''
    Purpose: An interactive button to move a disk between towers.
    Parameters: -> window
    Returns: -> button
    '''        
    # Building the button
    button = Rectangle(Point(270, 457), Point(320, 482))
    button.setFill('gray')
    button.draw(window)
    
    # Labeling the button:
    label = Text(Point(295, 470), 'Move')
    label.setSize(10)
    label.setFill('black')
    label.draw(window)
    
    return button


# ---------- Helper function for disk movement text and info ----------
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
    
    source_tower_txt.setFill('gray')
    dest_tower_txt.setFill('gray')
    
    source_tower_txt.draw(window)
    dest_tower_txt.draw(window)
    
    return


# ---------- Helper function for disk movement input boxes ----------
def move_entry(window, x, y):
    '''
    Purpose: Sets an entry point to move disks.
    Parameters: -> win, x-coord, y-coord
    Returns: -> source_tower_box, dest_tower_box
    '''
    # Creating input entries:
    source_tower_box = Entry(Point(x + 30, y), 3)
    dest_tower_box = Entry(Point(x + 130, y), 3)
    source_tower_box.setText('1')
    dest_tower_box.setText('3')
    source_tower_box.setFill('gray')
    dest_tower_box.setFill('gray')
    
    # Access point for the entries:
    source_tower_box.draw(window)
    dest_tower_box.draw(window)
    
    return source_tower_box, dest_tower_box


# ---------- Helper function for obtaining a input when reading a user entry box, and validating or reverting to default values if not valid ----------
def get_valid_input(entry_box, min_val, max_val, default_val):
    '''
    Purpose: To read a entry box, validate the range, and falls back too default values and turns boxes yellow if the value is invalid.
    Parameters: entry_box, min_val, max_val, default_val
    Returns: int (either valid or default)
    '''
    try:
        val = int(entry_box.getText())
        if min_val <= val <= max_val:
            entry_box.setFill('gray')
            return val
    except ValueError:
        pass
    
    entry_box.setText(str(default_val))
    entry_box.setFill('yellow')
    return default_val