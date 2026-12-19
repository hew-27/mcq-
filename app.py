import streamlit as st

st.set_page_config(page_title="HMIS & Emerging Technology Practice", page_icon="📝")

# ============================================================
# ADVANCED HMIS AND EMERGING TECHNOLOGY MCQ PRACTICE
# (topic, question, options, correct letter, explanation)
# ============================================================
questions = [
# AUGMENTED REALITY (1-15)
("Augmented Reality", "What distinguishes AR from Virtual Reality?",
 ["It completely replaces the physical environment",
  "It overlays digital information onto the real environment",
  "It operates only in simulated environments",
  "It eliminates physical objects"],
 "B", "AR combines digital information with the user's real-world environment. VR replaces the real environment with a simulated one."),

("Augmented Reality", "A virtual tumor appears displaced when a patient moves. What is the likely problem?",
 ["Data encryption failure",
  "Registration and tracking error",
  "Database normalization failure",
  "Network interoperability failure"],
 "B", "Registration aligns virtual information with physical anatomy, while tracking monitors movement. Errors can cause spatial misalignment."),

("Augmented Reality", "What is the purpose of registration in AR-assisted surgery?",
 ["Rendering",
  "Aligning virtual information with the physical patient",
  "Compression",
  "Encryption"],
 "B", "Registration establishes the spatial correspondence between virtual anatomical data and the patient's physical body."),

("Augmented Reality", "Which technologies are essential for accurate AR visualization?",
 ["GPS and email",
  "Computer vision, tracking and spatial mapping",
  "Blockchain and cryptocurrency",
  "Word processing"],
 "B", "Computer vision recognizes the environment, tracking follows movement, and spatial mapping establishes environmental geometry."),

("Augmented Reality", "An AR application fails in poor lighting. Which component is most likely affected?",
 ["Optical tracking and computer vision",
  "Database backup",
  "Blockchain consensus",
  "Data compression"],
 "A", "Poor lighting can reduce the ability of cameras and computer vision algorithms to recognize and track environmental features."),

("Augmented Reality", "What is a limitation of marker-based AR?",
 ["It cannot display digital information",
  "It requires predefined visual markers",
  "It cannot use cameras",
  "It cannot support interaction"],
 "B", "Marker-based AR depends on predefined visual patterns that the system detects to determine position and orientation."),

("Augmented Reality", "Which technology enables markerless AR to map an environment?",
 ["SLAM",
  "EDI",
  "RDBMS",
  "PKI"],
 "A", "Simultaneous Localization and Mapping allows a system to estimate its position while constructing a map of the surrounding environment."),

("Augmented Reality", "Delayed AR guidance during surgery can cause:",
 ["Improved resolution",
  "Increased accuracy",
  "Misalignment between virtual guidance and actual anatomy",
  "Improved interoperability"],
 "C", "Latency means displayed information may no longer correspond to the patient's current position."),

("Augmented Reality", "What best distinguishes AR from Mixed Reality?",
 ["AR overlays information, while MR can spatially anchor and interact with digital objects in the real environment",
  "They are identical",
  "MR always eliminates the real world",
  "AR requires VR headsets only"],
 "A", "MR generally provides more advanced spatial interaction between digital objects and the physical environment."),

("Augmented Reality", "An incorrect 3D anatomical model creates misleading AR visualization. What risk is involved?",
 ["Content accuracy risk",
  "Network availability only",
  "Physical security only",
  "Interoperability only"],
 "A", "Incorrect source models can produce misleading educational or clinical information even when the AR tracking works correctly."),

("Augmented Reality", "Remote AR surgical assistance requires:",
 ["High latency",
  "Real-time communication, tracking and secure transmission",
  "Offline-only access",
  "Elimination of patient information"],
 "B", "Remote assistance requires timely information, reliable positioning and protection of sensitive patient data."),

("Augmented Reality", "Which is an appropriate AR application in medical education?",
 ["Replacing all clinical practice",
  "Overlaying interactive anatomical information on physical models",
  "Eliminating instructors",
  "Diagnosing all diseases automatically"],
 "B", "AR enhances practical learning by combining physical anatomical models with digital visualizations."),

("Augmented Reality", "Collecting patient images and spatial information through AR devices creates which ethical concern?",
 ["Unauthorized collection of sensitive information",
  "Paper consumption",
  "Printer compatibility",
  "Hospital expenses"],
 "A", "Visual and spatial data can reveal sensitive information and therefore require privacy safeguards."),

("Augmented Reality", "Virtual anatomy appears in the wrong physical position. Which measure is compromised?",
 ["Spatial registration accuracy",
  "Storage capacity",
  "Transaction speed",
  "Authentication strength"],
 "A", "Registration accuracy measures how correctly virtual objects align with corresponding physical anatomy."),

("Augmented Reality", "What is the safest approach to introducing AR-assisted surgery?",
 ["Immediate implementation without testing",
  "Complete dependence on AR",
  "Validation, risk assessment, training and clinical verification",
  "Unrestricted access to patient information"],
 "C", "Clinical validation, professional training and independent verification reduce the risk of relying on inaccurate AR guidance."),

# OTHER EMERGING TECHNOLOGIES (16-30)
("Emerging Technologies", "An AI model performs poorly in another hospital. What is the likely explanation?",
 ["Data distribution differences",
  "Increased processing speed",
  "Improved encryption",
  "Reduced storage"],
 "A", "Differences in patient populations, clinical practices and data collection can cause dataset shift and reduce model performance."),

("Emerging Technologies", "Which blockchain characteristic supports tamper-evident healthcare access records?",
 ["Centralized control",
  "Distributed and tamper-evident records",
  "Automatic elimination of consent",
  "Unlimited medical image storage"],
 "B", "Blockchain uses distributed ledger mechanisms and cryptographic linking to make unauthorized alteration detectable."),

("Emerging Technologies", "What distinguishes cloud computing from edge computing?",
 ["Cloud operates locally while edge uses distant servers",
  "Cloud provides remote resources while edge processes data near its source",
  "Both require permanent disconnection",
  "Edge eliminates cloud"],
 "B", "Cloud computing uses remote infrastructure, whereas edge computing processes information closer to the device or data source."),

("Emerging Technologies", "What is a major IoMT implementation challenge?",
 ["Interoperability, cybersecurity and data management",
  "Elimination of documentation",
  "Complete prevention of errors",
  "Elimination of networks"],
 "A", "Connected medical devices create challenges involving secure communication, compatibility, device management and data quality."),

("Emerging Technologies", "Which data is useful for predicting missed appointments?",
 ["Historical attendance and appointment-related patterns",
  "Hospital architecture",
  "Electricity consumption only",
  "Random identifiers"],
 "A", "Historical attendance and relevant patient and appointment characteristics can help identify patterns associated with missed visits."),

("Emerging Technologies", "What is a major NLP challenge in clinical notes?",
 ["Understanding abbreviations, context and negation",
  "Increasing building size",
  "Preventing internet connections",
  "Replacing databases"],
 "A", "Clinical language contains ambiguous abbreviations, specialized terminology and negation that can change the meaning of a statement."),

("Emerging Technologies", "What distinguishes a digital twin from a static simulation?",
 ["It can be updated using data from its real-world counterpart",
  "It must be physical",
  "It cannot use real-time data",
  "It is only financial"],
 "A", "A digital twin is connected to a real-world entity or process and can reflect changing operational conditions."),

("Emerging Technologies", "What is a key advantage of 3D printing in surgery?",
 ["It eliminates complications",
  "It creates patient-specific anatomical models",
  "It replaces clinical decisions",
  "It eliminates imaging"],
 "B", "3D printing can convert patient-specific imaging data into physical models for planning and education."),

("Emerging Technologies", "Which quantum computing concepts support certain computational applications?",
 ["Traditional binary bits only",
  "Superposition and entanglement",
  "No physical hardware",
  "Guaranteed speed for every task"],
 "B", "Quantum computers use qubits and quantum phenomena such as superposition and entanglement. They are not faster for every problem."),

("Emerging Technologies", "Which task is appropriate for RPA?",
 ["Independent clinical diagnosis",
  "Repetitive rule-based data entry",
  "Unsupervised surgery",
  "Ethical decision-making"],
 "B", "Robotic process automation is particularly useful for repetitive, structured and rule-based administrative tasks."),

("Emerging Technologies", "What is the main advantage of federated learning?",
 ["No security is required",
  "Training across institutions while raw data remains locally stored",
  "Public patient records",
  "Complete elimination of bias"],
 "B", "Federated learning enables collaborative model training without centralizing raw training data, although privacy risks still require controls."),

("Emerging Technologies", "What is a limitation of wearable healthcare devices?",
 ["They generate continuous data",
  "Measurement errors and poor adherence",
  "They support monitoring",
  "They transmit information"],
 "B", "Inaccurate sensors, device non-adherence and connectivity issues can affect reliability."),

("Emerging Technologies", "Which concept addresses the lack of interpretability in AI predictions?",
 ["Explainable AI",
  "RPA",
  "Cloud storage",
  "Data duplication"],
 "A", "Explainable AI develops methods for understanding and interpreting model outputs and the factors influencing predictions."),

("Emerging Technologies", "What is an appropriate role of computer vision in radiology?",
 ["Supporting image interpretation",
  "Replacing radiologists without validation",
  "Obtaining consent automatically",
  "Eliminating imaging equipment"],
 "A", "Computer vision can detect patterns and support image interpretation, but clinical validation and professional oversight remain necessary."),

("Emerging Technologies", "What is essential for coordinating IoMT, AI, cloud and EHR systems?",
 ["Interoperability and standardized exchange",
  "Independent operation",
  "Different patient identifiers",
  "Manual entry only"],
 "A", "Interoperability enables systems to exchange and meaningfully use healthcare information."),

# HMIS (31-40)
("HMIS", "What is the relationship between EMR and HMIS?",
 ["EMR documents individual patient care; HMIS supports management and decision-making",
  "They are identical",
  "EMR is only financial",
  "HMIS stores only images"],
 "A", "EMRs primarily support patient-level clinical records, whereas HMIS supports health information management, monitoring and planning."),

("HMIS", "A malaria report suddenly increases. What should the HMIS officer do first?",
 ["Immediately declare an outbreak",
  "Verify completeness, consistency, accuracy and duplication",
  "Delete the previous report",
  "Change the figures"],
 "B", "Data should be verified before interpreting a change as a true epidemiological increase."),

("HMIS", "Different hospital systems use different patient IDs. What problem does this create?",
 ["Interoperability and patient identity management",
  "Image resolution",
  "Cloud storage",
  "Improved decision-making"],
 "A", "Different identifiers make record linkage difficult and can result in fragmented or duplicated patient records."),

("HMIS", "Which dimensions are used to assess HMIS data quality?",
 ["Accuracy, completeness, timeliness, consistency and validity",
  "Colour and font",
  "Computer brand and screen size",
  "Staff age and building size"],
 "A", "These dimensions assess whether health information is correct, complete, timely, coherent and conforms to required definitions."),

("HMIS", "Staff continue using paper records after electronic system implementation. What is a likely organizational issue?",
 ["Insufficient training and change management",
  "Excessive encryption",
  "Processing speed",
  "Database normalization"],
 "A", "User involvement, trust, training and change management are important for successful information system adoption."),

("HMIS", "Using HMIS reports to allocate maternal health resources demonstrates:",
 ["Evidence-based planning and resource allocation",
  "Replacement of consultations",
  "Elimination of policies",
  "Automated surgery"],
 "A", "HMIS information helps managers identify service needs and allocate limited resources appropriately."),

("HMIS", "What is the difference between interoperability and integration?",
 ["Interoperability enables meaningful exchange; integration connects systems into a coordinated environment",
  "Integration prevents communication",
  "Interoperability is hardware sharing only",
  "Both mean internet connectivity"],
 "A", "Integration connects components, while interoperability concerns the ability to exchange and use information meaningfully."),

("HMIS", "Why use ICD-11, LOINC and SNOMED CT together?",
 ["Semantic consistency and meaningful clinical information exchange",
  "Increasing duplicates",
  "Replacing EHR",
  "Preventing exchange"],
 "A", "The standards serve complementary purposes: disease classification, laboratory observation identification and detailed clinical terminology."),

("HMIS", "Forty percent of outpatient visits are missing from the monthly report. What is the problem?",
 ["Incomplete data reporting",
  "Encryption",
  "Network topology",
  "Image compression"],
 "A", "The report does not include all required outpatient records, compromising completeness."),

("HMIS", "What is the purpose of a dashboard displaying occupancy, waiting time and mortality?",
 ["Monitoring and managerial decision-making",
  "Replacing healthcare professionals",
  "Eliminating validation",
  "Storing narratives only"],
 "A", "Dashboards summarize key indicators to support monitoring and timely management decisions."),

# ETHICS (41-50)
("Ethics", "An AI system is less accurate for an underrepresented population. Which principle is compromised?",
 ["Justice and fairness",
  "Autonomy only",
  "Confidentiality only",
  "Beneficence only"],
 "A", "Unequal model performance can create discriminatory outcomes and violate fairness and justice."),

("Ethics", "A physician follows an AI treatment recommendation without reviewing the patient. What is the main concern?",
 ["Overreliance on AI and professional accountability",
  "Interoperability",
  "Data availability",
  "Administrative efficiency"],
 "A", "Clinicians remain responsible for appropriate clinical judgment and should not blindly follow automated recommendations."),

("Ethics", "Patient records are used for commercial AI development without informing patients. What is the concern?",
 ["Secondary data use without appropriate transparency and authorization",
  "Clinical documentation",
  "Database efficiency",
  "Network performance"],
 "A", "Secondary use requires appropriate governance, transparency and a valid legal or ethical basis."),

("Ethics", "Facial recognition has higher false rejection rates in certain groups. What should the hospital do?",
 ["Continue because technology is objective",
  "Evaluate bias and provide alternative verification",
  "Remove all identification",
  "Allow unrestricted algorithmic decisions"],
 "B", "The system must be evaluated across demographic groups, and safeguards should reduce discriminatory outcomes."),

("Ethics", "A patient refuses optional AI research use of their data, but the hospital includes it anyway. Which principle is violated?",
 ["Respect for autonomy",
  "Non-maleficence only",
  "Interoperability",
  "Efficiency"],
 "A", "Respect for autonomy requires honoring informed patient choices, subject to applicable law and research governance."),

("Ethics", "Unauthorized access to sensitive patient information compromises:",
 ["Confidentiality and privacy",
  "Beneficence and efficiency",
  "Availability only",
  "Portability"],
 "A", "Unauthorized disclosure violates confidentiality and may violate privacy protections."),

("Ethics", "A harmful AI recommendation creates disagreement between a hospital and its developer about responsibility. What issue is illustrated?",
 ["Accountability",
  "Data compression",
  "Interoperability",
  "Digital literacy only"],
 "A", "AI governance must establish clear responsibilities among developers, institutions and healthcare professionals."),

("Ethics", "An AI chatbot gives incorrect medical advice. What is the appropriate response?",
 ["Continue without changes",
  "Validate outputs, disclose limitations and establish clinical oversight",
  "Remove human involvement",
  "Hide the errors"],
 "B", "Safe deployment requires testing, transparency, oversight and referral to qualified professionals."),

("Ethics", "Patients feel uncomfortable with continuous wearable monitoring despite clinical benefits. What should be balanced?",
 ["Beneficence, privacy, autonomy and informed consent",
  "Storage capacity",
  "Printer performance",
  "Department numbers"],
 "A", "Healthcare benefits should be balanced with patients' rights, privacy expectations and informed choices."),

("Ethics", "What is the most responsible strategy for implementing clinical AI?",
 ["Ignore patient concerns",
  "Ensure transparency, fairness, privacy, accountability, validation and monitoring",
  "Give unrestricted access to data",
  "Eliminate human supervision"],
 "B", "Responsible AI requires governance, safety validation, fairness, privacy safeguards and ongoing human oversight."),
]

