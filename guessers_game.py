import streamlit as st
import time

# --------------------------------------------------------------
# INITIALIZE SESSION
# --------------------------------------------------------------


def initialize_session():

    if "page" not in st.session_state:
        st.session_state.page = "player_setup"

    if "players" not in st.session_state:
        st.session_state.players = []

    if "chooser" not in st.session_state:
        st.session_state.chooser = None

    if "secret_number" not in st.session_state:
        st.session_state.secret_number = None

    if "round" not in st.session_state:
        st.session_state.round = 1

    if "max_rounds" not in st.session_state:
        st.session_state.max_rounds = 5

    if "winners" not in st.session_state:
        st.session_state.winners = []


# --------------------------------------------------------------
# TITLE
# --------------------------------------------------------------

def page_title():
    st.title("🎮 Guessers Game Web App")
    st.write("One Chooser, Multiple Guessers — Try to guess the secret number!")


# --------------------------------------------------------------
# PLAYER SETUP
# --------------------------------------------------------------

def player_setup():

    st.subheader("👥 Player Setup")

    num_players = st.number_input(
        "Enter number of players", min_value=2, max_value=10, step=1)

    names = []

    for i in range(int(num_players)):
        name = st.text_input(f"Player {i+1} Name", key=f"name_{i}")
        if name:
            names.append(name)

    if st.button("Confirm Players"):

        if len(names) == int(num_players):

            st.session_state.players = names
            st.session_state.page = "chooser"
            st.rerun()

        else:
            st.error("Enter all player names")


# --------------------------------------------------------------
# CHOOSER SCREEN
# --------------------------------------------------------------

def chooser_screen():

    st.subheader("🎯 Select Chooser")

    chooser = st.selectbox("Select chooser", st.session_state.players)

    secret = st.number_input("Enter secret number",
                             min_value=0, max_value=9999)

    if st.button("Start Game"):

        st.session_state.chooser = chooser
        st.session_state.secret_number = secret
        st.session_state.page = "game"
        st.rerun()


# --------------------------------------------------------------
# GAME SCREEN
# --------------------------------------------------------------

def game_screen():

    st.subheader(f"🎲 Round {st.session_state.round}")

    st.write(f"Chooser: **{st.session_state.chooser}**")

    guesses = {}

    for player in st.session_state.players:

        if player != st.session_state.chooser:

            guesses[player] = st.number_input(
                f"{player} guess",
                min_value=0,
                max_value=9999,
                key=f"guess_{player}_{st.session_state.round}"
            )

    if st.button("Submit Guess"):

        winners = []

        for player, guess in guesses.items():

            if guess == st.session_state.secret_number:
                winners.append(player)

        st.session_state.winners = winners

        if winners:

            st.session_state.page = "result"

        else:

            st.session_state.round += 1

            if st.session_state.round > st.session_state.max_rounds:
                st.session_state.page = "result"

        st.rerun()


# --------------------------------------------------------------
# RESULT SCREEN
# --------------------------------------------------------------

def result_screen():

    st.subheader("🏁 Game Result")

    if st.session_state.winners:

        st.success(f"Winner: {', '.join(st.session_state.winners)}")

    else:

        st.error(f"No winner. Chooser {st.session_state.chooser} wins")

    if st.button("Restart Game"):

        st.session_state.clear()
        st.rerun()


# --------------------------------------------------------------
# MAIN
# --------------------------------------------------------------

def main():

    initialize_session()

    page_title()

    if st.session_state.page == "player_setup":
        player_setup()

    elif st.session_state.page == "chooser":
        chooser_screen()

    elif st.session_state.page == "game":
        game_screen()

    elif st.session_state.page == "result":
        result_screen()


# --------------------------------------------------------------

if __name__ == "__main__":
    main()
