def check_bit(value):

    if type(value) is bool or type(value) is not int:
        raise ValueError("Input must be an integer (0 or 1)")

    if value != 0 and value != 1:
        raise ValueError("Input must be 0 or 1")

    return value


def check_cell(cell_name):
    if type(cell_name) is not str:
        raise ValueError("Cell name must be text like 'A1'")

    cell_name = cell_name.strip().upper()

    if len(cell_name) < 2:
        raise ValueError("Cell name is too short")


    letters = ""
    numbers = ""
    for char in cell_name:
        if char.isalpha() and numbers == "":
            letters += char
        elif char.isdigit():
            numbers += char
        else:
            raise ValueError("Invalid cell name: " + cell_name)

    if letters == "" or numbers == "" or numbers.startswith("0"):
        raise ValueError("Invalid cell name: " + cell_name)

    return cell_name