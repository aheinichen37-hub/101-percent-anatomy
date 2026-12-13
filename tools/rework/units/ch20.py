"""Unit 20 content: blood vessels and circulation. Data only."""
from _kit import E

E("ch20-str", """
Artery || Vessel that carries blood away from the heart. || A for away. Not always oxygen-rich. || conf: vein=Veins carry blood toward the heart.
Arteriole || Tiny artery that sets flow into capillaries. || The main site of resistance.
Capillary || Thinnest vessel, where gases and nutrients swap. || One cell thick.
Venule || Tiny vein that collects blood from capillaries. || Merge into veins.
Vein || Vessel that carries blood back to the heart. || Thin walls and low pressure. || conf: artery=Arteries carry blood away from the heart.
Tunica intima || Innermost vessel layer. || Endothelium on a thin base. || conf: tunicaexterna=The tunica externa is the outer layer.
Tunica media || Middle vessel layer of smooth muscle. || Thickest in arteries; changes vessel diameter.
Tunica externa || Outer connective tissue layer of a vessel. || Thickest in veins. || conf: tunicaintima=The tunica intima is the inner layer.
Endothelium || Simple squamous lining inside every vessel. || Also lines the heart (endocardium).
Elastic artery || Big stretchy artery near the heart. || Aorta; recoils to keep blood moving between beats.
Muscular artery || Medium artery that controls flow to organs. || Thick smooth muscle layer.
Continuous capillary || Capillary with an unbroken lining. || Most common; tightest form in the brain. || conf: fenestratedcapillary=Fenestrated capillaries have pores.
Fenestrated capillary || Capillary with pores for fast filtering. || In kidneys, intestines and glands. || conf: sinusoidcapillary=Sinusoids have large gaps.
Sinusoid capillary || Leakiest capillary with big gaps. || Liver, spleen, bone marrow; lets cells pass.
Precapillary sphincter || Muscle ring that opens or closes a capillary bed. || Sends blood where it's needed.
Venous valves || Flaps that keep vein blood from flowing backward. || Mostly in the limbs.
Skeletal muscle pump || Working muscles squeezing veins to push blood up. || Why cooling down by walking helps.
Varicose veins || Bulging, twisted veins from leaky valves. || Most often in the legs.
Vasa vasorum || Tiny vessels feeding big vessel walls. || 'Vessels of the vessels'.
""")

E("ch20-flow", """
Blood flow || How much blood moves through an area per minute. || Total flow equals cardiac output.
Blood pressure || Push of blood on vessel walls. || Measured in mmHg.
Systolic pressure || Peak artery pressure when the ventricles squeeze. || Top number, about 120. || conf: diastolicpressure=Diastolic is the bottom number.
Diastolic pressure || Lowest artery pressure when the ventricles relax. || Bottom number, about 80. || conf: systolicpressure=Systolic is the top number.
Pulse pressure || Systolic minus diastolic. || 120 − 80 = 40.
Mean arterial pressure || Average pressure pushing blood into tissues. || About diastolic + one third of pulse pressure.
Resistance || Anything that slows blood flow. || Vessel diameter, length and blood thickness.
Vessel diameter || Biggest factor in resistance. || Halving the radius raises resistance 16 times.
Viscosity || Thickness of blood. || Rises with more red cells or dehydration.
Vasoconstriction || Vessel narrowing. || Raises resistance and blood pressure. || conf: vasodilation=Vasodilation is widening.
Vasodilation || Vessel widening. || Lowers resistance; more flow to working muscle. || conf: vasoconstriction=Vasoconstriction is narrowing.
Compliance || How easily a vessel stretches. || Veins are very compliant and hold most blood.
Hypertension || Long-term high blood pressure. || 130/80 or higher. || conf: hypotension=Hypotension is low.
Hypotension || Low blood pressure. || Can cause dizziness on standing. || conf: hypertension=Hypertension is high.
Korotkoff sounds || Tapping sounds heard while taking blood pressure. || First sound = systolic; sounds stop = diastolic.
Sphygmomanometer || Blood pressure cuff. || Sphygmo = pulse.
""")

