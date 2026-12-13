"""Unit 22 content: respiratory system. Data only."""
from _kit import E

E("ch22-anat", """
Conducting zone || Airways that only move air. || Nose to terminal bronchioles. || conf: respiratoryzone=The respiratory zone is where gas exchange happens.
Respiratory zone || Airways where gases swap. || Respiratory bronchioles to alveoli. || conf: conductingzone=The conducting zone only moves air.
Nasal cavity || Space inside the nose that warms, cleans and moistens air. || Lined with mucus and cilia.
Nasal conchae || Curled bony shelves inside the nose. || Swirl air to trap dust.
Pharynx || Throat tube shared by air and food. || Three parts: naso, oro, laryngo.
Nasopharynx || Top of the throat behind the nose. || Air only; holds the adenoids.
Oropharynx || Middle of the throat behind the mouth. || Air and food; holds the palatine tonsils.
Laryngopharynx || Bottom of the throat above the larynx and esophagus. || Where air and food split.
Larynx || Voice box. || Cartilage frame holding the vocal folds.
Epiglottis || Lid that covers the airway when you swallow. || Epi = over, glottis = voice opening.
Thyroid cartilage || Biggest larynx cartilage. || Forms the Adam's apple.
Vocal folds || Vibrating folds that make your voice. || Also called true vocal cords.
Trachea || Windpipe. || C-shaped cartilage rings keep it open.
Carina || Ridge where the windpipe splits in two. || Very sensitive; touching it triggers coughing.
Bronchus || Main airway into each lung. || The right one is wider and more vertical.
Bronchiole || Small airway without cartilage. || Smooth muscle controls its width.
Terminal bronchiole || Last air-only airway. || End of the conducting zone. || conf: respiratorybronchiole=The respiratory bronchiole starts gas exchange.
Respiratory bronchiole || First airway with alveoli budding off. || Start of the respiratory zone. || conf: terminalbronchiole=The terminal bronchiole ends the conducting zone.
Alveolus || Tiny air sac where gases swap. || About 300-500 million per pair of lungs.
Type I alveolar cell || Flat cell making up most of the alveolar wall. || Thin for fast diffusion. || conf: typeiialveolarcell=Type II cells make surfactant.
Type II alveolar cell || Alveolar cell that makes surfactant. || Rounder and fewer in number. || conf: typeialveolarcell=Type I cells form the thin wall.
Alveolar macrophage || Cleaner cell in the alveoli. || Also called a dust cell.
Surfactant || Soapy film that keeps alveoli from collapsing. || Premature babies often lack it.
Respiratory membrane || Super-thin wall where air meets blood. || Alveolar wall plus capillary wall.
Pleura || Two-layer membrane around each lung. || Fluid between layers lets lungs glide.
Hilum || Spot on the lung where airways and vessels enter. || On the inner (medial) surface.
""")

E("ch22-mech", """
Pulmonary ventilation || Breathing air in and out. || Driven by pressure differences.
Inspiration || Breathing in. || Active: the diaphragm contracts. || conf: expiration=Expiration is breathing out.
Expiration || Breathing out. || Passive at rest: muscles relax and lungs recoil. || conf: inspiration=Inspiration is breathing in.
Boyle's law || Bigger space, lower pressure; smaller space, higher pressure. || Why chest expansion pulls air in.
Atmospheric pressure || Air pressure outside the body. || About 760 mmHg at sea level.
Intra-alveolar pressure || Air pressure inside the alveoli. || Drops below atmospheric to pull air in. || conf: intrapleuralpressure=Intrapleural pressure is in the pleural space.
Intrapleural pressure || Pressure between the pleural layers. || Always lower than alveolar pressure, keeping lungs open. || conf: intraalveolarpressure=Intra-alveolar pressure is inside the air sacs.
Diaphragm || Dome muscle that does most of breathing in. || Flattens when it contracts.
External intercostals || Rib muscles that lift the ribs to breathe in. || Internal intercostals help forced exhaling.
Compliance || How easily the lungs stretch. || Low in scarred lungs; high in emphysema.
Tidal volume || Air per normal quiet breath. || About 500 mL.
Inspiratory reserve volume || Extra air you can still breathe in after a normal breath. || About 3,000 mL. || conf: expiratoryreservevolume=ERV is extra air you can push out.
Expiratory reserve volume || Extra air you can force out after a normal breath. || About 1,200 mL. || conf: inspiratoryreservevolume=IRV is extra air you can pull in.
Residual volume || Air that stays in the lungs even after blowing out all you can. || About 1,200 mL; keeps alveoli open.
Vital capacity || Most air you can blow out after the deepest breath. || TV + IRV + ERV.
Total lung capacity || All the air the lungs can hold. || Vital capacity + residual volume, about 6 L.
Dead space || Air in airways that never reaches alveoli. || About 150 mL; why deeper breaths beat faster shallow ones.
Spirometer || Machine that measures lung volumes. || You blow into a tube.
""")

