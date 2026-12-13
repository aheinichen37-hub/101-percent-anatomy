"""Unit 10 content: muscle tissue. Data only; tools/rework/build.py writes it."""
from _kit import E, x

E("ch10-typ", """
Skeletal muscle || Voluntary, striped muscle with many nuclei per fiber. || About 40% of body mass. || conf: cardiacmuscle=Cardiac muscle is involuntary and only in the heart.
Cardiac muscle || Involuntary, striped muscle that works as one unit. || Linked by intercalated discs. || conf: skeletalmuscle=Skeletal muscle is voluntary.
Smooth muscle || Muscle with no stripes. || Its filaments crisscross instead of lining up.
Excitability || Muscle property of reacting to a signal. || Also called responsiveness. || conf: contractility=Contractility is shortening. Excitability is responding to a signal.
Contractility || Muscle property of pulling shorter with force. || Muscles can only pull, never push.
Extensibility || Muscle property of being stretched. || The triceps stretches as the biceps contracts. || conf: elasticity=Elasticity is recoiling back. Extensibility is stretching.
Elasticity || Muscle property of snapping back after a stretch. || Like a rubber band returning to shape. || conf: extensibility=Extensibility is being stretched. Elasticity is recoiling.
""")

E("ch10-str", """
Epimysium || Connective tissue sheath around a whole muscle. || Epi = upon. Order: epi- (muscle), peri- (fascicle), endo- (fiber). || conf: perimysium=Perimysium wraps fascicles.; endomysium=Endomysium wraps single fibers.
Perimysium || Connective tissue around each fascicle. || Peri = around the bundles. || conf: epimysium=Epimysium wraps the whole muscle.; endomysium=Endomysium wraps single fibers.
Endomysium || Connective tissue around each fiber. || Endo = within, around each cell. || conf: perimysium=Perimysium wraps bundles.
Fascicle || Bundle of muscle fibers. || Fasciculus = little bundle.
Tendon || Connective tissue cord from muscle to bone. || The three connective tissue layers merge into it.
Muscle fiber || One skeletal muscle cell. || Long, with many nuclei.
Sarcolemma || Cell membrane of a muscle fiber. || Sarco = flesh, lemma = husk.
Sarcoplasm || Cytoplasm of a muscle fiber. || Packed with myofibrils and mitochondria.
Sarcoplasmic reticulum || Calcium-storing network around myofibrils. || Releases Ca2+ to trigger contraction.
Myofibril || Chain of sarcomeres inside a fiber. || Hundreds per fiber. || conf: musclefiber=A fiber is the whole cell. Myofibrils are the strands inside it.
Sarcomere || Smallest contracting unit, Z-line to Z-line. || Sarcomeres shorten and the whole muscle shortens.
Z-line || Border of a sarcomere where thin filaments attach. || Z for the end of the alphabet: the end of a sarcomere. || conf: mline=The M-line is the middle. Z-lines are the ends.
A band || Dark band the length of the thick filaments. || A = dArk. It stays the same length in contraction. || conf: iband=The I band is light. The A band is dark.
I band || Light band of only thin filaments. || I = lIght. It shrinks in contraction. || conf: aband=The A band is dark. The I band is light.
H zone || Middle part of the A band with only thick filaments. || It shrinks and can disappear in contraction.
M-line || Middle line of a sarcomere holding thick filaments. || M = middle. || conf: zline=Z-lines are the ends. The M-line is the middle.
Thick filament || Myosin filament. || Myosin heads form cross-bridges. || conf: thinfilament=Thin filaments are actin.
Thin filament || Actin filament with troponin and tropomyosin. || Anchored at the Z-lines. || conf: thickfilament=Thick filaments are myosin.
Neuromuscular junction || Synapse between a motor neuron and a muscle fiber. || NMJ. ACh crosses it to start contraction.
Motor end-plate || ACh-receptor-rich patch of the muscle membrane at the NMJ. || It's the receiving side of the junction.
Acetylcholine || Neurotransmitter that triggers skeletal muscle. || ACh opens channels in the motor end-plate.
T-tubule || Tube of membrane that carries the signal deep into the fiber. || T = transverse.
Triad || T-tubule flanked by two SR sacs. || Where the signal turns into calcium release.
""")

