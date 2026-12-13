"""Unit 26 content: fluid, electrolyte and acid-base balance. Data only."""
from _kit import E

E("ch26-fl", """
Intracellular fluid || Water inside cells. || About two-thirds of body water. || conf: extracellularfluid=Extracellular fluid is outside cells.
Extracellular fluid || Water outside cells. || About one-third: interstitial fluid plus plasma. || conf: intracellularfluid=Intracellular fluid is inside cells.
Interstitial fluid || Fluid bathing the spaces between cells. || The biggest part of extracellular fluid. || conf: plasma=Plasma is the fluid inside blood vessels.
Plasma || Extracellular fluid inside blood vessels. || About a fifth of extracellular fluid.
Transcellular fluid || Special fluids like CSF, synovial and eye fluid. || A small part of extracellular fluid.
Osmotic pressure || Solute pull that draws water across a membrane. || Water moves toward more solute. || conf: hydrostaticpressure=Hydrostatic pressure is a push.
Hydrostatic pressure || Pushing force of a fluid. || Blood pressure in capillaries. || conf: osmoticpressure=Osmotic pressure is a pull.
Osmolarity || How concentrated a solution is. || Body fluids are about 290 mOsm/L.
Electrolyte || Substance that splits into ions in water. || Salts, acids, bases. Conducts electricity. || conf: nonelectrolyte=Nonelectrolytes don't form ions.
Nonelectrolyte || Substance that stays whole in water. || Glucose, urea. || conf: electrolyte=Electrolytes form ions.
Edema || Fluid pooling between cells. || Swelling, often in ankles.
Dehydration || Losing more water than you take in. || Body fluids get more concentrated. || conf: overhydration=Overhydration is too much water.
Overhydration || Too much water diluting body fluids. || Can drop blood sodium dangerously. || conf: dehydration=Dehydration is too little water.
Fluid shift || Water moving between compartments. || Follows changes in solute concentration.
""")

E("ch26-water", """
Water balance || Water in equals water out. || About 2.5 L a day each way at rest.
Metabolic water || Water made by cellular respiration. || About 10% of daily water.
Thirst center || Hypothalamus area that makes you want to drink. || Triggered by concentrated blood.
Osmoreceptors || Hypothalamus sensors for blood concentration. || Trigger thirst and ADH release.
Antidiuretic hormone || Hormone that makes the kidneys keep water. || Released from the posterior pituitary.
Insensible water loss || Water lost without noticing, through skin and breath. || About 0.9 L a day. || conf: sensiblewaterloss=Sensible loss is noticed, like urine and sweat.
Sensible water loss || Water loss you notice. || Urine and sweat. || conf: insensiblewaterloss=Insensible loss goes unnoticed.
Diabetes insipidus || Too little ADH causing lots of dilute urine. || Insipidus = tasteless urine, unlike sweet diabetes mellitus.
Obligatory water loss || Minimum daily water loss no matter what. || The kidneys need about 500 mL to clear wastes.
""")

E("ch26-elec", """
Sodium || Main positive ion outside cells. || Na+; controls extracellular volume. || conf: potassium=Potassium is the main ion inside cells.
Potassium || Main positive ion inside cells. || K+; critical for heart rhythm. || conf: sodium=Sodium is the main ion outside cells.
Chloride || Main negative ion outside cells. || Cl−; follows sodium.
Calcium || Ion for muscle contraction, clotting and bone. || Ca2+; 99% is in bone.
Phosphate || Main negative ion inside cells. || Part of ATP, DNA and bone.
Bicarbonate || The blood's main buffer ion. || HCO3−.
Magnesium || Ion that helps many enzymes work. || Mg2+; needed for ATP use.
Hyponatremia || Low blood sodium. || Can come from drinking too much plain water during long events. || conf: hypernatremia=Hypernatremia is high sodium.
Hypernatremia || High blood sodium. || Usually from dehydration. || conf: hyponatremia=Hyponatremia is low sodium.
Hypokalemia || Low blood potassium. || Muscle weakness and cramps. || conf: hyperkalemia=Hyperkalemia is high potassium.
Hyperkalemia || High blood potassium. || Can stop the heart. || conf: hypokalemia=Hypokalemia is low potassium.
Hypocalcemia || Low blood calcium. || Twitchy muscles and spasms (tetany). || conf: hypercalcemia=Hypercalcemia is high calcium.
Hypercalcemia || High blood calcium. || Weakness, kidney stones. || conf: hypocalcemia=Hypocalcemia is low calcium.
Hypochloremia || Low blood chloride. || Often from vomiting.
Aldosterone || Hormone that keeps sodium and dumps potassium. || From the adrenal cortex.
""")

