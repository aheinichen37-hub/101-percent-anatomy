"""Unit 2 content: chemistry. Data only; tools/rework/build.py writes it."""
from _kit import X, x

A = "ch2-atom"
x(A, "Matter", ["Anything with mass that occupies space."], "Solids, liquids and gases are all matter.")
x(A, "Mass", ["How much matter something contains, whatever the gravity."], "Mass stays the same on the Moon; weight doesn't.", conf={"weight": "Weight depends on gravity. Mass doesn't."})
x(A, "Weight", ["The force of gravity acting on a mass."], "An astronaut weighs less on the Moon but has the same mass.", conf={"mass": "Mass is the amount of matter. Weight is gravity's pull on it."})
x(A, "Element", ["Pure substance made of only one kind of atom, like oxygen or carbon."], "Elements are listed on the periodic table.", conf={"compound": "A compound has two or more elements bonded. An element is one kind of atom."})
x(A, "Compound", ["Two or more different elements chemically bonded, like water."], "Water (H2O) is a compound of hydrogen and oxygen.", conf={"element": "An element is one kind of atom. A compound joins different elements.", "molecule": "Molecule is any bonded group of atoms. A compound must have different elements."})
x(A, "Atom", ["Smallest particle that still acts like its element."], "Atom = 'uncuttable', though it has smaller parts.")
x(A, "Proton", ["Positive particle in the nucleus."], "Protons = positive; their number sets which element it is.", conf={"neutron": "Neutrons have no charge. Protons are positive.", "electron": "Electrons are negative and orbit outside the nucleus."})
x(A, "Neutron", ["Uncharged particle in the nucleus."], "Neutron = neutral.", conf={"proton": "Protons are positive. Neutrons are neutral."})
x(A, "Electron", ["Negative particle around the nucleus."], "Electrons form bonds; they're lost or gained to make ions.", conf={"proton": "Protons are positive and in the nucleus. Electrons are negative."})
x(A, "Atomic number", ["Count of protons, which tells you the element."], "Carbon is always 6 protons.", conf={"massnumber": "Mass number adds the neutrons. Atomic number is protons only."})
x(A, "Mass number", ["Protons plus neutrons."], "Electrons weigh so little they're left out.", conf={"atomicnumber": "Atomic number is protons only. Mass number adds neutrons."})
x(A, "Isotope", ["Same element, different number of neutrons."], "Carbon-12 and carbon-14 are isotopes: same protons, different neutrons.")
x(A, "Radioactive isotope", ["Isotope that breaks down and gives off radiation."], "Used in PET scans and to treat thyroid disease.")
x(A, "Half-life", ["Time for half of a radioactive sample to break down."], "After two half-lives, a quarter is left.")
x(A, "Electron shell", ["Energy level around the nucleus that holds electrons."], "The first shell holds 2 electrons, the next ones up to 8 (for the elements in the body).")
x(A, "Valence shell", ["Outermost shell, whose electrons form bonds."], "Valence electrons decide how an atom bonds.")
x(A, "Octet rule", ["Atoms tend to bond until their outer shell holds 8 electrons."], "Octet = eight.")
x(A, "Oxygen", ["Element that makes up about 65% of body mass, mostly in water."], "Then carbon, hydrogen and nitrogen: together about 96% of the body.")

B = "ch2-bond"
x(B, "Molecule", ["Group of atoms held together by bonds, like O2 or H2O."], "O2 is a molecule but not a compound; H2O is both.")
x(B, "Ion", ["Charged atom from gaining or losing electrons."], "Na+, K+, Cl- and Ca2+ are key body ions.")
x(B, "Cation", ["Positive ion."], "Cation: the 't' looks like a plus sign.", conf={"anion": "An anion is negative. A cation is positive."})
x(B, "Anion", ["Negative ion."], "Anion: A Negative ION.", conf={"cation": "A cation is positive. An anion is negative."})
x(B, "Ionic bond", ["Bond between a cation and an anion that attract each other."], "Table salt (NaCl) is held by ionic bonds.", conf={"covalentbond": "Covalent bonds share electrons. Ionic bonds are attraction between ions."})
x(B, "Electrolyte", ["Substance that splits into ions in water and carries current."], "Sodium and potassium are electrolytes lost in sweat.")
x(B, "Covalent bond", ["Bond formed when two atoms share electrons."], "The strongest bonds in body molecules.", conf={"ionicbond": "Ionic bonds transfer electrons. Covalent bonds share them."})
x(B, "Nonpolar covalent bond", ["Covalent bond with electrons shared evenly."], "Found in O2 and between carbon and hydrogen.", close={"covalentbond": "Close. Polar or nonpolar?"},
  conf={"polarcovalentbond": "Polar bonds share unevenly. This one shares evenly."})
