import streamlit as st
import functions

st.title("My Todo App")
st.subheader("list of todo items")
st.write("Lets increase our productivity")

todos = functions.get_todos()

def add_todo():
    tod = st.session_state["new_todo"] + '\n'
    todos.append(tod)
    functions.write_todos(todos)

for index, todo in enumerate(todos):
    checkbox = st.checkbox(todo, key=todo)
    if checkbox:
        todos.pop(index)
        functions.write_todos(todos)
        del st.session_state[todo]
        st.rerun()

st.text_input(label="", placeholder="Add new todo here",
              on_change=add_todo, key="new_todo")

#st.session_state