E("ch10-con", """
Sliding filament model || Theory that thin filaments slide over thick ones to shorten a sarcomere. || Filaments don't get shorter; they overlap more.
Cross-bridge || Myosin head attached to actin. || The cross-bridge cycle repeats as long as Ca2+ and ATP are there.
Power stroke || Myosin head pivots and drags actin. || Pulls the thin filament toward the M-line.
Calcium || Ion that switches on contraction. || It binds troponin, which moves tropomyosin.
Troponin || Protein on actin that grabs calcium. || Troponin moves tropomyosin out of the way. || conf: tropomyosin=Tropomyosin is the strand that blocks the sites. Troponin binds calcium.
Tropomyosin || Strand that blocks actin's binding sites at rest. || It's moved aside when troponin binds calcium. || conf: troponin=Troponin binds calcium. Tropomyosin is the blocking strand.
ATP || Fuel that cocks the myosin head and frees it from actin. || No ATP = myosin stays stuck (rigor mortis).
Action potential || Electrical signal along the muscle membrane. || It spreads down the T-tubules.
Excitation-contraction coupling || Steps linking the electrical signal to filament sliding. || Action potential → SR releases Ca2+ → contraction.
Acetylcholinesterase || Enzyme that clears ACh from the NMJ. || Without it the muscle would stay stimulated.
Relaxation || Return to rest when calcium is pumped away. || Pumping Ca2+ back into the SR uses ATP.
Creatine phosphate || Quick backup that rebuilds ATP for a few seconds of max effort. || Fuels about 10-15 seconds of all-out work.
Anaerobic glycolysis || Fast glucose breakdown without oxygen. || Quick but only 2 ATP per glucose. || conf: aerobicrespiration=Aerobic respiration uses oxygen and makes much more ATP.
Aerobic respiration || Slow, oxygen-using glucose breakdown in mitochondria. || Far more ATP per glucose; fuels long exercise. || conf: anaerobicglycolysis=Anaerobic glycolysis needs no oxygen and makes only 2 ATP.
Lactic acid || What pyruvate becomes when oxygen runs short. || The liver turns it back into glucose.
Rigor mortis || Stiffness after death from no ATP. || Myosin can't let go of actin.
""")

E("ch10-ten", """
Motor unit || A motor neuron and the fibers it supplies. || Small units for fine control (eyes), big ones for power (thigh).
Recruitment || Calling in more motor units for more force. || Small units are recruited first, then larger ones.
Muscle tone || Slight tension in a resting muscle. || Keeps posture and readiness.
Isotonic contraction || Contraction where the muscle changes length. || Concentric or eccentric. || conf: isometriccontraction=In isometric contractions length doesn't change.
Concentric contraction || Shortening under load. || Lifting phase of a curl. || conf: eccentriccontraction=Eccentric is lengthening under load.
Eccentric contraction || Lengthening under load. || Lowering phase of a curl; causes the most soreness. || conf: concentriccontraction=Concentric is shortening.
Isometric contraction || Tension with no change in length. || Holding a plank or a wall sit. || conf: isotoniccontraction=Isotonic changes length. Isometric doesn't.
Length-tension relationship || Force depends on how much the filaments overlap. || Too stretched or too squished gives less force.
Myogram || Recording of muscle tension over time. || Shows twitches, summation and tetanus.
Twitch || Single contraction from a single signal. || Latent, contraction, relaxation phases.
Latent period || Brief delay before tension starts. || Excitation-contraction coupling is happening.
Contraction phase || Twitch phase where tension climbs. || Cross-bridges are cycling.
Relaxation phase || Twitch phase where tension falls. || Ca2+ is pumped back into the SR.
Wave summation || Twitches stacking when signals come fast. || More force from faster signaling.
Incomplete tetanus || Rapid stimulation with a little relaxation between. || Tension wobbles near its peak.
Complete tetanus || Steady max contraction with no relaxation. || Signals come so fast the muscle never relaxes. || conf: incompletetetanus=Incomplete tetanus still relaxes a little between stimuli.
Treppe || Staircase increase in tension with repeated stimuli. || Like a warm-up effect.
Size principle || Rule that small motor units are recruited before large ones. || Light loads use small units; heavy lifts add the big ones.
""")

