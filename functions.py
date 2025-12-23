FILEPATH = "todos.txt"

def get_todos(filepath=FILEPATH):
    """Read a text file and return the list of
    to-do items."""
    with open(filepath, 'r') as data_file:
        lines= data_file.readlines()
        #lines = [line.strip() for line in data_file.readlines()]
    return lines


##print(help(get_todos))


def write_todos(todo_arg, filepath=FILEPATH ):
    """Write the to-do items list in the text file."""
    with open(filepath, 'w') as data_file:
        data_file.writelines(todo_arg)

# this code bellow only execute if run this file only
if __name__ == "__main__":
    print("Hello")
    print((get_todos()))