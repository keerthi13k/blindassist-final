"""
Comprehensive Indian Medicine Database
Covers most common OTC and prescription medicines found in Indian households.
"""

MEDICINE_DB = {
    # ── PAIN / FEVER ─────────────────────────────────────────────────────────
    "paracetamol": {
        "name": "Paracetamol (Crocin / Dolo / Calpol)",
        "safe": True,
        "uses": "Fever, headache, body pain, toothache, cold & flu symptoms",
        "english": "Paracetamol — a pain reliever and fever reducer. Safe for adults and children.",
        "tamil": "பாராசிட்டமால் மாத்திரை. காய்ச்சல், தலைவலி மற்றும் உடல் வலிக்கு பயன்படுகிறது.",
        "dosage": "Adults: 500mg–1000mg every 4–6 hours as needed",
        "max_dose": "Maximum 4000mg (4g) per day. Do not exceed 8 tablets of 500mg.",
        "warning": "Avoid alcohol. Do not use if you have liver disease.",
    },
    "dolo": {
        "name": "Dolo 650 (Paracetamol 650mg)",
        "safe": True,
        "uses": "Fever, mild to moderate pain, COVID fever management",
        "english": "Dolo 650 — Paracetamol 650mg. Widely used for fever and pain.",
        "tamil": "டோலோ 650 மாத்திரை. காய்ச்சல் மற்றும் வலிக்கு பயன்படுகிறது.",
        "dosage": "1 tablet every 6–8 hours",
        "max_dose": "Maximum 3 tablets per day (1950mg). Do not take more.",
        "warning": "Do not crush or chew. Take with water.",
    },
    "crocin": {
        "name": "Crocin (Paracetamol 500mg)",
        "safe": True,
        "uses": "Fever, headache, cold, body pain",
        "english": "Crocin — Paracetamol 500mg for fever and pain relief.",
        "tamil": "க்ரோசின் மாத்திரை. காய்ச்சல், தலைவலிக்கு மருந்து.",
        "dosage": "1–2 tablets every 4–6 hours",
        "max_dose": "Maximum 8 tablets (4000mg) per day",
        "warning": "Avoid in liver disease. Do not take with other paracetamol products.",
    },
    "ibuprofen": {
        "name": "Ibuprofen (Brufen / Combiflam)",
        "safe": True,
        "uses": "Pain, inflammation, arthritis, menstrual cramps, fever, dental pain",
        "english": "Ibuprofen — anti-inflammatory pain reliever. Take with food.",
        "tamil": "இப்யூபுரோஃபன் — வலி மற்றும் வீக்கத்திற்கான மருந்து. சாப்பிட்டுக்கொண்டே எடுக்கவும்.",
        "dosage": "200–400mg every 4–6 hours with food",
        "max_dose": "Maximum 1200mg per day without prescription. Up to 2400mg with doctor advice.",
        "warning": "⚠️ Do NOT take on empty stomach. Avoid in kidney/stomach ulcer patients. Not for children under 6 months.",
    },
    "combiflam": {
        "name": "Combiflam (Ibuprofen + Paracetamol)",
        "safe": True,
        "uses": "Pain, fever, toothache, headache, joint pain, menstrual pain",
        "english": "Combiflam — combines Ibuprofen and Paracetamol for stronger pain relief.",
        "tamil": "காம்பிஃப்ளாம் — வலி மற்றும் காய்ச்சலுக்கான சக்திவாய்ந்த மருந்து.",
        "dosage": "1 tablet every 6–8 hours with food",
        "max_dose": "Maximum 3 tablets per day",
        "warning": "⚠️ Must take with food. Avoid alcohol. Not for stomach ulcer patients.",
    },
    "aspirin": {
        "name": "Aspirin (Ecosprin / Disprin)",
        "safe": True,
        "uses": "Pain, fever, heart attack prevention (low dose), blood clot prevention",
        "english": "Aspirin — pain reliever also used in low doses for heart protection.",
        "tamil": "ஆஸ்பிரின் — வலி மற்றும் இதய பாதுகாப்புக்கு பயன்படுகிறது.",
        "dosage": "Pain/fever: 300–600mg every 4–6 hours. Heart: 75–150mg once daily",
        "max_dose": "Maximum 4000mg per day for pain. For heart use, only as prescribed.",
        "warning": "⚠️ Do NOT give to children under 16. Avoid in stomach ulcer. Risk of bleeding.",
    },
    "diclofenac": {
        "name": "Diclofenac (Voveran / Voltaren)",
        "safe": True,
        "uses": "Arthritis, joint pain, back pain, muscle pain, post-surgery pain",
        "english": "Diclofenac — strong anti-inflammatory for joint and muscle pain.",
        "tamil": "டைக்ளோஃபெனாக் — மூட்டு வலி மற்றும் தசை வலிக்கான மருந்து.",
        "dosage": "50mg 2–3 times daily with food, or as prescribed",
        "max_dose": "Maximum 150mg per day",
        "warning": "⚠️ Prescription recommended. Take with food. Not for heart/kidney patients.",
    },

    # ── ANTIBIOTICS ───────────────────────────────────────────────────────────
    "amoxicillin": {
        "name": "Amoxicillin (Novamox / Mox)",
        "safe": True,
        "uses": "Bacterial infections — throat, ear, urinary tract, chest, skin",
        "english": "Amoxicillin — antibiotic for bacterial infections. Complete full course.",
        "tamil": "அமோக்சிசிலின் — பாக்டீரியா நோய்த்தொற்றுக்கான நுண்ணுயிர் எதிர்ப்பு மருந்து.",
        "dosage": "250–500mg every 8 hours (3 times daily)",
        "max_dose": "Maximum 3000mg per day. Complete full prescribed course.",
        "warning": "⚠️ Prescription required. Check for penicillin allergy. NEVER stop mid-course.",
    },
    "azithromycin": {
        "name": "Azithromycin (Zithromax / Azee)",
        "safe": True,
        "uses": "Chest infection, typhoid, skin infection, STIs, COVID-associated infections",
        "english": "Azithromycin — antibiotic usually given as a 3–5 day course.",
        "tamil": "அசித்ரோமைசின் — நோய்த்தொற்றுக்கான நுண்ணுயிர் மருந்து.",
        "dosage": "500mg once daily for 3–5 days (as prescribed)",
        "max_dose": "500mg per day maximum. Do not double dose.",
        "warning": "⚠️ Prescription required. Take on empty stomach if possible. Heart rhythm risk at high doses.",
    },
    "ciprofloxacin": {
        "name": "Ciprofloxacin (Ciplox / Cifran)",
        "safe": True,
        "uses": "UTI, diarrhoea, typhoid, chest infection, bone infection",
        "english": "Ciprofloxacin — broad-spectrum antibiotic for serious bacterial infections.",
        "tamil": "சிப்ரோஃப்ளோக்சாசின் — சிறுநீர் மற்றும் நோய்த்தொற்றுக்கான மருந்து.",
        "dosage": "250–500mg twice daily for 5–14 days as prescribed",
        "max_dose": "1500mg per day maximum",
        "warning": "⚠️ Prescription required. Avoid dairy/antacids within 2 hours. Avoid in children.",
    },
    "metronidazole": {
        "name": "Metronidazole (Flagyl / Metrogyl)",
        "safe": True,
        "uses": "Stomach infections, amoeba, diarrhoea, dental infection, pelvic infection",
        "english": "Metronidazole — antibiotic/antiprotozoal for gut and other infections.",
        "tamil": "மெட்ரோனிடசோல் — வயிற்று நோய்த்தொற்று மற்றும் அமீபாவிற்கான மருந்து.",
        "dosage": "400mg 3 times daily for 5–7 days",
        "max_dose": "2400mg per day maximum",
        "warning": "⚠️ STRICTLY avoid alcohol during and 48 hours after course. Causes severe reaction.",
    },

    # ── ANTACIDS / GI ─────────────────────────────────────────────────────────
    "pantoprazole": {
        "name": "Pantoprazole (Pan / Pantocid)",
        "safe": True,
        "uses": "Acidity, GERD, stomach ulcers, heartburn, gastritis",
        "english": "Pantoprazole — reduces stomach acid. Take 30 minutes before meals.",
        "tamil": "பான்டோபிரசோல் — அமிலத்தன்மை மற்றும் வயிற்று புண்ணுக்கு மருந்து.",
        "dosage": "20–40mg once daily, 30 minutes before breakfast",
        "max_dose": "80mg per day maximum",
        "warning": "Long-term use over 1 year — consult doctor. Can mask stomach cancer symptoms.",
    },
    "omeprazole": {
        "name": "Omeprazole (Omez / Prilosec)",
        "safe": True,
        "uses": "Acidity, heartburn, peptic ulcer, GERD",
        "english": "Omeprazole — proton pump inhibitor that reduces stomach acid production.",
        "tamil": "ஓமிப்ராசோல் — வயிற்று அமிலம் குறைக்கும் மருந்து.",
        "dosage": "20mg once daily before meals",
        "max_dose": "40mg per day",
        "warning": "Take 30–60 minutes before eating for best effect.",
    },
    "ranitidine": {
        "name": "Ranitidine (Zinetac / Rantac)",
        "safe": True,
        "uses": "Acidity, heartburn, stomach ulcers, GERD",
        "english": "Ranitidine — reduces stomach acid. Take before meals or at bedtime.",
        "tamil": "ரனிடிடின் — அமிலத்தன்மை மற்றும் நெஞ்செரிச்சலுக்கு மருந்து.",
        "dosage": "150mg twice daily or 300mg once at night",
        "max_dose": "300mg per day",
        "warning": "Some brands recalled in some countries — check with pharmacist.",
    },
    "domperidone": {
        "name": "Domperidone (Domstal / Motilium)",
        "safe": True,
        "uses": "Nausea, vomiting, bloating, gastric motility issues",
        "english": "Domperidone — anti-nausea medicine that speeds up stomach emptying.",
        "tamil": "டாம்பெரிடோன் — குமட்டல் மற்றும் வாந்திக்கான மருந்து.",
        "dosage": "10mg 3 times daily, 15–30 minutes before meals",
        "max_dose": "30mg per day. Use lowest effective dose.",
        "warning": "Not for long-term use. Consult doctor if symptoms persist beyond 1 week.",
    },
    "ondansetron": {
        "name": "Ondansetron (Emset / Zofran)",
        "safe": True,
        "uses": "Severe nausea and vomiting, chemotherapy-induced nausea",
        "english": "Ondansetron — powerful anti-nausea medicine.",
        "tamil": "ஆண்டன்செட்ரான் — கடுமையான குமட்டல் மற்றும் வாந்திக்கான மருந்து.",
        "dosage": "4–8mg every 8–12 hours as needed",
        "max_dose": "32mg per day",
        "warning": "⚠️ May cause headache, constipation. Prescription recommended.",
    },

    # ── ANTIHISTAMINES / ALLERGY ──────────────────────────────────────────────
    "cetirizine": {
        "name": "Cetirizine (Cetzine / Alerid / Zyrtec)",
        "safe": True,
        "uses": "Allergic rhinitis, urticaria (hives), hay fever, runny nose, skin allergy",
        "english": "Cetirizine — antihistamine for allergies. May cause mild drowsiness.",
        "tamil": "செட்ரிசின் — ஒவ்வாமை மற்றும் ஜலதோஷத்திற்கான மருந்து.",
        "dosage": "10mg once daily, preferably at bedtime",
        "max_dose": "10mg per day",
        "warning": "May cause drowsiness. Avoid driving. Avoid alcohol.",
    },
    "fexofenadine": {
        "name": "Fexofenadine (Allegra / Fexo)",
        "safe": True,
        "uses": "Allergic rhinitis, chronic urticaria, seasonal allergies",
        "english": "Fexofenadine — non-drowsy antihistamine for allergies.",
        "tamil": "ஃபெக்ஸோஃபெனடைன் — தூக்கம் வராத ஒவ்வாமை மருந்து.",
        "dosage": "120–180mg once daily",
        "max_dose": "180mg per day",
        "warning": "Avoid taking with fruit juice (reduces absorption). Take with water.",
    },
    "loratadine": {
        "name": "Loratadine (Lorfast / Clarityn)",
        "safe": True,
        "uses": "Hay fever, allergic rhinitis, hives, skin rashes",
        "english": "Loratadine — non-drowsy antihistamine for allergy symptoms.",
        "tamil": "லோராடடின் — ஒவ்வாமை அறிகுறிகளுக்கான மருந்து.",
        "dosage": "10mg once daily",
        "max_dose": "10mg per day",
        "warning": "Reduce dose in kidney/liver disease.",
    },
    "chlorpheniramine": {
        "name": "Chlorpheniramine (Piriton / CTM)",
        "safe": True,
        "uses": "Cold, allergic rhinitis, hay fever, hives, itching",
        "english": "Chlorpheniramine — older antihistamine. Very effective but causes drowsiness.",
        "tamil": "க்ளோர்ஃபெனிரமின் — சளி மற்றும் ஒவ்வாமைக்கான மருந்து. தூக்கம் வரலாம்.",
        "dosage": "4mg every 4–6 hours",
        "max_dose": "24mg per day",
        "warning": "⚠️ Causes significant drowsiness. Do NOT drive. Avoid alcohol.",
    },

    # ── DIABETES ──────────────────────────────────────────────────────────────
    "metformin": {
        "name": "Metformin (Glycomet / Glucophage)",
        "safe": True,
        "uses": "Type 2 diabetes management, insulin resistance, PCOS",
        "english": "Metformin — first-line diabetes medication. Take with meals to reduce nausea.",
        "tamil": "மெட்ஃபார்மின் — நீரிழிவு நோய்க்கான முதல் வரிசை மருந்து.",
        "dosage": "500–1000mg twice daily with meals, as prescribed",
        "max_dose": "2000–2550mg per day maximum",
        "warning": "⚠️ Prescription required. Monitor blood sugar. Stop before contrast scans. Avoid in kidney disease.",
    },
    "glimepiride": {
        "name": "Glimepiride (Amaryl / Glimpid)",
        "safe": True,
        "uses": "Type 2 diabetes — stimulates insulin release",
        "english": "Glimepiride — diabetes medicine that increases insulin production.",
        "tamil": "க்ளிமேபிரைட் — நீரிழிவுக்கு இன்சுலின் உற்பத்தியை அதிகரிக்கும் மருந்து.",
        "dosage": "1–4mg once daily with breakfast, as prescribed",
        "max_dose": "8mg per day",
        "warning": "⚠️ Prescription required. Risk of hypoglycemia (low sugar). Do not skip meals.",
    },

    # ── BLOOD PRESSURE ────────────────────────────────────────────────────────
    "amlodipine": {
        "name": "Amlodipine (Amcard / Norvasc)",
        "safe": True,
        "uses": "High blood pressure, angina (chest pain), coronary artery disease",
        "english": "Amlodipine — calcium channel blocker for blood pressure.",
        "tamil": "அம்லோடிபைன் — இரத்த அழுத்தம் குறைக்கும் மருந்து.",
        "dosage": "5–10mg once daily at same time every day",
        "max_dose": "10mg per day",
        "warning": "⚠️ Prescription required. Do NOT stop suddenly. Monitor BP regularly. May cause ankle swelling.",
    },
    "atenolol": {
        "name": "Atenolol (Tenormin / Aten)",
        "safe": True,
        "uses": "High blood pressure, angina, heart rhythm disorders, anxiety",
        "english": "Atenolol — beta-blocker for blood pressure and heart rate control.",
        "tamil": "அட்டெனோலால் — இரத்த அழுத்தம் மற்றும் இதய துடிப்பு கட்டுப்பாட்டு மருந்து.",
        "dosage": "25–100mg once daily, as prescribed",
        "max_dose": "200mg per day",
        "warning": "⚠️ Prescription required. NEVER stop suddenly — taper under doctor supervision. May cause fatigue.",
    },
    "telmisartan": {
        "name": "Telmisartan (Telma / Telmikind)",
        "safe": True,
        "uses": "High blood pressure, diabetic kidney protection, heart failure prevention",
        "english": "Telmisartan — ARB blood pressure medication, also protects kidneys.",
        "tamil": "டெல்மிசார்டன் — இரத்த அழுத்தம் மற்றும் சிறுநீரக பாதுகாப்பு மருந்து.",
        "dosage": "40–80mg once daily",
        "max_dose": "80mg per day",
        "warning": "⚠️ Prescription required. Avoid in pregnancy. Monitor potassium levels.",
    },

    # ── THYROID ───────────────────────────────────────────────────────────────
    "levothyroxine": {
        "name": "Levothyroxine (Thyronorm / Eltroxin)",
        "safe": True,
        "uses": "Hypothyroidism (underactive thyroid), goiter, thyroid cancer after surgery",
        "english": "Levothyroxine — thyroid hormone replacement. Take on empty stomach.",
        "tamil": "லெவோதைராக்சின் — தைராய்டு ஹார்மோன் மாத்திரை.",
        "dosage": "As prescribed by doctor (25–200mcg). Take 30–60 min before breakfast",
        "max_dose": "Do not adjust dose without blood test results.",
        "warning": "⚠️ Prescription required. Take on empty stomach, alone. Avoid calcium/iron within 4 hours.",
    },

    # ── VITAMINS / SUPPLEMENTS ────────────────────────────────────────────────
    "vitamin c": {
        "name": "Vitamin C (Ascorbic Acid / Limcee)",
        "safe": True,
        "uses": "Immunity boost, antioxidant, iron absorption, wound healing, scurvy prevention",
        "english": "Vitamin C — essential vitamin for immunity and general health.",
        "tamil": "விட்டமின் C — நோய் எதிர்ப்பு சக்தி மற்றும் ஆரோக்கியத்திற்கு அவசியம்.",
        "dosage": "500–1000mg daily with water after food",
        "max_dose": "2000mg per day. Above this may cause kidney stones and diarrhoea.",
        "warning": "High doses can cause stomach upset and kidney stones in susceptible individuals.",
    },
    "vitamin d": {
        "name": "Vitamin D3 (Calcirol / Cholecalciferol)",
        "safe": True,
        "uses": "Bone strength, immunity, calcium absorption, depression prevention, muscle function",
        "english": "Vitamin D3 — critical for bone health and immune function.",
        "tamil": "விட்டமின் D3 — எலும்பு வலிமை மற்றும் நோய் எதிர்ப்பு சக்திக்கு முக்கியமானது.",
        "dosage": "1000–2000 IU daily. 60,000 IU weekly (sachet) as prescribed for deficiency.",
        "max_dose": "4000 IU per day for regular use. 60,000 IU weekly only under supervision.",
        "warning": "Fat-soluble — take with a fatty meal for better absorption. Overdose causes toxicity.",
    },
    "vitamin b12": {
        "name": "Vitamin B12 (Methylcobalamin / Cobadex)",
        "safe": True,
        "uses": "Nerve health, anemia, fatigue, numbness/tingling in hands/feet, memory",
        "english": "Vitamin B12 — essential for nerves and blood cell production.",
        "tamil": "விட்டமின் B12 — நரம்பு ஆரோக்கியம் மற்றும் இரத்த உற்பத்திக்கு அவசியம்.",
        "dosage": "500–1500mcg daily or as prescribed",
        "max_dose": "No established toxic upper limit — excess excreted in urine.",
        "warning": "Vegetarians and vegans commonly deficient. Take after food to reduce nausea.",
    },
    "folic acid": {
        "name": "Folic Acid (Folvite)",
        "safe": True,
        "uses": "Pregnancy (prevents neural tube defects), anemia, cell growth",
        "english": "Folic Acid — essential vitamin especially important during pregnancy.",
        "tamil": "ஃபோலிக் அமிலம் — கர்ப்பகாலத்தில் மிக அவசியமான விட்டமின்.",
        "dosage": "400–800mcg daily for general use. 5mg daily in pregnancy as prescribed.",
        "max_dose": "1000mcg (1mg) per day without prescription",
        "warning": "Pregnant women must take as prescribed. High doses can mask B12 deficiency.",
    },
    "iron": {
        "name": "Iron / Ferrous Sulphate (Autrin / Ferium)",
        "safe": True,
        "uses": "Iron deficiency anaemia, fatigue, weakness, during pregnancy",
        "english": "Iron supplement — treats and prevents iron deficiency anaemia.",
        "tamil": "இரும்பு சத்து மாத்திரை — இரத்த சோகை மற்றும் சோர்வுக்கான மருந்து.",
        "dosage": "100–200mg elemental iron daily, in divided doses",
        "max_dose": "As prescribed. Excess iron is toxic.",
        "warning": "Take on empty stomach for best absorption but can cause nausea — take with food if needed. Causes black stools (normal).",
    },

    # ── RESPIRATORY ───────────────────────────────────────────────────────────
    "salbutamol": {
        "name": "Salbutamol / Albuterol (Asthalin / Ventolin)",
        "safe": True,
        "uses": "Asthma attack relief, COPD, bronchospasm, exercise-induced asthma",
        "english": "Salbutamol — bronchodilator inhaler for fast asthma relief. Acts in 5 minutes.",
        "tamil": "சால்புட்டமால் — ஆஸ்துமாவிற்கான மூச்சுக்குழாய் திறக்கும் மருந்து.",
        "dosage": "Inhaler: 1–2 puffs every 4–6 hours as needed. Tablet: 2–4mg 3–4 times daily",
        "max_dose": "Inhaler: maximum 8 puffs per day. Seek emergency help if more needed.",
        "warning": "⚠️ If needing inhaler more than 3 times per week — see doctor. May cause tremors, fast heartbeat.",
    },
    "montelukast": {
        "name": "Montelukast (Montair / Singulair)",
        "safe": True,
        "uses": "Asthma prevention, allergic rhinitis, exercise-induced bronchospasm",
        "english": "Montelukast — prevents asthma and allergy symptoms. Not for acute attacks.",
        "tamil": "மான்டிலுகாஸ்ட் — ஆஸ்துமா மற்றும் ஒவ்வாமை தடுக்கும் மருந்து.",
        "dosage": "10mg once daily in the evening",
        "max_dose": "10mg per day",
        "warning": "⚠️ Prescription required. Not for immediate relief. May rarely cause mood changes.",
    },

    # ── SKIN ──────────────────────────────────────────────────────────────────
    "hydrocortisone": {
        "name": "Hydrocortisone Cream (Locoid / HC Cream)",
        "safe": True,
        "uses": "Eczema, dermatitis, insect bites, mild skin inflammation, itching",
        "english": "Hydrocortisone cream — mild steroid for skin inflammation and itching.",
        "tamil": "ஹைட்ரோகார்டிசோன் கிரீம் — தோல் அழற்சி மற்றும் அரிப்புக்கான கிரீம்.",
        "dosage": "Apply thin layer to affected area 1–2 times daily",
        "max_dose": "Do not use for more than 7 days without medical advice.",
        "warning": "⚠️ Do NOT use on face for prolonged periods. Do not use on infected skin.",
    },
    "clotrimazole": {
        "name": "Clotrimazole (Candid / Canesten)",
        "safe": True,
        "uses": "Fungal infections — ringworm, athlete's foot, candida, jock itch",
        "english": "Clotrimazole — antifungal cream for skin and vaginal fungal infections.",
        "tamil": "க்ளோட்ரிமசோல் — பூஞ்சை தொற்றுக்கான கிரீம்.",
        "dosage": "Apply 2–3 times daily to affected area for 2–4 weeks",
        "max_dose": "Continue even after symptoms clear. Complete the full course.",
        "warning": "Keep area dry. For vaginal use, use as directed by doctor.",
    },

    # ── SLEEP / ANXIETY ───────────────────────────────────────────────────────
    "alprazolam": {
        "name": "Alprazolam (Alprax / Xanax)",
        "safe": False,
        "uses": "Anxiety disorders, panic attacks, short-term anxiety relief",
        "english": "⚠️ Alprazolam — benzodiazepine for anxiety. HIGH RISK of dependence. Prescription only.",
        "tamil": "⚠️ அல்ப்ராசோலம் — கவலைக்கான மருந்து. மருத்துவர் பரிந்துரை அவசியம். அடிமையாகும் ஆபத்து உள்ளது.",
        "dosage": "0.25–0.5mg 2–3 times daily as prescribed only",
        "max_dose": "4mg per day maximum. Do NOT exceed.",
        "warning": "🚨 HIGH RISK — causes dependence and withdrawal. Never stop suddenly. Avoid alcohol. Prescription required.",
    },

    # ── CHOLESTEROL ───────────────────────────────────────────────────────────
    "atorvastatin": {
        "name": "Atorvastatin (Atorva / Lipitor)",
        "safe": True,
        "uses": "High cholesterol, heart attack prevention, stroke prevention",
        "english": "Atorvastatin — statin medicine to lower bad cholesterol (LDL).",
        "tamil": "அடோர்வாஸ்டாடின் — கொலஸ்ட்ரால் குறைக்கும் மருந்து.",
        "dosage": "10–80mg once daily at night",
        "max_dose": "80mg per day",
        "warning": "⚠️ Prescription required. Report any muscle pain immediately. Avoid grapefruit juice.",
    },
    "rosuvastatin": {
        "name": "Rosuvastatin (Rozavel / Crestor)",
        "safe": True,
        "uses": "High cholesterol, cardiovascular disease prevention",
        "english": "Rosuvastatin — statin for lowering cholesterol and protecting heart.",
        "tamil": "ரோசுவாஸ்டாடின் — கொலஸ்ட்ரால் மற்றும் இதய நோய் தடுப்பு மருந்து.",
        "dosage": "5–40mg once daily",
        "max_dose": "40mg per day",
        "warning": "⚠️ Prescription required. Monitor liver enzymes and muscle pain.",
    },
}

