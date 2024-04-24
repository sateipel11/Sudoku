import math, random

import pygame

pygame.init()

class SudokuGenerator:
    '''
	create a sudoku board - initialize class variables and set up the 2D board
	This should initialize:
	self.row_length		- the length of each row
	self.removed_cells	- the total number of cells to be removed
	self.board			- a 2D list of ints to represent the board
	self.box_length		- the square root of row_length

	Parameters:
    row_length is the number of rows/columns of the board (always 9 for this project)
    removed_cells is an integer value - the number of cells to be removed

	Return:
	None
    '''

    def __init__(self, row_length, removed_cells):
        self.row_length = 9
        self.removed_cells = removed_cells
        self.board = [[0] * row_length for i in range(row_length)]
        self.box_length = int(row_length ** 0.5)
    '''
	Returns a 2D python list of numbers which represents the board

	Parameters: None
	Return: list[list]
    '''

    def get_board(self):
        return self.board
    '''
	Displays the board to the console
    This is not strictly required, but it may be useful for debugging purposes

	Parameters: None
	Return: None
    '''

    def print_board(self):
        for row in self.board:
            for col in row:
                print("0", end=" ")
            print()

    '''
	Determines if num is contained in the specified row (horizontal) of the board
    If num is already in the specified row, return False. Otherwise, return True

	Parameters:
	row is the index of the row we are checking
	num is the value we are looking for in the row

	Return: boolean
    '''

    def valid_in_row(self, row, num):
        return num not in self.board[row]

    '''
	Determines if num is contained in the specified column (vertical) of the board
    If num is already in the specified col, return False. Otherwise, return True

	Parameters:
	col is the index of the column we are checking
	num is the value we are looking for in the column

	Return: boolean
    '''

    def valid_in_col(self, col, num):
        return all(row[col] != num for row in self.board)

    '''
	Determines if num is contained in the 3x3 box specified on the board
    If num is in the specified box starting at (row_start, col_start), return False.
    Otherwise, return True

	Parameters:
	row_start and col_start are the starting indices of the box to check
	i.e. the box is from (row_start, col_start) to (row_start+2, col_start+2)
	num is the value we are looking for in the box

	Return: boolean
    '''

    def valid_in_box(self, row_start, col_start, num):
        for row in range(row_start, row_start + self.box_length):
            for col in range(col_start, col_start + self.box_length):
                if self.board[row][col] == num:
                    return False
        return True

    '''
    Determines if it is valid to enter num at (row, col) in the board
    This is done by checking that num is unused in the appropriate, row, column, and box

	Parameters:
	row and col are the row index and col index of the cell to check in the board
	num is the value to test if it is safe to enter in this cell

	Return: boolean
    '''

    def is_valid(self, row, col, num):
        return (self.valid_in_row(row, num) and
                self.valid_in_col(col, num) and
                self.valid_in_box(row - row % self.box_length, col - col % self.box_length, num))

    '''
    Fills the specified 3x3 box with values
    For each position, generates a random digit which has not yet been used in the box

	Parameters:
	row_start and col_start are the starting indices of the box to check
	i.e. the box is from (row_start, col_start) to (row_start+2, col_start+2)

	Return: None
    '''

    def fill_box(self, row_start, col_start):
        nums = list(range(1, 10))  # List of numbers to choose from
        for i in range(row_start, row_start + 2):
            for j in range(col_start, col_start + 2):
                random.shuffle(nums)  # Shuffle the numbers to select randomly
                for num in nums:
                    if self.valid_in_box(row_start, col_start, num):
                        self.board[i][j] = num
                        break  # Break out of the inner loop once a valid number is found

    '''
    Fills the three boxes along the main diagonal of the board
    These are the boxes which start at (0,0), (3,3), and (6,6)

	Parameters: None
	Return: None
    '''

    def fill_diagonal(self):
        for i in range(0, self.row_length, self.box_length):
            self.fill_box(i, i)

    '''
    DO NOT CHANGE
    Provided for students
    Fills the remaining cells of the board
    Should be called after the diagonal boxes have been filled

	Parameters:
	row, col specify the coordinates of the first empty (0) cell

	Return:
	boolean (whether or not we could solve the board)
    '''

    def fill_remaining(self, row, col):
        if row == self.row_length:
            return True  # Base case: All cells have been filled

        next_row = row + 1 if col == self.row_length - 1 else row
        next_col = 0 if col == self.row_length - 1 else col + 1

        if self.board[row][col] != 0:
            return self.fill_remaining(next_row, next_col)  # Move to the next cell if current cell is already filled

        for num in range(1, self.row_length + 1):
            if self.is_valid(row, col, num):
                self.board[row][col] = num  # Try placing the number in the current cell
                if self.fill_remaining(next_row, next_col):
                    return True  # If successful, return True
                self.board[row][col] = 0  # Backtrack if unsuccessful

        return False  # If no valid number can be placed, return False
    '''
    DO NOT CHANGE
    Provided for students
    Constructs a solution by calling fill_diagonal and fill_remaining

	Parameters: None
	Return: None
    '''

    def fill_values(self):
        self.fill_diagonal()
        self.fill_remaining(0, self.box_length)


    '''
    Removes the appropriate number of cells from the board
    This is done by setting some values to 0
    Should be called after the entire solution has been constructed
    i.e. after fill_values has been called

    NOTE: Be careful not to 'remove' the same cell multiple times
    i.e. if a cell is already 0, it cannot be removed again

	Parameters: None
	Return: None
    '''

    def remove_cells(self):
        cells_to_remove = self.removed_cells
        while cells_to_remove > 0:
            row = random.randint(0, self.row_length - 1)
            col = random.randint(0, self.row_length - 1)

            if self.board[row][col] != 0:
                self.board[row][col] = 0
                cells_to_remove -= 1
