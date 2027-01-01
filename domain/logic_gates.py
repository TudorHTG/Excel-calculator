from domain.validator import check_bit, check_cell


# --- Python versions of the 4 basic logic gates ---

def gate_not(a):
    a = check_bit(a)
    if a == 0:
        return 1
    else:
        return 0


def gate_and(a, b):
    a = check_bit(a)
    b = check_bit(b)
    if a == 1 and b == 1:
        return 1
    else:
        return 0


def gate_or(a, b):
    a = check_bit(a)
    b = check_bit(b)
    if a == 1 or b == 1:
        return 1
    else:
        return 0


def gate_xor(a, b):
    a = check_bit(a)
    b = check_bit(b)
    if a != b:
        return 1
    else:
        return 0


# --- Excel formula versions of the same 4 gates ---

def excel_not(cell_a):
    cell_a = check_cell(cell_a)
    return f"=IF({cell_a}=0, 1, 0)"


def excel_and(cell_a, cell_b):
    cell_a = check_cell(cell_a)
    cell_b = check_cell(cell_b)
    return f"=IF(AND({cell_a}=1, {cell_b}=1), 1, 0)"


def excel_or(cell_a, cell_b):
    cell_a = check_cell(cell_a)
    cell_b = check_cell(cell_b)
    return f"=IF(OR({cell_a}=1, {cell_b}=1), 1, 0)"


def excel_xor(cell_a, cell_b):
    cell_a = check_cell(cell_a)
    cell_b = check_cell(cell_b)
    return f"=IF({cell_a}<>{cell_b}, 1, 0)"