"""Unit 15 content: autonomic nervous system. Data only."""
from _kit import E

E("ch15-div", """
Sympathetic division || The fight-or-flight half of the autonomic system. || Speeds the heart, opens airways, slows digestion. || conf: parasympatheticdivision=The parasympathetic division is rest and digest.
Parasympathetic division || The rest-and-digest half of the autonomic system. || Slows the heart, boosts digestion. || conf: sympatheticdivision=The sympathetic division is fight or flight.
Thoracolumbar system || Sympathetic division, named for where it leaves the cord. || Exits from T1 to L2. || conf: craniosacralsystem=Craniosacral is the parasympathetic division.
Craniosacral system || Parasympathetic division, named for where it leaves the CNS. || Cranial nerves and sacral cord. || conf: thoracolumbarsystem=Thoracolumbar is the sympathetic division.
Preganglionic neuron || First autonomic neuron, from the CNS to a ganglion. || Always releases acetylcholine. || conf: postganglionicneuron=The postganglionic neuron runs from the ganglion to the organ.
Postganglionic neuron || Second autonomic neuron, from a ganglion to the organ. || Sympathetic ones mostly release norepinephrine. || conf: preganglionicneuron=The preganglionic neuron starts in the CNS.
Sympathetic chain ganglia || Beaded chain of ganglia beside the spine. || Also called paravertebral ganglia.
Collateral ganglia || Sympathetic ganglia in front of the spine, like the celiac. || Serve abdominal organs.
Terminal ganglion || Parasympathetic ganglion near or in its organ. || So parasympathetic postganglionic fibers are short.
Adrenal medulla || Inner adrenal gland that pours epinephrine into blood. || A sympathetic ganglion turned gland.
Vagus nerve || Cranial nerve carrying most parasympathetic signals. || About 75% of parasympathetic output.
Short || How long are sympathetic preganglionic fibers compared with parasympathetic ones? || Sympathetic ganglia sit near the spine, so the first fiber is short.
""")

E("ch15-rec", """
Acetylcholine || Transmitter of every autonomic preganglionic neuron. || Also of parasympathetic postganglionic neurons. || conf: norepinephrine=Norepinephrine is from most sympathetic postganglionic neurons.
Norepinephrine || Transmitter of most sympathetic postganglionic neurons. || Also a hormone from the adrenal medulla. || conf: acetylcholine=Acetylcholine is the preganglionic transmitter.
Cholinergic || Using acetylcholine. || Choline → acetylcholine. || conf: adrenergic=Adrenergic uses norepinephrine or epinephrine.
Adrenergic || Using norepinephrine or epinephrine. || Adrenaline = epinephrine. || conf: cholinergic=Cholinergic uses acetylcholine.
Nicotinic receptor || ACh receptor on ganglion neurons and skeletal muscle. || Nicotine stimulates it. || conf: muscarinicreceptor=Muscarinic receptors are on parasympathetic target organs.
Muscarinic receptor || ACh receptor on parasympathetic target organs. || Named for muscarine, a mushroom toxin. || conf: nicotinicreceptor=Nicotinic receptors are on ganglia and skeletal muscle.
Alpha receptor || Adrenergic receptor that tightens blood vessels. || Alpha-1 causes vasoconstriction. || conf: betareceptor=Beta receptors raise heart rate and open airways.
Beta receptor || Adrenergic receptor that speeds the heart or opens airways. || Beta-1 on the heart, beta-2 on airways. || conf: alphareceptor=Alpha receptors mostly constrict vessels.
Agonist || Drug that copies a natural signal at its receptor. || It activates the receptor. || conf: antagonist=An antagonist blocks the receptor.
Antagonist || Drug that blocks a receptor. || Beta blockers are antagonists. || conf: agonist=An agonist activates the receptor.
Beta blocker || Drug that blocks beta receptors to slow the heart. || Used for high blood pressure; it blunts exercise heart rate.
Atropine || Muscarinic blocker that dilates pupils and speeds the heart. || Used in eye exams and for very slow heart rates.
Sympathomimetic || Drug that acts like the sympathetic system. || Mimetic = mimic. Decongestants and asthma inhalers.
""")