'''
DO NOT CHANGE
Provided for students
Given a number of rows and number of cells to remove, this function:
1. creates a SudokuGenerator
2. fills its values and saves this as the solved state
3. removes the appropriate number of cells
4. returns the representative 2D Python Lists of the board and solution

Parameters:
size is the number of rows/columns of the board (9 for this project)
removed is the number of cells to clear (set to 0)

Return: list[list] (a 2D Python list to represent the board)
'''


def generate_sudoku(size, removed):
    sudoku = SudokuGenerator(size, removed)
    sudoku.fill_values()
    sudoku.remove_cells()
    board = sudoku.get_board()

    return board


class cell():
    def __init__(self, value, row, col, screen):
        self.value = value
        self.row = row
        self.sketched_value = None
        self.col = col
        self.screen = screen
        self.selected = False
        self.starting_value = value != 0


    def set_cell_value(self, value):
        self.value = value

    def set_sketched_value(self, value):
        self.sketched_value = value

    def draw(self):
        cell_size = 50
        cell_x = self.col * cell_size
        cell_y = self.row * cell_size

        cell_rect = pygame.Rect(cell_x, cell_y, cell_size, cell_size)
        pygame.draw.rect(self.screen, (255, 255, 255), cell_rect)

        if self.value != 0:
            font = pygame.font.Font(None, 36)
            text_surface = font.render(str(self.value), True, (0,0,0))
            text_rect = text_surface.get_rect(center = cell_rect.center)
            self.screen.blit(text_surface, text_rect)


        if self.selected:
            pygame.draw.rect(self.screen, (255, 0, 0), cell_rect, 3)


