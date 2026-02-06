import turtle
import pandas

screen = turtle.Screen()
screen.title('U.S. states game')
image = 'blank_states_img.gif'
screen.addshape(image)
turtle.shape(image)

writer = turtle.Turtle()
writer.penup()
writer.hideturtle()
writer.color("black")

states = pandas.read_csv('50_states.csv')
num_of_states_guessed = 0
guessed_states = []

while(num_of_states_guessed < 50):

    answer_state = screen.textinput(title=f'{num_of_states_guessed}/50 states guessed', prompt="What's the state?").title()
    if answer_state == 'Exit':
        break

    row = states[states.state == answer_state]
    if not row.empty and answer_state not in guessed_states:
        x = row.x.item()
        y = row.y.item()

        writer.goto(x,y)
        writer.write(answer_state, font=("Arial", 12, "normal"))
        num_of_states_guessed += 1
        guessed_states.append(answer_state)

        print(f"Wrote {answer_state} at {x}, {y}")
        print(num_of_states_guessed)

all_states = states['state'].tolist()
missed_states = []
for state in all_states:
    if state not in guessed_states:
        missed_states.append(state)

df_to_save = pandas.DataFrame(missed_states)
df_to_save.to_csv('missed_states.csv', index=False, header=False)
