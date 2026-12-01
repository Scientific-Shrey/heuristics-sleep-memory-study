import streamlit as st
import time
import csv
import os
import random
import datetime

# ------------------ STYLE ------------------ #
st.markdown("""
<style>
html, body, [class*="css"]  { font-size: 18px !important; }
h1 { font-size: 28px !important; }
h2 { font-size: 24px !important; }
.stButton>button { 
    width: 100%; 
    border-radius: 12px; 
    height: 3em;
    font-size: 18px !important; 
    font-weight: bold; 
    background-color: #4CAF50; 
    color: white; 
}
.big-text { font-size: 26px !important; font-weight: bold; text-align: center; }
</style>
""", unsafe_allow_html=True)

# ------------------ HELPERS ------------------ #

def next_step():
    st.session_state.step += 1
    st.session_state.q_start_time = time.time()
    st.rerun()

def record_math_answer(idx, user_ans, expected):
    elapsed = round(time.time() - st.session_state.q_start_time, 2)
    st.session_state.data[f"Math_{idx}_Time"] = elapsed
    st.session_state.data[f"Math_{idx}_Correct"] = (user_ans == expected)
    st.session_state.current_math_index += 1
    st.session_state.q_start_time = time.time()
    st.rerun()

def save_data():
    st.session_state.data["Completed_At"] = datetime.datetime.now().isoformat()

    for col in st.session_state.columns:
        if col not in st.session_state.data:
            st.session_state.data[col] = ""

    file_exists = os.path.isfile("responses_update.csv")

    with open("responses_update.csv", "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=st.session_state.columns)
        if not file_exists:
            writer.writeheader()
        writer.writerow(st.session_state.data)

    next_step()

# ------------------ INIT ------------------ #

if "step" not in st.session_state:
    st.session_state.step = 1
    st.session_state.data = {}
    st.session_state.current_math_index = 0
    st.session_state.q_start_time = time.time()

    st.session_state.data["Participant_ID"] = random.randint(100000, 999999)

    st.session_state.columns = [
        "Participant_ID","Completed_At","Name","Contact",
        "Mongolia_Anchor_Val","Mongolia_MoreLess","Mongolia_Estimate","Mongolia_Reflection",
        "Kanpur_Anchor_Val","Kanpur_MoreLess","Kanpur_Estimate","Kanpur_Reflection",
        "Avail_Choice","Avail_Conf","Avail_Ref",
        "Frame_Type","Frame_Rating","Frame_Ref",
        "Rep_Choice","Rep_Ref",
        "Sleep_General","Sleep_Yesterday","Sleep_Qual","Nap","Forget_Count",
        "Math_1_Time","Math_1_Correct","Math_2_Time","Math_2_Correct",
        "Math_3_Time","Math_3_Correct","Math_4_Time","Math_4_Correct",
        "Math_5_Time","Math_5_Correct",
        "Recall_Words","Recall_Time_Sec","Memory_Score",
        "Reflection_Intuition","Reflection_Sleep",
        "Reflection_Difficulty","Reflection_Anchors"
    ]

    st.session_state.math_qs = [
        ("17 × 3", 51),
        ("48 + 76", 124),
        ("100 − 37", 63),
        ("6 × 8", 48),
        ("84 ÷ 7", 12)
    ]

# ------------------ STEP 1: WELCOME ------------------ #

if st.session_state.step == 1:

    st.title("🧠 CGS402: Applied Cognitive Science – Interactive Study")

    st.markdown("""
Hello I’m **Shrey Solanki**, a Third Year Undergraduate from the **CSE Department**! 👋  
I'm trying to explore some of the phenomenon of your:

• Decision making  
• Cognitive biases  
• Sleep and memory  

Kindly Help Me work for a course assignment and also fulfill my curiosities :)
                
⏱ Estimated time: 5–7 minutes  
🔒 Personal details (if provided) remain confidential.  
Participation is voluntary.
""")

    st.markdown("""
### Important Instructions
• This is NOT a test.  
• No prize or grading.  
• Do NOT use Google or calculator.  
• Use only your brain.
""")

    name = st.text_input("Your Name (Optional, A Fancy Pseudonym Also Works)")
    contact = st.text_input("Contact Details (Optional, If you want to hear about the results of the study)")

    consent = st.radio("Do you agree to participate?", ["Yes, I agree", "No"])

    if st.button("Start Study"):
        if consent == "Yes, I agree":
            st.session_state.data["Name"] = name
            st.session_state.data["Contact"] = contact

            st.session_state.mongolia_anchor = random.choice([
                "3 crore (30 million)",
                "30 lakh (3 million)"
            ])
            st.session_state.kanpur_anchor = random.choice([
                "3 lakh (0.3 million)",
                "30 lakh (3 million)"
            ])
            st.session_state.frame_type = random.choice(["Gain","Loss"])

            next_step()
        else:
            st.session_state.step = 999
            st.rerun()

# ------------------ STEP 2: MONGOLIA ------------------ #

elif st.session_state.step == 2:

    anchor = st.session_state.mongolia_anchor
    st.header("Q1. Mongolia Estimation (1/2)")
    st.markdown(f"Is Mongolia's population more or less than **{anchor}**?")

    q1 = st.radio("Select:", ["More","Less"], key="mongolia_moreless")
    q2 = st.number_input(
        "Your estimate (Please Take care of the Zeros):",
        min_value=0,
        step=1,
        format="%d",
        key="mongolia_estimate"
    )

    ref = st.text_area(
        "(Optional) How did you make your estimate?",
        placeholder="Intuition, Guesstimate, News, Wiki, Map etc.",
        key="mongolia_reflection"
    )
    if st.button("Next"):
        st.session_state.data.update({
            "Mongolia_Anchor_Val":anchor,
            "Mongolia_MoreLess":q1,
            "Mongolia_Estimate":q2,
            "Mongolia_Reflection":ref
        })
        next_step()

# ------------------ STEP 3: KANPUR ------------------ #

elif st.session_state.step == 3:

    anchor = st.session_state.kanpur_anchor
    st.header("Q1. Kanpur Estimation (2/2)")
    st.markdown(f"Is Kanpur's population more or less than **{anchor}**?")

    q1 = st.radio("Select:", ["More","Less"], key="kanpur_moreless")
    q2 = st.number_input(
        "Your estimate: (Please Take care of the Zeros)",
        min_value=0,
        key="kanpur_estimate"
    )

    ref = st.text_area(
        "(Optional) How did you make your estimate?",
        placeholder="Intuition, Guesstimate, News, Wiki, Map etc.",
        key="kanpur_reflection"
    )
    if st.button("Next"):
        st.session_state.data.update({
            "Kanpur_Anchor_Val":anchor,
            "Kanpur_MoreLess":q1,
            "Kanpur_Estimate":q2,
            "Kanpur_Reflection":ref
        })
        next_step()

# ------------------ STEP 4: AVAILABILITY ------------------ #

elif st.session_state.step == 4:

    st.header("Q2. Rapid Choice")

    choice = st.radio("In India, which causes more deaths?", ["Floods","Lightning strikes"])

    conf = st.slider("Confidence (1=Low,4=Neutral,7=High)",1,7,4)

    if st.button("Next"):
        st.session_state.data.update({
            "Avail_Choice":choice,
            "Avail_Conf":conf
        })
        next_step()

# ------------------ STEP 5: FRAMING ------------------ #

elif st.session_state.step == 5:

    st.header("Q3. Medical Decision")

    if st.session_state.frame_type == "Gain":
        st.info("Treatment A: 200 out of 600 will be saved.")
    else:
        st.error("Treatment A: 400 out of 600 will die.")

    rating = st.slider("Recommend? (1=No,4=Neutral,7=Yes)",1,7,4)

    if st.button("Next"):
        st.session_state.data.update({
            "Frame_Type":st.session_state.frame_type,
            "Frame_Rating":rating
        })
        next_step()

# ------------------ STEP 6: REPRESENTATIVENESS ------------------ #

elif st.session_state.step == 6:

    st.header("Q4. Probability")

    st.markdown("""
            Rekha is 31, single, outspoken, studied philosophy,
            concerned with social justice.

            What do you think is more probable?
            """)

    choice = st.radio("Select:",
                      ["Rekha works at a bank",
                       "Rekha works at a bank and is active in the feminist movement"],None)

    if st.button("Next"):
        st.session_state.data["Rep_Choice"] = choice
        next_step()

# ------------------ STEP 7: SLEEP ------------------ #

elif st.session_state.step == 7:

    st.header("Sleep & State")

    general = st.number_input("How many hours do you generally sleep?",0.0,step=0.5)
    yesterday = st.number_input("How many hours did you sleep last night?",0.0,step=0.5)
    quality = st.slider("How was your sleep quality yesterday? (1=Poor,4=Neutral,7=Excellent)",1,7,4)

    st.markdown("""
        Now we have some quick mental tasks. (Sorry if they're too annoying 😅)
    """)
    if st.button("Start Mental Tasks"):
        st.session_state.data.update({
            "Sleep_General":general,
            "Sleep_Yesterday":yesterday,
            "Sleep_Qual":quality
        })
        next_step()

# ------------------ STEP 8: MATH ------------------ #

elif st.session_state.step == 8:

    idx = st.session_state.current_math_index

    if idx < len(st.session_state.math_qs):

        q_text, expected = st.session_state.math_qs[idx]
        st.markdown(f"<div class='big-text'>{q_text} = ?</div>", unsafe_allow_html=True)
        ans = st.number_input("Answer:", key=f"math{idx}",step=1, format="%d")

        if st.button("Submit"):
            record_math_answer(idx+1, ans, expected)

    else:
        if st.button("Go to Memory Task"):
            next_step()

# ------------------ STEP 9: MEMORY ------------------ #

elif st.session_state.step == 9:

    st.header("Memory Task")
    st.markdown(""" Try your best to remember these words.
""")
    words = ["apple","mirror","river","helmet",
             "candle","blanket","rabbit","clock"]

    st.session_state.memory_words = words

    st.markdown(f"<div class='big-text'>{', '.join(words)}</div>",
                unsafe_allow_html=True)

    placeholder = st.empty()

    for i in range(10,0,-1):
        placeholder.markdown(f"### ⏳ {i} seconds remaining")
        time.sleep(1)

    placeholder.empty()

    next_step()

# ------------------ STEP 10: RECALL ------------------ #

elif st.session_state.step == 10:

    recall = st.text_area("Type whatever you remember, separate them by a space or a comma")

    if st.button("Next"):
        elapsed = round(time.time()-st.session_state.q_start_time,2)

        correct = set(st.session_state.memory_words)
        user = set(recall.lower().replace(","," ").split())
        score = len(correct.intersection(user))

        st.session_state.data.update({
            "Recall_Words":recall,
            "Recall_Time_Sec":elapsed,
            "Memory_Score":score
        })
        next_step()

# ------------------ STEP 11: REFLECTION ------------------ #

elif st.session_state.step == 11:

    intuition = st.text_area("How did ou answer the initial questions? Did you rely on intuition or reasoning?")
    sleep_ref = st.text_area("Do you think yesterday's sleep affected your performance?")
    diff = st.text_area("Which was the most difficult task?")
    anchor = st.text_area("Did the initial guess of the city's population influence you?")

    if st.button("Submit Study"):
        st.session_state.data.update({
            "Reflection_Intuition":intuition,
            "Reflection_Sleep":sleep_ref,
            "Reflection_Difficulty":diff,
            "Reflection_Anchors":anchor
        })
        save_data()

# ------------------ STEP 12: DEBRIEF ------------------ #

elif st.session_state.step == 12:

    st.header("🔹 Final Debrief")

    st.markdown("""
Thank you for participating! 🙏

This study explores cognitive biases (anchoring, availability, framing, representativeness)
and how sleep relates to memory and decision-making.

If you have curiosities, concerns, feedback, or suggestions,
please feel free to reach out.


Responses are analyzed anonymously for CGS402.
""")

# ------------------ EXIT ------------------ #

elif st.session_state.step == 999:
    st.header("Study Ended")