x(B, "Polar covalent bond", ["Covalent bond with electrons shared unevenly, as in water."], "Oxygen pulls electrons harder than hydrogen, making water polar.", close={"covalentbond": "Close. Polar or nonpolar?"},
  conf={"nonpolarcovalentbond": "Nonpolar bonds share evenly. This one shares unevenly."})
x(B, "Hydrogen bond", ["Weak attraction that holds water molecules to each other and DNA strands together."], "Weak alone, strong in large numbers.")

Rx = "ch2-rxn"
x(Rx, "Metabolism", ["Every chemical reaction happening in the body."], "Anabolism builds, catabolism breaks down; together they make metabolism.")
x(Rx, "Reactant", ["Substance you start with in a reaction."], "Reactants → products.", conf={"product": "Products are what's made. Reactants are what you start with."})
x(Rx, "Product", ["Substance that comes out of a reaction."], "Reactants → products.", conf={"reactant": "Reactants are the starting substances. Products are what's made."})
x(Rx, "Kinetic energy", ["Energy an object has because it's moving."], "Kinetic = motion (kinesiology studies movement).", conf={"potentialenergy": "Potential energy is stored. Kinetic is moving."})
x(Rx, "Potential energy", ["Stored energy, like in a chemical bond or a stretched spring."], "ATP's bonds hold potential energy.", conf={"kineticenergy": "Kinetic energy is motion. Potential is stored."})
x(Rx, "Synthesis reaction", ["Reaction that builds something bigger from smaller pieces."], "A + B → AB. It's anabolic.", conf={"decompositionreaction": "Decomposition breaks things apart. Synthesis builds."})
x(Rx, "Decomposition reaction", ["Reaction that breaks something big into smaller pieces."], "AB → A + B. It's catabolic.", conf={"synthesisreaction": "Synthesis builds. Decomposition breaks apart."})
x(Rx, "Exchange reaction", ["Reaction where partners swap."], "AB + CD → AD + BC.")
x(Rx, "Reversible reaction", ["Reaction that can go forward or backward."], "Shown with a double arrow (⇌).")
x(Rx, "Activation energy", ["Energy hill a reaction must get over to begin."], "Enzymes lower this hill.")
x(Rx, "Catalyst", ["Something that speeds a reaction and comes out unchanged."], "Enzymes are the body's catalysts.", close={"enzyme": "Close: an enzyme is the body's protein version. Name the general term."})
x(Rx, "Enzyme", ["Biological catalyst, usually a protein."], "Names often end in -ase: lactase, amylase.", close={"catalyst": "Close: that's the general term. Name the body's protein version."})