# ── Aliases — alternative names pointing to main entry ───────────────────────
ALIASES = {
    "calpol": "paracetamol", "panadol": "paracetamol", "tylenol": "paracetamol",
    "brufen": "ibuprofen", "advil": "ibuprofen", "nurofen": "ibuprofen",
    "voveran": "diclofenac", "voltaren": "diclofenac", "volini": "diclofenac",
    "flagyl": "metronidazole", "metrogyl": "metronidazole",
    "novamox": "amoxicillin", "mox": "amoxicillin",
    "azee": "azithromycin", "zithromax": "azithromycin",
    "ciplox": "ciprofloxacin", "cifran": "ciprofloxacin",
    "pantocid": "pantoprazole",
    "omez": "omeprazole",
    "rantac": "ranitidine", "zinetac": "ranitidine",
    "domstal": "domperidone",
    "emset": "ondansetron", "zofran": "ondansetron",
    "zyrtec": "cetirizine", "cetzine": "cetirizine", "alerid": "cetirizine",
    "allegra": "fexofenadine",
    "glycomet": "metformin", "glucophage": "metformin",
    "amaryl": "glimepiride",
    "norvasc": "amlodipine", "amcard": "amlodipine",
    "tenormin": "atenolol", "aten": "atenolol",
    "telma": "telmisartan",
    "thyronorm": "levothyroxine", "eltroxin": "levothyroxine",
    "limcee": "vitamin c", "celin": "vitamin c",
    "calcirol": "vitamin d",
    "cobadex": "vitamin b12",
    "folvite": "folic acid",
    "asthalin": "salbutamol", "ventolin": "salbutamol",
    "montair": "montelukast", "singulair": "montelukast",
    "candid": "clotrimazole", "canesten": "clotrimazole",
    "alprax": "alprazolam", "xanax": "alprazolam",
    "atorva": "atorvastatin", "lipitor": "atorvastatin",
    "rozavel": "rosuvastatin", "crestor": "rosuvastatin",
    "ecosprin": "aspirin", "disprin": "aspirin",
    "combiflam": "combiflam",
}