E("ch22-gas", """
Partial pressure || Pressure from one gas in a mix. || Gases move from high to low partial pressure.
Dalton's law || Total pressure equals all the partial pressures added up. || Oxygen is about 21% of air pressure.
Henry's law || More gas dissolves in liquid at higher partial pressure. || Why divers get the bends.
External respiration || Gas swap between the alveoli and the blood. || In the lungs. || conf: internalrespiration=Internal respiration is in the tissues.
Internal respiration || Gas swap between the blood and the tissues. || O2 in, CO2 out of cells. || conf: externalrespiration=External respiration is in the lungs.
Ventilation-perfusion coupling || Matching air flow to blood flow in the lungs. || Poorly aired areas get less blood.
Oxyhemoglobin || Hemoglobin carrying oxygen. || About 98% of blood O2 rides this way.
Oxygen-hemoglobin dissociation curve || S-shaped graph of how hemoglobin holds and releases O2. || A right shift means easier release.
Bohr effect || Acid lowering hemoglobin's grip on oxygen. || Working muscle is acidic, so it gets more O2.
Bicarbonate || Main way blood carries carbon dioxide. || About 70% of CO2.
Carbonic anhydrase || Enzyme turning CO2 and water into carbonic acid. || Fast, inside red cells.
Chloride shift || Chloride moving into red cells as bicarbonate leaves. || Keeps the charge balanced.
Carbaminohemoglobin || Hemoglobin carrying carbon dioxide. || About 20% of CO2.
Haldane effect || Low-oxygen blood carrying more carbon dioxide. || Helps load CO2 in the tissues. || conf: bohreffect=The Bohr effect is about oxygen release.
Hypoxia || Too little oxygen reaching tissues. || Causes include altitude, anemia, poor circulation.
""")

E("ch22-reg", """
Respiratory rate || Breaths per minute. || About 12-18 at rest.
Medulla oblongata || Brainstem area with the main breathing centers. || Damage here can stop breathing.
Dorsal respiratory group || Medulla center that sets the basic in-breath rhythm. || Fires to the diaphragm. || conf: ventralrespiratorygroup=The VRG handles forced breathing.
Ventral respiratory group || Medulla center for forced breathing. || Used in exercise. || conf: dorsalrespiratorygroup=The DRG sets the basic rhythm.
Pontine respiratory group || Pons center that smooths breathing transitions. || Fine-tunes the medulla.
Central chemoreceptors || Brainstem sensors for CSF pH. || Respond to CO2. || conf: peripheralchemoreceptors=Peripheral ones are in the carotid and aortic bodies.
Peripheral chemoreceptors || Sensors in the carotid and aortic bodies. || Sense low O2, high CO2 and acid. || conf: centralchemoreceptors=Central ones are in the brainstem.
Carbon dioxide || The strongest everyday trigger to breathe. || Not low oxygen.
Hyperventilation || Over-breathing that blows off too much CO2. || Causes dizziness and tingling. || conf: hypoventilation=Hypoventilation is under-breathing.
Hypoventilation || Under-breathing that lets CO2 build up. || Makes blood acidic. || conf: hyperventilation=Hyperventilation is over-breathing.
Hering-Breuer reflex || Lung stretch reflex that stops over-inflation. || Stretch receptors signal the medulla.
Hyperpnea || Deeper breathing during exercise. || Matches need, so blood CO2 stays normal.
Asthma || Airway narrowing from inflammation and spasm. || Wheezing; treated with inhalers.
COPD || Long-term blocked airflow. || Mostly emphysema and chronic bronchitis; smoking is the top cause.
Emphysema || Breakdown of alveolar walls. || Less surface area; air gets trapped.
Exercise-induced bronchoconstriction || Airways tightening during or after exercise. || Cold, dry air is a common trigger.
""")

