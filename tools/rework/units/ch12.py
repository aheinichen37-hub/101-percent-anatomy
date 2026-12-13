"""Unit 12 content: nervous system and nervous tissue. Data only."""
from _kit import E

E("ch12-org", """
Central nervous system || The brain and spinal cord. || CNS: the command center. || conf: peripheralnervoussystem=The PNS is everything outside the brain and cord.
Peripheral nervous system || Nerves and ganglia outside the brain and cord. || PNS: the wiring to and from the body. || conf: centralnervoussystem=The CNS is the brain and spinal cord.
Somatic nervous system || Part of the nervous system for voluntary movement and conscious senses. || Soma = body. Controls skeletal muscle. || conf: autonomicnervoussystem=The autonomic system runs involuntary functions.
Autonomic nervous system || Part of the nervous system that runs the body automatically. || Sympathetic and parasympathetic divisions. || conf: somaticnervoussystem=The somatic system controls voluntary skeletal muscle.
Enteric nervous system || The gut's own nervous system. || Sometimes called the 'second brain'; it can run digestion on its own.
Gray matter || Nervous tissue full of cell bodies. || Gray because it lacks myelin. || conf: whitematter=White matter is myelinated axons.
White matter || Nervous tissue full of myelinated axons. || Myelin is fatty and looks white. || conf: graymatter=Gray matter is cell bodies.
Nucleus || Group of neuron cell bodies inside the CNS. || Same idea as a ganglion, but in the CNS. || conf: ganglion=A ganglion is in the PNS.
Ganglion || Group of neuron cell bodies outside the CNS. || Same idea as a nucleus, but in the PNS. || conf: nucleus=A nucleus is in the CNS.
Tract || Axon bundle inside the CNS. || Same idea as a nerve, but in the CNS. || conf: nerve=A nerve is in the PNS.
Nerve || Axon bundle outside the CNS. || Same idea as a tract, but in the PNS. || conf: tract=A tract is in the CNS.
Sensation || First job of the nervous system: taking in information. || Sensory input from receptors.
Integration || Nervous system job of making sense of input. || Mostly done in the CNS.
Response || Nervous system job of acting on a decision. || Muscles contract or glands secrete.
""")

E("ch12-cell", """
Neuron || The signaling cell of the nervous system. || Excitable: it fires action potentials. || conf: neuroglia=Glia support neurons but don't send signals.
Soma || The neuron's cell body. || Holds the nucleus and most organelles.
Dendrite || Input branch of a neuron. || Dendron = tree. || conf: axon=The axon carries signals away.
Axon || Output fiber of a neuron. || Usually one per neuron. || conf: dendrite=Dendrites bring signals in.
Axon hillock || Cone where the axon starts and the action potential begins. || The neuron's 'decision point'. || conf: axonterminal=The terminal is the far end that releases transmitter.
Initial segment || First stretch of the axon after the hillock. || Packed with voltage-gated Na+ channels.
Axon terminal || Tip of an axon that releases neurotransmitter. || Also called the synaptic end bulb.
Node of Ranvier || Bare gap between myelin segments. || Signals jump node to node.
Myelin sheath || Fatty wrapping that insulates an axon. || Speeds conduction up to about 100 times.
Multipolar neuron || Neuron with many dendrites and one axon. || Motor neurons and most CNS neurons.
Bipolar neuron || Neuron with one dendrite and one axon at opposite ends. || Found in the retina and smell epithelium.
Unipolar neuron || Neuron with one process that splits in two. || Most sensory neurons.
Astrocyte || Star-shaped glial cell that helps make the blood-brain barrier. || The most common CNS glia.
Oligodendrocyte || CNS glial cell that myelinates many axons. || Oligo = few branches, each wrapping an axon. || conf: schwanncell=Schwann cells are PNS and wrap one axon.
Microglia || Small immune glia of the CNS. || They eat debris and microbes.
Ependymal cell || Glial cell lining the brain's ventricles. || Helps make and move CSF.
Schwann cell || PNS glial cell that myelinates one axon segment. || Helps PNS axons regrow after injury. || conf: oligodendrocyte=Oligodendrocytes are CNS and myelinate many axons.
Satellite cell || PNS glial cell around cell bodies in ganglia. || Supports and protects them.
Blood-brain barrier || Tight wall limiting what crosses from blood into the brain. || Tight junctions in capillaries plus astrocytes. Many drugs can't cross.
""")

