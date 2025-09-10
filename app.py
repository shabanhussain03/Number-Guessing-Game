import streamlit as st
import random

st.title("🎲 Number Guessing Game")

# Difficulty levels
difficulty = st.selectbox("Choose the difficulty level:", ["Easy", "Medium", "Hard"])

if difficulty == "Easy":
    max_num = 50
    max_attempts = 12
elif difficulty == "Medium":
    max_num = 100
    max_attempts = 10
else:
    max_num = 200
    max_attempts = 8

st.write(f"You have **{max_attempts} attempts** to guess the number between 1 and {max_num}.")

# Initialize session state
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, max_num)
    st.session_state.attempts = 0
    st.session_state.game_over = False

# Guess input
if not st.session_state.game_over:
    guess = st.number_input(f"Enter your guess (1-{max_num}):", min_value=1, max_value=max_num, step=1)
    if st.button("Submit Guess"):
        st.session_state.attempts += 1
        if guess > st.session_state.number:
            st.warning("Your guess is **High!**")
        elif guess < st.session_state.number:
            st.info("Your guess is **Low!**")
        else:
            st.success(f"🎉 Congratulations! You guessed it in {st.session_state.attempts} attempts!")
            st.session_state.game_over = True
            
        if st.session_state.attempts >= max_attempts and guess != st.session_state.number:
            st.error(f"Game Over! The correct number was {st.session_state.number}.")
            st.session_state.game_over = True

# Restart game
if st.session_state.game_over:
    if st.button("Play Again"):
        st.session_state.clear()