E("ch26-ab", """
pH || Scale of hydrogen ion concentration. || Lower pH = more acid.
7.35 to 7.45 || What is the normal blood pH range? || Slightly basic.
Buffer || Chemical that soaks up or releases H+ to steady pH. || Acts in seconds.
Bicarbonate buffer system || Main blood buffer: carbonic acid and bicarbonate. || Lungs and kidneys both adjust it.
Phosphate buffer system || Buffer important inside cells and in urine. || Works well in the kidney tubules.
Protein buffer system || Buffering by proteins like hemoglobin. || The most plentiful buffer in the body.
Carbonic acid || Weak acid from CO2 plus water. || CO2 + H2O ⇌ H2CO3 ⇌ H+ + HCO3−.
Respiratory compensation || Lungs changing breathing to fix pH. || Fast: minutes. || conf: renalcompensation=Renal compensation is the kidneys and takes days.
Renal compensation || Kidneys changing H+ and bicarbonate output to fix pH. || Slow but powerful: hours to days. || conf: respiratorycompensation=Respiratory compensation is the lungs.
Acidosis || Blood pH below 7.35. || Depresses the nervous system. || conf: alkalosis=Alkalosis is above 7.45.
Alkalosis || Blood pH above 7.45. || Overexcites nerves; tingling and spasms. || conf: acidosis=Acidosis is below 7.35.
Respiratory acidosis || Low pH from CO2 buildup. || Hypoventilation, COPD, overdose. || conf: respiratoryalkalosis=Respiratory alkalosis is from blowing off CO2.
Respiratory alkalosis || High pH from blowing off too much CO2. || Hyperventilation, high altitude. || conf: respiratoryacidosis=Respiratory acidosis is CO2 buildup.
Metabolic acidosis || Low pH from extra acid or lost bicarbonate. || Ketoacidosis, diarrhea, lactic acid. || conf: metabolicalkalosis=Metabolic alkalosis is acid loss.
Metabolic alkalosis || High pH from losing acid or gaining base. || Vomiting, too many antacids. || conf: metabolicacidosis=Metabolic acidosis is acid gain.
""")

APP = [
    dict(f="gym", s="A first-time marathoner drinks plain water at every station and collapses confused near the finish. Blood sodium is very low. What is this?", a="Hyponatremia",
         w=["Hypernatremia", "Hyperkalemia", "Respiratory acidosis"], ex="Too much plain water dilutes blood sodium; sports drinks with sodium help."),
    dict(f="gym", s="During a hard sprint, lactic acid builds up. Which buffer is the blood's main first defense?", a="Bicarbonate buffer system",
         w=["Phosphate buffer system", "Urea cycle", "Aldosterone"], ex="Bicarbonate soaks up H+; the extra CO2 is breathed off."),
    dict(f="gym", s="After a heavy sprint set, you keep breathing hard for a while. Besides oxygen debt, what is this breathing fixing?", a="Blowing off CO2 to raise blood pH (respiratory compensation)",
         w=["Lowering blood sodium", "Making ADH", "Storing calcium"], ex="Lungs remove CO2 to correct exercise acidosis."),
    dict(f="gym", s="Climbing high in the mountains makes you breathe faster and your blood becomes slightly alkaline. Why?", a="Faster breathing blows off CO2 (respiratory alkalosis)",
         w=["The kidneys keep all acid", "Bicarbonate is lost in sweat", "Oxygen lowers pH"], ex="Low oxygen drives hyperventilation, lowering CO2."),
    dict(f="clinic", s="A patient who has been vomiting for two days has high blood pH. Which acid-base problem is this?", a="Metabolic alkalosis",
         w=["Metabolic acidosis", "Respiratory acidosis", "Respiratory alkalosis"], ex="Vomiting loses stomach acid."),
    dict(f="clinic", s="After an opioid overdose, a patient breathes very slowly and blood pH drops. Which problem is this?", a="Respiratory acidosis",
         w=["Respiratory alkalosis", "Metabolic alkalosis", "Hypernatremia"], ex="Hypoventilation lets CO2 build up."),
    dict(f="clinic", s="A patient urinates huge amounts of very dilute urine and is always thirsty, but blood sugar is normal. What's a likely cause?", a="Diabetes insipidus (too little ADH)",
         w=["Diabetes mellitus", "Hyperkalemia", "Too much aldosterone"], ex="Without ADH, the kidneys can't keep water."),
    dict(f="clinic", s="A patient's blood potassium is dangerously high. Which organ is most at risk?", a="Heart",
         w=["Liver", "Stomach", "Skin"], ex="Hyperkalemia disturbs heart rhythm and can cause arrest."),
]

ORD = [
    dict(q="Put the body's defenses against a pH change in order from fastest to slowest.", seq=["Chemical buffers", "Respiratory compensation", "Renal compensation"], ex="Seconds, minutes, then hours to days."),
    dict(q="Put the bicarbonate buffer reaction in order as CO2 enters the blood.", seq=["Carbon dioxide", "Joins water", "Carbonic acid", "Hydrogen ion plus bicarbonate"], ex="CO2 + H2O ⇌ H2CO3 ⇌ H+ + HCO3−."),
    dict(q="Follow the body's response to dehydration.", seq=["Blood becomes more concentrated", "Osmoreceptors detect it", "Thirst and ADH release", "Kidneys keep water and you drink", "Blood concentration returns to normal"], ex="A negative feedback loop through the hypothalamus."),
]
