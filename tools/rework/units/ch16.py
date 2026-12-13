"""Unit 16 content: the neurological exam. Data only."""
from _kit import E

E("ch16-ex", """
Neurological exam || Checkup of how well the nervous system works. || Five parts: mental status, cranial nerves, sensory, motor, coordination (plus gait).
Mental status exam || Exam part that checks memory, language and orientation. || Tests the cerebrum.
Cranial nerve exam || Exam part that checks the 12 cranial nerves. || Also tests the brainstem.
Sensory exam || Exam part that checks touch, pain, vibration and position sense. || Tests the ascending pathways.
Motor exam || Exam part that checks strength, tone and reflexes. || Tests motor pathways and lower motor neurons.
Coordination exam || Exam part that checks smooth, accurate movement. || Tests the cerebellum.
Gait exam || Exam part that watches how someone walks. || Combines motor, sensory and cerebellar function.
Stroke || Brain injury from loss of blood flow. || Ischemic (blocked) or hemorrhagic (bleeding).
Transient ischemic attack || Mini-stroke whose symptoms clear within a day. || TIA: a warning sign for a full stroke. || conf: stroke=A stroke causes lasting damage. A TIA resolves.
Aphasia || Loss of the ability to use language. || A = without, phasia = speech.
Broca's aphasia || Halting speech with understanding mostly intact. || Expressive aphasia; frontal lobe. || conf: wernickesaphasia=Wernicke's speech is fluent but makes little sense.
Wernicke's aphasia || Fluent but meaningless speech with poor understanding. || Receptive aphasia; temporal lobe. || conf: brocasaphasia=Broca's is halting speech with good understanding.
Amnesia || Memory loss. || Can be anterograde or retrograde.
Anterograde amnesia || Can't make new memories. || Antero = forward. || conf: retrogradeamnesia=Retrograde is losing old memories.
Retrograde amnesia || Losing memories from before an injury. || Retro = backward. || conf: anterogradeamnesia=Anterograde is not forming new memories.
""")

E("ch16-cn", """
Visual acuity || How sharp vision is. || 20/20 on the Snellen chart. Tests CN II.
Visual field || How far you can see around without moving your eyes. || Tested by wiggling fingers at the edges.
Pupillary light reflex || Light makes the pupils constrict. || Tests CN II (in) and CN III (out).
Gag reflex || Touching the back of the throat makes you gag. || Tests CN IX and X.
Corneal reflex || Touching the cornea makes you blink. || Tests CN V (in) and CN VII (out).
Weber test || Tuning fork on top of the head: which ear hears it louder? || Tells nerve hearing loss from conduction loss. || conf: rinnetest=The Rinne test compares air and bone at one ear.
Rinne test || Tuning fork on the mastoid, then by the ear. || Air conduction should beat bone conduction. || conf: webertest=The Weber test is on top of the head.
Romberg test || Standing feet together, eyes closed. || Swaying means a position sense (proprioception) problem.
Pronator drift || Outstretched arm sinking and turning palm-down with eyes closed. || A sign of subtle upper motor neuron weakness.
Deep tendon reflex || Reflex from tapping a tendon. || Knee, ankle, biceps, triceps.
Babinski sign || Big toe pointing up when the sole is stroked. || Normal in babies; in adults it signals upper motor neuron damage.
Upper motor neuron lesion || Damage giving stiff muscles and overactive reflexes. || Plus a Babinski sign. || conf: lowermotorneuronlesion=Lower motor neuron damage gives floppy, wasting muscles.
Lower motor neuron lesion || Damage giving floppy weakness and wasting. || Reflexes are reduced or absent. || conf: uppermotorneuronlesion=Upper motor neuron damage gives stiffness and brisk reflexes.
""")

E("ch16-coord", """
Ataxia || Clumsy, uncoordinated movement. || Usually from cerebellar damage.
Finger-to-nose test || Touch your nose, then the examiner's finger, back and forth. || Tests the cerebellum.
Heel-to-shin test || Slide your heel down the other shin. || Tests leg coordination.
Dysmetria || Missing a target by overshooting or undershooting. || Dys = bad, metria = measure.
Dysdiadochokinesia || Trouble with fast flipping movements. || Like flipping the hands quickly palm up, palm down.
Intention tremor || Shaking that worsens as the hand nears a target. || Cerebellar sign; unlike the resting tremor of Parkinson's.
Tandem gait || Walking heel to toe in a line. || Roadside sobriety test.
Hemiparesis || Weakness of one side of the body. || Hemi = half, paresis = weakness. || conf: hemiplegia=Hemiplegia is full paralysis of one side.
Hemiplegia || Paralysis of one side of the body. || Hemi = half, plegia = paralysis. || conf: hemiparesis=Hemiparesis is weakness, not full paralysis.
""")

APP = [
    dict(f="clinic", s="After a stroke, a man understands everything but can only get out a few halting words. Which aphasia is this?", a="Broca's aphasia",
         w=["Wernicke's aphasia", "Anterograde amnesia", "Ataxia"], ex="Broca's (expressive) aphasia damages speech production in the frontal lobe."),
    dict(f="clinic", s="Stroking an adult patient's sole makes the big toe point up. What does this suggest?", a="Upper motor neuron damage",
         w=["Lower motor neuron damage", "Normal adult reflex", "Middle ear infection"], ex="A Babinski sign in adults points to upper motor neuron (corticospinal) damage."),
    dict(f="clinic", s="A patient stands steady with eyes open but sways and nearly falls when eyes close, feet together. Which test is positive?", a="Romberg test",
         w=["Weber test", "Rinne test", "Gag reflex"], ex="A positive Romberg means poor proprioception; vision was covering for it."),
    dict(f="clinic", s="Face numbness and weakness lasted 20 minutes and then fully cleared. What was it, and why does it matter?", a="A transient ischemic attack, a warning sign of stroke",
         w=["A Babinski sign", "Retrograde amnesia", "A harmless migraine every time"], ex="TIAs resolve but signal high stroke risk."),
    dict(f="clinic", s="A patient's hand shakes more and more as it gets closer to touching your finger. Which brain region is likely affected?", a="Cerebellum",
         w=["Occipital lobe", "Medulla oblongata", "Postcentral gyrus"], ex="Intention tremor and dysmetria are cerebellar signs."),
    dict(f="gym", s="After a hard head hit, an athlete remembers the game but can't hold onto anything said in the last hour. What type of memory loss is this?", a="Anterograde amnesia",
         w=["Retrograde amnesia", "Aphasia", "Ataxia"], ex="Not forming new memories after an injury is anterograde amnesia."),
    dict(f="gym", s="On the sideline after a hit, a trainer asks the athlete to walk heel to toe in a line. What does this test?", a="Coordination (cerebellum)",
         w=["Hearing", "Taste", "Smell"], ex="Tandem gait checks cerebellar coordination and balance."),
]

ORD = [
    dict(q="Put the parts of the neurological exam in the usual order.", seq=["Mental status exam", "Cranial nerve exam", "Sensory exam", "Motor exam", "Coordination exam", "Gait exam"], ex="From the cerebrum down to how the whole system works together."),
    dict(q="Follow the corneal reflex.", seq=["Cornea is touched", "Trigeminal nerve (V) carries it in", "Brainstem", "Facial nerve (VII) carries it out", "Eyelids blink"], ex="Sensory in on V, motor out on VII."),
]
