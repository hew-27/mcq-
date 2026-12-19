import streamlit as st

st.set_page_config(page_title="HMIS & Emerging Technology Practice", page_icon="📝")

# ============================================================
# ADVANCED HMIS AND EMERGING TECHNOLOGY MCQ PRACTICE
# (topic, question, options, correct letter, explanation)
# ============================================================
AR = "Augmented Reality"
ET = "Emerging Technologies"
HM = "HMIS"
EH = "Ethics"

questions = [
# ---------------- SECTION I: AUGMENTED REALITY (1-15) ----------------
(AR, "A medical student uses an AR application to visualize the internal structure of a human heart while looking at a physical anatomical model. Which feature makes this application an example of Augmented Reality rather than Virtual Reality?",
 ["It completely replaces the physical environment with a simulated environment.",
  "It overlays computer-generated information onto the user's real-world environment.",
  "It allows the user to interact only with a computer-generated environment.",
  "It eliminates the need for physical objects during learning."],
 "B", "AR combines digital information with the user's real-world environment. VR replaces the real environment with a simulated one."),

(AR, "An AR-based surgical navigation system displays a virtual tumor location over a patient's body. However, the virtual tumor appears slightly displaced when the patient moves. Which technical problem is most likely responsible?",
 ["Data encryption failure.",
  "Registration and tracking error.",
  "Database normalization failure.",
  "Network interoperability failure."],
 "B", "Registration aligns virtual information with physical anatomy, while tracking monitors movement. Errors can cause spatial misalignment."),

(AR, "In an AR-assisted surgical procedure, the system uses anatomical landmarks to align virtual images with the patient's physical body. What is the primary purpose of this process?",
 ["Rendering.",
  "Registration.",
  "Compression.",
  "Encryption."],
 "B", "Registration establishes the spatial correspondence between virtual anatomical data and the patient's physical body."),

(AR, "A hospital introduces an AR application that allows surgeons to visualize blood vessels beneath the skin. Which combination of technologies is most essential for accurate visualization?",
 ["GPS, email, and cloud storage.",
  "Computer vision, tracking, and spatial mapping.",
  "Blockchain, cryptocurrency, and digital signatures.",
  "Word processing, spreadsheets, and databases."],
 "B", "Computer vision recognizes the environment, tracking follows movement, and spatial mapping establishes environmental geometry."),

(AR, "An AR application works accurately in a well-lit operating room but fails when the lighting becomes poor. Which component is most likely affected?",
 ["Optical tracking and computer vision.",
  "Database backup.",
  "Blockchain consensus.",
  "Data compression."],
 "A", "Poor lighting can reduce the ability of cameras and computer vision algorithms to recognize and track environmental features."),

(AR, "A hospital uses marker-based AR to display patient information when a camera detects a specific printed marker. What is the major limitation of this approach?",
 ["It cannot display digital information.",
  "It requires predefined visual markers for recognition and positioning.",
  "It cannot operate using a camera.",
  "It does not support real-world interaction."],
 "B", "Marker-based AR depends on predefined visual patterns that the system detects to determine position and orientation."),

(AR, "A medical student uses markerless AR to visualize the human skeletal system without placing printed markers in the environment. Which technology primarily enables this functionality?",
 ["Simultaneous Localization and Mapping (SLAM).",
  "Electronic Data Interchange (EDI).",
  "Relational Database Management System (RDBMS).",
  "Public Key Infrastructure (PKI)."],
 "A", "Simultaneous Localization and Mapping allows a system to estimate its position while constructing a map of the surrounding environment."),

(AR, "A surgeon relies on AR glasses during an operation. The displayed anatomical information is delayed by 300 milliseconds. What is the most significant potential consequence?",
 ["Improved image resolution.",
  "Increased surgical accuracy.",
  "Misalignment between virtual guidance and actual anatomy.",
  "Improved data interoperability."],
 "C", "Latency means displayed information may no longer correspond to the patient's current position."),

(AR, "Which situation best illustrates the difference between AR and Mixed Reality (MR)?",
 ["AR overlays digital information on the real environment, while MR can enable digital objects to interact spatially with the real environment.",
  "AR and MR are completely identical technologies.",
  "MR completely replaces the real world, while AR does not.",
  "AR requires virtual reality headsets, while MR requires smartphones only."],
 "A", "MR generally provides more advanced spatial interaction between digital objects and the physical environment."),

(AR, "An AR application used in medical education displays an incorrect anatomical structure because the underlying 3D model contains an error. Which risk does this primarily represent?",
 ["Algorithmic and content accuracy risk.",
  "Network availability risk only.",
  "Physical security risk only.",
  "Interoperability risk only."],
 "A", "Incorrect source models can produce misleading educational or clinical information even when the AR tracking works correctly."),

(AR, "A hospital wants to implement AR for remote surgical assistance. A specialist at another hospital should see the surgeon's real-world view and provide visual guidance. Which requirement is MOST important?",
 ["High-latency communication.",
  "Real-time communication, reliable tracking, and secure data transmission.",
  "Offline-only database access.",
  "Elimination of all patient information."],
 "B", "Remote assistance requires timely information, reliable positioning and protection of sensitive patient data."),

(AR, "Which of the following is the most appropriate application of AR in Health Professions Education?",
 ["Replacing all clinical practice with virtual examinations.",
  "Overlaying interactive anatomical information on physical models to support practical learning.",
  "Eliminating the need for instructors.",
  "Automatically diagnosing every disease without clinical evaluation."],
 "B", "AR enhances practical learning by combining physical anatomical models with digital visualizations."),

(AR, "A healthcare institution collects images and spatial information from patients using AR devices. Which ethical concern is particularly relevant?",
 ["Unauthorized collection of sensitive visual and spatial information.",
  "Excessive paper consumption.",
  "Lack of printer compatibility.",
  "Inability to calculate hospital expenses."],
 "A", "Visual and spatial data can reveal sensitive information and therefore require privacy safeguards."),

(AR, "An AR system correctly identifies a patient's anatomy but displays the virtual structure in the wrong physical position. Which performance measure is most directly compromised?",
 ["Spatial registration accuracy.",
  "Data storage capacity.",
  "Database transaction speed.",
  "User authentication strength."],
 "A", "Registration accuracy measures how correctly virtual objects align with corresponding physical anatomy."),

(AR, "A hospital plans to introduce AR-assisted surgery. Which approach provides the strongest basis for safe implementation?",
 ["Implement the technology immediately without testing.",
  "Depend entirely on the AR system instead of the surgeon.",
  "Validate accuracy, assess clinical risks, train users, and maintain conventional clinical verification.",
  "Allow all users to access patient information without restrictions."],
 "C", "Clinical validation, professional training and independent verification reduce the risk of relying on inaccurate AR guidance."),

# ---------------- SECTION II: OTHER EMERGING TECHNOLOGIES (16-30) ----------------
(ET, "A hospital uses Artificial Intelligence to predict patients at risk of developing sepsis. The model performs well during development but poorly when implemented in another hospital. What is the most likely explanation?",
 ["Data distribution differences between the development and implementation environments.",
  "Increased computer processing speed.",
  "Improved data encryption.",
  "Reduced database storage capacity."],
 "A", "Differences in patient populations, clinical practices and data collection can cause dataset shift and reduce model performance."),

(ET, "A healthcare institution uses blockchain to maintain a tamper-evident record of access to electronic medical records. What is the most important characteristic supporting this application?",
 ["Centralized control of all records by one user.",
  "Distributed and tamper-evident transaction records.",
  "Automatic elimination of patient consent.",
  "Unlimited storage of medical images directly on the blockchain."],
 "B", "Blockchain uses distributed ledger mechanisms and cryptographic linking to make unauthorized alteration detectable."),

(ET, "Which statement best describes the relationship between cloud computing and edge computing in healthcare?",
 ["Cloud computing processes everything locally, while edge computing requires distant servers.",
  "Cloud computing provides centralized remote resources, while edge computing processes data closer to where it is generated.",
  "Both technologies require permanent internet disconnection.",
  "Edge computing completely eliminates cloud computing."],
 "B", "Cloud computing uses remote infrastructure, whereas edge computing processes information closer to the device or data source."),

(ET, "A hospital deploys Internet of Medical Things (IoMT) devices to continuously monitor patients' vital signs. Which challenge is most directly associated with this implementation?",
 ["Device interoperability, cybersecurity, and continuous data management.",
  "Elimination of all clinical documentation.",
  "Complete prevention of medical errors.",
  "Removal of the need for network infrastructure."],
 "A", "Connected medical devices create challenges involving secure communication, compatibility, device management and data quality."),

(ET, "A healthcare organization wants to use predictive analytics to identify patients likely to miss their appointments. Which data would be most useful?",
 ["Historical appointment attendance, demographic information, and appointment-related patterns.",
  "Only the hospital's architectural design.",
  "Only the hospital's electricity consumption.",
  "Randomly generated patient identification numbers."],
 "A", "Historical attendance and relevant patient and appointment characteristics can help identify patterns associated with missed visits."),

(ET, "A hospital uses Natural Language Processing (NLP) to extract disease information from unstructured clinical notes. Which challenge is particularly important?",
 ["Understanding medical abbreviations, context, negation, and clinical terminology.",
  "Increasing the physical size of hospital buildings.",
  "Preventing all internet connections.",
  "Replacing every database with spreadsheets."],
 "A", "Clinical language contains ambiguous abbreviations, specialized terminology and negation that can change the meaning of a statement."),

(ET, "A healthcare institution uses a digital twin of an intensive care unit to simulate patient flow and resource allocation. What makes a digital twin different from a simple static simulation?",
 ["It can be continuously updated using data from its corresponding real-world system.",
  "It is always a physical replica of the hospital.",
  "It cannot use real-time data.",
  "It is exclusively used for financial transactions."],
 "A", "A digital twin is connected to a real-world entity or process and can reflect changing operational conditions."),

(ET, "A hospital introduces 3D printing to produce patient-specific anatomical models before complex surgery. What is the greatest advantage of this technology?",
 ["It guarantees that all surgical complications will be eliminated.",
  "It enables customized physical models based on patient-specific anatomical data.",
  "It automatically replaces surgical decision-making.",
  "It eliminates the need for medical imaging."],
 "B", "3D printing can convert patient-specific imaging data into physical models for planning and education."),

(ET, "A healthcare organization uses quantum computing to investigate complex molecular interactions. Which characteristic makes quantum computing potentially useful for certain computational problems?",
 ["It uses only traditional binary bits.",
  "It uses quantum phenomena such as superposition and entanglement.",
  "It does not require physical hardware.",
  "It guarantees faster execution for every computational task."],
 "B", "Quantum computers use qubits and quantum phenomena such as superposition and entanglement. They are not faster for every problem."),

(ET, "A hospital implements robotic process automation (RPA) to transfer patient registration data between two systems. Which task is most appropriate for RPA?",
 ["Making complex clinical diagnoses independently.",
  "Repetitive, rule-based data-entry and transfer tasks.",
  "Performing surgery without human supervision.",
  "Determining the ethical acceptability of medical treatment."],
 "B", "Robotic process automation is particularly useful for repetitive, structured and rule-based administrative tasks."),

(ET, "A healthcare institution uses federated learning to develop an AI model across multiple hospitals without transferring their raw patient records to a central location. What is the main advantage?",
 ["Hospitals no longer need data security.",
  "Model training can occur across institutions while raw data remains locally stored.",
  "All hospitals must publish their patient records.",
  "It completely eliminates algorithmic bias."],
 "B", "Federated learning enables collaborative model training without centralizing raw training data, although privacy risks still require controls."),

(ET, "A hospital wants to use wearable devices to monitor patients with chronic diseases. Which situation represents a major limitation?",
 ["Wearable devices can generate continuous health information.",
  "Inaccurate measurements and poor patient adherence may affect data reliability.",
  "Wearable devices can support remote monitoring.",
  "Wearable devices can transmit information to healthcare systems."],
 "B", "Inaccurate sensors, device non-adherence and connectivity issues can affect reliability."),

(ET, "A medical AI model produces highly accurate predictions but cannot explain why it classified a patient as high risk. Which emerging technology-related concept addresses this problem?",
 ["Explainable Artificial Intelligence (XAI).",
  "Robotic Process Automation.",
  "Cloud storage.",
  "Data duplication."],
 "A", "Explainable AI develops methods for understanding and interpreting model outputs and the factors influencing predictions."),

(ET, "A hospital uses computer vision to identify abnormalities in radiological images. What is the most appropriate role of the technology?",
 ["Supporting image interpretation and identifying patterns for clinical review.",
  "Replacing all radiologists without validation.",
  "Automatically obtaining informed consent.",
  "Eliminating the need for medical imaging equipment."],
 "A", "Computer vision can detect patterns and support image interpretation, but clinical validation and professional oversight remain necessary."),

(ET, "A hospital integrates IoMT devices, cloud computing, AI, and electronic health records. Which factor is most essential to ensure these technologies function as a coordinated healthcare ecosystem?",
 ["Interoperability and standardized data exchange.",
  "Independent operation without communication.",
  "Different patient identifiers in every system.",
  "Restricting all systems to manual data entry."],
 "A", "Interoperability enables systems to exchange and meaningfully use healthcare information."),

# ---------------- SECTION III: HMIS (31-40) ----------------
(HM, "A hospital collects patient information through an electronic medical record system and uses aggregated information to monitor disease trends and hospital performance. Which statement best explains the relationship between EMR and HMIS?",
 ["EMR supports individual patient-level clinical documentation, while HMIS uses health information for management, monitoring, and decision-making.",
  "HMIS and EMR are exactly the same systems.",
  "EMR is exclusively used for financial reporting.",
  "HMIS is used only for storing radiological images."],
 "A", "EMRs primarily support patient-level clinical records, whereas HMIS supports health information management, monitoring and planning."),

(HM, "A health facility reports 250 malaria cases in one month. However, the number of cases is much higher than the previous month's report. Before concluding that malaria transmission has increased, what should the HMIS officer do first?",
 ["Immediately publish the report as evidence of an outbreak.",
  "Verify the completeness, consistency, accuracy, and possible duplication of the reported data.",
  "Delete the previous month's report.",
  "Change the current month's data to match the previous month."],
 "B", "Data should be verified before interpreting a change as a true epidemiological increase."),

(HM, "A hospital has separate laboratory, pharmacy, and patient registration systems. Each system uses a different patient identification number, making it difficult to combine patient records. Which HMIS challenge does this illustrate?",
 ["Data interoperability and patient identity management.",
  "Increased image resolution.",
  "Excessive cloud storage.",
  "Improved clinical decision-making."],
 "A", "Different identifiers make record linkage difficult and can result in fragmented or duplicated patient records."),

(HM, "A healthcare institution wants to evaluate the quality of its HMIS data. Which set of dimensions provides the most comprehensive assessment?",
 ["Accuracy, completeness, timeliness, consistency, and validity.",
  "Colour, font size, page orientation, and printing quality.",
  "Computer brand, monitor size, and keyboard type.",
  "Staff age, building size, and office location."],
 "A", "These dimensions assess whether health information is correct, complete, timely, coherent and conforms to required definitions."),

(HM, "A hospital has implemented an electronic health information system, but healthcare workers continue maintaining separate paper registers because they do not trust the electronic system. What is the most likely organizational problem?",
 ["Insufficient user engagement, training, and change management.",
  "Excessive data encryption.",
  "Increased computer processing speed.",
  "Improved database normalization."],
 "A", "User involvement, trust, training and change management are important for successful information system adoption."),

(HM, "A district health office uses HMIS reports to allocate additional healthcare resources to facilities experiencing increased maternal health service utilization. Which function of HMIS is being demonstrated?",
 ["Supporting evidence-based planning and resource allocation.",
  "Replacing all clinical consultations.",
  "Eliminating the need for health policies.",
  "Automatically performing surgical procedures."],
 "A", "HMIS information helps managers identify service needs and allocate limited resources appropriately."),

(HM, "Which statement correctly distinguishes interoperability from integration in health information systems?",
 ["Interoperability is the ability of systems to exchange and meaningfully use information, while integration connects systems or components into a coordinated environment.",
  "Integration means that systems cannot exchange information.",
  "Interoperability refers only to sharing computer hardware.",
  "Both terms exclusively refer to internet connectivity."],
 "A", "Integration connects components, while interoperability concerns the ability to exchange and use information meaningfully."),

(HM, "A hospital uses ICD-11 to classify diseases, LOINC to identify laboratory observations, and SNOMED CT to represent detailed clinical concepts. What is the primary purpose of using these standards together?",
 ["To improve semantic consistency and meaningful exchange of clinical information.",
  "To increase the number of duplicate patient records.",
  "To replace all electronic health records.",
  "To prevent clinical information exchange."],
 "A", "The standards serve complementary purposes: disease classification, laboratory observation identification and detailed clinical terminology."),

(HM, "A hospital administrator observes that 40% of patients who attended the outpatient department were not included in the monthly HMIS report. What is the most direct problem?",
 ["Incomplete data reporting.",
  "Excessive data encryption.",
  "Incorrect network topology.",
  "Inappropriate image compression."],
 "A", "The report does not include all required outpatient records, compromising completeness."),

(HM, "A healthcare institution introduces a dashboard displaying bed occupancy, patient waiting time, mortality, and service utilization. What is the principal purpose of this dashboard?",
 ["To support timely monitoring and managerial decision-making.",
  "To replace all healthcare professionals.",
  "To eliminate the need for data validation.",
  "To store only unstructured patient narratives."],
 "A", "Dashboards summarize key indicators to support monitoring and timely management decisions."),

# ---------------- SECTION IV: ETHICS (41-50) ----------------
(EH, "An AI-based diagnostic system consistently produces less accurate results for patients from a particular population group because its training dataset underrepresents that group. Which ethical principle is most directly violated?",
 ["Justice and fairness.",
  "Autonomy only.",
  "Confidentiality only.",
  "Beneficence only."],
 "A", "Unequal model performance can create discriminatory outcomes and violate fairness and justice."),

(EH, "A hospital introduces an AI system that recommends treatment options. A physician follows the recommendation without reviewing the patient's clinical condition. The patient experiences harm. Which ethical issue is most significant?",
 ["Overreliance on AI and failure of professional accountability.",
  "Improved interoperability.",
  "Increased data availability.",
  "Reduced administrative workload."],
 "A", "Clinicians remain responsible for appropriate clinical judgment and should not blindly follow automated recommendations."),

(EH, "A healthcare institution uses patient records collected for clinical treatment to develop a commercial AI product. Patients were never informed about this secondary use. Which ethical concern is most directly involved?",
 ["Secondary data use without appropriate transparency and authorization.",
  "Improved clinical documentation.",
  "Increased database efficiency.",
  "Better network performance."],
 "A", "Secondary use requires appropriate governance, transparency and a valid legal or ethical basis."),

(EH, "A hospital introduces facial recognition technology to identify patients. However, the system has a significantly higher false rejection rate among certain demographic groups. What is the most appropriate response?",
 ["Continue using the system because technological decisions are always objective.",
  "Evaluate demographic performance, address bias, and introduce appropriate safeguards and alternative verification methods.",
  "Remove all patient identification procedures.",
  "Allow the algorithm to make all identification decisions without human review."],
 "B", "The system must be evaluated across demographic groups, and safeguards should reduce discriminatory outcomes."),

(EH, "A patient refuses to allow their health information to be used for an optional AI research project. The hospital includes the patient's data anyway because it may improve model accuracy. Which ethical principle is most directly violated?",
 ["Respect for autonomy.",
  "Non-maleficence only.",
  "Technical interoperability.",
  "Operational efficiency."],
 "A", "Respect for autonomy requires honoring informed patient choices, subject to applicable law and research governance."),

(EH, "A healthcare organization stores sensitive patient information on a cloud platform. An unauthorized person accesses the information because of weak access controls. Which ethical and security principles are most directly compromised?",
 ["Confidentiality and privacy.",
  "Beneficence and efficiency.",
  "Availability and usability only.",
  "Interoperability and portability."],
 "A", "Unauthorized disclosure violates confidentiality and may violate privacy protections."),

(EH, "An AI system recommends a treatment that is clinically inappropriate. The manufacturer argues that the hospital is responsible, while the hospital argues that the AI developer is responsible. Which ethical challenge does this situation illustrate?",
 ["Accountability and responsibility in AI-supported decision-making.",
  "Data compression.",
  "System interoperability.",
  "Digital literacy only."],
 "A", "AI governance must establish clear responsibilities among developers, institutions and healthcare professionals."),

(EH, "A hospital introduces an AI chatbot to provide health information. The chatbot provides incorrect medical advice to patients, who believe the information is reliable because it comes from the hospital. What is the most ethically appropriate action?",
 ["Allow the chatbot to continue operating without changes.",
  "Clearly communicate its limitations, validate its outputs, establish clinical oversight, and provide escalation to qualified professionals.",
  "Remove all human involvement in healthcare communication.",
  "Hide the errors to maintain public confidence."],
 "B", "Safe deployment requires testing, transparency, oversight and referral to qualified professionals."),

(EH, "A hospital uses continuous patient monitoring through wearable devices. Although the technology improves early detection of complications, patients are uncomfortable because they feel constantly monitored. Which ethical issue requires the greatest attention?",
 ["Balancing beneficence with privacy, autonomy, and informed consent.",
  "Increasing computer storage capacity.",
  "Improving printer performance.",
  "Reducing the number of hospital departments."],
 "A", "Healthcare benefits should be balanced with patients' rights, privacy expectations and informed choices."),

(EH, "A hospital wants to deploy an AI-based clinical decision-support system. Which implementation strategy best reflects responsible and ethical use of emerging technology?",
 ["Prioritize speed of deployment and ignore patient concerns.",
  "Ensure transparency, informed consent where applicable, fairness, privacy, accountability, clinical validation, and continuous monitoring.",
  "Give the AI system unrestricted access to all patient information.",
  "Eliminate human supervision to reduce operational costs."],
 "B", "Responsible AI requires governance, safety validation, fairness, privacy safeguards and ongoing human oversight."),
]

assert len(questions) == 50, f"Expected 50 questions, found {len(questions)}"

TOPICS = ["All Topics", AR, ET, HM, EH]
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
