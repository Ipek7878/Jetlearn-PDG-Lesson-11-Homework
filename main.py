import pgzrun

WIDTH=870
HEIGHT=650

marquee_box= Rect(0,0,870,80)
question_box= Rect(0,0,650,150)
skip_box= Rect(0,0,150,330)
timer_box= Rect(0,0,150,150)
answer_box1= Rect(0,0,300,200)
answer_box2= Rect(0,0,300,200)

marquee_box.move_ip(0,0)
question_box.move_ip(20,100)
skip_box.move_ip(700,270)
timer_box.move_ip(700,100)
answer_box1.move_ip(20,300)
answer_box2.move_ip(370,300)

score=0
time_left=7
is_game_Over=False

question_file_name='C:/Users/Özgül/Desktop/Python Game Development/Lesson 12/questions.txt'
marquee_message=''
answer_boxes=[answer_box1,answer_box2]
questions=[]
question_count=0
question_index=0

def draw():
    global marquee_message
    screen.clear()
    screen.fill(color="pink")
    screen.draw.filled_rect(marquee_box,"light green")
    screen.draw.filled_rect(question_box,"light blue")
    screen.draw.filled_rect(skip_box,"purple")
    screen.draw.filled_rect(timer_box,"light yellow")

    for answer_box in answer_boxes:
        screen.draw.filled_rect(answer_box,"orange")


    marquee_message="Welcome to General Science Quiz..."+f"Q:{question_index} of {question_count}"
    screen.draw.textbox(marquee_message,marquee_box,color="black")

    screen.draw.textbox("Skip",skip_box,color="black")
    screen.draw.textbox(str(time_left),timer_box,color="black")
    screen.draw.textbox(question[0].strip(),question_box,color="black")
    index=1

    for answer_box in answer_boxes:
        screen.draw.textbox(question[index].strip(),answer_box,color="black")
        index=index+1

def move_marquee():
    marquee_box.x = marquee_box.x-2
    if marquee_box.right<0:
        marquee_box.left = WIDTH

def update():
    move_marquee()

def read_question_file():
    global question_count,questions
    q_file=open(question_file_name,"r")
    for question in q_file:
        questions.append(question)
        question_count=question_count+1
    q_file.close()

def read_next_question():
    global question_index
    question_index=question_index+1
    return questions.pop(0).split("|")
#pop() is a list method that removes and returns an element of a list

read_question_file()
question=read_next_question()

def on_mouse_down(pos):
    index=1
    for box in answer_boxes:
        if box.collidepoint(pos):
            if index is int(question[3]):
                correct_answer()
            else:
                game_over()
        index=index+1
    if skip_box.collidepoint(pos):
        skip_question()

def correct_answer():
    global question,questions,time_left,score
    score=score+1
    if questions:
        question=read_next_question()
        time_left=7
    else:
        game_over()

def game_over():
    global score,time_left,question,is_game_Over
    is_game_Over=True
    time_left=0
    message=f"Game over! \n You got {score} out of 10 questions correct! "
    question=[message,"-","-",3]


def skip_question():
    global question,time_left
    if questions and not is_game_Over:
        question=read_next_question()
        time_left=7 
    else:
        game_over()

def update_time():
    global time_left
    if time_left:
        time_left=time_left-1
    else:
        game_over()
clock.schedule_interval(update_time, 1)
pgzrun.go()


  

