from turtle import Turtle, Screen
import pandas

screen=Screen()
screen.addshape("blank_states_img.gif")
timmy=Turtle("blank_states_img.gif")
pen=Turtle()
pen.penup()
pen.hideturtle()
correct_guesses=[]
score=0
states=pandas.read_csv("50_states.csv")
while len(correct_guesses)<50:
    guess=screen.textinput(title=f"{score} out of 50 states correct",prompt="What's another state's name:").title()
    if guess=="Exit":
        states_list=states.state.tolist()
        for guesses in correct_guesses:
            states_list.remove(guesses)
        pandas.DataFrame(states_list).to_csv("states_to_learn.csv")
        break
    if guess in states.state.tolist():
        pen.goto(states[states.state==guess].x.tolist()[0],states[states.state==guess].y.tolist()[0])
        pen.write(guess)
        correct_guesses.append(guess)
        score+=1