E("ch10-fib", """
Slow oxidative fiber || Endurance fiber: slow, aerobic, hard to tire. || Type I; marathoners have more. || conf: fastglycolyticfiber=Fast glycolytic fibers are powerful but tire quickly.
Fast oxidative fiber || Middle fiber: fast but mostly aerobic. || Type IIa; trainable either direction.
Fast glycolytic fiber || Power fiber: fast, anaerobic, tires quickly. || Type IIx; sprinters and lifters have more. || conf: slowoxidativefiber=Slow oxidative fibers are endurance fibers.
Myoglobin || Muscle protein that holds oxygen. || Gives oxidative fibers their red color. || conf: hemoglobin=Hemoglobin carries O2 in blood. Myoglobin stores it in muscle.
Red muscle || Muscle that looks red from myoglobin and blood. || Mostly oxidative fibers. || conf: whitemuscle=White muscle has little myoglobin.
White muscle || Pale muscle with little myoglobin. || Mostly glycolytic fibers. || conf: redmuscle=Red muscle has lots of myoglobin.
Mitochondria || Aerobic power plants packed in oxidative fibers. || Endurance training adds more of them.
Glycogen || Stored glucose packed in glycolytic fibers. || Fuel for fast anaerobic bursts.
Capillaries || Tiny vessels dense around endurance fibers. || More capillaries = more oxygen delivery.
Postural muscles || Muscles that hold you upright all day. || Mostly slow oxidative fibers, like the back and neck muscles.
Fatigue || Muscle losing its ability to make force. || Glycolytic fibers fatigue first.
""")

E("ch10-ex", """
Hypertrophy || Muscle growth from bigger fibers. || More myofibrils per fiber, not more fibers. || conf: hyperplasia=Hyperplasia is more cells. Hypertrophy is bigger cells.
Atrophy || Muscle loss from not using it. || A cast can shrink a limb's muscles in weeks.
Hyperplasia || Growth by adding more cells. || Rare in adult skeletal muscle. || conf: hypertrophy=Hypertrophy is bigger cells. Hyperplasia is more cells.
Endurance training || Aerobic training that builds capillaries and mitochondria. || Fibers get more efficient, not much bigger. || conf: resistancetraining=Resistance training grows fiber size.
Resistance training || Lifting that grows fast fibers. || Causes hypertrophy. || conf: endurancetraining=Endurance training builds capillaries and mitochondria.
Sarcopenia || Muscle loss with aging. || Resistance training slows it.
Anabolic steroids || Testosterone-like drugs that build muscle. || Side effects include liver, heart and hormone damage.
Oxygen debt || Extra oxygen breathed after exercise to recover. || Also called EPOC: refills creatine phosphate, clears lactate.
Creatine || Supplement that tops up the muscle's phosphagen (quick ATP backup) stores. || Helps repeated short, intense efforts.
Lactic acid || Byproduct of fast anaerobic glycolysis. || Builds up when oxygen supply can't keep up.
Muscle fatigue || Force dropping during sustained work. || From low ATP, ion shifts and acid buildup.
Delayed onset muscle soreness || Soreness 1 to 3 days after unfamiliar or eccentric exercise. || DOMS comes from small muscle damage and inflammation, not trapped lactic acid.
""")
x("ch10-ex", "Oxygen debt", acc=["epoc", "excess post-exercise oxygen consumption"])

