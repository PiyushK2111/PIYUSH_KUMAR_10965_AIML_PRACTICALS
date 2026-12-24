# Name: Piyush Kumar, ERP: 10965

# Experiment 13: Blocks World Problem

def check_state(on, on_table):
    blocks = set(on_table)
    for a, b in on:
        blocks.add(a)
        blocks.add(b)

    # Check self stacking
    for a, b in on:
        if a == b:
            return False

    # Check multiple blocks on same block
    below = [b for a, b in on]
    if len(below) != len(set(below)):
        return False

    # Check circular stacking
    for block in blocks:
        visited = set()
        current = block
        while True:
            if current in visited:
                return False
            visited.add(current)
            next_block = None
            for a, b in on:
                if a == current:
                    next_block = b
                    break
            if next_block is None:
                break
            current = next_block

    # Check clear blocks
    occupied = set(b for a, b in on)
    clear = blocks - set(a for a, b in on)
    print("On:", on)
    print("On Table:", on_table)
    print("Clear:", clear)
    return True

# Example stacking state
on = [('A', 'B'), ('B', 'C')]
on_table = ['C']
if check_state(on, on_table):
    print("Valid stacking state")
else:
    print("Invalid stacking state")