NEW = {
    "ch22-reg": [
        "Exercise-induced bronchoconstriction | exercise induced asthma; EIB | Narrowing of the airways triggered by exercise, often in cold, dry air. | -",
    ],
}

APP = [
    dict(f="gym", s="During a hard run, breathing gets deeper and faster. What is the strongest chemical driving this?", a="Rising carbon dioxide",
         w=["Falling nitrogen", "Rising oxygen", "Falling glucose"], ex="Chemoreceptors respond mostly to CO2 and the acid it forms."),
    dict(f="gym", s="Working muscle is warm and acidic. How does that help it get oxygen?", a="It shifts hemoglobin to release oxygen more easily (Bohr effect)",
         w=["It makes hemoglobin hold oxygen tighter", "It stops blood flow", "It makes muscle produce oxygen"], ex="Lower pH and higher temperature shift the curve right."),
    dict(f="gym", s="Why are slow, deep breaths more efficient than fast, shallow ones?", a="Less of each breath is wasted in dead space",
         w=["Shallow breaths use more surfactant", "Deep breaths bypass the alveoli", "Fast breaths stop gas exchange"], ex="About 150 mL of each breath stays in the airways."),
    dict(f="gym", s="An athlete coughs and wheezes after sprints in cold air but is fine otherwise. What is the likely cause?", a="Exercise-induced bronchoconstriction",
         w=["Emphysema", "Pneumothorax", "Anemia"], ex="Cold, dry air during exercise can narrow the airways."),
    dict(f="gym", s="A nervous runner breathes very fast before a race and gets dizzy with tingling fingers. Why?", a="Hyperventilation lowered blood CO2",
         w=["Blood oxygen fell too low", "The diaphragm stopped", "Surfactant ran out"], ex="Blowing off CO2 raises blood pH and causes these symptoms."),
    dict(f="clinic", s="A baby born at 28 weeks struggles to keep the lungs inflated. Which substance is missing?", a="Surfactant",
         w=["Hemoglobin", "Mucus", "Bicarbonate"], ex="Type II alveolar cells don't make enough surfactant until later in pregnancy."),
    dict(f="clinic", s="A long-time smoker has trapped air and trouble breathing out because alveolar walls are destroyed. What is this?", a="Emphysema",
         w=["Asthma", "Pneumonia", "Bronchitis only"], ex="Emphysema destroys alveolar walls and elastic recoil."),
    dict(f="clinic", s="A child inhales a peanut. Into which main bronchus does it most often go?", a="Right main bronchus",
         w=["Left main bronchus", "The esophagus", "The nasopharynx"], ex="The right bronchus is wider, shorter and more vertical."),
    dict(f="clinic", s="A spirometer test asks you to breathe in as far as possible, then blow out everything. What is being measured?", a="Vital capacity",
         w=["Residual volume", "Tidal volume", "Dead space"], ex="Vital capacity = the most air you can exhale after a maximal breath in."),
]

ORD = [
    dict(q="Follow air from the nose to the gas exchange site.", seq=["Nasal cavity", "Pharynx", "Larynx", "Trachea", "Bronchus", "Bronchiole", "Alveolus"], ex="Down the conducting zone into the respiratory zone."),
    dict(q="Put the steps of a quiet breath in order.", seq=["Diaphragm contracts", "Chest volume increases", "Alveolar pressure drops below atmospheric", "Air flows in", "Diaphragm relaxes and air flows out"], ex="Boyle's law: bigger volume, lower pressure."),
    dict(q="Follow oxygen from the air to a muscle cell.", seq=["Alveolus", "Respiratory membrane", "Binds hemoglobin in a red cell", "Carried in systemic arteries", "Released in tissue capillaries", "Enters the muscle cell"], ex="External respiration, transport, internal respiration."),
    dict(q="Put the parts of the pharynx in order from top to bottom.", seq=["Nasopharynx", "Oropharynx", "Laryngopharynx"], ex="Behind the nose, behind the mouth, above the larynx."),
    dict(q="Follow carbon dioxide from a muscle cell out of the body.", seq=["Leaves the muscle cell", "Enters a red cell", "Becomes bicarbonate (carbonic anhydrase)", "Turns back into CO2 in the lungs", "Diffuses into the alveolus", "Exhaled"], ex="Most CO2 rides as bicarbonate and converts back in the lungs."),
]
