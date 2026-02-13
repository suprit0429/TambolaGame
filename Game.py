import random
import time
import os

class TambolaTicket:
    def __init__(self, player_name):
        self.player_name = player_name
        self.grid = [[0 for _ in range(9)] for _ in range(3)]
        self.marked = [[False for _ in range(9)] for _ in range(3)]
        self._generate_ticket()

    def _generate_ticket(self):
      
        while True:
            structure = [[0 for _ in range(9)] for _ in range(3)]
            for r in range(3):
                cols = random.sample(range(9), 5)
                for c in cols:
                    structure[r][c] = 1
            
            col_counts = [sum(structure[r][c] for r in range(3)) for c in range(9)]
            if 0 not in col_counts:
                break

        for c in range(9):
  
            start = 1 if c == 0 else c * 10
            end = 90 if c == 8 else (c * 10) + 9
            if c == 0: 
                 num_range = range(1, 10)
            elif c == 8: 
                 num_range = range(80, 91)
            else:
                 num_range = range(c * 10, c * 10 + 10)
            
            count = sum(structure[r][c] for r in range(3))
            nums = sorted(random.sample(num_range, count))
            
            idx = 0
            for r in range(3):
                if structure[r][c] == 1:
                    self.grid[r][c] = nums[idx]
                    idx += 1

    def mark_number(self, number):
        marked_any = False
        for r in range(3):
            for c in range(9):
                if self.grid[r][c] == number:
                    self.marked[r][c] = True
                    marked_any = True
        return marked_any

    def check_wins(self, claimed_wins):
        wins = []
 
        if "Early 5" not in claimed_wins:
            count = sum(sum(row) for row in self.marked)
            if count >= 5:
                wins.append("Early 5")

        if "Top Row" not in claimed_wins:
            if all(self.marked[0][c] for c in range(9) if self.grid[0][c] != 0):
                wins.append("Top Row")

        
        if "Middle Row" not in claimed_wins:
            if all(self.marked[1][c] for c in range(9) if self.grid[1][c] != 0):
                wins.append("Middle Row")

  
        if "Bottom Row" not in claimed_wins:
            if all(self.marked[2][c] for c in range(9) if self.grid[2][c] != 0):
                wins.append("Bottom Row")

     
        if "Full House" not in claimed_wins:
            if all(all(self.marked[r][c] for c in range(9) if self.grid[r][c] != 0) for r in range(3)):
                wins.append("Full House")
                
        return wins

    def __str__(self):
        s = f"--- Ticket: {self.player_name} ---\n"
        for r in range(3):
            row_str = "|"
            for c in range(9):
                val = self.grid[r][c]
                if val == 0:
                    item = "    "
                else:
                    mark = "X" if self.marked[r][c] else " "
                    item = f"{mark}{val:<2} "
                row_str += item + "|"
            s += row_str + "\n"
        s += "-" * 56
        return s

class TambolaGame:
    def __init__(self):
        self.players = []
        self.called_numbers = []
        self.call_sequence = list(range(1, 91))
        random.shuffle(self.call_sequence)
        self.claimed_wins = {
            "Early 5": None,
            "Top Row": None,
            "Middle Row": None,
            "Bottom Row": None,
            "Full House": None
        }
        self.game_over = False

    def add_player(self, name):
        self.players.append(TambolaTicket(name))

    def play(self):
        print("Welcome to Python Tambola!")
        print(f"Players: {', '.join(p.player_name for p in self.players)}\n")
        
        while not self.game_over and self.call_sequence:
            # Display Tickets
            self.print_tickets()
            
            input("\nPress Enter to call next number...")
            
            number = self.call_sequence.pop(0)
            self.called_numbers.append(number)
            print(f"\n>>> CALLING NUMBER: {number} <<<\n")
            
            # Mark and Check Wins
            round_winners = []
            for p in self.players:
                p.mark_number(number)
                new_wins = p.check_wins(self.claimed_wins.keys())
                for w in new_wins:
                    # Double check if already claimed in this exact step by another player (shared win)
                    # or strictly first. For simplicity, first in list gets it, or strict locking.
                    # Let's check against our global claimed_wins dict which stores WHO won it.
                    if self.claimed_wins[w] is None:
                        self.claimed_wins[w] = p.player_name
                        round_winners.append(f"{p.player_name} wins {w}!")
                        
            if round_winners:
                print("*"*40)
                for msg in round_winners:
                    print(msg)
                print("*"*40)
            
            if self.claimed_wins["Full House"]:
                print(f"\nGAME OVER! Full House won by {self.claimed_wins['Full House']}")
                self.print_tickets()
                self.game_over = True
                
    def print_tickets(self):
        # os.system('cls' if os.name == 'nt' else 'clear') # Optional: clear screen
        print(f"Called Numbers: {sorted(self.called_numbers)}")
        print("="*60)
        for p in self.players:
            print(p)

if __name__ == "__main__":
    game = TambolaGame()
    
    # Setup Players
    try:
        num_players = int(input("Enter number of players (default 2): ") or 2)
    except ValueError:
        num_players = 2
        
    for i in range(num_players):
        # Name defaults to Player 1, Player 2 etc if empty
        name_input = input(f"Enter name for Player {i+1}: ").strip()
        name = name_input if name_input else f"Player {i+1}"
        game.add_player(name)
        
    game.play()