E("ch12-ap", """
Resting membrane potential || Inside-negative charge of a neuron at rest. || About -70 mV, set by the Na+/K+ pump and K+ leak.
-70 mV || Usual resting voltage of a neuron. || The inside is 70 millivolts more negative than the outside.
Depolarization || Inside of the cell becoming more positive. || Na+ rushing in. || conf: repolarization=Repolarization is returning toward rest.; hyperpolarization=Hyperpolarization goes more negative.
Repolarization || Return toward the resting voltage. || K+ flowing out. || conf: depolarization=Depolarization moves toward positive.
Hyperpolarization || Dropping below the resting voltage. || K+ channels stay open a bit too long. || conf: depolarization=Depolarization moves toward positive.
Threshold || Voltage that triggers an action potential. || About -55 mV.
Action potential || Full-size electrical spike that travels down the axon. || All-or-none. || conf: gradedpotential=Graded potentials vary in size and fade with distance.
Graded potential || Local voltage change that can be big or small. || Fades with distance; can add up to threshold. || conf: actionpotential=An action potential is all-or-none and travels.
Voltage-gated sodium channel || Channel that opens at threshold and lets Na+ in. || Drives depolarization.
Voltage-gated potassium channel || Slower channel that lets K+ out. || Drives repolarization.
Sodium-potassium pump || ATP pump moving 3 Na+ out and 2 K+ in. || Keeps the gradients ready.
Absolute refractory period || Time when no stimulus can fire another action potential. || Na+ channels are inactivated. || conf: relativerefractoryperiod=In the relative period a strong stimulus can fire one.
Relative refractory period || Time when only a strong stimulus can fire another action potential. || The membrane is hyperpolarized. || conf: absoluterefractoryperiod=In the absolute period nothing can fire one.
All-or-none || The rule that an action potential fires fully or not at all. || Stronger stimuli fire more often, not bigger spikes.
Saltatory conduction || Action potential jumping between nodes of Ranvier. || Saltare = to leap. Fast. || conf: continuousconduction=Continuous conduction is slower, along unmyelinated axons.
Continuous conduction || Action potential spreading along every bit of an unmyelinated axon. || Slower than saltatory. || conf: saltatoryconduction=Saltatory conduction jumps along myelinated axons.
Ligand-gated channel || Channel opened by a chemical binding. || At synapses, neurotransmitters open them.
Mechanically gated channel || Channel opened by stretch or pressure. || Touch receptors use them.
""")

E("ch12-syn", """
Synapse || Communication point between a neuron and its target. || Usually chemical.
Chemical synapse || Synapse that uses a neurotransmitter across a gap. || Most synapses are chemical. || conf: electricalsynapse=Electrical synapses pass ions through gap junctions.
Electrical synapse || Synapse where ions flow straight through gap junctions. || Very fast; common in heart and smooth muscle. || conf: chemicalsynapse=Chemical synapses use neurotransmitters.
Synaptic cleft || Tiny gap that neurotransmitter crosses. || About 20 nanometers wide.
Presynaptic neuron || The sending neuron at a synapse. || Pre = before. || conf: postsynapticneuron=The postsynaptic cell receives.
Postsynaptic neuron || The receiving cell at a synapse. || Post = after. || conf: presynapticneuron=The presynaptic neuron sends.
Synaptic vesicle || Sac of neurotransmitter in the axon terminal. || Releases by exocytosis.
Calcium || Ion whose entry makes the axon terminal release transmitter. || Ca2+ triggers vesicles to fuse.
EPSP || Small depolarization that nudges a neuron toward firing. || Excitatory postsynaptic potential. || conf: ipsp=An IPSP hyperpolarizes and inhibits.
IPSP || Small hyperpolarization that holds a neuron back. || Inhibitory postsynaptic potential. || conf: epsp=An EPSP depolarizes and excites.
Spatial summation || Many synapses firing at once adding up. || Spatial = space: different places. || conf: temporalsummation=Temporal summation is one synapse firing fast.
Temporal summation || One synapse firing rapidly adding up. || Temporal = time. || conf: spatialsummation=Spatial summation is many synapses at once.
Acetylcholine || Transmitter of the neuromuscular junction. || Also used by all autonomic preganglionic neurons.
Glutamate || Brain's main 'go' transmitter. || The most common excitatory transmitter. || conf: gaba=GABA is the brain's main inhibitory transmitter.
GABA || Brain's main 'stop' transmitter. || Anti-anxiety drugs boost GABA. || conf: glutamate=Glutamate is the main excitatory transmitter.
Glycine || Inhibitory transmitter mostly in the spinal cord. || Also an amino acid.
Norepinephrine || Sympathetic nervous system transmitter. || Also called noradrenaline.
Dopamine || Transmitter for movement and reward. || Its loss in the basal nuclei causes Parkinson's disease.
Serotonin || Transmitter linked to mood, sleep and appetite. || SSRIs boost it.
Neuropeptide || Small protein used as a transmitter, like endorphins. || Endorphins dull pain during long exercise.
Ionotropic receptor || Receptor that is an ion channel; fast. || Ion + tropic: acts on ions directly. || conf: metabotropicreceptor=Metabotropic receptors work through G proteins and are slower.
Metabotropic receptor || G-protein receptor; slower and longer-lasting. || Works through second messengers. || conf: ionotropicreceptor=Ionotropic receptors are ion channels and fast.
Neurotransmitter || Chemical a neuron releases to signal across a synapse. || Examples: ACh, glutamate, GABA, dopamine.
Reuptake || Pumping neurotransmitter back into the sending neuron. || SSRIs block serotonin reuptake.
""")

