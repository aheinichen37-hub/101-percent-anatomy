"""Unit 1 content: anatomical terminology, homeostasis. Data only; tools/rework/build.py writes it."""
from _kit import X, x

R = "ch1-reg"
x(R, "Anatomical position", ["Standing tall, facing forward, feet together, arms down with palms forward.", "The reference posture every directional term assumes."],
  "All directions (left, right, above, below) are described as if the body stands this way.", conf={"supine": "Supine is lying face up. This is the standing reference posture."})
x(R, "Prone", ["Body position lying on the stomach."], "Prone: think 'on your belly, nose to the ground'.", conf={"supine": "Supine is face up. Prone is face down."})
x(R, "Supine", ["Body position lying on the back."], "Supine has 'up' in it: face up.", conf={"prone": "Prone is face down. Supine is face up."})
x(R, "Cephalic", ["Region name for the whole head."], "Cephal- = head (as in encephalitis, brain swelling).", conf={"cranial": "Cranial is only the part around the brain. Cephalic is the whole head."})
x(R, "Cranial", ["Region of the head around the brain."], "Cranium = skull. Cephalic is the whole head; cranial is the brain case.", conf={"cephalic": "Cephalic is the whole head. Name just the brain-case part."})
x(R, "Facial", ["Region name for the face."], "Facial = face.")
x(R, "Frontal", ["Region name for the forehead."], "Frontal = front of the head, over the frontal bone.")
x(R, "Orbital", ["Region name for the eye area."], "Orbit = eye socket.", conf={"otic": "Otic is the ear. Orbital is the eye."})
x(R, "Otic", ["Region name for the ear."], "Ot- = ear (otitis = ear infection).", conf={"orbital": "Orbital is the eye. Otic is the ear."})
x(R, "Nasal", ["Region name for the nose."], "Nasus = nose.")
x(R, "Buccal", ["Region name for the cheek."], "Bucca = cheek; a buccal swab rubs the inside of the cheek.", conf={"oral": "Oral is the mouth. Buccal is the cheek."})
x(R, "Oral", ["Region name for the mouth."], "Os, oris = mouth.", conf={"buccal": "Buccal is the cheek. Oral is the mouth."})
x(R, "Mental", ["Region name for the chin."], "Mentum = chin (not the mind).")
x(R, "Occipital", ["Region name for the back of the head."], "Occiput = back of the head.")
x(R, "Cervical", ["Region name for the neck."], "Cervix = neck; cervical vertebrae are the neck bones.")
x(R, "Thoracic", ["Region name for the chest."], "Thorax = chest.", conf={"sternal": "Sternal is just the breastbone. Thoracic is the whole chest."})
x(R, "Sternal", ["Region over the breastbone."], "Sternum = breastbone.", conf={"thoracic": "Thoracic is the whole chest. Name just the breastbone area."})
x(R, "Mammary", ["Region name for the breast."], "Mamma = breast; mammals nurse their young.")
x(R, "Axillary", ["Region name for the armpit."], "Axilla = armpit; axillary temperature is taken there.")
x(R, "Acromial", ["Region at the very top point of the shoulder."], "Acromion = the bony tip of the shoulder.", conf={"scapular": "Scapular is the shoulder blade on the back. Acromial is the shoulder's tip."})
x(R, "Scapular", ["Region over the shoulder blade."], "Scapula = shoulder blade.", conf={"acromial": "Acromial is the shoulder's tip. Scapular is the shoulder blade."})
x(R, "Brachial", ["Region of the upper arm."], "Brachium = arm (shoulder to elbow); the biceps brachii lives here.", conf={"antebrachial": "Ante- means before: antebrachial is the forearm. Brachial is the upper arm."})
x(R, "Antecubital", ["Region at the front of the elbow, where blood is often drawn."], "Ante = in front of, cubitus = elbow.", conf={"olecranal": "Olecranal is the back of the elbow. Antecubital is the front."})
x(R, "Olecranal", ["Region at the back of the elbow."], "The olecranon is the elbow's bony point.", conf={"antecubital": "Antecubital is the front of the elbow. Olecranal is the back."})
x(R, "Antebrachial", ["Region of the forearm."], "Ante- (before) + brachium (arm): the part beyond the upper arm.", conf={"brachial": "Brachial is the upper arm. Antebrachial is the forearm."})
x(R, "Carpal", ["Region name for the wrist."], "Carpus = wrist; carpal tunnel is in the wrist.", conf={"tarsal": "Tarsal is the ankle. Carpal is the wrist."})
x(R, "Palmar", ["Region name for the palm."], "Palmar = palm.", conf={"plantar": "Plantar is the sole of the foot. Palmar is the palm."})
x(R, "Digital", ["Region name for the fingers or toes."], "Digit = finger or toe.")
x(R, "Pollex", ["Region name for the thumb."], "Pollex = thumb; hallux is the big toe.", conf={"hallux": "Hallux is the big toe. Pollex is the thumb."})
x(R, "Abdominal", ["Region name for the belly between the ribs and hips."], "Abdomen = belly.")
x(R, "Umbilical", ["Region name for the belly button."], "Umbilicus = navel.")
x(R, "Lumbar", ["Region name for the lower back."], "Lumbus = loin; lumbar vertebrae are the low-back bones.", conf={"sacral": "Sacral is lower, between the hips. Lumbar is the low back above it."})
x(R, "Sacral", ["Region between the hips over the sacrum."], "It sits over the sacrum, below the lumbar region.", conf={"lumbar": "Lumbar is the low back above it. Sacral is between the hips."})
x(R, "Gluteal", ["Region name for the buttock."], "Gloutos = buttock; the gluteus maximus is here.", conf={"coxal": "Coxal is the hip at the side. Gluteal is the buttock."})
x(R, "Coxal", ["Region name for the hip."], "Coxa = hip; the hip bone is the os coxae.", conf={"gluteal": "Gluteal is the buttock. Coxal is the hip."})
x(R, "Inguinal", ["Region name for the groin."], "Inguen = groin; an inguinal hernia bulges here.")
x(R, "Pubic", ["Region over the front of the pelvis where the genitals are."], "Over the pubis, the front of the pelvis.")
x(R, "Femoral", ["Region name for the thigh."], "Femur = thigh bone.")
x(R, "Patellar", ["Region at the front of the knee."], "Patella = kneecap.", conf={"popliteal": "Popliteal is the back of the knee. Patellar is the front."})
x(R, "Popliteal", ["Region at the back of the knee."], "Poples = ham, the back of the knee.", conf={"patellar": "Patellar is the front of the knee. Popliteal is the back."})
x(R, "Crural", ["Region name for the shin."], "Crus = leg (the part below the knee).", conf={"sural": "Sural is the calf at the back. Crural is the shin at the front."})
x(R, "Sural", ["Region name for the calf."], "Sura = calf.", conf={"crural": "Crural is the shin at the front. Sural is the calf."})
x(R, "Tarsal", ["Region name for the ankle."], "Tarsus = ankle.", conf={"carpal": "Carpal is the wrist. Tarsal is the ankle."})
x(R, "Pedal", ["Region name for the foot."], "Ped- = foot (pedal, pedestrian).")
x(R, "Calcaneal", ["Region name for the heel."], "Calcaneus = heel bone.")
x(R, "Plantar", ["Region name for the sole."], "Plantar = sole; plantar fasciitis is heel and sole pain.", conf={"palmar": "Palmar is the palm. Plantar is the sole."})
x(R, "Hallux", ["Region name for the big toe."], "Hallux = great toe; pollex is the thumb.", conf={"pollex": "Pollex is the thumb. Hallux is the big toe."})
x(R, "Manual", ["Region name for the hand."], "Manus = hand (manual labor = hand work).")
x(R, "Fibular", ["Region on the outer side of the leg below the knee."], "It lies over the fibula, the thin lateral leg bone.", acc=["peroneal"])
x(R, "Vertebral", ["Region along the spine of the back."], "Over the vertebral column.")
x(R, "Pelvic", ["Region name for the pelvis."], "Pelvis = basin, the bowl of the hip bones.")

