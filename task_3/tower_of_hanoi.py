def tower_of_hanoi(n: int, source: str, auxiliary: str, destination: str, pegs: dict):
    """
    Recursively solves the Tower of Hanoi puzzle and logs the steps.

    Args:
        n (int): The number of disks to move.
        source (str): The name of the source peg (e.g., 'A').
        auxiliary (str): The name of the auxiliary peg (e.g., 'B').
        destination (str): The name of the destination peg (e.g., 'C').
        pegs (dict): A dictionary representing the state of the pegs,
                     e.g., {'A': [3, 2, 1], 'B': [], 'C': []}.
    """
    if n == 1:
        # Base case: Move the smallest disk from source to destination
        disk = pegs[source].pop()
        pegs[destination].append(disk)

        print(f"Move disk from {source} to {destination}: {disk}")
        print(f"Intermediate state: {pegs}")
        return

    # 1. Move n-1 disks from Source to Auxiliary, using Destination as auxiliary
    tower_of_hanoi(n - 1, source, destination, auxiliary, pegs)

    # 2. Move the n-th disk (largest of the current set) from Source to Destination
    disk = pegs[source].pop()
    pegs[destination].append(disk)

    print(f"Move disk from {source} to {destination}: {disk}")
    print(f"Intermediate state: {pegs}")

    # 3. Move the n-1 disks from Auxiliary to Destination, using Source as auxiliary
    tower_of_hanoi(n - 1, auxiliary, source, destination, pegs)


def solve_hanoi():
    """
    Main function to get user input and start the puzzle solution.
    """
    try:
        n = int(input("Enter the number of disks (n): "))
        if n < 1:
            print("The number of disks must be at least 1.")
            return

    except ValueError:
        print("Invalid input. Please enter an integer.")
        return

    initial_disks = list(range(n, 0, -1))

    pegs = {
        'A': initial_disks,  # Source peg
        'B': [],             # Auxiliary peg
        'C': []              # Destination peg
    }

    print("\n" + "="*50)
    print(f"Starting Tower of Hanoi with {n} disks.")
    print("Initial state: {}".format(pegs))
    print("="*50 + "\n")

    tower_of_hanoi(n, 'A', 'B', 'C', pegs)

    print("\n" + "="*50)
    print("Final state: {}".format(pegs))
    print("All disks have been successfully moved from A to C.")
    print("Total moves required: {}".format(2**n - 1))
    print("="*50)

if __name__ == "__main__":
    solve_hanoi()