def input_matrix(size):
    """Function to take matrix input from user"""
    matrix = []
    print(f"Enter {size}x{size} matrix elements row-wise:")
    for i in range(size):
        row = list(map(int, input(f"Enter row {i+1} elements separated by spaces: ").split()))
        if len(row) != size:
            print(f"Error: Expected {size} elements, got {len(row)}")
            return None
        matrix.append(row)
    return matrix

def add_matrices(matrix_a, matrix_b, size):
    """Function to add two matrices"""
    result = [[0 for _ in range(size)] for _ in range(size)]
    for i in range(size):
        for j in range(size):
            result[i][j] = matrix_a[i][j] + matrix_b[i][j]
    return result

def print_matrix(matrix, name):
    """Function to print a matrix"""
    print(f"\n{name}:")
    for row in matrix:
        print(" ".join(map(str, row)))

def main():
    size = 3  # For 3x3 matrices
    
    # Input first matrix
    print("Matrix A:")
    matrix_a = input_matrix(size)
    while matrix_a is None:
        matrix_a = input_matrix(size)
    
    # Input second matrix
    print("\nMatrix B:")
    matrix_b = input_matrix(size)
    while matrix_b is None:
        matrix_b = input_matrix(size)
    
    # Add matrices
    result = add_matrices(matrix_a, matrix_b, size)
    
    # Print results
    print_matrix(matrix_a, "Matrix A")
    print_matrix(matrix_b, "Matrix B")
    print_matrix(result, "Result (A + B)")

if __name__ == "__main__":
    main()