Dr = "ch1-dir"
x(Dr, "Anterior", ["Toward the belly side of the body."], "Ante = before: in anatomical position the front leads.", conf={"posterior": "Posterior is toward the back. Anterior is toward the front."})
x(Dr, "Posterior", ["Toward the back side of the body."], "Post = behind.", conf={"anterior": "Anterior is toward the front. Posterior is toward the back."})
x(Dr, "Superior", ["Toward the top of the head."], "Superior = higher.", conf={"inferior": "Inferior is lower. Superior is higher."})
x(Dr, "Inferior", ["Toward the feet; lower."], "Inferior = lower.", conf={"superior": "Superior is higher. Inferior is lower."})
x(Dr, "Medial", ["Closer to the body's center line."], "Medial = toward the middle.", conf={"lateral": "Lateral is toward the side. Medial is toward the middle."})
x(Dr, "Lateral", ["Farther from the body's center line."], "Lateral = side (think of a lateral pass to the side).", conf={"medial": "Medial is toward the middle. Lateral is toward the side."})
x(Dr, "Proximal", ["Nearer to where a limb joins the trunk."], "Proximal = proximity: close to the attachment.", conf={"distal": "Distal is farther from the attachment. Proximal is closer."})
x(Dr, "Distal", ["Farther from where a limb joins the trunk."], "Distal = distant from the attachment.", conf={"proximal": "Proximal is closer to the attachment. Distal is farther."})
x(Dr, "Superficial", ["Nearer to the skin."], "Superficial = on the surface.", conf={"deep": "Deep is farther from the surface. Superficial is closer."})
x(Dr, "Deep", ["Farther in from the skin."], "Deep = away from the surface.", conf={"superficial": "Superficial is toward the surface. Deep is farther in."})
x("@ch1-dir-10", v=["The feet are ___ to the knees.", "The mouth is ___ to the nose."], ex="Inferior means closer to the feet in anatomical position.")
x("@ch1-dir-11", v=["The heart is ___ to the lungs.", "The nose is ___ to the eyes."], ex="Medial means closer to the body's midline.")
x("@ch1-dir-12", v=["The head is ___ to the neck.", "The chest is ___ to the abdomen."], ex="Superior means closer to the head.")
x("@ch1-dir-13", v=["The spine is ___ to the sternum.", "The heel is ___ to the toes."], ex="Posterior means toward the back.")
x("@ch1-dir-14", v=["The fingers are ___ to the wrist.", "The ankle is ___ to the knee."], ex="Distal means farther from the limb's attachment to the trunk.")
x("@ch1-dir-15", v=["The shoulder is ___ to the elbow.", "The hip is ___ to the knee."], ex="Proximal means closer to the limb's attachment to the trunk.")
x("@ch1-dir-16", v=["The skin is ___ to the bones.", "The ribs are ___ to the lungs."], ex="Superficial means closer to the body surface.")
x("@ch1-dir-17", v=["The bones are ___ to the skin.", "The heart is ___ to the sternum."], ex="Deep means farther from the body surface.")
x("@ch1-dir-18", v=["The navel is ___ to the spine.", "The kneecap is ___ to the back of the knee."], ex="Anterior means toward the front.")
x("@ch1-dir-19", v=["The thumb is ___ to the pinky in anatomical position.", "The arms are ___ to the chest."], ex="Lateral means farther from the midline. Palms face forward, so the thumb is on the outside.")
x("@ch1-dir-20", v=["The eyes are ___ to the mouth.", "The neck is ___ to the chest."], ex="Superior means closer to the head.")
x(Dr, "Ipsilateral", ["On the same side of the body as another structure."], "Ipsi = same. The right arm and right leg are ipsilateral.", conf={"contralateral": "Contra = opposite. Ipsilateral is the same side."})
x(Dr, "Contralateral", ["On the opposite side of the body from another structure."], "Contra = against. The left brain controls the contralateral (right) side of the body.", conf={"ipsilateral": "Ipsi = same side. Contralateral is the opposite side."})
x(Dr, "Intermediate", ["Between a more medial and a more lateral structure."], "The collarbone is intermediate between the sternum and the shoulder.")