TOPICS = ["All Topics", "Augmented Reality", "Emerging Technologies", "HMIS", "Ethics"]
LETTERS = ["A", "B", "C", "D"]

# ---------------- STATE ----------------
S = st.session_state
S.setdefault("answers", {})      # question index -> submitted letter
S.setdefault("revealed", set())  # question indices revealed without answering
S.setdefault("pos", 0)           # position within the filtered list
S.setdefault("show_score", False)


def reset_position():
    S.pos = 0
    S.show_score = False


def go_next():
    S.pos += 1
    S.show_score = False


def go_prev():
    S.pos -= 1
    S.show_score = False


def restart():
    S.answers = {}
    S.revealed = set()
    S.pos = 0
    S.show_score = False


# ---------------- HEADER ----------------
st.title("Advanced HMIS & Emerging Technology Practice")
st.caption("50 questions | Choose an answer, submit it, and read the explanation")

st.selectbox("Topic", TOPICS, key="topic", on_change=reset_position)

selected = [i for i, q in enumerate(questions)
            if st.session_state.topic == "All Topics" or q[0] == st.session_state.topic]

S.pos = max(0, min(S.pos, len(selected) - 1))
qindex = selected[S.pos]
topic, text, options, correct, explanation = questions[qindex]

# ---------------- QUESTION ----------------
done = sum(i in S.answers for i in selected)
st.progress(done / len(selected), text=f"Answered {done} of {len(selected)} in this topic")

