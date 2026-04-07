"""
File: PotholeFilling.py
Name:Wayne
--------------------------
This program demonstrates how Karel fills multiple potholes
by using decomposition.

In this program, we will guide Karel to fix three potholes
on the road. Instead of writing all the commands in one place,
we will practice breaking a big task into smaller, reusable
functions to make the program clearer and easier to manage.
"""

from karel.stanfordkarel import *

def turn_right():
    turn_left()
    turn_left()
    turn_left()
def main():
    re_3()
def put_beeper_99():
    for i in range(99):
        put_beeper()
def re_3():
    for i in range(3):
        move()
        pick_beeper()
        turn_right()
        move()
        put_beeper_99()
        turn_left()
        turn_left()
        move()
        turn_right()
        move()

# ----- DO NOT EDIT CODE BELOW THIS LINE ----- #
if __name__ == '__main__':
    execute_karel_task(main)