P = "ch1-pl"
x(P, "Sagittal plane", ["Vertical slice that splits the body into left and right parts."], "Forward and backward movements (squats, curls, running) happen in this plane.",
  conf={"frontalplane": "The frontal plane splits front from back. This one splits left from right."})
x(P, "Midsagittal plane", ["Left-right split right down the middle, into equal halves."], "Mid = middle; also called the median plane.", conf={"parasagittalplane": "Para- means beside: off center. Name the one exactly in the middle."})
x(P, "Parasagittal plane", ["Left-right split off to one side, making unequal parts."], "Para = beside: beside the midline.", conf={"midsagittalplane": "Midsagittal is exactly in the middle. This one is off to the side."})
x(P, "Frontal plane", ["Vertical slice that separates the front of the body from the back.", "Plane of jumping jacks and side raises."], "Also called the coronal plane. Side-to-side movements happen here.",
  conf={"sagittalplane": "The sagittal plane splits left from right. This one splits front from back."})
x(P, "Transverse plane", ["Horizontal slice that separates upper from lower body.", "Plane of twisting and rotation."], "Also called the horizontal plane. Rotations (twists, swings) happen here.")
x("@ch1-pl-5", v=["MRI and CT 'slices' that show the body as if cut across like a loaf of bread."], ex="A cross section is a transverse (horizontal) cut.")

C = "ch1-cav"
x(C, "Dorsal cavity", ["The back-side body cavity that protects the brain and spinal cord."], "Dorsal = back. It holds the cranial cavity and vertebral canal.", conf={"ventralcavity": "The ventral cavity is the front one. The dorsal cavity holds the brain and cord."})
x(C, "Cranial cavity", ["Space inside the skull that holds the brain."], "Part of the dorsal cavity.", close={"cranial": "Close. You named the region. Which body cavity is it?"},
  conf={"vertebralcanal": "That holds the spinal cord. This cavity holds the brain."})
