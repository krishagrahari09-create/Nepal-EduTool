import tkinter as tk
from tkinter import messagebox

# Questions ra Data
questions = [
    ("Highest peak in the world?", "mount everest"),
    ("Birthplace of Lord Buddha?", "nepal"),
    ("Capital city of Nepal?", "kathmandu")
]
current_q = 0
score = 0
time_left = 10  # 10 second ko timer

def update_timer():
    global time_left
    if time_left > 0:
        time_left -= 1
        timer_label.config(text=f"Time Left: {time_left}s")
        root.after(1000, update_timer)
    else:
        messagebox.showwarning("Time Up!", "Opps! Time is over for this question.")
        next_question()

def check_answer():
    global score
    user_ans = entry.get().strip().lower()
    if user_ans == questions[current_q][1]:
        score += 10
    next_question()

def next_question():
    global current_q, time_left
    current_q += 1
    if current_q < len(questions):
        time_left = 10 # Timer reset garne
        question_label.config(text=questions[current_q][0])
        entry.delete(0, tk.END)
        score_label.config(text=f"Score: {score}")
    else:
        messagebox.showinfo("Global Edu", f"Quiz Finished! Final Score: {score}")
        root.destroy()

# GUI Design
root = tk.Tk()
root.title("Global EduTool Pro")
root.geometry("500x450")
root.configure(bg="#2c3e50") # Dark Blue Professional Theme

# Timer Label
timer_label = tk.Label(root, text="Time Left: 10s", font=("Arial", 12), bg="#2c3e50", fg="#e74c3c")
timer_label.pack(pady=10)

# Question
question_label = tk.Label(root, text=questions[current_q][0], font=("Helvetica", 16, "bold"), 
                          bg="#2c3e50", fg="white", wraplength=400)
question_label.pack(pady=30)

# Input box with better design
entry = tk.Entry(root, font=("Arial", 14), justify='center')
entry.pack(pady=10)

# Button with color
btn = tk.Button(root, text="Submit & Next", command=check_answer, 
                bg="#27ae60", fg="black", font=("Arial", 12, "bold"), padx=20)
btn.pack(pady=20)

# Score
score_label = tk.Label(root, text=f"Score: {score}", font=("Arial", 12), bg="#2c3e50", fg="#ecf0f1")
score_label.pack(pady=10)

# Timer suru garne
update_timer()

# Button thapne code (edu_v2.py ko vitra)
def change_language():
    if btn_lang.config('text')[-1] == 'English':
        question_label.config(text="संसारको सबैभन्दा अग्लो हिमाल कुन हो?")
        btn_lang.config(text="Nepali")
    else:
        question_label.config(text="Highest peak in the world?")
        btn_lang.config(text="English")

btn_lang = tk.Button(root, text="English", command=change_language)
btn_lang.pack(side="top", anchor="ne") # Screen ko कुनामा बस्छ
root.mainloop()