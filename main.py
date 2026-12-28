# Main file

# Check whether a token is valid or not
# A token is valid if
# - Consist only of alphanumerical character
# - Consist of 2 character
# - The alphabet characters are uppercase
def is_token(token):
    return (len(token) == 2 and all(ch.isdigit() or ("A" <= ch <= "Z") for ch in token))

# Function to generate all possible paths
# A path starts from a token in the first row, then alternatively going vertically - horizontally
# curr_path is array of (token, row, col)
def find_all_paths(matrix, matrix_width, matrix_height, buffer_size, vertical, curr_path, paths):
    if len(curr_path) == buffer_size:
        paths.append(list(curr_path))
        return

    curr_row, curr_col = curr_path[-1][1], curr_path[-1][2]
    moved = False

    if vertical:
        for r in range(matrix_height):
            if not any((row, col) == (r, curr_col) for _, row, col in curr_path):
                moved = True
                curr_path.append((matrix[r][curr_col], r, curr_col))
                find_all_paths(matrix, matrix_width, matrix_height, buffer_size, False, curr_path, paths)
                curr_path.pop()
    else:
        for c in range(matrix_width):
            if not any((row, col) == (curr_row, c) for _, row, col in curr_path):
                moved = True
                curr_path.append((matrix[curr_row][c], curr_row, c))
                find_all_paths(matrix, matrix_width, matrix_height, buffer_size, True, curr_path, paths)
                curr_path.pop()

    if not moved:
        paths.append(list(curr_path))

# Calculate the reward for that path
def score_sequence(sequences, path):
    reward = 0
    path_length = len(path)
    for key, value in sequences.items():
        if not key:
            continue
        key_length = len(key)
        for i in range(path_length):
            if path[i] == key[0]:
                if tuple(path[i : i + key_length]) == key:
                    reward += value
    return reward

# Brute force algorithm to check all path possibilities
# and find the path with highest possible reward
def brute_force(matrix, matrix_width, matrix_height, buffer_size, sequences):
    paths = []

    for start_col in range(matrix_width):
        find_all_paths(matrix, matrix_width, matrix_height, buffer_size, True, [(matrix[0][start_col], 0, start_col)], paths)

    best_path = []
    best_reward = 0
    for path in paths:
        tokens = [token for token, _, _ in path]
        reward = score_sequence(sequences, tokens)
        if reward > best_reward:
            best_reward = reward
            best_path = path

    best_tokens = [token for token, _, _ in best_path]
    best_coords = [(row, col) for _, row, col in best_path]

    print(f"Best path: {best_tokens}")
    print(f"Best path coordinates: {best_coords}")
    print(f"Best reward: {best_reward}")

if __name__ == "__main__":
    # Buffer
    buffer_size = int(input("Input the buffer size: "))
    print()

    # Matrix
    matrix_width = int(input("Input the matrix width: "))
    matrix_height = int(input("Input the matrix height: "))

    matrix = []
    i = 0
    print("Input matrix (separated by spaces and newlines):")
    while i < matrix_height:
        try:
            row = input().split(" ")
            if len(row) != matrix_width:
                raise ValueError(f"Matrix width input is not {matrix_width}. Try again.")
            for cell in row:
                if not is_token(cell):
                    raise ValueError(f"Invalid element '{cell}'. Each element must be 2 alphanumeric characters. Try again.")
            matrix.append(row)
            i += 1
        except ValueError as e:
            print(e)
    print()

    # Sequences and points
    sequences = {}
    number_of_sequences = int(input("Input the number of sequences: "))
    i = 0
    while i < number_of_sequences:
        try:
            sequence = input(f"Sequence {i+1}: ").split()
            if not sequence:
                raise ValueError("Sequence cannot be empty. Try again.")
            if len(sequence) < 2:
                raise ValueError("Sequence length must be more than 1. Try again.")
            for cell in sequence:
                if not is_token(cell):
                    raise ValueError(f"Invalid element '{cell}'. Each element must be 2 alphanumeric characters. Try again.")
            reward = int(input("Reward: "))
            seq_key = tuple(sequence)
            if seq_key in sequences:
                raise ValueError("Duplicate sequence. Enter a unique sequence and try again.")
            sequences[seq_key] = reward
            i += 1
        except ValueError as e:
            print(e)

    brute_force(matrix, matrix_width, matrix_height, buffer_size, sequences)