I = "ch2-inorg"
x(I, "Inorganic compound", ["Compound such as water, salts, acids or bases that usually lacks carbon-hydrogen bonds."], "CO2 has carbon but no C-H bonds, so it's inorganic.", conf={"organiccompound": "Organic compounds have carbon bonded to hydrogen. Inorganic ones usually don't."})
x(I, "Water", ["Compound that makes up most of the body's weight and dissolves most substances."], "It absorbs lots of heat, so it buffers body temperature.")
x(I, "Solvent", ["The liquid that does the dissolving."], "Water is the body's universal solvent.", conf={"solute": "The solute is what gets dissolved. The solvent does the dissolving."})
x(I, "Solution", ["Clear, even mix of solute in solvent that never settles."], "Salt water is a solution.", conf={"suspension": "A suspension settles out. A solution stays evenly mixed."})
x(I, "Colloid", ["Mixture whose medium-size particles stay suspended without settling."], "Plasma proteins in blood form a colloid.", conf={"suspension": "A suspension settles. A colloid stays suspended."})
x(I, "Suspension", ["Mixture whose large particles settle if it sits still."], "Spin blood and the cells settle: a suspension.", conf={"colloid": "A colloid doesn't settle. A suspension does."})
x(I, "Dehydration synthesis", ["Building a bond by pulling out a water molecule."], "De-hydrate = remove water. It builds polymers.", conf={"hydrolysis": "Hydrolysis adds water to break bonds. Dehydration synthesis removes water to build."})
x(I, "Hydrolysis", ["Splitting a bond by adding water."], "Hydro = water, lysis = split. Digestion is hydrolysis.", conf={"dehydrationsynthesis": "That removes water to build. Hydrolysis adds water to break."})
x(I, "Salt", ["Ionic compound that dissolves into ions besides H+ and OH-."], "NaCl splits into Na+ and Cl-.")
x(I, "Acid", ["Substance that gives off H+ in water."], "More H+ = lower pH = more acidic.", conf={"base": "A base takes up H+ or gives OH-. An acid gives off H+."})
x(I, "Base", ["Substance that soaks up H+ or gives off OH-."], "Bases raise pH; bicarbonate is the body's key base.", conf={"acid": "An acid gives off H+. A base takes it up."})
x(I, "pH", ["Measure of how acidic or basic a solution is."], "Each pH step is 10 times the H+ concentration. Blood is about 7.35-7.45.")
x(I, "7", ["Neutral pH."], "Below 7 is acidic, above 7 is basic.")
x(I, "Buffer", ["Chemical system that keeps pH from swinging."], "The bicarbonate buffer keeps blood near pH 7.4.")

