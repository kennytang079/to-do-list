import streamlit as st
from utils import *


st.title("To-Do List")

st.header ("Create New task")
title_input = st.text_input("Task", placeholder="Type in a task!!!", autocomplete="off")
st.button("Add Task", on_click=add_task, args=(title_input,))

st.header("Tasks")
for i in range(len(tasks)):
    task = tasks[i]

    if task[1] == False:
        done = st.checkbox(task[0], key=i)
        if done: 
            task[1] = True
            st.rerun()

st.header("Completed Tasks")
for i in range(len(tasks)):
    task = tasks[i]

    if task[1] == True:
        done = st.checkbox(task[0], key=i, value=True)
        if not done: 
            task[1] = False
            st.rerun()

st.button("Delete All Tasks", on_click= delete_task, args=(title_input,))