x(C, "Vertebral canal", ["Space running through the vertebrae that holds the spinal cord."], "Part of the dorsal cavity, continuous with the cranial cavity.", conf={"cranialcavity": "That holds the brain. This one holds the spinal cord."})
x(C, "Ventral cavity", ["The large front-side body cavity that holds the chest and belly organs."], "Ventral = belly side. It splits into thoracic and abdominopelvic cavities.", conf={"dorsalcavity": "The dorsal cavity holds the brain and cord. This is the front one."})
x(C, "Thoracic cavity", ["Chest cavity, above the diaphragm."], "Holds the lungs, heart and mediastinum.", close={"thoracic": "Close. You named the region. Which body cavity is it?"},
  conf={"abdominopelviccavity": "That's below the diaphragm. This one is the chest."})
x(C, "Abdominopelvic cavity", ["Cavity below the diaphragm."], "Abdominal cavity on top, pelvic cavity below, with no wall between them.", conf={"abdominalcavity": "That's only the upper part. Name the whole cavity below the diaphragm."})
x(C, "Diaphragm", ["Dome-shaped breathing muscle that forms the floor of the chest cavity."], "It contracts and flattens to pull air into the lungs.")
x(C, "Pleural cavity", ["Small cavity around each lung."], "Pleura = side, rib: these cavities lie at the sides of the chest.", conf={"pericardialcavity": "That surrounds the heart. This surrounds a lung."})
x(C, "Pericardial cavity", ["Small cavity around the heart."], "Peri = around, cardi = heart.", conf={"pleuralcavity": "That surrounds a lung. This surrounds the heart.", "mediastinum": "The mediastinum is the whole middle region. Name the cavity right around the heart."})
x(C, "Mediastinum", ["Middle region of the chest between the two pleural cavities."], "Holds the heart, great vessels, trachea, esophagus and thymus.")
x(C, "Abdominal cavity", ["Upper part of the abdominopelvic cavity with the stomach, liver and intestines."], "Upper part of the abdominopelvic cavity.", close={"abdominal": "Close. You named the region. Which body cavity is it?"},
  conf={"pelviccavity": "The pelvic cavity is the lower part. This is the upper part."})
x(C, "Pelvic cavity", ["Lowest part of the cavity below the diaphragm, inside the bowl of the hips."], "Holds the bladder, rectum and reproductive organs.", close={"pelvic": "Close. You named the region. Which body cavity is it?"},
  conf={"abdominalcavity": "That's the upper part. This is the lower part inside the hips."})
x(C, "Meninges", ["Protective membranes that wrap the brain and spinal cord."], "Meningitis is inflammation of these membranes.")

A = "ch1-abd"
x(A, "Right upper quadrant", ["Quadrant above the navel on the patient's right side.", "Quadrant where gallbladder pain is felt."], "Patient's right, so it appears on your left when you face them.", conf={"leftupperquadrant": "Check the side: the liver and gallbladder are on the patient's right."})
x(A, "Left upper quadrant", ["Quadrant above the navel on the patient's left side."], "Stomach and spleen sit here.", conf={"rightupperquadrant": "Check the side: the stomach and spleen are on the patient's left."})
x(A, "Right lower quadrant", ["Quadrant below the navel on the patient's right side.", "Quadrant where appendicitis pain settles."], "The appendix hangs off the large intestine on the lower right.", conf={"leftlowerquadrant": "Check the side: the appendix is on the patient's right."})
x(A, "Left lower quadrant", ["Quadrant below the navel on the patient's left side."], "The sigmoid colon curves here before the rectum.", conf={"rightlowerquadrant": "Check the side: the sigmoid colon is on the patient's left."})
x(A, "Right hypochondriac region", ["Upper-right region of the nine, under the ribs; holds most of the liver."], "Hypo = below, chondr = cartilage: under the rib cartilages.", close={"hypochondriac": "Close. Right or left?", "hypochondriacregion": "Close. Right or left?"})
x(A, "Epigastric region", ["Upper-middle region of the nine, over the stomach."], "Epi = above, gastric = stomach.")
x(A, "Left hypochondriac region", ["Upper-left region of the nine, under the ribs; holds the spleen."], "Under the left rib cartilages.", close={"hypochondriac": "Close. Right or left?", "hypochondriacregion": "Close. Right or left?"})
x(A, "Right lumbar region", ["Middle-right region of the nine, at the level of the navel."], "Lumbar = loin, the side of the waist.", close={"lumbar": "Close. Right or left?", "lumbarregion": "Close. Right or left?"})
x(A, "Umbilical region", ["Center region of the nine."], "Umbilicus = navel.", close={"umbilical": "Close. Give the full region name."})
x(A, "Left lumbar region", ["Middle-left region of the nine, at the level of the navel."], "Lumbar = loin, the side of the waist.", close={"lumbar": "Close. Right or left?", "lumbarregion": "Close. Right or left?"})
x(A, "Right iliac region", ["Lower-right region of the nine; holds the appendix."], "Over the iliac bone of the hip; also called inguinal.", close={"iliac": "Close. Right or left?", "iliacregion": "Close. Right or left?"})
x(A, "Hypogastric region", ["Lower-middle region of the nine, over the bladder."], "Hypo = below the stomach.", conf={"epigastricregion": "Epi = above the stomach. Hypo = below it."})
x(A, "Left iliac region", ["Lower-left region of the nine."], "Over the left iliac bone; also called inguinal.", close={"iliac": "Close. Right or left?", "iliacregion": "Close. Right or left?"})

