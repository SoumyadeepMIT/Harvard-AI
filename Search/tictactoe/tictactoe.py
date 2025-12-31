"""
Tic Tac Toe Player
"""

import math
import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    co = 0
    cx = 0
    for i in range(3):
        for j in range(3):
            if board[i][j] == X:
                cx+=1
            elif board[i][j] == O:
                co+=1
    
    if cx==co: return X
    elif cx>co: return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    poss = []
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                poss.append((i,j))
    return poss


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    newBoard = copy.deepcopy(board)
    newBoard[action[0]][action[1]] = player(board)
    return newBoard


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    if board[0][0] == board[0][1] and board[0][0] == board[0][2]: return board[0][0]
    elif board[1][0] == board[1][1] and board[1][0] == board[1][2]: return board[1][0]
    elif board[2][0] == board[2][1] and board[2][0] == board[2][2]: return board[2][0]
    elif board[0][0] == board[1][0] and board[2][0] == board[0][0]: return board[0][0]
    elif board[0][1] == board[1][1] and board[0][1] == board[2][1]: return board[0][1]
    elif board[0][2] == board[1][2] and board[0][2] == board[2][2]: return board[2][2]
    elif board[0][0] == board[1][1] and board[0][0] == board[2][2]: return board[0][0]
    elif board[0][2] == board[1][1] and board[0][2] == board[2][0]: return board[0][2]
    else: return None

def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) is not None: return True
    elif not any(EMPTY in sublist for sublist in board): return True
    else: return False


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    if terminal(board):
        if winner(board) == X: return 1
        elif winner(board) == O: return -1
        else: return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board): return None
    if player(board) == X:
        val, move = max_value(board)
        return move
    elif player(board) == O:
        val, move = min_value(board)
        return move

def max_value(board):
    if(terminal(board)):
        return utility(board), None
    
    v = float('-inf')
    move = None
    for action in actions(board):
        val, act = min_value(result(board, action))
        if val>v:
            v = val
            move = action
            if v==1:
                return v, move
        
    return v, move

def min_value(board):
    if(terminal(board)):
        return utility(board), None
    
    v = float('inf')
    move = None
    for action in actions(board):
        val, act = max_value(result(board, action))
        if val<v:
            v = val
            move = action
            if v==-1:
                return v, move
        
    return v, move