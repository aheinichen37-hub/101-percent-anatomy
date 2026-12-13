"""Unit 19 content: the heart. Data only."""
from _kit import E

E("ch19-anat", """
Mediastinum || Middle chest space between the lungs that holds the heart. || Also holds the trachea, esophagus and great vessels.
Pericardium || Two-layer sac around the heart. || Fluid inside lets the heart beat without friction.
Fibrous pericardium || Tough outer bag of the pericardium. || Anchors the heart and keeps it from overfilling.
Epicardium || Outermost layer of the heart wall. || Also the visceral pericardium. || conf: endocardium=The endocardium lines the inside.
Myocardium || Heart muscle layer. || Myo = muscle. Thickest in the left ventricle.
Endocardium || Smooth lining inside the heart chambers. || Continuous with blood vessel lining. || conf: epicardium=The epicardium is the outer layer.
Right atrium || Chamber that receives blood returning from the body. || Through the venae cavae. || conf: leftatrium=The left atrium receives blood from the lungs.
Right ventricle || Chamber that pumps blood to the lungs. || Thinner wall; low-pressure lung circuit. || conf: leftventricle=The left ventricle pumps to the body.
Left atrium || Chamber that receives oxygen-rich blood from the lungs. || Through the pulmonary veins. || conf: rightatrium=The right atrium receives blood from the body.
Left ventricle || Thick-walled chamber that pumps blood to the body. || Works hardest, so its wall is about three times thicker. || conf: rightventricle=The right ventricle pumps to the lungs.
Interventricular septum || Wall dividing the left and right ventricles. || Carries the bundle branches.
Tricuspid valve || Right atrioventricular valve. || Three flaps. Try before you buy: tricuspid before bicuspid. || conf: mitralvalve=The mitral valve is on the left side.
Mitral valve || Left atrioventricular valve. || Also called bicuspid; two flaps like a bishop's mitre. || conf: tricuspidvalve=The tricuspid valve is on the right side.
Pulmonary valve || Exit valve from the right ventricle. || A semilunar valve. || conf: aorticvalve=The aortic valve is the exit from the left ventricle.
Aortic valve || Exit valve from the left ventricle. || A semilunar valve. || conf: pulmonaryvalve=The pulmonary valve exits the right ventricle.
Chordae tendineae || Cords holding the AV valve flaps. || 'Heart strings' that stop the flaps from inverting.
Papillary muscles || Ventricle muscles that tighten the heart strings. || They contract with the ventricle.
Pulmonary trunk || Vessel from the right ventricle to the lungs. || Splits into the pulmonary arteries; carries low-oxygen blood.
Aorta || Main artery out of the left ventricle. || The largest artery in the body.
Superior vena cava || Big vein bringing blood from the head and arms. || Enters the right atrium. || conf: inferiorvenacava=The inferior vena cava brings blood from the lower body.
Inferior vena cava || Big vein bringing blood from the legs and abdomen. || Enters the right atrium. || conf: superiorvenacava=The superior vena cava brings blood from the upper body.
Coronary arteries || Arteries that feed the heart muscle itself. || Branch off the aorta right above the aortic valve.
Coronary sinus || Vein that drains the heart wall into the right atrium. || On the back of the heart.
Foramen ovale || Fetal hole between the two atria. || Lets blood skip the lungs before birth. || conf: fossaovalis=The fossa ovalis is the dent left after it closes.
Fossa ovalis || Dent in the adult atrial wall where the fetal hole closed. || Remnant of the foramen ovale. || conf: foramenovale=The foramen ovale is the open fetal hole.
""")

E("ch19-cond", """
Sinoatrial node || Natural pacemaker in the right atrium. || Sets about 60-100 beats per minute. || conf: atrioventricularnode=The AV node delays the signal.
Atrioventricular node || Node that delays the signal so the atria finish emptying. || About 0.1 second delay. || conf: sinoatrialnode=The SA node is the pacemaker.
Atrioventricular bundle || Bundle that carries the signal into the septum. || Also called the bundle of His.
Bundle branches || Left and right paths down the septum. || Carry the signal toward the apex.
Purkinje fibers || Fibers that spread the signal through the ventricle walls. || Make the ventricles squeeze from the apex up.
Electrocardiogram || Tracing of the heart's electrical activity. || ECG or EKG.
P wave || Atria depolarizing. || First bump on the ECG. || conf: qrscomplex=The QRS is the ventricles depolarizing.
QRS complex || Ventricles depolarizing. || Big spike; hides atrial repolarization. || conf: pwave=The P wave is the atria. ; twave=The T wave is ventricles repolarizing.
T wave || Ventricles repolarizing. || The last wave of a beat. || conf: qrscomplex=The QRS is ventricles depolarizing.
Arrhythmia || Irregular heart rhythm. || A = without, rhythm.
Heart block || Signals failing to pass from atria to ventricles. || Often at the AV node; may need a pacemaker.
Ventricular fibrillation || Chaotic quivering of the ventricles with no pumping. || Cardiac arrest; needs a shock fast.
Defibrillator || Device that shocks the heart back to a normal rhythm. || AEDs are in gyms and schools.
Prepotential depolarization || Slow automatic drift to threshold in pacemaker cells. || Why the heart beats on its own (autorhythmicity).
""")