S = "ch1-ser"
x(S, "Serous membrane", ["Two-layer slippery membrane that lines the ventral cavity and covers its organs."], "Like a fist pushed into a balloon: the organ sits in a fold of one membrane.")
x(S, "Parietal layer", ["Layer of a serous membrane on the cavity wall."], "Paries = wall.", conf={"viscerallayer": "Visceral covers the organ. Parietal lines the wall."})
x(S, "Visceral layer", ["Layer of a serous membrane on an organ's surface."], "Viscera = organs.", conf={"parietallayer": "Parietal lines the wall. Visceral covers the organ."})
x(S, "Serous fluid", ["Watery fluid between the layers of a serous membrane."], "It lets organs like the beating heart and the lungs glide without friction.")
x(S, "Pleura", ["Serous membrane of the lungs."], "Pleurisy is inflamed pleura that rubs when you breathe.", conf={"pericardium": "That's around the heart. The pleura wraps the lungs."})
x(S, "Pericardium", ["Serous membrane of the heart."], "Peri = around, cardium = heart.", conf={"pleura": "That's around the lungs. The pericardium wraps the heart."})
x(S, "Peritoneum", ["Serous membrane of the abdominopelvic cavity."], "Peritonitis is inflammation of this membrane.")
x(S, "Parietal pleura", ["Pleural layer stuck to the chest wall."], "Parietal = wall layer.", conf={"visceralpleura": "Visceral pleura covers the lung itself. Parietal lines the chest wall."})
x(S, "Visceral peritoneum", ["Peritoneal layer stuck to the abdominal organs."], "Visceral = organ layer.", conf={"parietalperitoneum": "Parietal lines the abdominal wall. Visceral covers the organs."})
x(S, "Visceral pleura", ["Pleural layer covering the surface of each lung."], "Visceral = organ layer.", conf={"parietalpleura": "Parietal lines the chest wall. Visceral covers the lung."})
x(S, "Parietal pericardium", ["Outer serous layer of the sac around the heart."], "Parietal = wall layer of the heart's sac.", conf={"visceralpericardium": "Visceral covers the heart itself. Parietal is the outer sac layer."})
x(S, "Visceral pericardium", ["Serous layer on the heart's surface."], "Also called the epicardium.", conf={"parietalpericardium": "Parietal is the outer sac layer. Visceral covers the heart."}, acc=["epicardium"])
x(S, "Parietal peritoneum", ["Peritoneal layer lining the abdominal wall."], "Parietal = wall layer.", conf={"visceralperitoneum": "Visceral covers the organs. Parietal lines the wall."})