class Board():
    def __init__(self, width, height, screen, difficulty):
        self.width = width
        self.height = height
        self.difficulty = difficulty
        self.screen = screen
        self.cells = [[cell(0, i, j, screen) for j in range(9)] for i in range(9)]
        self.selected_cell = None

    def draw(self):
        self.screen.fill((173, 216, 230))

        # Determine the minimum of width and height for cell size calculation
        min_dimension = min(self.width, self.height)
        cell_size = self.height // 9


        for i in range(10):
            if i % 3 == 0:
                line_thickness = 3
            else:
                line_thickness = 1
            pygame.draw.line(self.screen, (0, 0, 0), (i * cell_size, 0), (i * cell_size, min_dimension), line_thickness)
            pygame.draw.line(self.screen, (0, 0, 0), (0, i * cell_size), (min_dimension, i * cell_size), line_thickness)

        font = pygame.font.Font(None, 36)
        for i in range(9):
            for j in range(9):

                cell_value = self.cells[i][j].value
                sketched_value = self.cells[i][j].sketched_value
                starting_value = self.cells[i][j].starting_value
                if sketched_value is not None:
                    # Draw sketched value in the top-left corner of the cell
                    text_color = (0, 0, 0) if not starting_value else (150, 150, 150)
                    text_surface = font.render(str(sketched_value), True, text_color)
                    # Adjust the position to the top-left corner of the cell
                    text_rect = text_surface.get_rect(topleft=((j * cell_size) + 5, (i * cell_size) + 5))
                    self.screen.blit(text_surface, text_rect)
                elif cell_value != 0:
                    # Draw cell value in the center of the cell
                    text_color = (0,0,0) if not starting_value else (150,150,150)
                    text_surface = font.render(str(cell_value), True, text_color)
                    text_rect = text_surface.get_rect(center=((j * cell_size) + cell_size // 2, (i * cell_size) + cell_size // 2))
                    self.screen.blit(text_surface, text_rect)


        for i in range(0, min_dimension, cell_size * 3):
            pygame.draw.line(self.screen, (0, 0, 0), (i, 0), (i, min_dimension), 3)
            pygame.draw.line(self.screen, (0, 0, 0), (0, i), (min_dimension, i), 3)

        if self.selected_cell:
            selected_rect = pygame.Rect(self.selected_cell.col * cell_size, self.selected_cell.row * cell_size,
                                        cell_size, cell_size)
            pygame.draw.rect(self.screen, (255, 0, 0), selected_rect, 3)
    def select(self, row, col):
        for r in range(9):
            for c in range(9):
                self.cells[r][c].selected = False
        self.cells[row][col].selected = True
        self.selected_cell = self.cells[row][col]
    def click(self, x, y):
        cell_size = 50
        col = x // cell_size
        row = y // cell_size
        if 0 <= row < 9 and 0 <= col < 9:
            return row, col
        else:
            return None

    def clear(self):
        if self.selected_cell:
            self.selected_cell.set_cell_value(None)

    def sketch(self, value):
        if self.selected_cell:
            self.selected_cell.set_sketched_value(value)
            # Redraw the cell to update the sketched value
            self.draw()

    def place_number(self, value):
        if self.selected_cell:
            self.selected_cell.set_cell_value(value)
            # Redraw the board to update the display
            self.draw()


def main():
    pygame.init()

    # Set window dimensions
    SCREEN_WIDTH, SCREEN_HEIGHT = 450, 500

    # Create screen
    SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption('Sudoku')

    # Define colors
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    ORANGE = (255, 165, 0)
    LIGHT_BLUE = (173, 216, 230)  # Light blue color for background

    # Define fonts
    WELCOME_FONT = pygame.font.Font(None, 48)  # Font size for the welcome text
    SELECT_FONT = pygame.font.Font(None, 36)   # Font size for the select game mode text

    # Define button properties
    BUTTON_WIDTH = 100  # Reduced button width to fit side by side
    BUTTON_HEIGHT = 50
    BUTTON_GAP = 20
    BUTTON_X = (SCREEN_WIDTH - (BUTTON_WIDTH * 3 + BUTTON_GAP * 2)) // 2  # Adjusted button X position
    BUTTON_Y = (SCREEN_HEIGHT - BUTTON_HEIGHT) // 2  # Centered button Y position

    # Function to draw buttons
    def draw_button(text, x, y):
        button_rect = pygame.Rect(x, y, BUTTON_WIDTH, BUTTON_HEIGHT)
        pygame.draw.rect(SCREEN, ORANGE, button_rect)  # Colored the button orange
        pygame.draw.rect(SCREEN, BLACK, button_rect, 2)
        text_surface = SELECT_FONT.render(text, True, BLACK)
        text_rect = text_surface.get_rect(center=button_rect.center)
        SCREEN.blit(text_surface, text_rect)

    # Main game loop
    home_screen = True
    while home_screen:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                home_screen = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_pos = pygame.mouse.get_pos()
                if BUTTON_Y <= mouse_pos[1] <= BUTTON_Y + BUTTON_HEIGHT:
                    if BUTTON_X <= mouse_pos[0] <= BUTTON_X + BUTTON_WIDTH:
                        pygame.display.set_caption("Board Display")
                        sudoku_game(SCREEN, 'Easy')
                    elif BUTTON_X + BUTTON_WIDTH + BUTTON_GAP <= mouse_pos[0] <= BUTTON_X + 2 * BUTTON_WIDTH + BUTTON_GAP:
                        pygame.display.set_caption("Board Display")
                        sudoku_game(SCREEN, 'Medium')
                    elif BUTTON_X + 2 * (BUTTON_WIDTH + BUTTON_GAP) <= mouse_pos[0] <= BUTTON_X + 3 * BUTTON_WIDTH + 2 * BUTTON_GAP:
                        pygame.display.set_caption("Board Display")
                        sudoku_game(SCREEN, 'Hard')

        # Clear the screen
        SCREEN.fill(LIGHT_BLUE)  # Fill the screen with light blue

        # Draw welcome text with light blue background
        welcome_text = WELCOME_FONT.render("Welcome to Sudoku!", True, BLACK)
        welcome_rect = welcome_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 4))
        SCREEN.blit(welcome_text, welcome_rect)

        # Draw "Select Game Mode:" line with light blue background
        select_text = SELECT_FONT.render("Select Game Mode:", True, BLACK)
        select_rect = select_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 3))
        SCREEN.blit(select_text, select_rect)

        # Draw buttons side by side
        draw_button("Easy", BUTTON_X, BUTTON_Y)
        draw_button("Medium", BUTTON_X + BUTTON_WIDTH + BUTTON_GAP, BUTTON_Y)
        draw_button("Hard", BUTTON_X + 2 * (BUTTON_WIDTH + BUTTON_GAP), BUTTON_Y)

        # Update the display
        pygame.display.flip()

    pygame.quit()