def check_medicine(ocr_text):
    if not ocr_text or not ocr_text.strip():
        return {
            "found": False,
            "english": "No text found. Please take a clearer photo of the medicine label or strip.",
            "tamil": "எழுத்துக்கள் கண்டறியப்படவில்லை. மருந்தின் பெயர் தெளிவாக தெரியுமாறு படம் எடுங்கள்.",
        }

    text_lower = ocr_text.lower()

    # Check aliases first
    for alias, main_key in ALIASES.items():
        if alias in text_lower:
            return _build_result(MEDICINE_DB[main_key])

    # Check main DB keys
    for key, info in MEDICINE_DB.items():
        if key in text_lower:
            return _build_result(info)

    # Fuzzy: check if any word in name matches
    for key, info in MEDICINE_DB.items():
        name_words = [w.lower() for w in info["name"].split() if len(w) > 4]
        if any(word in text_lower for word in name_words):
            return _build_result(info)

    return {
        "found": False,
        "english": f"Medicine not found in database.\nText detected: \"{ocr_text[:150].strip()}\"\n\nPlease consult a pharmacist for accurate information.",
        "tamil": "மருந்து தரவுத்தளத்தில் கிடைக்கவில்லை. மருந்தாளரிடம் கேளுங்கள்.",
    }


