import json
from turing_machine import TuringMachine

def main():
    """Main function to run the Turing Machine simulator from the CLI."""
    print("--- Turing Machine Simulator ---")
    
    config_file = ''
    while not config_file:
        choice = input("Choose the Turing Machine to simulate:\n1. L = {0^n1^n | n >= 0} (tm_config.json)\n2. L = {w | w has equal 0s and 1s} (tm_config_equal.json)\nEnter choice (1 or 2): ").strip()
        if choice == '1':
            config_file = 'tm_config.json'
        elif choice == '2':
            config_file = 'tm_config_equal.json'
        else:
            print("Invalid choice. Please enter 1 or 2.")

    try:
        with open(config_file, 'r') as f:
            config = json.load(f)
        print(f"\nLoaded Turing Machine definition from '{config_file}'.")
        print(f"Description: {config.get('description', 'N/A')}\n")
    except FileNotFoundError:
        print(f"Error: Configuration file '{config_file}' not found.")
        return
    except json.JSONDecodeError:
        print(f"Error: Could not decode JSON from '{config_file}'.")
        return

    tm = TuringMachine(config)

    while True:
        input_string = input("Enter the input string (or 'quit' to exit): ")
        if input_string.lower() == 'quit':
            break

        mode = ''
        while True:
            mode_input = input("Enter execution mode ([auto], [s]tep): ").lower().strip()
            if mode_input.startswith('s'):
                mode = 'step'
                break
            elif mode_input == 'auto' or mode_input == 'a' or mode_input == '':
                mode = 'auto'
                break
            else:
                print("Invalid mode. Please choose 'auto' or 'step'.")

        result = tm.run(input_string, mode=mode)

        print("\n--- Simulation Trace ---")
        for record in tm.history:
            print(record)
        
        print("\n--- Result ---")
        if result == "Accepted":
            print(f"\033[92mString '{input_string}' was Accepted.\033[0m")
        else:
            print(f"\033[91mString '{input_string}' was {result}.\033[0m")
        print("---------------------\n")

if __name__ == "__main__":
    main()