O = "ch2-org"
x(O, "Organic compound", ["Carbon-based compound with C-H bonds."], "Carbohydrates, lipids, proteins and nucleic acids are all organic.", conf={"inorganiccompound": "Inorganic compounds usually lack C-H bonds. Organic ones have them."})
x(O, "Carbohydrate", ["Sugars and starches that cells burn first for energy."], "Carbo-hydrate: carbon + water, about CH2O per unit.")
x(O, "Monosaccharide", ["Simplest sugar, one unit."], "Mono = one. Glucose, fructose, galactose.", conf={"disaccharide": "Di = two units. Mono = one.", "polysaccharide": "Poly = many units. Mono = one."})
x(O, "Glucose", ["Main sugar cells burn for energy."], "Blood sugar is glucose.")
x(O, "Disaccharide", ["Sugar made of two units."], "Sucrose, lactose and maltose.", conf={"monosaccharide": "Mono = one unit. Di = two.", "polysaccharide": "Poly = many. Di = two."})
x(O, "Polysaccharide", ["Sugar made of many units, like starch or glycogen."], "Poly = many.", conf={"disaccharide": "Di = two units. Poly = many."})
x(O, "Glycogen", ["Animal storage form of glucose, kept in liver and muscle."], "Muscles burn glycogen during hard exercise; 'hitting the wall' is running out.")
x(O, "Lipid", ["Fats, oils and steroids: they don't mix with water."], "Lipids store energy, build membranes and make hormones.")
x(O, "Triglyceride", ["Main stored fat: glycerol plus three fatty acids."], "Tri = three fatty acids.", conf={"phospholipid": "Phospholipids have two fatty acids and a phosphate. Triglycerides have three fatty acids."})
x(O, "Saturated fatty acid", ["Fatty acid with no double bonds, solid at room temperature."], "Saturated with hydrogen. Butter is high in it.", conf={"unsaturatedfattyacid": "Unsaturated has double bonds and kinks. Saturated is straight."})
x(O, "Unsaturated fatty acid", ["Fatty acid with double bonds and kinks, liquid at room temperature."], "Olive oil is high in it.", conf={"saturatedfattyacid": "Saturated has no double bonds. Unsaturated has them."})
x(O, "Phospholipid", ["Lipid with a water-loving head and two water-fearing tails."], "Two layers of them make the cell membrane.", conf={"triglyceride": "Triglycerides have three fatty acids and store fat. Phospholipids build membranes."})
x(O, "Steroid", ["Lipid with four fused carbon rings."], "Cholesterol, testosterone, estrogen and cortisol are steroids.")
x(O, "Prostaglandin", ["Fatty-acid-based local signal that causes inflammation and pain."], "Ibuprofen and aspirin block prostaglandin production.")
x(O, "Amino acid", ["Building block of protein; 20 kinds."], "Each has an amino group, a carboxyl group and a unique side chain (R group).")
x(O, "Peptide bond", ["Bond that joins amino acids into a chain."], "Formed by dehydration synthesis.")
x(O, "Protein", ["Folded chain of amino acids, like an enzyme or keratin."], "Shape decides function.")
x(O, "Denaturation", ["When a protein unfolds and stops working."], "Cooking an egg white denatures its proteins.")
x(O, "Substrate", ["What an enzyme works on."], "Lock and key: the substrate fits the enzyme's active site.", conf={"activesite": "The active site is the pocket on the enzyme. The substrate fits into it."})
x(O, "Active site", ["Pocket on an enzyme that the substrate fits into."], "Change its shape (denaturation) and the enzyme stops working.", conf={"substrate": "The substrate is the molecule. The active site is the pocket it fits."})
x(O, "Nucleotide", ["Unit of DNA or RNA: sugar, phosphate and base."], "Nucleotides chain into nucleic acids.")
x(O, "DNA", ["Double helix that carries genes."], "Sugar is deoxyribose; bases A, T, C, G.", conf={"rna": "RNA is single-stranded and helps make proteins. DNA is the double helix."})
x(O, "RNA", ["Single-stranded nucleic acid with uracil instead of thymine."], "Sugar is ribose; bases A, U, C, G.", conf={"dna": "DNA is the double-stranded gene carrier. RNA is single-stranded."})
x(O, "ATP", ["The cell's energy currency."], "Breaking its last phosphate bond releases energy for muscle contraction and pumps.")
x(O, "Fatty acid", ["Long hydrocarbon chain that makes up the tails of fats."], "Three of them plus glycerol make a triglyceride.")
x(O, "Glycerol", ["Three-carbon backbone of a triglyceride."], "Glycerol + 3 fatty acids = triglyceride.")
x(O, "Cofactor", ["Non-protein helper, like zinc or iron, that an enzyme needs."], "Organic cofactors, often from vitamins, are called coenzymes.")
x(O, "Nucleic acid", ["Chain of nucleotides: DNA or RNA."], "Found first in the nucleus, hence the name.")

NEW = {
    "ch2-org": [
        "Fatty acid | fatty acids | Long hydrocarbon chain with an acid group at one end; three join glycerol to make a triglyceride. | -",
        "Glycerol | | Three-carbon molecule that forms the backbone of a triglyceride. | -",
        "Cofactor | cofactors; coenzyme | Non-protein helper, such as a mineral or vitamin, that an enzyme needs to work. | -",
        "Nucleic acid | nucleic acids | Large molecule built from nucleotides, such as DNA or RNA. | -",
    ],
}

