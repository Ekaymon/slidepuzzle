from random import randint

row0 = []
row1 = []
row2 = []
rows = [row0, row1, row2]

pos_x = 0
pos_y = 0

values = ["00", "01", "02", "03", "04", "05", "06", "07", "08"]
values_len = len(values)

row_count = 3

for i in range(row_count):
    for j in range(int(values_len / row_count)):
        value = values[randint(0, len(values) - 1)]
        values.remove(value)
        (rows[i]).append(value)
        if value == "00":
            pos_x = j
            pos_y = i



#row0 = ["01", "00", "02"]
#row1 = ["03", "04", "05"]
#row2 = ["06", "07", "08"]
#rows = [row0, row1, row2]

answer_row0 = ["00", "01", "02"]
answer_row1 = ["03", "04", "05"]
answer_row2 = ["06", "07", "08"]
answer_rows = [answer_row0, answer_row1, answer_row2]

moves = 0

playing = True

def swap_values(x1, y1, x2, y2):
    current_cell_value = (rows[y1])[x1]
    new_cell_value = (rows[y2])[x2]

    (rows[y1])[x1] = new_cell_value
    (rows[y2])[x2] = current_cell_value
    

while playing:
    try:
        for i in range(len(rows)):
            print(rows[i])

        won = 0
        if row0 == answer_row0:
            won += 1
        if row1 == answer_row1:
            won += 1
        if row2 == answer_row2:
            won += 1

        if won == 3:
            print(f"Congratulations! You win! It took you {moves} moves!")
            playing = False
            break
        
        direction = input("Enter direction to swap (you are 00): ").lower()

        old_x = pos_x
        old_y = pos_y

        moving = False
        
        if direction == "w":
            if pos_y < 1:
                print("You can't move up.")
            else:
                pos_y -= 1
                moving = True
        if direction == "s":
            if pos_y > 1:
                print("You can't move down.")
            else:
                pos_y += 1
                moving = True
        if direction == "a":
            if pos_x < 1:
                print("You can't move left.")
            else:
                pos_x -= 1
                moving = True
        if direction == "d":
            if pos_x > 1:
                print("You can't move right.")
            else:
                pos_x += 1
                moving = True

        if moving:     
            swap_values(old_x, old_y, pos_x, pos_y)
            moves += 1
            
    except KeyboardInterrupt:
        print(f"You're bad and quit after {moves} moves.")
        quit()




    
