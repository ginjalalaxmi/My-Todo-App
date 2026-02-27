FILEPATH = "todos.txt"

# Defining custom functions
def get_todos(filepath=FILEPATH):
    """ Reads the text file and returns the list
    of to-do items
    """
    with open(filepath, "r") as file_local:
        todos_local = file_local.readlines()
    return todos_local


# always default parameter should be placed last
def write_todos(todos_arg, filepath=FILEPATH):
    """ Writes the to-do items to the text file h"""
    with open(filepath, "w") as file:
        file.writelines(todos_arg)


if __name__ == "__main__":
    print("Hello")
    print(get_todos())