
# Experiment 13: Blocks World Problem

# Initial arrangement of blocks
on = {
    "A": "B",
    "B": "C"
}

on_table = {"C"}

# Blocks having nothing on top
clear = {"A"}

# All blocks
blocks = {"A", "B", "C"}


# Function to check stacking state
def check_validity():

    valid = True

    # Check whether all blocks are accounted for
    for block in blocks:

        if block not in on and block not in on_table:
            print(block, "is not placed anywhere")
            valid = False

    # Check whether a block is placed on itself
    for block, support in on.items():

        if block == support:
            print("Invalid: Block cannot be on itself")
            valid = False

        # Check whether support block exists
        if support not in blocks:
            print("Invalid: Unknown support block")
            valid = False

    # Check whether each block has only one position
    for block in blocks:

        if block in on and block in on_table:
            print("Invalid:", block,
                  "cannot be both on another block and table")
            valid = False

    # Check clear relationship
    occupied = set(on.values())

    for block in blocks:

        if block in clear and block in occupied:
            print("Invalid: Block", block,
                  "is marked clear but has another block on it")
            valid = False

        if block not in clear and block not in occupied:
            print("Invalid: Block", block,
                  "should be clear")
            valid = False

    if valid:
        print("The stacking arrangement is VALID.")
    else:
        print("The stacking arrangement is INVALID.")


# Display arrangement
print("Blocks World Arrangement:")
print("On:", on)
print("On Table:", on_table)
print("Clear:", clear)

# Check validity
check_validity()