L = "ch1-lvl"
x(L, "Chemical level", ["Lowest level of organization: atoms and molecules."], "Everything is built from atoms bonded into molecules.")
x(L, "Cell", ["Smallest unit that can carry out life on its own."], "Cell theory: all living things are made of cells.")
x(L, "Tissue", ["Group of similar cells that share one job."], "Four types: epithelial, connective, muscle, nervous.", conf={"organ": "An organ is made of several tissue types. A tissue is one kind of cell group."})
x(L, "Organ", ["Structure built from two or more tissue types with a specific job."], "The stomach uses epithelial, muscle, connective and nervous tissue.", conf={"tissue": "A tissue is one kind of cell group. An organ combines several."})
x(L, "Organ system", ["Group of organs that work together, like the digestive system."], "The body has 11 organ systems.")
x(L, "Organism", ["Highest level of organization: a whole living being."], "All organ systems working together make one organism.")
x(L, "Anatomy", ["The study of what body structures are and where they are."], "Ana-tomy = cutting apart.", conf={"physiology": "Physiology is how parts work. Anatomy is their structure."})
x(L, "Physiology", ["The study of how body parts function."], "Physio = nature, function.", conf={"anatomy": "Anatomy is structure. Physiology is function."})
x(L, "Metabolism", ["Sum of anabolism and catabolism in the body."], "Metabolism = anabolism (building) + catabolism (breaking down).")
x(L, "Anabolism", ["Building complex molecules from simpler ones; uses energy."], "Anabolic steroids help build muscle: anabolism builds.", conf={"catabolism": "Catabolism breaks down. Anabolism builds up."})
x(L, "Catabolism", ["Breaking complex molecules into simpler ones; releases energy."], "Cata = down: breaking down.", conf={"anabolism": "Anabolism builds up. Catabolism breaks down."})
x(L, "Responsiveness", ["Ability to detect and react to a change, like pulling a hand off a hot stove."], "One of the characteristics of life.")
x(L, "Growth", ["Increase in body size from more or bigger cells."], "One of the characteristics of life.")

H = "ch1-home"
x(H, "Homeostasis", ["Steady internal balance the body keeps despite outside changes."], "Homeo = same, stasis = standing still. It's a dynamic balance, not a fixed one.")
x(H, "Set point", ["Target value for a body variable, like 37 °C."], "Feedback loops push a variable back toward its set point.")
x(H, "Normal range", ["Band of acceptable values a body variable moves within."], "Variables wobble around the set point inside this range.")
x(H, "Sensor", ["Feedback-loop part that detects a change, such as temperature nerve endings in the skin."], "Sensor detects, control center decides, effector acts.", conf={"effector": "The effector carries out the response. The sensor detects the change.", "controlcenter": "The control center decides. The sensor detects."})
x(H, "Control center", ["Feedback-loop part that decides the response, often the brain."], "Sensor detects, control center decides, effector acts.", conf={"effector": "The effector carries out the response. The control center decides on it."})
x(H, "Effector", ["Feedback-loop part that makes the change, like sweat glands or muscles."], "Sensor detects, control center decides, effector acts.", conf={"sensor": "The sensor detects. The effector acts.", "controlcenter": "The control center decides. The effector acts."})
x(H, "Negative feedback", ["Loop that pushes a variable back the opposite way, toward normal.", "Type of loop behind sweating when you're hot and shivering when you're cold."], "Most body loops are negative: they reverse the change.", conf={"positivefeedback": "Positive feedback makes the change bigger. This loop reverses it."})
x(H, "Positive feedback", ["Loop that amplifies a change until something ends it.", "Type of loop in childbirth contractions and blood clotting."], "Rare in the body; it needs an end point to stop it.", conf={"negativefeedback": "Negative feedback reverses a change. This loop amplifies it."})
x(H, "Stimulus", ["The change a sensor picks up, like a rise in body temperature."], "Stimulus → sensor → control center → effector → response.")
x(H, "Thermoregulation", ["Control of body temperature."], "Thermo = heat. A classic negative feedback loop.")
x(H, "Hypothalamus", ["Brain region that is the body's thermostat."], "It compares body temperature to the set point and signals sweat glands, vessels and muscles.")
x(H, "Vasodilation", ["Blood vessels in the skin widen to release heat."], "Dilate = widen. That's why skin flushes red during exercise.", conf={"vasoconstriction": "Vasoconstriction narrows vessels to keep heat in. Vasodilation widens them to lose heat."})
x(H, "Vasoconstriction", ["Blood vessels in the skin narrow to hold heat in."], "Constrict = squeeze. Fingers go pale in the cold.", conf={"vasodilation": "Vasodilation widens vessels to lose heat. Vasoconstriction narrows them."})
x(H, "Oxytocin", ["Hormone that drives stronger and stronger labor contractions."], "Stretch of the cervix → more oxytocin → stronger contractions → more stretch, until birth.")
x(H, "Blood clotting", ["Positive feedback where each activated platelet calls in more platelets."], "The loop ends once the clot seals the injury.")

NEW = {
    "ch1-reg": [
        "Manual | | Region: the hand. | -",
        "Fibular | peroneal | Region: the side of the leg, over the fibula. | -",
        "Vertebral | | Region: the spinal column. | -",
        "Pelvic | | Region: the pelvis. | -",
    ],
    "ch1-dir": [
        "Ipsilateral | | On the same side of the body. | -",
        "Contralateral | | On the opposite side of the body. | -",
        "Intermediate | | Between a more medial and a more lateral structure. | -",
    ],
    "ch1-cav": ["Meninges | meninx | Membranes that line the dorsal cavity and protect the brain and spinal cord. | -"],
    "ch1-ser": [
        "Visceral pleura | | Serous layer covering the surface of the lungs. | -",
        "Parietal pericardium | | Serous layer lining the inside of the fibrous sac around the heart. | -",
        "Visceral pericardium | epicardium | Serous layer covering the surface of the heart. | -",
        "Parietal peritoneum | | Serous layer lining the abdominopelvic wall. | -",
    ],
}

