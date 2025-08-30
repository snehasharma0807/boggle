from multiprocessing import Queue
from typing import List, Tuple, Set, Dict

class TrieNode:
    def __init__(self, letter=None) -> None:
        self.letter = letter
        self.is_end_of_word = False
        # add attributes for whether it is the end of a word and a collection of pointers to
        # next letters
        self.next_nodes: Dict[str, TrieNode] = {}

class Trie:
    def __init__(self, suffix: str) -> None:
        self.root = TrieNode()
        self.suffix = suffix

    def generate_tree_from_file(self)->None:
        #add code here to set up the TrieNode tree structure for the words
        #filtering the words
        filtered_words = self.filter_words_file(self.suffix)

        #set up the trie
        for word in filtered_words:
            cur_node = self.root
            for index in range(len(word)):
                if word[index] not in cur_node.next_nodes.keys():
                    cur_node.next_nodes[word[index]]: TrieNode = TrieNode(word[index])        
                cur_node = cur_node.next_nodes[word[index]]    
                if index == len(word) - 1:
                    cur_node.is_end_of_word = True


    #filter words to the ones that include the suffix and add them to the list in reverse order
    def filter_words_file(self, suffix) -> None:
        len_suffix = len(suffix)
        filtered_words = []
        words = self._load_words()
        
        #filter words
        for word in words:
            if len(word) >= len_suffix:
                if word[len(word)- len_suffix:] == suffix:
                    reversed_word =word[::-1]
                    filtered_words.append(reversed_word)
                

        return filtered_words



    # helper to load words. No modifications needed
    def _load_words(self):
        words = []
        with open("words.txt", "r", encoding="utf-8") as file:
            for line in file:
                word = line.strip()
                words.append(word)
        return words

# Implement the Boggled Solver. This Boggle has the following special properties:
# 1) All words returned should end in a specified suffix (i.e. encode the trie in reverse)
# 2) Board tiles may have more than 1 letter (e.g. "qu" or "an")
# 3) The number of times you can use the same tile in a word is variable
# Your implementation should account for all these properties.
class Boggled:

    # setup test initializes the game with the game board and the max number of times we can use each 
    # tile per word
    def setup_board(self, max_uses_per_tile: int, board:List[List[str]])->None:
        self.board: List[List[str]] = board
        self.max_uses = max_uses_per_tile
        self.all_words = set()
        self.used_tiles_num = [[0 for _ in range(len(board))] for _ in range(len(board))]
        self.suffix = ""


    # Returns a set of all words on the Boggle board that end in the suffix parameter string. Words can be found
    # in all 8 directions from a position on the board
    def get_all_words(self, suffix:str)->Set:

        trie = Trie(suffix)
        trie.generate_tree_from_file()
        self.suffix = suffix

        # go through every tile in the board
        for row in range(len(self.board)):
            for col in range(len(self.board)):
                self.get_all_words_recursive(row, col, trie.root, "")    
                
        return self.all_words



    # recursive helper for get_all_words. Customize parameters as needed; you will likely need params for 
    # at least a board position and tile
    def get_all_words_recursive(self, row, col, trie_node: TrieNode, word: str) -> bool:
        
        #check if the (row, col) is valid, if not, then return
        if (row < 0 or row >= len(self.board) or col < 0 or col >= len(self.board)):
            return
        
        #make sure that the used_tiles_name isnt more than the max allowed
        if self.used_tiles_num[row][col] == self.max_uses:
            return
        
        
        #go through the current tile in backwards (bc trie is backwards bc suffix)
        for index in range(len(self.board[row][col])-1, -1, -1):
            #look if the current letter in the tile is in the next level of the trie
            if (self.board[row][col][index] in trie_node.next_nodes.keys()):
                #if in the next level of the trie, get that node and add the letter to the current word
                trie_node = trie_node.next_nodes.get(self.board[row][col][index])
                word = self.board[row][col][index] + word #add reversed
            else:
                return
            
        self.used_tiles_num[row][col] += 1
        
        # if the word that i built is longer than the suffix and its the end of the word, then add it to all words
        if (len(word) > len(self.suffix)) and trie_node.is_end_of_word:
            self.all_words.add(word)    
        
        #go to the next positions to traverse and go into them recursively (choose)
        for pos in self.return_all_possible_board_positions_to_traverse(row, col):
            x, y = pos
            self.get_all_words_recursive(x, y, trie_node, word) #explore          
        
        #after youve exhausted all possible options (unchoose)
        self.used_tiles_num[row][col] -= 1        

    def return_all_possible_board_positions_to_traverse(self, x, y):
        to_return = []
        
        #get a list of all tuples that are surrounding the thing, whether valid or not (valid check is on line 99)
        for r in range(-1, 2):
            for c in range(-1, 2):
                if not (r == 0 and c == 0): #make sure its not the same position
                    to_return.append((x + r, y + c))    
        
        return to_return