E("ch19-cyc", """
Cardiac cycle || One full heartbeat: contraction then relaxation. || About 0.8 seconds at 75 beats per minute.
Systole || Squeezing phase of a chamber. || The top blood pressure number. || conf: diastole=Diastole is the relaxation phase.
Diastole || Relaxing and filling phase of a chamber. || The bottom blood pressure number. || conf: systole=Systole is contraction.
Isovolumic contraction || Ventricles squeezing while every valve is shut. || Iso = same, volumic = volume. Pressure climbs. || conf: isovolumicrelaxation=Isovolumic relaxation is the ventricles relaxing with valves shut.
Ventricular ejection || Blood rushing out as the semilunar valves open. || Happens once ventricle pressure beats artery pressure.
Isovolumic relaxation || Ventricles relaxing while every valve is shut. || Right after the semilunar valves close. || conf: isovolumiccontraction=Isovolumic contraction is squeezing with valves shut.
End diastolic volume || Blood in the ventricle when it's full. || EDV, about 130 mL at rest. || conf: endsystolicvolume=ESV is what's left after contraction.
End systolic volume || Blood left in the ventricle after it squeezes. || ESV, about 50-60 mL at rest. || conf: enddiastolicvolume=EDV is the full volume.
Lub || First heart sound. || S1: the AV valves closing as the ventricles start to squeeze. || conf: dub=Dub is the semilunar valves closing.
Dub || Second heart sound. || S2: the semilunar valves closing. || conf: lub=Lub is the AV valves closing.
Heart murmur || Whooshing heart sound from rough blood flow. || Often a leaky or stiff valve.
Auscultation || Listening to the body with a stethoscope. || Used for heart, lung and bowel sounds.
""")

E("ch19-phys", """
Cardiac output || Blood pumped per minute by one ventricle. || CO = HR × SV; about 5 L/min at rest.
Stroke volume || Blood pumped in one beat. || SV = EDV − ESV; about 70 mL at rest.
Heart rate || Beats per minute. || Resting adult: 60-100.
Cardiac reserve || Gap between resting and maximum cardiac output. || Trained athletes have a big reserve.
Preload || How much the ventricle is stretched before it squeezes. || Mostly set by venous return. || conf: afterload=Afterload is the pressure the ventricle pushes against.
Afterload || Pressure the ventricle must beat to open its valve. || High blood pressure raises afterload. || conf: preload=Preload is the stretch before contraction.
Contractility || Squeezing strength not caused by stretch. || Raised by epinephrine and calcium.
Frank-Starling mechanism || More filling stretch means a stronger squeeze. || Keeps both sides pumping the same amount.
Ejection fraction || Share of the filled ventricle pumped out each beat. || SV ÷ EDV; normal about 55-70%.
Positive inotropic factor || Something that raises contractility. || Epinephrine, calcium, digoxin. || conf: negativeinotropicfactor=Negative inotropes lower contractility.
Negative inotropic factor || Something that lowers contractility. || Some calcium blockers and acidosis. || conf: positiveinotropicfactor=Positive inotropes raise contractility.
Tachycardia || Resting heart rate over 100. || Tachy = fast. || conf: bradycardia=Bradycardia is under 60.
Bradycardia || Resting heart rate under 60. || Brady = slow; normal in trained athletes. || conf: tachycardia=Tachycardia is over 100.
Cardiovascular centers || Medulla areas that set heart rate. || Cardioaccelerator and cardioinhibitory centers.
Congestive heart failure || Heart can't keep up with the body's needs. || Fluid backs up into the lungs or legs.
Athlete's heart || Bigger, stronger heart from endurance training. || Bigger stroke volume, slower resting rate.
""")