TERM = [
    {"id": "ch1-lvl", "name": "Levels of Organization & Life", "q": "Name the term.", "lines": [
        "Chemical level | chemical | Simplest level of organization: atoms and molecules.",
        "Cell | cells; cellular level | Smallest independently functioning unit of a living organism.",
        "Tissue | tissues; tissue level | Group of similar cells working together on one function.",
        "Organ | organs; organ level | Structure of two or more tissue types that performs a specific job.",
        "Organ system | organ systems; system | Group of organs working together on major body functions.",
        "Organism | organism level; organismal level | A whole living being; the highest level of organization.",
        "Anatomy | gross anatomy | Study of body structure.",
        "Physiology | | Study of how the body and its parts work.",
        "Metabolism | | All the chemical reactions in the body, both building up and breaking down.",
        "Anabolism | anabolic | Building larger molecules from smaller ones.",
        "Catabolism | catabolic | Breaking larger molecules into smaller ones, releasing energy.",
        "Responsiveness | response; irritability | Ability of an organism to sense and react to changes in its environment.",
        "Growth | | Increase in body size from more cells or larger cells.",
    ]},
    {"id": "ch1-home", "name": "Homeostasis & Feedback", "q": "Name the term.", "lines": [
        "Homeostasis | | Keeping the body's internal conditions steady within a narrow range.",
        "Set point | setpoint | The ideal value a body variable is held near, like 37 °C body temperature.",
        "Normal range | | The narrow band of values around a set point that the body allows.",
        "Sensor | receptor; sensors | Part of a feedback loop that detects a change in a variable.",
        "Control center | integrating center; control centre | Part of a feedback loop that compares a value to its set point and sends out a response.",
        "Effector | effectors | Organ or tissue that carries out the response in a feedback loop.",
        "Negative feedback | negative feedback loop | Loop that reverses a change, bringing a variable back toward its set point.",
        "Positive feedback | positive feedback loop | Loop that strengthens a change until an end point is reached.",
        "Stimulus | stimuli | A change in a variable that a sensor detects.",
        "Thermoregulation | | Keeping body temperature near its set point.",
        "Hypothalamus | | Brain region that acts as the control center for body temperature.",
        "Vasodilation | | Widening of blood vessels, which sends more blood to the skin to release heat.",
        "Vasoconstriction | | Narrowing of blood vessels, which keeps warm blood away from the skin.",
        "Oxytocin | | Hormone that strengthens uterine contractions in the positive feedback loop of childbirth.",
        "Blood clotting | clotting; coagulation | Positive feedback example in which activated platelets attract more platelets until a plug forms.",
    ]},
]