def _build_result(info):
    return {
        "found": True,
        "safe": info["safe"],
        "name": info["name"],
        "uses": info.get("uses", ""),
        "english": info["english"],
        "tamil": info["tamil"],
        "dosage": info.get("dosage", ""),
        "max_dose": info.get("max_dose", ""),
        "warning": info.get("warning", ""),
    }


def check_medicine_from_image(img_array):
    """
    Full pipeline: image → clean OCR → medicine lookup.
    Use this instead of check_medicine() for image inputs.
    """
    from ocr_reader import read_text_clean_for_medicine, read_text_from_image

    # Get clean word-only text for matching
    clean_text = read_text_clean_for_medicine(img_array)
    print(f"Clean medicine OCR: '{clean_text[:200]}'")

    result = check_medicine(clean_text)
    if result["found"]:
        return result

    # Also try with raw OCR
    raw = read_text_from_image(img_array)
    result2 = check_medicine(raw.get("text", ""))
    if result2["found"]:
        return result2

    # Return not found with clean text shown
    return {
        "found": False,
        "english": f"Medicine not found in database.\n\nWords detected: \"{clean_text[:150]}\"\n\nTip: Hold medicine strip flat, fill the frame, good lighting.",
        "tamil": "மருந்து கண்டறியப்படவில்லை. மருந்தை தெளிவாக படம் எடுங்கள்.",
        "raw_text": raw.get("text", ""),
        "clean_text": clean_text,
    }