E("ch10-cs", """
Cardiac muscle || The heart's striped, involuntary muscle. || Branched cells, 1-2 nuclei.
Intercalated discs || Links between heart cells with gap junctions and desmosomes. || Unique to cardiac muscle.
Gap junction || Channel that passes ions between heart cells. || Lets the signal spread so the heart beats as one. || conf: desmosome=Desmosomes hold cells together. Gap junctions pass ions.
Desmosome || Junction that holds heart cells together as they pull. || Like rivets. || conf: gapjunction=Gap junctions pass ions. Desmosomes hold.
Pacemaker cells || Heart cells that start each beat on their own. || Found in the SA node.
Autorhythmicity || Ability to make its own rhythm with no nerve signal. || A heart keeps beating even when removed.
Plateau phase || Long flat part of a cardiac action potential. || Ca2+ entering keeps the heart from tetanus.
Smooth muscle || Involuntary muscle without stripes in organ walls. || Spindle-shaped cells.
Dense bodies || Anchor points for thin filaments in smooth muscle. || Like Z-lines scattered through the cell.
Calmodulin || Smooth muscle's calcium-binding protein. || Smooth muscle uses calmodulin instead of troponin. || conf: troponin=Troponin is in skeletal and cardiac muscle. Smooth muscle uses calmodulin.
Myosin light chain kinase || Enzyme that switches on myosin in smooth muscle. || Activated by calcium-calmodulin.
Latch-bridge mechanism || Smooth muscle's way of holding tension cheaply. || Keeps vessel walls toned for hours.
Single-unit smooth muscle || Smooth muscle that contracts as a sheet. || Gut and uterus walls. || conf: multiunitsmoothmuscle=Multiunit cells contract on their own.
Multiunit smooth muscle || Smooth muscle whose cells act alone. || Iris and large airways. || conf: singleunitsmoothmuscle=Single-unit cells contract together.
Stress-relaxation response || Smooth muscle relaxing after being stretched. || Lets the bladder and stomach fill without pressure spiking.
Varicosities || Bead-like swellings on autonomic nerves that release transmitter. || Diffuse junctions, not tidy NMJs.
""")

E("ch10-dev", """
Mesoderm || Germ layer most muscle comes from. || Middle layer.
Myoblast || Embryonic muscle cell that fuses with others. || Blast = builder.
Satellite cell || Muscle stem cell that repairs damaged fibers. || Lives under the basal lamina; key to recovery from training.
Myotube || Tube of fused myoblasts that becomes a fiber. || Why skeletal fibers have many nuclei.
Pericyte || Stem cell around small vessels that can rebuild smooth muscle. || Peri = around.
Fibrosis || Scar repair in cardiac muscle. || Cardiac muscle can barely regenerate.
Somite || Embryo block of mesoderm that becomes skeletal muscle. || Somites line up along the neural tube.
""")

NEW = {
    "ch10-ten": ["Size principle | henneman size principle; hennemans size principle | Motor units are recruited from smallest to largest as more force is needed. | -"],
    "ch10-ex": ["Delayed onset muscle soreness | doms | Muscle soreness that peaks 1 to 3 days after unaccustomed or eccentric exercise. | -"],
}