E("ch15-refl", """
Autonomic reflex || Involuntary reflex controlling an organ. || Also called a visceral reflex.
Visceral sensory neuron || Neuron carrying organ information to the CNS. || Feeds autonomic reflexes.
Baroreceptor || Stretch sensor for blood pressure. || In the aortic arch and carotid sinus.
Baroreceptor reflex || Reflex that changes heart rate to fix blood pressure. || High pressure → slower heart; low pressure → faster heart.
Pupillary light reflex || Pupil shrinking in bright light. || Parasympathetic, via CN III.
Dual innervation || Getting signals from both autonomic divisions. || Most organs are dually innervated.
Autonomic tone || Steady background activity of one division. || The heart's resting rate reflects parasympathetic tone.
Hypothalamus || Top control center of the autonomic system. || Links emotions and body state to autonomic output.
Medulla oblongata || Brainstem part with heart and breathing centers. || Runs the baroreceptor reflex.
Amygdala || Brain region that ties fear to fight-or-flight. || Part of the limbic system.
Long reflex || Organ reflex routed through the CNS. || Contrast: short reflexes stay in the gut wall. || conf: shortreflex=A short reflex stays in the enteric nervous system.
Short reflex || Gut reflex that skips the CNS. || Run by the enteric nervous system. || conf: longreflex=A long reflex goes through the CNS.
""")

APP = [
    dict(f="gym", s="Right before a big race, an athlete's heart pounds, pupils widen and mouth feels dry. Which division is in charge?", a="Sympathetic division",
         w=["Parasympathetic division", "Enteric nervous system", "Somatic nervous system"], ex="Fight-or-flight speeds the heart, dilates pupils and cuts saliva."),
    dict(f="gym", s="An athlete on a beta blocker can't get their heart rate very high during exercise. Why?", a="The drug blocks receptors that speed up the heart",
         w=["The drug destroys the SA node", "The drug blocks acetylcholine at muscles", "The drug causes dehydration"], ex="Beta blockers block beta-1 receptors on the heart."),
    dict(f="gym", s="A trained endurance athlete has a resting heart rate of 45. Which division's tone is strong at rest?", a="Parasympathetic division",
         w=["Sympathetic division", "Somatic nervous system", "Corticospinal tract"], ex="High vagal (parasympathetic) tone slows the resting heart."),
    dict(f="gym", s="Standing up fast after squats, blood pressure dips, then the heart speeds up to fix it. Which reflex responds?", a="Baroreceptor reflex",
         w=["Pupillary light reflex", "Stretch reflex", "Withdrawal reflex"], ex="Baroreceptors sense the drop and the medulla raises heart rate."),
    dict(f="clinic", s="An asthma inhaler opens the airways by stimulating which receptor?", a="Beta-2 adrenergic receptor",
         w=["Muscarinic receptor", "Alpha-1 receptor", "Nicotinic receptor"], ex="Beta-2 agonists relax airway smooth muscle."),
    dict(f="clinic", s="An eye doctor uses drops that block muscarinic receptors. What happens to the pupils?", a="They dilate",
         w=["They constrict", "Nothing changes", "They stop reacting to the optic nerve only"], ex="Blocking parasympathetic input (like atropine) lets the pupils dilate."),
    dict(f="clinic", s="During a panic attack, which gland adds epinephrine straight into the blood?", a="Adrenal medulla",
         w=["Adrenal cortex", "Thyroid gland", "Pancreas"], ex="The adrenal medulla is a modified sympathetic ganglion that releases epinephrine."),
    dict(f="clinic", s="Most parasympathetic signals to the heart, lungs and gut travel in which nerve?", a="Vagus nerve",
         w=["Phrenic nerve", "Sciatic nerve", "Accessory nerve"], ex="The vagus nerve carries about 75% of parasympathetic output."),
]

ORD = [
    dict(q="Follow a sympathetic signal to the heart.", seq=["Preganglionic neuron leaves the thoracic cord", "Synapse in a chain ganglion (ACh)", "Postganglionic neuron to the heart", "Norepinephrine binds beta-1 receptors", "Heart rate rises"], ex="Short preganglionic, ganglion near the spine, long postganglionic, NE on beta-1."),
    dict(q="Put the baroreceptor reflex for high blood pressure in order.", seq=["Blood pressure rises", "Baroreceptors stretch", "Medulla increases parasympathetic output", "Heart rate slows", "Blood pressure falls"], ex="A negative feedback loop through the medulla."),
    dict(q="Put the parts of an autonomic pathway in order.", seq=["CNS", "Preganglionic neuron", "Autonomic ganglion", "Postganglionic neuron", "Target organ"], ex="Two neurons with a ganglion between them."),
]
