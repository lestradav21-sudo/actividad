import time

class Tape:
    """Represents the tape of a Turing Machine, simulated using a dictionary."""
    def __init__(self, blank_symbol='_'):
        self.tape = {}
        self.blank_symbol = blank_symbol

    def __getitem__(self, index):
        return self.tape.get(index, self.blank_symbol)

    def __setitem__(self, index, char):
        self.tape[index] = char

    def __str__(self):
        if not self.tape:
            return "(empty)"
        min_idx = min(self.tape.keys())
        max_idx = max(self.tape.keys())
        return ''.join(self[i] for i in range(min_idx, max_idx + 1))

class TuringMachine:
    """The main Turing Machine simulator."""
    def __init__(self, config):
        self.states = set(config['states'])
        self.input_alphabet = set(config['input_alphabet'])
        self.tape_alphabet = set(config['tape_alphabet'])
        self.initial_state = config['initial_state']
        self.accept_states = set(config['accept_states'])
        self.reject_states = set(config['reject_states'])
        self.blank_symbol = config['blank_symbol']
        self.transitions = config['transitions']
        
        self.tape = Tape(self.blank_symbol)
        self.head_position = 0
        self.current_state = self.initial_state
        self.history = []

    def _initialize(self, input_string):
        """Resets the machine and sets up the tape with the input string."""
        self.tape = Tape(self.blank_symbol)
        for i, char in enumerate(input_string):
            if char not in self.input_alphabet:
                raise ValueError(f"Input character '{char}' not in input alphabet.")
            self.tape[i] = char
        self.head_position = 0
        self.current_state = self.initial_state
        self.history = []

    def _log_step(self):
        """Logs the current configuration of the machine."""
        tape_str = str(self.tape)
        # Find the actual position in the string representation
        min_idx = min(self.tape.tape.keys()) if self.tape.tape else 0
        head_str_pos = self.head_position - min_idx
        
        tape_display = list(tape_str)
        if head_str_pos >= 0 and head_str_pos < len(tape_display):
            tape_display[head_str_pos] = f"\033[94m\033[1m{tape_display[head_str_pos]}\033[0m"

        self.history.append(
            f"State: {self.current_state}, Tape: {''.join(tape_display)}"
        )

    def step(self):
        """Executes a single step of the computation."""
        if self.current_state in self.accept_states or self.current_state in self.reject_states:
            return False # Halt state

        self._log_step()

        current_symbol = self.tape[self.head_position]
        
        # Get transition or implicitly reject
        transition = self.transitions.get(self.current_state, {}).get(current_symbol)
        if not transition:
            self.current_state = list(self.reject_states)[0] if self.reject_states else 'q_reject'
            return False

        new_state, write_symbol, move = transition
        
        self.tape[self.head_position] = write_symbol
        self.current_state = new_state
        
        if move == 'R':
            self.head_position += 1
        elif move == 'L':
            self.head_position -= 1
        # 'N' (No move) does nothing

        return True

    def run(self, input_string, max_steps=1000, mode='auto'):
        """Runs the simulation.

        Args:
            input_string (str): The input to process.
            max_steps (int): The maximum number of steps to prevent infinite loops.
            mode (str): 'auto' or 'step'.

        Returns:
            str: 'Accepted', 'Rejected', or 'Undecided'.
        """
        try:
            self._initialize(input_string)
        except ValueError as e:
            print(f"Error: {e}")
            return "Rejected"

        step_count = 0
        while step_count < max_steps:
            if mode == 'step':
                self._log_step()
                print(self.history[-1])
                input("Press Enter to continue...")

            if not self.step():
                break
            step_count += 1

        self._log_step() # Log the final state

        if self.current_state in self.accept_states:
            return "Accepted"
        if self.current_state in self.reject_states:
            return "Rejected"
        
        return "Undecided (max steps reached)"