APP = [
    dict(f="clinic", s="A patient's pain starts around the navel, then settles low on their right side. Which quadrant should you check for appendicitis?",
         a="Right lower quadrant", w=["Left lower quadrant", "Right upper quadrant", "Left upper quadrant"], ex="The appendix sits in the right lower quadrant (right iliac region)."),
    dict(f="clinic", s="After a fatty meal, a patient has sharp pain under the right ribs where the gallbladder sits. Which of the nine regions is this?",
         a="Right hypochondriac region", w=["Epigastric region", "Left hypochondriac region", "Umbilical region"], ex="The liver and gallbladder lie mostly under the right rib cartilages: the right hypochondriac region."),
    dict(f="clinic", s="A nurse draws blood from the large vein on the front of the elbow. Which region is that?",
         a="Antecubital", w=["Olecranal", "Brachial", "Carpal"], ex="Antecubital is the front of the elbow; olecranal is the back."),
    dict(f="clinic", s="A patient is positioned face down on the table for spine surgery. What is this position called?",
         a="Prone", w=["Supine", "Anatomical position", "Lateral"], ex="Prone means lying face down; supine means face up."),
    dict(f="clinic", s="A radiologist scrolls through CT images that each show the body as a horizontal cross section. Which plane are the slices in?",
         a="Transverse plane", w=["Sagittal plane", "Frontal plane", "Midsagittal plane"], ex="Cross-sectional slices are cut in the transverse (horizontal) plane."),
    dict(f="clinic", s="With pleurisy, the membranes around the lungs are inflamed and rub painfully with each breath. What normally keeps them gliding smoothly?",
         a="Serous fluid", w=["Mediastinum", "Peritoneum", "Diaphragm"], ex="A thin layer of serous fluid between the visceral and parietal pleura stops friction."),
    dict(f="clinic", s="Fluid builds up around a patient's heart and squeezes it. Which space is filling?",
         a="Pericardial cavity", w=["Pleural cavity", "Abdominal cavity", "Vertebral canal"], ex="The pericardial cavity sits between the layers of the serous pericardium around the heart."),
    dict(f="clinic", s="For a spinal tap, the needle goes between low-back vertebrae to sample the fluid around the spinal cord. Which cavity is it entering?",
         a="Vertebral canal", w=["Pelvic cavity", "Abdominal cavity", "Cranial cavity"], ex="The spinal cord and its fluid sit in the vertebral canal, part of the dorsal cavity."),
    dict(f="clinic", s="During labor, cervical stretch releases oxytocin, which makes contractions stronger, which stretches the cervix more. What kind of loop is this?",
         a="Positive feedback", w=["Negative feedback", "A set point", "Homeostasis"], ex="Positive feedback amplifies a change until an end point, here the birth of the baby."),
    dict(f="clinic", s="A patient gets cold and starts to shiver. In this temperature loop, what role do the shivering skeletal muscles play?",
         a="Effector", w=["Sensor", "Control center", "Set point"], ex="The hypothalamus (control center) signals muscles (effectors) to shiver and make heat."),
    dict(f="gym", s="A client does a bodyweight squat, bending and straightening at the hips and knees. In which plane does the movement happen?",
         a="Sagittal plane", w=["Frontal plane", "Transverse plane", "Oblique plane"], ex="Forward-backward bending and straightening happens in the sagittal plane."),
    dict(f="gym", s="During jumping jacks, the arms and legs swing out to the sides and back. Which plane is that?",
         a="Frontal plane", w=["Sagittal plane", "Transverse plane", "Oblique plane"], ex="Side-to-side movement happens in the frontal (coronal) plane."),
    dict(f="gym", s="A golfer rotates the trunk through the swing. Which plane does the rotation happen in?",
         a="Transverse plane", w=["Sagittal plane", "Frontal plane", "Midsagittal plane"], ex="Twisting and rotation happen in the transverse (horizontal) plane."),
    dict(f="gym", s="During a hard run, body temperature rises and the client starts sweating, which cools them down. What kind of loop is this?",
         a="Negative feedback", w=["Positive feedback", "A change in set point", "No loop: sweating is voluntary"], ex="Sweating reverses the temperature rise, which makes it negative feedback."),
    dict(f="gym", s="Compared with the quadriceps, where are the hamstrings?",
         a="Posterior", w=["Anterior", "Medial", "Superior"], ex="The hamstrings are on the back (posterior) of the thigh; the quadriceps are on the front."),
    dict(f="gym", s="A client foam rolls the back of the lower leg after running. Which region is that?",
         a="Sural", w=["Crural", "Popliteal", "Femoral"], ex="Sural is the calf; crural is the shin; popliteal is the back of the knee."),
    dict(f="gym", s="A client points to pain at the very tip of the shoulder after overhead presses. Which region is that?",
         a="Acromial", w=["Scapular", "Axillary", "Brachial"], ex="Acromial is the shoulder's tip, over the acromion."),
]

ORD = [
    dict(q="Put the levels of organization in order from smallest to largest.", seq=["Chemical", "Cell", "Tissue", "Organ", "Organ system", "Organism"], ex="Atoms and molecules build cells, cells build tissues, tissues build organs, organs form systems, systems make the organism."),
    dict(q="Put the steps of a negative feedback loop in order.", seq=["A variable changes (stimulus)", "Sensor detects it", "Control center compares it to the set point", "Effector responds", "Variable returns toward the set point"], ex="Stimulus, sensor, control center, effector, back to normal."),
    dict(q="Put the arm regions in order from the shoulder to the fingertips.", seq=["Acromial", "Brachial", "Antecubital", "Antebrachial", "Carpal", "Palmar", "Digital"], ex="Shoulder tip, upper arm, front of elbow, forearm, wrist, palm, fingers."),
    dict(q="Put the leg regions in order from the hip to the foot.", seq=["Coxal", "Femoral", "Patellar", "Crural", "Tarsal", "Pedal"], ex="Hip, thigh, kneecap, shin, ankle, foot."),
    dict(q="Go from the lung's surface out to the chest wall.", seq=["Lung tissue", "Visceral pleura", "Pleural cavity with serous fluid", "Parietal pleura", "Chest wall"], ex="The visceral layer covers the lung, the parietal layer lines the wall, and serous fluid sits between them."),
]
