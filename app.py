
import streamlit as st

from data import WORD_BANK, MAX_WRONG_GUESSES

from game_logic import (
    create_game,
    start_round,
    display_word,
    guess_letter,
    use_hint
)


# PAGE SETTINGS

st.set_page_config(
    page_title="Word Detective",
    page_icon="🔎",
    layout="centered"
)


# SESSION STATE

if "game" not in st.session_state:

    st.session_state.game = create_game()

game = st.session_state.game


# HEADER

st.title("🔎 WORD DETECTIVE")

st.subheader("Crack the Code. Find the Hidden Word!")

st.write(
    "Become a detective and solve the mystery "
    "word before your attempts run out."
)

st.divider()


# SIDEBAR

with st.sidebar:

    st.header("📋 How to Play")

    st.write("1. Enter your detective name.")

    st.write("2. Choose a category.")

    st.write("3. Guess one letter at a time.")

    st.write("4. You have six incorrect guesses.")

    st.write("5. Correct letters earn points.")

    st.write("6. A hint costs 10 points.")

    st.divider()

    st.metric("Total Score", game["total_score"])

    st.metric("Rounds Played", game["round_number"])


# PLAYER REGISTRATION

if not game["player_name"]:

    st.header("Detective Registration")

    name = st.text_input(
        "Enter your detective name",
        max_chars=25
    )

    if st.button("Start Detective Career", type="primary"):

        if name.strip():

            game["player_name"] = name.strip()

            st.rerun()

        else:

            st.warning("Please enter your name!")


# MAIN GAME

else:

    st.success(
        "Welcome Detective " + game["player_name"] + "!"
    )

    # CATEGORY SELECTION

    if not game["word"]:

        st.header("🗂️ Choose Your Case")

        categories = list(WORD_BANK.keys())

        category = st.selectbox(
            "Select word category",
            categories
        )

        if st.button("Open New Case", type="primary"):

            start_round(game, category)

            st.rerun()

    else:

        st.header("🧩 Case File")

        st.write("Category:", game["category"])

        st.write("Round:", game["round_number"])

        # SCORE DISPLAY

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Attempts Left",
            game["attempts_left"]
        )

        col2.metric(
            "Round Points",
            game["round_score"]
        )

        col3.metric(
            "Total Score",
            game["total_score"]
        )

        st.divider()

        # HIDDEN WORD

        st.subheader("Find the Hidden Word")

        st.markdown(
            "<h1 style='text-align:center;"
            "letter-spacing:8px;'>"
            + display_word(game)
            + "</h1>",
            unsafe_allow_html=True
        )

        st.caption(
            "Each underscore represents a hidden letter."
        )

        # GUESS LETTER

        if not game["game_over"]:

            with st.form(
                "letter_guess_form",
                clear_on_submit=True
            ):

                letter = st.text_input(
                    "Enter one letter",
                    max_chars=1
                )

                submitted = st.form_submit_button(
                    "Check Letter"
                )

            if submitted:

                result = guess_letter(game, letter)

                st.session_state.last_result = result

                st.rerun()

            # HINT BUTTON

            col1, col2 = st.columns(2)

            with col1:

                if st.button(
                    "💡 Reveal Hint",
                    disabled=game["hint_used"]
                ):

                    result = use_hint(game)

                    st.session_state.last_result = result

                    st.rerun()

            # WRONG LETTERS

            with col2:

                st.write("Wrong Letters:")

                if game["wrong_letters"]:

                    st.write(
                        ", ".join(
                            sorted(game["wrong_letters"])
                        )
                    )

                else:

                    st.write("None yet")

        # MESSAGE

        if st.session_state.get("last_result"):

            st.info(st.session_state.last_result)

        # GAME RESULT

        if game["game_over"]:

            if game["won"]:

                st.balloons()

                st.success(
                    "🏆 CASE SOLVED! You found the word!"
                )

            else:

                st.error(
                    "❌ CASE FAILED! Better luck next time!"
                )

            st.write(
                "**The hidden word was:**",
                game["word"]
            )

            st.write(
                "**Points earned:**",
                game["round_score"]
            )

            if st.button(
                "Play Another Round",
                type="primary"
            ):

                st.session_state.last_result = ""

                game["word"] = ""
                

                st.rerun()

    # RESTART GAME

    st.divider()

    if st.button("🔄 Restart Entire Game"):

        st.session_state.game = create_game()

        st.session_state.last_result = ""

        st.rerun()
