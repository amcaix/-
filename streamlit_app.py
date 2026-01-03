import streamlit as st
import random

def initialize_game():
    if 'game_started' not in st.session_state:
        st.session_state.game_started = True
        st.session_state.players = ['Red', 'Green', 'Yellow', 'Blue']
        st.session_state.current_player_index = 0
        st.session_state.dice_roll = None
        st.session_state.winner = None
        st.session_state.pieces_pos = {
            'Red': [0, 0, 0, 0],
            'Green': [0, 0, 0, 0],
            'Yellow': [0, 0, 0, 0],
            'Blue': [0, 0, 0, 0]
        }

st.title("AMC Ludo")

initialize_game()

# Display current player
current_player = st.session_state.players[st.session_state.current_player_index]
st.write(f"It's your turn, **{current_player}**!")

# Dice rolling
if st.button("Roll Dice"):
    st.session_state.dice_roll = random.randint(1, 6)

if st.session_state.dice_roll is not None:
    st.metric(label="Dice Roll", value=st.session_state.dice_roll)

# Game board placeholder
st.header("Game Board")
board_placeholder = st.empty()
board_placeholder.text("The game board will be displayed here.")