st.subheader(f"Question {qindex + 1} of {len(questions)}")
st.markdown(f"**Topic:** {topic}")
st.markdown(f"**{text}**")

previous = S.answers.get(qindex)
choice = st.radio(
    "Choose your answer",
    LETTERS,
    index=LETTERS.index(previous) if previous else None,
    format_func=lambda L: f"{L}. {options[LETTERS.index(L)]}",
    key=f"choice_{qindex}",
    label_visibility="collapsed",
)

c1, c2 = st.columns(2)
submit = c1.button("Submit Answer", type="primary", use_container_width=True)
reveal = c2.button("Reveal Answer", use_container_width=True)

if submit:
    if choice is None:
        st.warning("Please select an answer first.")
    else:
        S.answers[qindex] = choice
        S.revealed.discard(qindex)
if reveal:
    S.revealed.add(qindex)

# ---------------- FEEDBACK ----------------
if qindex in S.answers:
    if S.answers[qindex] == correct:
        st.success("Correct!")
    else:
        st.error(f"Incorrect. Correct answer: {correct}. {options[LETTERS.index(correct)]}")
    st.info(explanation)
elif qindex in S.revealed:
    st.warning(f"Correct answer: {correct}. {options[LETTERS.index(correct)]}")
    st.info(explanation)
    st.markdown("**Review all four alternatives and explain why the other three "
                "are incorrect before moving on.**")

# ---------------- NAVIGATION ----------------
n1, n2 = st.columns(2)
n1.button("Previous Question", on_click=go_prev,
          disabled=S.pos == 0, use_container_width=True)
n2.button("Next Question", on_click=go_next,
          disabled=S.pos >= len(selected) - 1, use_container_width=True)

st.divider()

# ---------------- SCORE ----------------
s1, s2 = st.columns(2)
if s1.button("View My Score", use_container_width=True):
    S.show_score = True
s2.button("Restart Practice", on_click=restart, use_container_width=True)

if S.show_score:
    correct_count = sum(S.answers.get(i) == questions[i][3] for i in selected)
    st.markdown(f"**Attempted:** {done}/{len(selected)}")
    st.markdown(f"**Correct:** {correct_count}")
    st.markdown(f"**Score:** {correct_count / len(selected) * 100:.1f}%")
    st.markdown("**By topic**")
    for t in TOPICS[1:]:
        ids = [i for i, q in enumerate(questions) if q[0] == t]
        score = sum(S.answers.get(i) == questions[i][3] for i in ids)
        st.write(f"{t}: {score}/{len(ids)}")
