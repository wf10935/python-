"""
File: Steeplechase.py
Name:Wayne
---------------------------------
"""





from karel.stanfordkarel import *


def main():
    while front_is_clear():
        move()
        while not front_is_clear():
            if left_is_clear():
                jump()

def jump():
    turn_left()
    # 上去
    while not right_is_clear():
        move()
    turn_right()
    move()
    # 下來
    turn_right()
    move()
    while front_is_clear():
        move()
    turn_left()

def turn_right():
    for i in range(3):
        turn_left()


# ----- DO NOT MODIFY CODE BELOW THIS LINE ----- #
if __name__ == '__main__':
    execute_karel_task(main)
