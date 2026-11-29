"""
Local, editable learning data for Drug Information Explorer.

Keep each summary short, educational, and linked to its references. Medicines,
indications, warnings, and approved uses can vary by country and formulation.
Check current local guidance and product information when studying a real case.
"""

DRUGS = [
    {
        "generic_name": "Paracetamol",
        "aliases": ["acetaminophen"],
        "class_name": "Non-opioid analgesic; antipyretic",
        "mechanism": (
            "Acts centrally to reduce pain and fever. Its precise mechanism is "
            "not fully established."
        ),
        "therapeutic_uses": [
            "Relief of mild to moderate pain",
            "Reduction of fever",
        ],
        "adverse_effects": [
            "Usually few effects at recommended use",
            "Skin or hypersensitivity reactions can occur",
            "Overdose can cause severe liver injury",
        ],
        "precautions": [
            "Check combination products to avoid accidentally taking more than one "
            "product containing paracetamol/acetaminophen.",
            "Liver disease and regular heavy alcohol use are important safety "
            "considerations.",
        ],
        "clinical_pearls": [
            "Paracetamol is the name commonly used in many countries; acetaminophen "
            "is the name used in the United States.",
            "The key serious toxicity to recognize is dose-related liver injury.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Acetaminophen Drug Information",
                "url": "https://medlineplus.gov/druginfo/meds/a681004.html",
            },
            {
                "title": "DailyMed: Acetaminophen product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=acetaminophen",
            },
        ],
    },
    {
        "generic_name": "Metformin",
        "aliases": [],
        "class_name": "Biguanide antihyperglycemic",
        "mechanism": (
            "Lowers blood glucose mainly by reducing glucose production by the "
            "liver and improving the body's response to insulin."
        ),
        "therapeutic_uses": [
            "Management of type 2 diabetes mellitus",
        ],
        "adverse_effects": [
            "Diarrhea",
            "Nausea and abdominal discomfort",
            "Gas or indigestion",
            "A metallic or altered taste",
        ],
        "precautions": [
            "Kidney function is important because impaired renal clearance can "
            "increase the risk of metformin-associated lactic acidosis.",
            "Acute severe illness, dehydration, or low-oxygen states require "
            "clinical review.",
        ],
        "clinical_pearls": [
            "Gastrointestinal effects are among the most frequently reported "
            "problems.",
            "Lactic acidosis is rare but serious; assess risk factors and renal "
            "function using current guidance.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Metformin Drug Information",
                "url": "https://medlineplus.gov/druginfo/meds/a696005.html",
            },
            {
                "title": "DailyMed: Metformin product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=metformin",
            },
        ],
    },
    {
        "generic_name": "Amlodipine",
        "aliases": [],
        "class_name": "Dihydropyridine calcium-channel blocker",
        "mechanism": (
            "Blocks L-type calcium channels, predominantly in vascular smooth "
            "muscle, causing arterial vasodilation."
        ),
        "therapeutic_uses": [
            "Hypertension",
            "Certain types of angina",
            "Coronary artery disease",
        ],
        "adverse_effects": [
            "Peripheral edema, especially ankle swelling",
            "Dizziness or light-headedness",
            "Flushing",
            "Fatigue or nausea",
        ],
        "precautions": [
            "Monitor for symptomatic hypotension or worsening chest pain.",
            "Use clinical judgment in severe hepatic impairment and with other "
            "blood-pressure-lowering medicines.",
        ],
        "clinical_pearls": [
            "Peripheral edema is a characteristic adverse effect of "
            "dihydropyridine calcium-channel blockers.",
            "Regular use can help prevent angina, but amlodipine does not stop an "
            "episode of chest pain once it has started.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Amlodipine Drug Information",
                "url": "https://medlineplus.gov/druginfo/meds/a692044.html",
            },
            {
                "title": "DailyMed: Amlodipine product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=amlodipine",
            },
        ],
    },
    {
        "generic_name": "Atenolol",
        "aliases": [],
        "class_name": "Beta-1-selective adrenergic blocker",
        "mechanism": (
            "Blocks beta-1 adrenergic receptors in the heart, reducing heart "
            "rate and cardiac workload."
        ),
        "therapeutic_uses": [
            "Hypertension",
            "Angina",
            "Selected care after myocardial infarction",
        ],
        "adverse_effects": [
            "Dizziness or light-headedness",
            "Tiredness",
            "Slow heart rate",
            "Nausea or diarrhea",
        ],
        "precautions": [
            "Use caution with bradycardia, heart block, or decompensated heart "
            "failure.",
            "Beta blockers may mask some warning signs of hypoglycemia and can "
            "worsen bronchospasm in susceptible patients.",
            "Abrupt withdrawal can worsen angina or precipitate cardiac events; "
            "changes should be clinician-directed.",
        ],
        "clinical_pearls": [
            "Atenolol is relatively beta-1 selective, but selectivity is not "
            "absolute.",
            "Check heart rate, blood pressure, comorbidities, and concomitant "
            "medicines when reviewing beta-blocker therapy.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Atenolol Drug Information",
                "url": "https://medlineplus.gov/druginfo/meds/a684031.html",
            },
            {
                "title": "DailyMed: Atenolol product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=atenolol",
            },
        ],
    },
    {
        "generic_name": "Omeprazole",
        "aliases": [],
        "class_name": "Proton-pump inhibitor (PPI)",
        "mechanism": (
            "Suppresses gastric acid secretion by inhibiting the H+/K+-ATPase "
            "proton pump in gastric parietal cells."
        ),
        "therapeutic_uses": [
            "Gastroesophageal reflux disease (GERD)",
            "Acid-related esophageal injury and peptic-ulcer conditions",
            "Helicobacter pylori eradication as part of combination therapy",
        ],
        "adverse_effects": [
            "Headache",
            "Abdominal discomfort",
            "Nausea",
            "Diarrhea or constipation",
        ],
        "precautions": [
            "Review for clinically important drug interactions, including "
            "interactions that may affect other medicines.",
            "Long-term use has additional potential risks; ongoing need should be "
            "reviewed in the context of current guidance.",
        ],
        "clinical_pearls": [
            "PPIs reduce acid production; they are not the same as immediate "
            "acid-neutralizing antacids.",
            "Omeprazole is also used in combination regimens for H. pylori; it "
            "is not used alone to eradicate the organism.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Omeprazole Drug Information",
                "url": "https://medlineplus.gov/druginfo/meds/a693050.html",
            },
            {
                "title": "DailyMed: Omeprazole product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=omeprazole",
            },
        ],
    },
    {
        "generic_name": "Amoxicillin",
        "aliases": [],
        "class_name": "Aminopenicillin beta-lactam antibiotic",
        "mechanism": (
            "Binds penicillin-binding proteins and interferes with bacterial "
            "cell-wall synthesis, inhibiting susceptible bacteria."
        ),
        "therapeutic_uses": [
            "Treatment of selected infections caused by susceptible bacteria",
            "H. pylori eradication as part of combination therapy",
        ],
        "adverse_effects": [
            "Nausea or vomiting",
            "Diarrhea",
            "Skin rash",
        ],
        "precautions": [
            "A history of serious penicillin or beta-lactam allergy is important.",
            "Severe or persistent diarrhea during or after antibiotic therapy "
            "needs clinical assessment.",
            "Use depends on the suspected organism, local resistance, infection "
            "site, and current guidance.",
        ],
        "clinical_pearls": [
            "Antibiotics such as amoxicillin do not treat viral infections such "
            "as the common cold or flu.",
            "Amoxicillin is a penicillin-family antibiotic; allergy history "
            "should be checked.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Amoxicillin Drug Information",
                "url": "https://medlineplus.gov/druginfo/meds/a685001.html",
            },
            {
                "title": "DailyMed: Amoxicillin product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=amoxicillin",
            },
        ],
    },
    {
        "generic_name": "Salbutamol",
        "aliases": ["albuterol"],
        "class_name": "Short-acting beta-2 agonist (SABA)",
        "mechanism": (
            "Stimulates beta-2 adrenergic receptors in bronchial smooth muscle, "
            "increasing intracellular cAMP and promoting bronchodilation."
        ),
        "therapeutic_uses": [
            "Relief or prevention of bronchospasm in asthma",
            "Bronchospasm associated with other obstructive airway diseases",
            "Prevention of exercise-related bronchospasm with some inhaled products",
        ],
        "adverse_effects": [
            "Tremor",
            "Nervousness",
            "Headache",
            "Palpitations or a faster heart rate",
        ],
        "precautions": [
            "Use caution in people with cardiovascular disease, arrhythmias, or "
            "conditions that may be affected by beta-agonists.",
            "Increasing symptoms or unusually frequent need for a reliever "
            "inhaler can indicate inadequate control and warrants clinical review.",
        ],
        "clinical_pearls": [
            "Salbutamol is called albuterol in the United States.",
            "It is a bronchodilator, not an inhaled anti-inflammatory controller "
            "medicine.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Albuterol Oral Inhalation",
                "url": "https://medlineplus.gov/druginfo/meds/a682145.html",
            },
            {
                "title": "DailyMed: Albuterol product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=albuterol",
            },
        ],
    },
    {
        "generic_name": "Atorvastatin",
        "aliases": [],
        "class_name": "HMG-CoA reductase inhibitor (statin)",
        "mechanism": (
            "Inhibits HMG-CoA reductase, reducing hepatic cholesterol synthesis "
            "and increasing clearance of LDL cholesterol from the blood."
        ),
        "therapeutic_uses": [
            "Treatment of dyslipidemia",
            "Reduction of cardiovascular risk in selected patients",
        ],
        "adverse_effects": [
            "Diarrhea or indigestion",
            "Joint or muscle pain",
            "Headache",
        ],
        "precautions": [
            "Assess for muscle symptoms and clinically important interactions "
            "that can increase myopathy risk.",
            "Liver disease, pregnancy, and breastfeeding are important "
            "considerations; consult current product labeling and guidance.",
        ],
        "clinical_pearls": [
            "New unexplained muscle pain, tenderness, or weakness is important "
            "to recognize because rare serious muscle injury can occur.",
            "Atorvastatin is a statin; its principal lipid effect is lowering "
            "LDL cholesterol.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Atorvastatin Drug Information",
                "url": "https://medlineplus.gov/druginfo/meds/a600045.html",
            },
            {
                "title": "DailyMed: Atorvastatin product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=atorvastatin",
            },
        ],
    },
    {
        "generic_name": "Aspirin",
        "aliases": ["acetylsalicylic acid"],
        "class_name": "Salicylate NSAID; antiplatelet agent",
        "mechanism": (
            "Irreversibly inhibits cyclooxygenase enzymes. This reduces "
            "prostaglandin synthesis and, in platelets, thromboxane A2 formation."
        ),
        "therapeutic_uses": [
            "Pain and fever relief",
            "Anti-inflammatory use in selected conditions",
            "Antiplatelet therapy for selected cardiovascular indications",
        ],
        "adverse_effects": [
            "Stomach irritation or heartburn",
            "Nausea",
            "Bleeding, including gastrointestinal bleeding",
            "Ringing in the ears at toxic exposure",
        ],
        "precautions": [
            "Use caution with a history of ulcer or bleeding, anticoagulants, "
            "other medicines that increase bleeding risk, or aspirin allergy.",
            "Avoid use in children and teenagers with viral illness unless "
            "specifically directed by a clinician because of Reye syndrome risk.",
        ],
        "clinical_pearls": [
            "Aspirin's platelet effect is irreversible and lasts for the life "
            "of the affected platelet.",
            "The intended use matters: analgesic/anti-inflammatory use and "
            "antiplatelet use have different risk-benefit considerations.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Aspirin Drug Information",
                "url": "https://medlineplus.gov/druginfo/meds/a682878.html",
            },
            {
                "title": "DailyMed: Aspirin product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=aspirin",
            },
        ],
    },
    {
        "generic_name": "Cetirizine",
        "aliases": [],
        "class_name": "Second-generation H1 antihistamine",
        "mechanism": (
            "Blocks peripheral histamine H1 receptors, reducing symptoms caused "
            "by histamine release."
        ),
        "therapeutic_uses": [
            "Allergic rhinitis symptoms",
            "Urticaria (hives)",
        ],
        "adverse_effects": [
            "Drowsiness",
            "Fatigue",
            "Dry mouth",
        ],
        "precautions": [
            "Drowsiness can still occur; take care with driving, alcohol, or "
            "other sedating medicines.",
            "Kidney impairment may affect medicine handling; consult current "
            "product information and clinical guidance.",
        ],
        "clinical_pearls": [
            "Cetirizine is generally less sedating than first-generation "
            "antihistamines, but it can still cause drowsiness.",
            "It blocks histamine H1 receptors; it does not treat the underlying "
            "cause of an allergy.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Cetirizine Drug Information",
                "url": "https://medlineplus.gov/druginfo/meds/a623043.html",
            },
            {
                "title": "DailyMed: Cetirizine product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=cetirizine",
            },
        ],
    },  # VERIFY: pregnancy warning; hyperkalemia; uric-acid effect; AT1 mechanism These a mark for where Another 5 drugs add.
    {
        "generic_name": "Losartan",
        "aliases": [],
        "class_name": "Angiotensin II receptor blocker (ARB)",
        "mechanism": (
            "Blocks angiotensin II type 1 (AT1) receptors, reducing "
            "vasoconstriction and aldosterone-driven salt and water retention, "
            "which lowers blood pressure."
        ),
        "therapeutic_uses": [
            "Hypertension",
            "Kidney protection in selected patients with type 2 diabetes and "
            "kidney disease",
            "Stroke-risk reduction in selected patients with hypertension and "
            "left ventricular hypertrophy",
        ],
        "adverse_effects": [
            "Dizziness or light-headedness",
            "Low blood pressure",
            "High blood potassium (hyperkalemia)",
            "Fatigue",
            "Rarely, swelling of the face, lips, or tongue (angioedema)",
        ],
        "precautions": [
            "Carries a boxed warning for fetal toxicity: it should be stopped "
            "as soon as pregnancy is detected, under clinician guidance.",
            "Potassium and kidney function need monitoring, especially with "
            "kidney disease, potassium supplements, potassium-sparing "
            "diuretics, or other renin-angiotensin system drugs.",
            "Dehydration or use with diuretics can make low blood pressure "
            "and dizziness more likely.",
        ],
        "clinical_pearls": [
            "ARBs rarely cause the dry cough seen with ACE inhibitors, because "
            "ACE inhibitors raise bradykinin levels and ARBs do not.",
            "Losartan has a mild uricosuric (uric-acid-lowering) effect that "
            "most other ARBs lack.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Losartan Drug Information",
                "url": "https://medlineplus.gov/druginfo/meds/a695008.html",
            },
            {
                "title": "DailyMed: Losartan product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=losartan",
            },
        ],
    },
    # VERIFY: calcium effect; sulfonamide caution; skin-cancer risk wording.
    {
        "generic_name": "Hydrochlorothiazide",
        "aliases": ["HCTZ"],
        "class_name": "Thiazide diuretic",
        "mechanism": (
            "Inhibits the sodium-chloride cotransporter in the distal "
            "convoluted tubule, increasing excretion of sodium and water."
        ),
        "therapeutic_uses": [
            "Hypertension",
            "Edema associated with conditions such as heart failure and "
            "cirrhosis",
        ],
        "adverse_effects": [
            "Low potassium (hypokalemia) and low sodium (hyponatremia)",
            "Increased urination",
            "High uric acid, which can trigger gout",
            "Raised blood glucose",
            "Dizziness on standing",
            "Sensitivity to sunlight",
        ],
        "precautions": [
            "Electrolytes, kidney function, and blood pressure need "
            "monitoring during therapy.",
            "Use caution with gout, diabetes, or a history of sulfonamide "
            "('sulfa') hypersensitivity.",
            "Long-term use has been linked to a higher risk of non-melanoma "
            "skin cancer; sun protection is advised.",
        ],
        "clinical_pearls": [
            "Thiazides reduce urinary calcium excretion, whereas loop "
            "diuretics such as furosemide increase it.",
            "Low potassium is a classic adverse effect of thiazide and loop "
            "diuretics, so potassium status is routinely reviewed.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Hydrochlorothiazide Drug Information",
                "url": "https://medlineplus.gov/druginfo/meds/a682571.html",
            },
            {
                "title": "DailyMed: Hydrochlorothiazide product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=hydrochlorothiazide",
            },
        ],
    },
    # VERIFY: ototoxicity; calcium effect; sulfonamide allergy; lithium.
    {
        "generic_name": "Furosemide",
        "aliases": ["frusemide"],
        "class_name": "Loop diuretic",
        "mechanism": (
            "Inhibits the sodium-potassium-2 chloride (Na+/K+/2Cl-) "
            "cotransporter in the thick ascending limb of the loop of Henle, "
            "causing a strong increase in salt and water excretion."
        ),
        "therapeutic_uses": [
            "Edema caused by heart, liver, or kidney disease",
            "Hypertension",
            "Urgent fluid overload when given by injection",
        ],
        "adverse_effects": [
            "Dehydration and low blood pressure",
            "Low potassium, sodium, magnesium, and calcium",
            "Dizziness or fainting on standing",
            "High uric acid, which can trigger gout",
            "Hearing problems (ototoxicity)",
            "Sensitivity to sunlight",
        ],
        "precautions": [
            "Fluid status, blood pressure, and electrolytes need monitoring.",
            "Hearing damage is more likely with high intravenous exposure or "
            "with other ototoxic medicines such as aminoglycosides.",
            "Check for a history of allergy to sulfonamide ('sulfa') drugs.",
            "Interactions exist (for example with lithium); check current "
            "references.",
        ],
        "clinical_pearls": [
            "Loop diuretics increase urinary calcium excretion, whereas "
            "thiazides reduce it.",
            "Given intravenously, furosemide acts within minutes, which is "
            "why it is used for urgent fluid overload.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Furosemide Drug Information",
                "url": "https://medlineplus.gov/druginfo/meds/a682858.html",
            },
            {
                "title": "DailyMed: Furosemide product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=furosemide",
            },
        ],
    },
    # VERIFY: heart-failure use (specific formulation); abrupt-withdrawal
    # warning; CYP2D6 metabolism; tartrate vs succinate.
    {
        "generic_name": "Metoprolol",
        "aliases": [],
        "class_name": "Beta-1-selective adrenergic blocker",
        "mechanism": (
            "Blocks beta-1 adrenergic receptors in the heart, lowering heart "
            "rate and the force of contraction, and reducing renin release."
        ),
        "therapeutic_uses": [
            "Hypertension",
            "Angina",
            "Reducing cardiovascular risk after myocardial infarction",
            "Chronic heart failure (with specific extended-release products)",
        ],
        "adverse_effects": [
            "Dizziness or light-headedness",
            "Tiredness",
            "Slow heart rate",
            "Cold hands and feet",
        ],
        "precautions": [
            "Abrupt withdrawal can worsen angina or trigger cardiac events; "
            "stopping should be clinician-directed.",
            "Use caution with bradycardia, heart block, or decompensated "
            "heart failure.",
            "Beta-1 selectivity is not absolute, so caution is needed in "
            "asthma or other bronchospastic disease.",
            "May mask warning signs of hypoglycemia, such as a fast heartbeat, "
            "in people with diabetes.",
        ],
        "clinical_pearls": [
            "Metoprolol is lipophilic and mainly cleared by liver metabolism "
            "(CYP2D6), whereas atenolol is hydrophilic and cleared by the "
            "kidneys.",
            "Metoprolol tartrate (immediate release) and metoprolol succinate "
            "(extended release) are different products and are not simply "
            "interchangeable.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Metoprolol Drug Information",
                "url": "https://medlineplus.gov/druginfo/meds/a682864.html",
            },
            {
                "title": "DailyMed: Metoprolol product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=metoprolol",
            },
        ],
    },
    # VERIFY: prodrug / CYP2C19; omeprazole interaction; TTP wording;
    # dual antiplatelet use after stents.
    {
        "generic_name": "Clopidogrel",
        "aliases": [],
        "class_name": "P2Y12 receptor antagonist (thienopyridine antiplatelet)",
        "mechanism": (
            "A prodrug: after activation in the liver (mainly by CYP2C19), "
            "its active metabolite irreversibly blocks the platelet P2Y12 "
            "ADP receptor, reducing platelet activation and aggregation."
        ),
        "therapeutic_uses": [
            "Reducing the risk of heart attack and stroke in selected "
            "patients with recent heart attack, recent stroke, or peripheral "
            "arterial disease",
            "Acute coronary syndrome",
            "After coronary stent placement, usually together with aspirin "
            "(dual antiplatelet therapy)",
        ],
        "adverse_effects": [
            "Bleeding and easy bruising",
            "Diarrhea or stomach pain",
            "Skin rash or itching",
            "Rarely, thrombotic thrombocytopenic purpura (TTP)",
        ],
        "precautions": [
            "Bleeding risk is higher with recent bleeding, ulcers, surgery, or "
            "other medicines that affect bleeding, such as NSAIDs and "
            "anticoagulants.",
            "Stopping early can raise the risk of heart attack or stroke; "
            "changes should be clinician-directed.",
            "Some people convert clopidogrel to its active form poorly "
            "(CYP2C19 variants) and get less benefit.",
            "Some acid-reducing medicines, notably omeprazole and "
            "esomeprazole, can reduce its activation; check current guidance.",
        ],
        "clinical_pearls": [
            "Clopidogrel and aspirin both have irreversible antiplatelet "
            "effects, but they act on different targets (P2Y12 vs COX-1).",
            "Because clopidogrel is a prodrug that needs CYP2C19, genetics "
            "and CYP2C19-inhibiting drugs can change how well it works.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Clopidogrel Drug Information",
                "url": "https://medlineplus.gov/druginfo/meds/a601040.html",
            },
            {
                "title": "DailyMed: Clopidogrel product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=clopidogrel",
            },
        ],
    },
  # VERIFY: pregnancy warning; hyperkalemia; uric-acid effect; AT1 mechanism.
    {
        "generic_name": "Losartan",
        "aliases": [],
        "class_name": "Angiotensin II receptor blocker (ARB)",
        "mechanism": (
            "Blocks angiotensin II type 1 (AT1) receptors, reducing "
            "vasoconstriction and aldosterone-driven salt and water retention, "
            "which lowers blood pressure."
        ),
        "therapeutic_uses": [
            "Hypertension",
            "Kidney protection in selected patients with type 2 diabetes and "
            "kidney disease",
            "Stroke-risk reduction in selected patients with hypertension and "
            "left ventricular hypertrophy",
        ],
        "adverse_effects": [
            "Dizziness or light-headedness",
            "Low blood pressure",
            "High blood potassium (hyperkalemia)",
            "Fatigue",
            "Rarely, swelling of the face, lips, or tongue (angioedema)",
        ],
        "precautions": [
            "Carries a boxed warning for fetal toxicity: it should be stopped "
            "as soon as pregnancy is detected, under clinician guidance.",
            "Potassium and kidney function need monitoring, especially with "
            "kidney disease, potassium supplements, potassium-sparing "
            "diuretics, or other renin-angiotensin system drugs.",
            "Dehydration or use with diuretics can make low blood pressure "
            "and dizziness more likely.",
        ],
        "clinical_pearls": [
            "ARBs rarely cause the dry cough seen with ACE inhibitors, because "
            "ACE inhibitors raise bradykinin levels and ARBs do not.",
            "Losartan has a mild uricosuric (uric-acid-lowering) effect that "
            "most other ARBs lack.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Losartan Drug Information",
                "url": "https://medlineplus.gov/druginfo/meds/a695008.html",
            },
            {
                "title": "DailyMed: Losartan product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=losartan",
            },
        ],
    },
    # VERIFY: calcium effect; sulfonamide caution; skin-cancer risk wording.
    {
        "generic_name": "Hydrochlorothiazide",
        "aliases": ["HCTZ"],
        "class_name": "Thiazide diuretic",
        "mechanism": (
            "Inhibits the sodium-chloride cotransporter in the distal "
            "convoluted tubule, increasing excretion of sodium and water."
        ),
        "therapeutic_uses": [
            "Hypertension",
            "Edema associated with conditions such as heart failure and "
            "cirrhosis",
        ],
        "adverse_effects": [
            "Low potassium (hypokalemia) and low sodium (hyponatremia)",
            "Increased urination",
            "High uric acid, which can trigger gout",
            "Raised blood glucose",
            "Dizziness on standing",
            "Sensitivity to sunlight",
        ],
        "precautions": [
            "Electrolytes, kidney function, and blood pressure need "
            "monitoring during therapy.",
            "Use caution with gout, diabetes, or a history of sulfonamide "
            "('sulfa') hypersensitivity.",
            "Long-term use has been linked to a higher risk of non-melanoma "
            "skin cancer; sun protection is advised.",
        ],
        "clinical_pearls": [
            "Thiazides reduce urinary calcium excretion, whereas loop "
            "diuretics such as furosemide increase it.",
            "Low potassium is a classic adverse effect of thiazide and loop "
            "diuretics, so potassium status is routinely reviewed.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Hydrochlorothiazide Drug Information",
                "url": "https://medlineplus.gov/druginfo/meds/a682571.html",
            },
            {
                "title": "DailyMed: Hydrochlorothiazide product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=hydrochlorothiazide",
            },
        ],
    },
    # VERIFY: ototoxicity; calcium effect; sulfonamide allergy; lithium.
    {
        "generic_name": "Furosemide",
        "aliases": ["frusemide"],
        "class_name": "Loop diuretic",
        "mechanism": (
            "Inhibits the sodium-potassium-2 chloride (Na+/K+/2Cl-) "
            "cotransporter in the thick ascending limb of the loop of Henle, "
            "causing a strong increase in salt and water excretion."
        ),
        "therapeutic_uses": [
            "Edema caused by heart, liver, or kidney disease",
            "Hypertension",
            "Urgent fluid overload when given by injection",
        ],
        "adverse_effects": [
            "Dehydration and low blood pressure",
            "Low potassium, sodium, magnesium, and calcium",
            "Dizziness or fainting on standing",
            "High uric acid, which can trigger gout",
            "Hearing problems (ototoxicity)",
            "Sensitivity to sunlight",
        ],
        "precautions": [
            "Fluid status, blood pressure, and electrolytes need monitoring.",
            "Hearing damage is more likely with high intravenous exposure or "
            "with other ototoxic medicines such as aminoglycosides.",
            "Check for a history of allergy to sulfonamide ('sulfa') drugs.",
            "Interactions exist (for example with lithium); check current "
            "references.",
        ],
        "clinical_pearls": [
            "Loop diuretics increase urinary calcium excretion, whereas "
            "thiazides reduce it.",
            "Given intravenously, furosemide acts within minutes, which is "
            "why it is used for urgent fluid overload.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Furosemide Drug Information",
                "url": "https://medlineplus.gov/druginfo/meds/a682858.html",
            },
            {
                "title": "DailyMed: Furosemide product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=furosemide",
            },
        ],
    },
    # VERIFY: heart-failure use (specific formulation); abrupt-withdrawal
    # warning; CYP2D6 metabolism; tartrate vs succinate.
    {
        "generic_name": "Metoprolol",
        "aliases": [],
        "class_name": "Beta-1-selective adrenergic blocker",
        "mechanism": (
            "Blocks beta-1 adrenergic receptors in the heart, lowering heart "
            "rate and the force of contraction, and reducing renin release."
        ),
        "therapeutic_uses": [
            "Hypertension",
            "Angina",
            "Reducing cardiovascular risk after myocardial infarction",
            "Chronic heart failure (with specific extended-release products)",
        ],
        "adverse_effects": [
            "Dizziness or light-headedness",
            "Tiredness",
            "Slow heart rate",
            "Cold hands and feet",
        ],
        "precautions": [
            "Abrupt withdrawal can worsen angina or trigger cardiac events; "
            "stopping should be clinician-directed.",
            "Use caution with bradycardia, heart block, or decompensated "
            "heart failure.",
            "Beta-1 selectivity is not absolute, so caution is needed in "
            "asthma or other bronchospastic disease.",
            "May mask warning signs of hypoglycemia, such as a fast heartbeat, "
            "in people with diabetes.",
        ],
        "clinical_pearls": [
            "Metoprolol is lipophilic and mainly cleared by liver metabolism "
            "(CYP2D6), whereas atenolol is hydrophilic and cleared by the "
            "kidneys.",
            "Metoprolol tartrate (immediate release) and metoprolol succinate "
            "(extended release) are different products and are not simply "
            "interchangeable.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Metoprolol Drug Information",
                "url": "https://medlineplus.gov/druginfo/meds/a682864.html",
            },
            {
                "title": "DailyMed: Metoprolol product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=metoprolol",
            },
        ],
    },
    # VERIFY: prodrug / CYP2C19; omeprazole interaction; TTP wording;
    # dual antiplatelet use after stents.
    {
        "generic_name": "Clopidogrel",
        "aliases": [],
        "class_name": "P2Y12 receptor antagonist (thienopyridine antiplatelet)",
        "mechanism": (
            "A prodrug: after activation in the liver (mainly by CYP2C19), "
            "its active metabolite irreversibly blocks the platelet P2Y12 "
            "ADP receptor, reducing platelet activation and aggregation."
        ),
        "therapeutic_uses": [
            "Reducing the risk of heart attack and stroke in selected "
            "patients with recent heart attack, recent stroke, or peripheral "
            "arterial disease",
            "Acute coronary syndrome",
            "After coronary stent placement, usually together with aspirin "
            "(dual antiplatelet therapy)",
        ],
        "adverse_effects": [
            "Bleeding and easy bruising",
            "Diarrhea or stomach pain",
            "Skin rash or itching",
            "Rarely, thrombotic thrombocytopenic purpura (TTP)",
        ],
        "precautions": [
            "Bleeding risk is higher with recent bleeding, ulcers, surgery, or "
            "other medicines that affect bleeding, such as NSAIDs and "
            "anticoagulants.",
            "Stopping early can raise the risk of heart attack or stroke; "
            "changes should be clinician-directed.",
            "Some people convert clopidogrel to its active form poorly "
            "(CYP2C19 variants) and get less benefit.",
            "Some acid-reducing medicines, notably omeprazole and "
            "esomeprazole, can reduce its activation; check current guidance.",
        ],
        "clinical_pearls": [
            "Clopidogrel and aspirin both have irreversible antiplatelet "
            "effects, but they act on different targets (P2Y12 vs COX-1).",
            "Because clopidogrel is a prodrug that needs CYP2C19, genetics "
            "and CYP2C19-inhibiting drugs can change how well it works.",
        ],
        "references": [
            {
                "title": "MedlinePlus: Clopidogrel Drug Information",
                "url": "https://medlineplus.gov/druginfo/meds/a601040.html",
            },
            {
                "title": "DailyMed: Clopidogrel product labels",
                "url": "https://dailymed.nlm.nih.gov/dailymed/search.cfm?query=clopidogrel",
            },
        ],
    },
]