E("ch20-reg", """
Capillary exchange || Swapping materials between blood and tissues. || By diffusion, filtration and reabsorption.
Hydrostatic pressure || Fluid pressure that pushes outward. || In capillaries it pushes fluid into tissues.
Capillary hydrostatic pressure || Blood pressure pushing fluid out of capillaries. || Highest at the arterial end. || conf: bloodcolloidosmoticpressure=Colloid osmotic pressure pulls fluid back in.
Blood colloid osmotic pressure || Plasma protein pull that draws fluid back into capillaries. || Mostly albumin. || conf: capillaryhydrostaticpressure=Hydrostatic pressure pushes fluid out.
Filtration || Fluid leaving the capillary. || At the arterial end. || conf: reabsorption=Reabsorption is fluid returning.
Reabsorption || Fluid returning into the capillary. || At the venous end. || conf: filtration=Filtration is fluid leaving.
Net filtration pressure || Push minus pull across a capillary. || Positive = out, negative = in.
Edema || Tissue swelling from extra fluid. || Lymph normally collects the leftover fluid.
Autoregulation || Tissues setting their own blood flow. || Responds to local O2, CO2 and waste.
Myogenic response || Vessel muscle tightening when stretched. || Keeps flow steady when pressure rises.
Baroreceptor reflex || Pressure sensors adjusting heart rate and vessels. || Carotid sinus and aortic arch.
Renin-angiotensin-aldosterone system || Kidney hormone chain that raises blood pressure. || RAAS: renin → angiotensin II → aldosterone.
Angiotensin II || Strong vessel-narrowing hormone made when pressure is low. || ACE inhibitors block its making.
Hypovolemic shock || Shock from losing too much blood or fluid. || Hypo = low, volemic = volume. || conf: circulatoryshock=Circulatory shock is the general term.
Circulatory shock || Blood flow too low for the tissues. || Includes hypovolemic, cardiogenic and septic shock.
""")

E("ch20-art", """
Ascending aorta || First part of the aorta, rising from the heart. || Gives off the coronary arteries.
Aortic arch || Curve of the aorta with three branches. || Brachiocephalic, left common carotid, left subclavian.
Brachiocephalic trunk || First aortic arch branch, on the right side only. || Brachio = arm, cephalic = head.
Common carotid artery || Neck artery that splits at the jaw. || Pulse felt beside the windpipe.
Internal carotid artery || Branch that supplies the brain. || Goes inside the skull. || conf: externalcarotidartery=The external carotid supplies the face and scalp.
External carotid artery || Branch that supplies the face and scalp. || Stays outside the skull. || conf: internalcarotidartery=The internal carotid supplies the brain.
Subclavian artery || Artery under the collarbone heading to the arm. || Sub = under, clavian = clavicle.
Vertebral artery || Artery through the neck vertebrae to the back of the brain. || Through the transverse foramina.
Axillary artery || Armpit artery. || Continues from the subclavian.
Brachial artery || Upper arm artery used for blood pressure. || Splits at the elbow.
Radial artery || Thumb-side forearm artery for the wrist pulse. || Most common pulse site. || conf: ulnarartery=The ulnar artery is on the little-finger side.
Ulnar artery || Little-finger side forearm artery. || Pairs with the radial in the hand. || conf: radialartery=The radial artery is on the thumb side.
Thoracic aorta || Part of the aorta in the chest. || Above the diaphragm. || conf: abdominalaorta=The abdominal aorta is below the diaphragm.
Abdominal aorta || Part of the aorta in the abdomen. || Below the diaphragm. || conf: thoracicaorta=The thoracic aorta is in the chest.
Celiac trunk || First belly branch of the aorta, to the stomach, liver and spleen. || Splits three ways.
Superior mesenteric artery || Artery to the small intestine and first half of the colon. || SMA. || conf: inferiormesentericartery=The IMA supplies the last part of the colon.
Inferior mesenteric artery || Artery to the last part of the colon. || IMA. || conf: superiormesentericartery=The SMA supplies the small intestine.
Renal artery || Artery to each kidney. || Gets about 20% of cardiac output.
Common iliac artery || One of the two arteries the aorta splits into. || Split at about L4.
Femoral artery || Main thigh artery. || Pulse felt in the groin.
Popliteal artery || Artery behind the knee. || In the popliteal fossa.
Dorsalis pedis artery || Top-of-foot artery for a foot pulse. || Checks circulation to the feet.
""")