NEW = {
    "ch12-syn": [
        "Neurotransmitter | neurotransmitters | Chemical messenger released by a neuron at a synapse. | -",
        "Reuptake | | Pumping of a neurotransmitter back into the presynaptic terminal to end its signal. | -",
    ],
}

APP = [
    dict(f="clinic", s="In multiple sclerosis, myelin in the brain and spinal cord is destroyed. Why do signals slow down?", a="Action potentials can no longer jump from node to node",
         w=["Neurons can't make ATP", "Dendrites disappear", "Synapses stop using calcium"], ex="Without myelin, saltatory conduction fails and signals crawl or stop."),
    dict(f="clinic", s="A dentist's local anesthetic blocks voltage-gated sodium channels in a nerve. What does that prevent?", a="Action potentials, so pain signals can't travel",
         w=["Neurotransmitter breakdown", "Myelin formation", "Potassium leaking in"], ex="Without Na+ influx there's no depolarization, so no action potential."),
    dict(f="clinic", s="In Parkinson's disease, neurons in the basal nuclei lose a transmitter that helps start smooth movement. Which one?", a="Dopamine",
         w=["Serotonin", "GABA", "Glycine"], ex="Dopamine loss in the basal nuclei causes tremor and slow movement."),
    dict(f="clinic", s="Many medications can't reach the brain from the blood. What blocks them?", a="The blood-brain barrier",
         w=["The myelin sheath", "The synaptic cleft", "The node of Ranvier"], ex="Tight capillary walls and astrocytes form the blood-brain barrier."),
    dict(f="clinic", s="A common class of antidepressants keeps serotonin in the synapse longer. How?", a="By blocking serotonin reuptake",
         w=["By making more vesicles", "By blocking sodium channels", "By destroying receptors"], ex="SSRIs stop the presynaptic neuron from pumping serotonin back in."),
    dict(f="gym", s="Late in a long run, many runners feel less pain and a 'runner's high'. Which transmitters are often credited?", a="Endorphins (neuropeptides)",
         w=["Glycine", "Acetylcholine", "GABA"], ex="Endorphins are opioid neuropeptides that dull pain; endocannabinoids also play a part."),
    dict(f="gym", s="A weak stimulus fires a motor neuron's action potential at full size. A strong stimulus also gives full-size spikes. How does the neuron signal 'stronger'?", a="By firing more action potentials per second",
         w=["By making each spike bigger", "By releasing a different transmitter", "By changing to continuous conduction"], ex="Action potentials are all-or-none; intensity is coded by frequency."),
    dict(f="gym", s="Myelinated motor axons carry the 'jump' signal to leg muscles. Why are they faster than unmyelinated fibers?", a="Saltatory conduction skips between nodes",
         w=["They have more dendrites", "They use electrical synapses", "They have no refractory period"], ex="Jumping node to node is much faster than continuous conduction."),
    dict(f="gym", s="Many small inputs arriving at once at a motor neuron add up and reach threshold. What is this called?", a="Spatial summation",
         w=["Temporal summation", "Repolarization", "Reuptake"], ex="Inputs from many synapses at the same moment add in space."),
]

ORD = [
    dict(q="Put the phases of an action potential in order.", seq=["Resting at -70 mV", "Threshold reached at about -55 mV", "Depolarization as Na+ rushes in", "Repolarization as K+ flows out", "Hyperpolarization", "Back to rest"], ex="Rest, threshold, Na+ in, K+ out, undershoot, rest."),
    dict(q="Put the steps of a chemical synapse in order.", seq=["Action potential reaches the axon terminal", "Calcium enters the terminal", "Vesicles release neurotransmitter", "Transmitter binds postsynaptic receptors", "Transmitter is broken down or taken back up"], ex="Arrival, Ca2+ entry, exocytosis, binding, clearing."),
    dict(q="Follow a signal through a neuron.", seq=["Dendrites", "Soma", "Axon hillock", "Axon", "Axon terminal"], ex="Input, cell body, trigger zone, cable, output."),
    dict(q="Put the nervous system's three jobs in order.", seq=["Sensation", "Integration", "Response"], ex="Take in information, decide, act."),
]
