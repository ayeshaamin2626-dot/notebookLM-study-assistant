                     "Use headings, explain important terms, and include source page citations.",
                    st.session_state.chunks,
                )
                st.markdown(answer)
            except Exception as exc:
                st.error(f"Summary generation failed: {exc}")

with questions_tab:
    st.subheader("Important questions and answers")
    question_count = st.slider("Number of questions", 5, 20, 10, key="question_count")
    question_level = st.selectbox(
        "Difficulty", ["Mixed", "Easy", "Medium", "Advanced"], key="question_level"
    )
    if st.button("Generate questions", type="primary", key="make_questions"):
        with st.spinner("Preparing questions and answers..."):
            try:
                answer = ask_gemini(
                    gemini_client,
                    model_name,
                    f"Create {question_count} important exam-preparation questions with "
                    f"clear answers. Difficulty: {question_level}. Mix conceptual and "
                    "fact-based questions. Cite the supporting PDF pages for each answer.",
                    st.session_state.chunks,
                )
                st.markdown(answer)
            except Exception as exc:
                st.error(f"Question generation failed: {exc}")

with guide_tab:
    st.subheader("Personalized study guide")
    guide_focus = st.text_input(
        "Optional topic to focus on", placeholder="e.g. Chapter 2: Data Structures"
    )
    if st.button("Build study guide", type="primary", key="make_guide"):
        with st.spinner("Organizing your study guide..."):
            try:
                focus_text = f" Focus especially on: {guide_focus}." if guide_focus.strip() else ""
                answer = ask_gemini(
                    gemini_client,
                    model_name,
                    "Create an organized study guide with: learning objectives, topic-by-topic "
                    "explanations, key definitions, important facts/formulas, common mistakes, "
                    "and a short revision checklist." + focus_text
                    + " Cite source pages throughout.",
                    st.session_state.chunks,
                )
                st.markdown(answer)
            except Exception as exc:
                st.error(f"Study guide generation failed: {exc}")

with notes_tab:
    st.subheader("Generate study notes")
    notes_style = st.radio(
        "Choose note length", ["Short notes", "Detailed notes"], horizontal=True
    )
    if st.button("Generate notes", type="primary", key="make_notes"):
        with st.spinner("Writing your notes..."):
            try:
                answer = ask_gemini(
                    gemini_client,
                    model_name,
                    f"Create {notes_style.lower()} from all uploaded PDFs. "
                    "Use clear headings, bullet points, definitions, and examples only "
                    "when supported by the documents. Add page citations.",
                    st.session_state.chunks,
                )
                st.markdown(answer)
            except Exception as exc:
                st.error(f"Notes generation failed: {exc}")

with quiz_tab:
    st.subheader("Test your knowledge")
    quiz_count = st.slider("Number of MCQs", 5, 20, 10, key="quiz_count")
    quiz_level = st.selectbox(
        "Quiz difficulty", ["Easy", "Medium", "Hard", "Mixed"], key="quiz_level"
    )
    if st.button("Generate MCQ quiz", type="primary", key="make_quiz"):
        with st.spinner("Generating your quiz..."):
            try:
                answer = ask_gemini(
                    gemini_client,
                    model_name,
                    f"Create {quiz_count} multiple-choice questions at {quiz_level.lower()} "
                    "difficulty. Each question must have exactly four options (A-D), one "
                    "correct answer, a brief explanation, and a source page citation. "
                    "Put a separate answer key at the end. Ensure questions are based only "
                    "on the supplied documents.",
                    st.session_state.chunks,
                )
                st.markdown(answer)
            except Exception as exc:
                st.error(f"Quiz generation failed: {exc}")

st.divider()
st.caption(
    "StudySpace uses keyword-based section retrieval, not a guaranteed full-text search. "
    "Always verify important answers against the cited PDF pages."
)