APP = [
    dict(f="clinic", s="Doctors treat an overactive thyroid with iodine-131, which gives off radiation as it breaks down. What is iodine-131?",
         a="Radioactive isotope", w=["Cation", "Electrolyte", "Anion"], ex="It has extra neutrons that make it unstable, so it decays and releases radiation."),
    dict(f="clinic", s="A patient vomits for days and loses lots of stomach acid. Normal blood pH is 7.35 to 7.45. Which way does their blood pH move?",
         a="Up: blood becomes more basic", w=["Down: blood becomes more acidic", "To exactly 7, neutral", "Nowhere: pH can't change"], ex="Losing acid (H+) leaves the blood more basic, a condition called alkalosis."),
    dict(f="clinic", s="A very high fever is dangerous partly because heat makes enzymes lose their shape and stop working. What is this called?",
         a="Denaturation", w=["Hydrolysis", "Dehydration synthesis", "Ionic bonding"], ex="Heat breaks the weak bonds holding a protein's shape, so its active site no longer fits."),
    dict(f="clinic", s="People with lactose intolerance lack the enzyme that splits lactose into two simple sugars using water. What kind of reaction does that enzyme run?",
         a="Hydrolysis", w=["Dehydration synthesis", "Exchange reaction", "Synthesis reaction"], ex="Lactase adds water to split the disaccharide lactose: hydrolysis."),
    dict(f="clinic", s="Ibuprofen eases swelling and pain by blocking production of which lipid signal?",
         a="Prostaglandins", w=["Triglycerides", "Phospholipids", "Glycogen"], ex="Prostaglandins drive local inflammation and pain; NSAIDs reduce how many are made."),
    dict(f="gym", s="Sports drinks replace sodium and potassium lost in sweat. What are these charged minerals called?",
         a="Electrolytes", w=["Isotopes", "Lipids", "Enzymes"], ex="Electrolytes break into ions in water and are lost in sweat."),
    dict(f="gym", s="During a hard interval, muscles release acid, yet blood pH barely changes. What keeps it steady?",
         a="Buffers", w=["Enzymes", "Isotopes", "Catalysts"], ex="Buffers such as bicarbonate soak up extra H+, keeping blood near pH 7.4."),
    dict(f="gym", s="Partway through a long run, the body breaks down stored glycogen for fuel. Where is most glycogen stored?",
         a="Liver and skeletal muscle", w=["Fat tissue", "Bones", "Blood plasma"], ex="Glycogen is stored mainly in the liver and skeletal muscles."),
    dict(f="gym", s="What molecule do muscle fibers spend directly to power each contraction?",
         a="ATP", w=["Glucose", "Glycogen", "Triglyceride"], ex="ATP releases energy when its last phosphate bond breaks; glucose and fat are used to remake ATP."),
    dict(f="gym", s="For long, easy endurance work, the body's biggest energy store is fat. In what form is it stored?",
         a="Triglycerides", w=["Phospholipids", "Steroids", "Polysaccharides"], ex="Stored body fat is triglycerides: glycerol plus three fatty acids."),
    dict(f="gym", s="Why does the water in the body help keep temperature steady during exercise?",
         a="It absorbs a lot of heat before its temperature rises", w=["It has no hydrogen bonds", "It is an organic compound", "It is a lipid"], ex="Hydrogen bonds give water a high heat capacity, so it soaks up heat."),
    dict(f="gym", s="Testosterone and anabolic steroids share their four-ring structure with which lipid?",
         a="Cholesterol", w=["Glucose", "Amino acids", "ATP"], ex="Steroid hormones are built from cholesterol's four fused carbon rings."),
]

ORD = [
    dict(q="Build a protein: put the steps in order.", seq=["Amino acids", "Peptide bonds form", "Polypeptide chain", "Folded protein"], ex="Amino acids link by peptide bonds into a chain that folds into a working protein."),
    dict(q="Put the carbohydrates in order from smallest to largest.", seq=["Monosaccharide", "Disaccharide", "Polysaccharide"], ex="One sugar, two sugars, many sugars."),
    dict(q="Go from the center of an atom outward.", seq=["Nucleus (protons and neutrons)", "Inner electron shell", "Valence shell"], ex="The nucleus is in the center; the outermost shell is the valence shell."),
    dict(q="Put these in order from most acidic to most basic.", seq=["Stomach acid (about pH 2)", "Pure water (pH 7)", "Blood (about pH 7.4)", "Bleach (about pH 13)"], ex="Lower pH means more H+ and more acidic."),
    dict(q="Put these in order from smallest to largest.", seq=["Proton", "Atom", "Molecule", "Macromolecule"], ex="Subatomic particles make atoms, atoms make molecules, and small molecules link into macromolecules like proteins."),
]