E("ch20-vein", """
Pulmonary circuit || Loop from the heart to the lungs and back. || Right side of the heart. || conf: systemiccircuit=The systemic circuit goes to the body.
Systemic circuit || Loop from the heart to the body and back. || Left side of the heart. || conf: pulmonarycircuit=The pulmonary circuit goes to the lungs.
Pulmonary veins || Veins bringing oxygen-rich blood from lungs to heart. || The only adult veins with oxygen-rich blood.
Internal jugular vein || Deep neck vein draining the brain. || Runs with the carotid. || conf: externaljugularvein=The external jugular drains the face and scalp.
External jugular vein || Surface neck vein draining the face and scalp. || Visible when you strain. || conf: internaljugularvein=The internal jugular drains the brain.
Brachiocephalic vein || Vein formed where the jugular and subclavian meet. || Both join into the superior vena cava.
Cephalic vein || Surface arm vein on the thumb side. || C for cephalic and the thumb side's 'C' shape. || conf: basilicvein=The basilic vein is on the little-finger side.
Basilic vein || Surface arm vein on the little-finger side. || Joins the deep veins. || conf: cephalicvein=The cephalic vein is on the thumb side.
Median cubital vein || Front-of-elbow vein used for blood draws. || Links the cephalic and basilic.
Azygos vein || Chest wall vein draining into the superior vena cava. || Azygos = unpaired.
Hepatic portal vein || Vein carrying gut blood to the liver. || Liver processes nutrients and toxins first. || conf: hepaticveins=Hepatic veins drain the liver into the IVC.
Hepatic veins || Veins draining the liver into the inferior vena cava. || After the liver processes the blood. || conf: hepaticportalvein=The hepatic portal vein brings blood into the liver.
Renal vein || Vein draining each kidney. || Into the inferior vena cava.
Great saphenous vein || Longest vein, along the inner leg. || Used for heart bypass grafts.
Femoral vein || Deep thigh vein. || Runs beside the femoral artery.
Ductus arteriosus || Fetal shunt from the pulmonary trunk to the aorta. || Skips the lungs; closes after birth. || conf: ductusvenosus=The ductus venosus skips the liver.
Ductus venosus || Fetal shunt that skips the liver. || Closes after birth. || conf: ductusarteriosus=The ductus arteriosus skips the lungs.
Umbilical vein || Fetal vessel bringing oxygen-rich blood from the placenta. || Even though it's a vein. || conf: umbilicalarteries=Umbilical arteries carry blood to the placenta.
Umbilical arteries || Fetal vessels taking low-oxygen blood to the placenta. || Two of them. || conf: umbilicalvein=The umbilical vein brings oxygen-rich blood.
""")