def sudoku_game(screen, difficulty):
    # Set window dimensions
    WIDTH, HEIGHT = 450, 450  # Increased the height to accommodate buttons
    SCREEN_WIDTH, SCREEN_HEIGHT = 450, 500
    ORANGE = (255, 165, 0)
    LIGHT_BLUE = (173, 216, 230)

    # Generate Sudoku puzzle
    sudoku_board = generate_sudoku(9, 30 if difficulty == 'Easy' else (40 if difficulty == 'Medium' else 50))

    # Create board instance
    board = Board(WIDTH, HEIGHT, screen, difficulty)

    # Set cell values based on generated puzzle
    for i in range(9):
        for j in range(9):
            board.cells[i][j].value = sudoku_board[i][j]

    # Main game loop
    running = True
    while running:
        # Event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                # Handle mouse click
                mouse_x, mouse_y = pygame.mouse.get_pos()
                row, col = mouse_y // 50, mouse_x // 50  # Convert mouse coordinates to row and column indices
                if 0 <= row < 9 and 0 <= col < 9:
                    board.select(row, col)
                # Check for button clicks
                BUTTON_X_START = (SCREEN_WIDTH - (3 * BUTTON_WIDTH + 2 * BUTTON_GAP)) // 2  # Define this here
                BUTTON_Y = SCREEN_HEIGHT - BUTTON_HEIGHT - 5  # Adjusted vertical position to move the buttons down
                if BUTTON_Y <= mouse_y <= BUTTON_Y + BUTTON_HEIGHT:
                    if BUTTON_X_START <= mouse_x <= BUTTON_X_START + BUTTON_WIDTH:
                        # Reset button clicked
                        reset_board(board)
                    elif BUTTON_X_START + BUTTON_WIDTH + BUTTON_GAP <= mouse_x <= BUTTON_X_START + 2 * BUTTON_WIDTH + BUTTON_GAP:
                        # Restart button clicked
                        return  # Return from the function to go back to the start screen
                    elif BUTTON_X_START + 2 * (BUTTON_WIDTH + BUTTON_GAP) <= mouse_x <= BUTTON_X_START + 3 * BUTTON_WIDTH + 2 * BUTTON_GAP:
                        # Exit button clicked
                        pygame.quit()
                        return  # Return from the function to quit the game


            elif event.type == pygame.KEYDOWN:
                # Handle key press (for entering numbers)
                if board.selected_cell:
                    if event.key == pygame.K_BACKSPACE or event.key == pygame.K_DELETE:
                        board.sketch(None)
                    elif event.key in range(pygame.K_1, pygame.K_9 + 1):
                        # Set the sketched value for the selected cell
                        board.sketch(event.key - pygame.K_0)

                    elif event.key == pygame.K_RETURN:
                        sketched_value = board.selected_cell.sketched_value
                        board.sketch(sketched_value)
                        if sketched_value is not None:
                            board.selected_cell.set_cell_value(sketched_value)
                            board.selected_cell.set_sketched_value(None)
                            board.draw()


        board.draw()

        # Define button properties
        BUTTON_WIDTH = 100
        BUTTON_HEIGHT = 40
        BUTTON_GAP = 20

        # Function to draw buttons
        def draw_button(text, x, y, color):
            button_rect = pygame.Rect(x, y, BUTTON_WIDTH, BUTTON_HEIGHT)
            pygame.draw.rect(screen, color, button_rect)
            pygame.draw.rect(screen, (0, 0, 0), button_rect, 2)
            font = pygame.font.Font(None, 24)
            text_surface = font.render(text, True, (0, 0, 0))
            text_rect = text_surface.get_rect(center=button_rect.center)
            screen.blit(text_surface, text_rect)

        # Draw buttons
        BUTTON_X_START = (SCREEN_WIDTH - (3 * BUTTON_WIDTH + 2 * BUTTON_GAP)) // 2
        BUTTON_Y = SCREEN_HEIGHT - BUTTON_HEIGHT - 5  # Adjusted vertical position to move the buttons down
        draw_button("Reset", BUTTON_X_START, BUTTON_Y, ORANGE)
        draw_button("Restart", BUTTON_X_START + BUTTON_WIDTH + BUTTON_GAP, BUTTON_Y, ORANGE)
        draw_button("Exit", BUTTON_X_START + 2 * (BUTTON_WIDTH + BUTTON_GAP), BUTTON_Y, ORANGE)

        pygame.display.flip()  # Update the display

    pygame.quit()

def reset_board(board):
    # Reset the cells where the user has inputted numbers
    pass




if __name__ == "__main__":
    main()