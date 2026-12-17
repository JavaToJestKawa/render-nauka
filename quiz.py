import streamlit as st


QUESTIONS = {
    "Które zwierzę nie jest gadem?": (
        ["Padalec", "Żmija", "Ropucha", "Jaszczurka"],
        "Ropucha"
    ),

    "Które z poniższych zwierząt składa jaja w wodzie?": (
        ["Żółw", "Salamandra", "Jaszczurka", "Padalec"],
        "Salamandra"
    ),

    "Które z tych zwierząt jest płazem?": (
        ["Kameleon", "Salamandra", "Padalec", "Żółw"],
        "Salamandra"
    ),

    "Dlaczego ludzie nie hodują świń w celu pozyskiwania mleka?": (
        [
            "Świnie produkują bardzo mało mleka, a ich dojenie jest trudne",
            "Świńskie mleko nie zawiera wapnia",
            "Świnie produkują mleko tylko przez kilka dni po porodzie",
            "Świńskie mleko jest szkodliwe dla zdrowia człowieka"
        ],
        "Świnie produkują bardzo mało mleka, a ich dojenie jest trudne"
    )
}


st.title("Quiz - zwierzęta")
st.write("Odpowiedz na wszystkie pytania, a następnie sprawdź swój wynik.")

with st.form("quiz_form"):
    answers = {}

    for question, (options, correct_answer) in QUESTIONS.items():
        answers[question] = st.radio(
            question,
            options,
            key=f"answer_{question}"
        )

    submitted = st.form_submit_button("Sprawdź wynik")


if submitted:
    score = 0

    for question, (options, correct_answer) in QUESTIONS.items():
        if answers[question] == correct_answer:
            score += 1

    st.subheader("Wynik")
    st.write(f"Zdobyte punkty: **{score}/{len(QUESTIONS)}**")

    if score == len(QUESTIONS):
        st.success("Gratulacje! Wszystkie odpowiedzi są poprawne.")
    elif score >= len(QUESTIONS) / 2:
        st.info("Całkiem dobrze! Spróbuj jeszcze raz poprawić wynik.")
    else:
        st.warning("Warto powtórzyć materiał i spróbować ponownie.")

    st.subheader("Sprawdzenie odpowiedzi")

    for question, (options, correct_answer) in QUESTIONS.items():
        if answers[question] == correct_answer:
            st.success(f"{question} - poprawnie")
        else:
            st.error(
                f"{question} - niepoprawnie. "
                f"Poprawna odpowiedź: {correct_answer}"
            )