APP = [
    dict(f="gym", s="During a hard run, blood flow to leg muscles jumps while flow to the gut drops. What do arterioles in the legs do?", a="Vasodilate",
         w=["Vasoconstrict", "Close their valves", "Stop all flow"], ex="Working muscle dilates its arterioles; the gut's arterioles constrict."),
    dict(f="gym", s="Why can stopping suddenly after a sprint make you lightheaded, and why does walking it off help?", a="Blood pools in the legs; walking restarts the skeletal muscle pump",
         w=["The heart stops beating", "The lungs fill with blood", "Arteries lose their valves"], ex="Muscle contractions squeeze veins and return blood to the heart."),
    dict(f="gym", s="Where do you usually check your pulse during a workout?", a="Radial artery at the wrist",
         w=["Median cubital vein", "Great saphenous vein", "Azygos vein"], ex="The radial pulse is easy to feel on the thumb side of the wrist."),
    dict(f="gym", s="Blood pressure is 130/85. What is the pulse pressure?", a="45 mmHg",
         w=["215 mmHg", "85 mmHg", "130 mmHg"], ex="Pulse pressure = systolic − diastolic."),
    dict(f="clinic", s="A nurse draws blood from the front of the elbow. Which vein is most commonly used?", a="Median cubital vein",
         w=["Brachial artery", "Femoral vein", "Internal jugular vein"], ex="The median cubital vein is superficial and easy to reach."),
    dict(f="clinic", s="A patient with liver disease has low albumin and swollen ankles. Why?", a="Low colloid osmotic pressure lets fluid stay in tissues",
         w=["Hydrostatic pressure drops to zero", "Veins gain extra valves", "The heart pumps too hard"], ex="Albumin pulls fluid back into capillaries; less albumin causes edema."),
    dict(f="clinic", s="After a car crash with major bleeding, a patient's blood pressure crashes. What type of shock is this?", a="Hypovolemic shock",
         w=["Cardiogenic shock", "Septic shock", "Anaphylactic shock"], ex="Loss of blood volume causes hypovolemic shock."),
    dict(f="clinic", s="An ACE inhibitor lowers blood pressure. Which hormone does it stop the body from making?", a="Angiotensin II",
         w=["Insulin", "Erythropoietin", "Cortisol"], ex="ACE converts angiotensin I to angiotensin II, a strong vasoconstrictor."),
    dict(f="clinic", s="Surgeons take a long leg vein to bypass a blocked coronary artery. Which vein?", a="Great saphenous vein",
         w=["Femoral artery", "Hepatic portal vein", "Renal vein"], ex="The great saphenous vein is long and superficial."),
    dict(f="clinic", s="A stroke from a blocked vessel in the neck that supplies the brain most likely involves which artery?", a="Internal carotid artery",
         w=["External carotid artery", "Subclavian artery", "Radial artery"], ex="The internal carotid feeds the brain."),
]

ORD = [
    dict(q="Follow blood from the heart through the body and back.", seq=["Artery", "Arteriole", "Capillary", "Venule", "Vein"], ex="Away, smaller, exchange, collect, return."),
    dict(q="Put the vessel wall layers in order from inside to outside.", seq=["Tunica intima", "Tunica media", "Tunica externa"], ex="Lining, muscle, outer wrap."),
    dict(q="Follow blood from the aorta to the wrist.", seq=["Aortic arch", "Subclavian artery", "Axillary artery", "Brachial artery", "Radial artery"], ex="Named by region: under the clavicle, armpit, arm, forearm (left side; the right starts at the brachiocephalic trunk)."),
    dict(q="Follow blood from the aorta to the foot.", seq=["Abdominal aorta", "Common iliac artery", "Femoral artery", "Popliteal artery", "Dorsalis pedis artery"], ex="Down through the pelvis, thigh, knee, to the foot."),
    dict(q="Put the RAAS steps in order.", seq=["Blood pressure drops", "Kidneys release renin", "Angiotensin II forms", "Aldosterone is released", "Blood pressure rises"], ex="Renin, angiotensin II, aldosterone, more salt and water kept."),
    dict(q="Follow nutrients absorbed from the gut.", seq=["Intestinal capillaries", "Hepatic portal vein", "Liver", "Hepatic veins", "Inferior vena cava"], ex="Gut blood goes to the liver before the heart."),
]