APP = [
    dict(f="gym", s="A sprinter's first 10 seconds of all-out running are mostly fueled by which quick ATP source?", a="Creatine phosphate",
         w=["Aerobic respiration", "Fat breakdown", "Lactic acid"], ex="Creatine phosphate rebuilds ATP instantly for about 10-15 seconds of max effort."),
    dict(f="gym", s="Which fiber type makes up most of an elite marathoner's leg muscles?", a="Slow oxidative fibers",
         w=["Fast glycolytic fibers", "Fast oxidative fibers", "Cardiac fibers"], ex="Slow oxidative (type I) fibers are fatigue-resistant and aerobic."),
    dict(f="gym", s="During the lowering phase of a squat, the quadriceps lengthen while still working. What contraction is this?", a="Eccentric contraction",
         w=["Concentric contraction", "Isometric contraction", "Complete tetanus"], ex="Lengthening under load is eccentric."),
    dict(f="gym", s="Holding a plank for 60 seconds uses which type of contraction?", a="Isometric contraction",
         w=["Concentric contraction", "Eccentric contraction", "Treppe"], ex="Tension without change in length is isometric."),
    dict(f="gym", s="Two days after a new workout heavy in downhill running, a client's quads ache. What is the most likely cause?", a="Delayed onset muscle soreness from eccentric work",
         w=["Lactic acid still trapped in the muscle", "Atrophy", "Rigor mortis"], ex="DOMS peaks 1-3 days after unfamiliar eccentric exercise; lactate clears within an hour."),
    dict(f="gym", s="As a lifter moves from light to near-max loads, how does the nervous system add force?", a="It recruits larger motor units after the small ones",
         w=["It adds new muscle fibers", "It switches to smooth muscle", "It lowers calcium release"], ex="The size principle: small motor units first, larger ones as force needs rise."),
    dict(f="gym", s="Months of heavy lifting make muscles bigger. What changed inside the fibers?", a="Each fiber added myofibrils (hypertrophy)",
         w=["The number of fibers tripled (hyperplasia)", "Fibers turned into tendon", "Myoglobin disappeared"], ex="Adult muscle grows mostly by hypertrophy of existing fibers."),
    dict(f="clinic", s="A patient's arm comes out of a six-week cast noticeably thinner. What happened to the muscle?", a="Disuse atrophy",
         w=["Hypertrophy", "Hyperplasia", "Fibrosis"], ex="Unused muscle loses proteins and shrinks: atrophy."),
    dict(f="clinic", s="Nerve gases block acetylcholinesterase. Why do muscles spasm?", a="ACh isn't cleared, so muscles keep getting stimulated",
         w=["Calcium can't leave the SR", "Myosin loses its heads", "Actin is destroyed"], ex="Acetylcholinesterase normally ends the signal by breaking down ACh."),
    dict(f="clinic", s="Older adults lose muscle and strength with age. What is this called, and what slows it?", a="Sarcopenia; resistance training slows it",
         w=["Hypertrophy; rest slows it", "Rigor mortis; stretching slows it", "Tetanus; caffeine slows it"], ex="Sarcopenia is age-related muscle loss; strength training is the best countermeasure."),
    dict(f="clinic", s="Why do heart muscle cells never go into sustained tetanus the way skeletal muscle can?", a="The long plateau phase stops new contractions until the heart relaxes",
         w=["Heart cells have no calcium", "The heart has no actin", "Heart cells aren't excitable"], ex="Calcium entry creates a long refractory period, so the heart must relax and refill."),
]

ORD = [
    dict(q="Put the steps of starting a skeletal muscle contraction in order.", seq=["Motor neuron releases ACh", "Action potential spreads down T-tubules", "SR releases calcium", "Calcium binds troponin", "Myosin forms cross-bridges and pulls"], ex="Nerve signal, electrical spread, calcium release, unblocking, cross-bridge cycling."),
    dict(q="Wrap a muscle from the whole muscle down to one fiber.", seq=["Epimysium", "Perimysium", "Endomysium"], ex="Around the muscle, around each fascicle, around each fiber."),
    dict(q="Put these from largest to smallest.", seq=["Muscle", "Fascicle", "Muscle fiber", "Myofibril", "Sarcomere", "Myofilament"], ex="Muscle → bundle → cell → strand → unit → filament."),
    dict(q="Put the cross-bridge cycle in order.", seq=["Myosin head binds actin", "Power stroke pulls actin", "ATP binds and myosin lets go", "ATP is split and the head re-cocks"], ex="Attach, pull, release, reset."),
    dict(q="Put the energy systems in order from fastest-acting to slowest.", seq=["Creatine phosphate", "Anaerobic glycolysis", "Aerobic respiration"], ex="Seconds, then up to about a minute or two, then minutes to hours."),
]