NEW = {
    "ch19-phys": [
        "Athlete's heart | athletic heart | Enlarged, efficient heart from training, with a larger stroke volume and lower resting heart rate. | -",
    ],
}

APP = [
    dict(f="gym", s="A marathoner's resting heart rate is 42 bpm. Why is this normal for them?", a="Training raised their stroke volume, so fewer beats move the same blood",
         w=["Their SA node is damaged", "Their heart is failing", "They have heart block"], ex="Athlete's heart: bigger stroke volume, same cardiac output at a lower rate."),
    dict(f="gym", s="At rest, heart rate is 60 bpm and stroke volume is 80 mL. What is the cardiac output?", a="4.8 L/min",
         w=["140 mL/min", "0.75 L/min", "14 L/min"], ex="CO = HR × SV = 60 × 80 mL = 4,800 mL/min."),
    dict(f="gym", s="During exercise more blood returns to the heart, stretching the ventricle so it squeezes harder. What is this called?", a="Frank-Starling mechanism",
         w=["Afterload", "Heart block", "Isovolumic relaxation"], ex="More preload stretch gives a stronger contraction."),
    dict(f="gym", s="A teammate collapses during practice with no pulse. Their heart is in ventricular fibrillation. What device should be used right away?", a="Defibrillator (AED)",
         w=["Stethoscope", "Electrocardiogram only", "Blood pressure cuff"], ex="V-fib pumps no blood; an AED shock can restore rhythm."),
    dict(f="gym", s="Why does the left ventricle have a much thicker wall than the right?", a="It pumps against higher pressure out to the whole body",
         w=["It holds more blood", "It pumps to the lungs", "It contracts first"], ex="The systemic circuit has much higher pressure than the lung circuit."),
    dict(f="clinic", s="A patient's ECG shows P waves that aren't followed by QRS complexes. Where is the problem?", a="Conduction between the atria and ventricles (heart block)",
         w=["The SA node stopped firing", "The ventricles repolarize too fast", "The mitral valve is leaking"], ex="P waves without QRS mean the AV signal isn't getting through."),
    dict(f="clinic", s="A doctor hears a whoosh between 'lub' and 'dub'. What could cause it?", a="A faulty valve causing turbulent flow (murmur)",
         w=["Normal valve closing", "The SA node firing", "Heart block"], ex="Murmurs come from rough flow, often leaky or stiff valves."),
    dict(f="clinic", s="A heart attack blocks blood to the heart muscle. Which vessels are blocked?", a="Coronary arteries",
         w=["Pulmonary veins", "Venae cavae", "Coronary sinus"], ex="Coronary arteries feed the myocardium."),
    dict(f="clinic", s="Chronic high blood pressure makes the left ventricle work harder to open the aortic valve. What has increased?", a="Afterload",
         w=["Preload", "Ejection fraction", "Heart rate reserve"], ex="Afterload is the pressure the ventricle must overcome."),
    dict(f="clinic", s="A patient's ejection fraction is 30%. What does this mean?", a="The left ventricle pumps out much less than normal each beat",
         w=["The heart rate is 30 bpm", "Only 30% of valves work", "It's a normal value"], ex="Normal EF is about 55-70%; 30% suggests heart failure."),
]

ORD = [
    dict(q="Follow the heart's electrical signal.", seq=["SA node", "AV node", "AV bundle", "Bundle branches", "Purkinje fibers"], ex="Pacemaker, delay, bundle, branches, spread through ventricles."),
    dict(q="Follow blood through the right side of the heart to the lungs.", seq=["Venae cavae", "Right atrium", "Tricuspid valve", "Right ventricle", "Pulmonary valve", "Pulmonary trunk"], ex="Body blood in, through the right side, out to the lungs."),
    dict(q="Follow blood from the lungs through the left side of the heart.", seq=["Pulmonary veins", "Left atrium", "Mitral valve", "Left ventricle", "Aortic valve", "Aorta"], ex="Oxygen-rich blood in, through the left side, out to the body."),
    dict(q="Put the ECG waves of one beat in order.", seq=["P wave", "QRS complex", "T wave"], ex="Atria depolarize, ventricles depolarize, ventricles repolarize."),
    dict(q="Put the ventricle phases of the cardiac cycle in order, starting after filling.", seq=["Isovolumic contraction", "Ventricular ejection", "Isovolumic relaxation", "Ventricular filling"], ex="Squeeze with valves shut, eject, relax with valves shut, fill."),
]
