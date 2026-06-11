import random
import streamlit as st
import images
from round_check import round_check

t_left, title_center, t_right = st.columns([1, 13.45, 1])
with title_center:
    st.header("Rock - Paper - Scissors - Lizard - Spock")

st.divider()    

# Anzeige für Spiele, Siege, Unentschieden, Niederlagen
for key in ["games", "wins", "draws", "loses"]:
    if key not in st.session_state:
        st.session_state[key] = 0

display_columns = st.columns(6)

with display_columns[1]:
    st.write(f"Games: {st.session_state['games']}")
with display_columns[2]:
    st.write(f"Victories: {st.session_state['wins']}")
with display_columns[3]:
    st.write(f"Draws: {st.session_state['draws']}")
with display_columns[4]:
    st.write(f"Defeats: {st.session_state['loses']}")
# User Auswahl für die Runde
header_left, header_center, header_right = st.columns([1, 2, 1])

with header_center:
    st.subheader("Welche Option wählst du?")

left, center, right = st.columns([1, 8, 1])
with center:
    cols = st.columns(5)

    for index, (column, image) in enumerate(zip(cols, images.choices_user)):
        options = ["Rock", "Paper", "Scissors", "Lizard", "Spock",]
        with column:
            st.image(image, width = 80)

            if st.button(options[index], key = index, use_container_width = True):
                st.session_state["wahl"] = index
                st.session_state["computer_choice"] = random.randint(0, 4)
                st.session_state["games"] += 1
                st.session_state["clicked"] = 1
                st.rerun()

st.divider()

# Anzeige des Duells
if "wahl" in st.session_state and "computer_choice" in st.session_state:

    sh_left, subheader_center, sh_right = st.columns([1, 2.7, 1])
    with subheader_center:
        st.subheader("Die Duellanten haben gewählt!")

    duell_columns = st.columns([1.2, 1, 1, 1, 1.2])

    with duell_columns[1]:
        st.image(images.choices_user[st.session_state["wahl"]])
    with duell_columns[2]:
        st.image(images.versus)
    with duell_columns[3]:
        st.image(images.choices_computer[st.session_state["computer_choice"]])

    duell_header_columns = st.columns([1.5, 0.5, 1.6, 0.5, 1.7])

    with duell_header_columns[1]:
        st.write("You")
    with duell_header_columns[3]:
        st.write("CPU")

# Auflösung des Duells
    my_choice = st.session_state["wahl"]
    computer_choice = st.session_state["computer_choice"]

    solution, decision, result = round_check(my_choice, computer_choice)

    if "clicked" in st.session_state:
        if result == -1:
            st.session_state["loses"] += 1
        if result == 0:
            st.session_state["draws"] += 1
        if result == 1:
            st.session_state["wins"] += 1
        del st.session_state["clicked"]
        st.rerun()
    
    if solution != None:
        s_left, solution_center, s_right = st.columns([2, 6, 2])
        with solution_center:
            st.subheader(solution)

    d_left, decision_center, d_right = st.columns([3, 2, 3])
    with decision_center:
        st.subheader(decision)



