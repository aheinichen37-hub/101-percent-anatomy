"""Unit 3 content: cells (membrane, transport, nucleus, protein synthesis, differentiation).
The older picture decks (u1-org, u1-fn, u1-mit) keep their own format and aren't reworked here.
Data only; tools/rework/build.py writes it."""
from _kit import X, x

M = "ch3-mem"
x(M, "Plasma membrane", ["Thin, flexible boundary that controls what enters and leaves a cell."], "A fluid mosaic of lipids with proteins floating in it.")
x(M, "Phospholipid", ["The main lipid of the membrane: polar head, two nonpolar tails."], "Heads face water; tails hide inside the bilayer.")
x(M, "Phospholipid bilayer", ["Double sheet of lipids, tails inward, that forms the membrane's core."], "Small nonpolar molecules (O2, CO2) slip straight through it.", close={"bilayer": "That's accepted too. Try the full name."})
x(M, "Hydrophobic", ["Repels water; describes phospholipid tails."], "Phobia = fear: water-fearing.", conf={"hydrophilic": "Hydrophilic is water-loving. Hydrophobic is water-fearing."})
x(M, "Hydrophilic", ["Attracted to water; describes phospholipid heads."], "Philia = love: water-loving.", conf={"hydrophobic": "Hydrophobic is water-fearing. Hydrophilic is water-loving."})
x(M, "Amphipathic", ["Having a water-loving part and a water-fearing part."], "Amphi = both: phospholipids are amphipathic.")
x(M, "Intracellular fluid", ["Fluid inside cells, also called cytosol."], "Intra = within. About two-thirds of body water.", conf={"extracellularfluid": "Extra = outside. Intra = inside."})
x(M, "Extracellular fluid", ["All fluid outside cells, including plasma and interstitial fluid."], "Extra = outside.", conf={"intracellularfluid": "Intra = inside. Extra = outside.", "interstitialfluid": "That's only the fluid between cells. Name all fluid outside cells."})
x(M, "Interstitial fluid", ["Fluid that bathes cells in the spaces between them."], "Inter = between. It's extracellular fluid outside the blood.", conf={"extracellularfluid": "That includes plasma too. Name just the fluid between cells."})
x(M, "Integral protein", ["Protein that spans or sits within the lipid bilayer."], "Channels, carriers and receptors are integral proteins.", conf={"peripheralprotein": "Peripheral proteins sit on the surface. Integral ones are embedded."})
x(M, "Peripheral protein", ["Protein loosely attached to the membrane's inner or outer surface."], "Peri = around the edge.", conf={"integralprotein": "Integral proteins are embedded. Peripheral ones sit on the surface."})
x(M, "Channel protein", ["Membrane protein that forms a pore for specific ions."], "Ions like Na+ and K+ can't cross lipids, so they use channels.")
x(M, "Receptor", ["Membrane protein that binds a signal, such as a hormone."], "Receptor + ligand = signal received.", conf={"ligand": "The ligand is the molecule that binds. The receptor is the protein it binds to."})
x(M, "Ligand", ["Signal molecule that fits a receptor."], "Ligare = to bind.", conf={"receptor": "The receptor is the protein. The ligand is what binds to it."})
x(M, "Glycoprotein", ["Membrane protein with sugar chains attached."], "Glyco = sugar. They act as ID tags (blood type markers are glycoproteins and glycolipids).")
x(M, "Glycocalyx", ["Sugar coat on the outside of the cell that works as an ID badge."], "Immune cells read it to tell self from non-self.")
x(M, "Cholesterol", ["Lipid in the membrane that steadies its fluidity."], "It keeps the membrane from getting too stiff or too runny.")
x(M, "Carrier protein", ["Membrane protein that changes shape to move a specific substance across."], "Glucose enters most cells on a carrier protein.", conf={"channelprotein": "A channel is an open pore. A carrier changes shape to move its cargo."})

T = "ch3-tr"
x(T, "Passive transport", ["Crossing the membrane down a gradient with no ATP."], "Diffusion, facilitated diffusion and osmosis are all passive.", conf={"activetransport": "Active transport uses ATP. Passive doesn't."})
x(T, "Active transport", ["Crossing the membrane with ATP, usually up a gradient."], "Like pushing a ball uphill: it costs energy.", conf={"passivetransport": "Passive transport needs no ATP. Active does."})
x(T, "Concentration gradient", ["Difference in how concentrated something is from one place to another."], "Things move down a gradient on their own: high to low.")
x(T, "Selective permeability", ["Letting some substances through but blocking others."], "Small nonpolar molecules pass easily; ions and large molecules need help.")
x(T, "Diffusion", ["Molecules spreading from high to low concentration on their own."], "O2 and CO2 diffuse straight through the bilayer.", conf={"osmosis": "Osmosis is just water. Diffusion is any substance.", "facilitateddiffusion": "That uses a protein. Simple diffusion goes straight through the lipids."})
x(T, "Facilitated diffusion", ["Passive movement through a channel or carrier protein."], "Down the gradient, no ATP, but needs a protein.", conf={"activetransport": "Active transport needs ATP. Facilitated diffusion is still passive."})
x(T, "Osmosis", ["Water moving across a membrane toward more solute."], "Water follows solute.", conf={"diffusion": "Diffusion is any substance. Osmosis is water."})
x(T, "Tonicity", ["Whether a solution makes cells gain, lose or keep water."], "Hypo-, hyper- or isotonic.")
x(T, "Hypotonic", ["Fewer solutes than inside the cell; cells swell."], "Hypo = under: less solute, so water rushes in. Hippo-tonic: cells swell like a hippo.", conf={"hypertonic": "Hypertonic has more solute and shrinks cells. Hypotonic swells them."})
x(T, "Hypertonic", ["More solutes than inside the cell; cells shrink."], "Hyper = over: more solute outside, so water leaves.", conf={"hypotonic": "Hypotonic swells cells. Hypertonic shrinks them."})
x(T, "Isotonic", ["Same solute level as the cell; no net water movement."], "Iso = equal. Normal saline (0.9% NaCl) is isotonic.")
x(T, "Solute", ["What gets dissolved in a solution."], "Salt is the solute; water is the solvent.")
x(T, "Sodium-potassium pump", ["ATP-powered pump that sends 3 Na+ out and brings 2 K+ in."], "It keeps Na+ high outside and K+ high inside, which nerves and muscles rely on.")
x(T, "Endocytosis", ["Bringing material in by wrapping it in membrane."], "Endo = in.", conf={"exocytosis": "Exo = out. Endo = in."})
x(T, "Phagocytosis", ["Cell eating: engulfing big particles like bacteria."], "Phago = eat. White blood cells do this.", conf={"pinocytosis": "Pinocytosis is drinking fluid. Phagocytosis is eating particles."})
x(T, "Pinocytosis", ["Cell drinking: taking in droplets of fluid."], "Pino = drink.", conf={"phagocytosis": "Phagocytosis eats big particles. Pinocytosis drinks fluid."})
x(T, "Receptor-mediated endocytosis", ["Endocytosis that only grabs molecules bound to specific receptors."], "Cells take up cholesterol (in LDL) this way.")
x(T, "Exocytosis", ["Releasing material out by fusing a vesicle with the membrane."], "Exo = out. Neurons release neurotransmitters this way.", conf={"endocytosis": "Endo = in. Exo = out."})
x(T, "Vesicle", ["Small membrane sac that carries material in, out or around the cell."], "Vesicles carry cargo in endocytosis and exocytosis.")
x(T, "Secondary active transport", ["Transport powered by a Na+ gradient that a pump built, not by ATP directly."], "Glucose rides into gut cells with Na+ this way.", close={"activetransport": "Close. Primary or secondary? This one uses a gradient, not ATP directly."})

N = "ch3-nuc"
x(N, "Nucleus", ["Control center of the cell that houses the DNA."], "Red blood cells lose theirs as they mature.")
x(N, "Nuclear envelope", ["Double membrane around the nucleus."], "Continuous with the rough ER.", close={"envelope": "Close. Which envelope?"})
x(N, "Nuclear pore", ["Channel through the nuclear envelope."], "mRNA leaves the nucleus through these pores.", close={"pore": "Close. Which pore?"})
x(N, "Nucleolus", ["Dense spot in the nucleus that builds ribosome parts."], "It makes rRNA and assembles ribosome subunits.", conf={"nucleus": "The nucleus is the whole organelle. The nucleolus is the dark spot inside it."})
x(N, "Chromatin", ["Loose, spread-out DNA and protein in a non-dividing cell."], "It condenses into chromosomes before division.", conf={"chromosome": "Chromosomes are condensed. Chromatin is loose."})
x(N, "Histone", ["Spool protein that DNA winds around."], "Eight histones + DNA = one nucleosome.")
x(N, "Nucleosome", ["DNA wrapped around eight histones: one bead on the string."], "Beads on a string, coiled further into chromatin.")
x(N, "Chromosome", ["Condensed package of DNA seen during division."], "Humans have 46 in each body cell (23 pairs).", conf={"chromatin": "Chromatin is loose DNA. Chromosomes are condensed."})
x(N, "DNA replication", ["Making a full copy of the genome before division."], "Happens in the S phase of interphase.")
x(N, "Semiconservative replication", ["Each new double helix has one old strand and one new strand."], "Semi = half: half the original is conserved.")
x(N, "Helicase", ["Enzyme that unzips the double helix."], "Helic- = helix: it unwinds it.", conf={"dnapolymerase": "DNA polymerase builds the new strand. Helicase unzips."})
x(N, "DNA polymerase", ["Enzyme that builds the new DNA strand."], "Polymer-ase: it builds the polymer.", conf={"helicase": "Helicase unzips. DNA polymerase builds.", "dnaligase": "Ligase seals gaps. Polymerase builds."})
x(N, "DNA ligase", ["Enzyme that glues DNA pieces together."], "Ligare = to bind.", conf={"dnapolymerase": "Polymerase builds. Ligase seals the gaps."})
x(N, "Replication fork", ["Y-shaped point where DNA is being unzipped."], "Helicase works at the fork.")
x(N, "Okazaki fragments", ["Short pieces of DNA made on the lagging strand."], "Ligase joins them into one strand.")
x(N, "Leading strand", ["Strand built in one smooth, continuous piece."], "It's made toward the fork, so it never stops.", conf={"laggingstrand": "The lagging strand is made in pieces. The leading strand is continuous."})
x(N, "Lagging strand", ["Strand built in short pieces."], "Made away from the fork in Okazaki fragments.", conf={"leadingstrand": "The leading strand is continuous. The lagging strand is in pieces."})
x(N, "Complementary base pairing", ["Rule that A matches T and C matches G."], "In RNA, A pairs with U instead.")
x(N, "Mutation", ["Permanent change in the DNA sequence."], "Can be harmless, harmful or helpful.")

Ps = "ch3-ps"
x(Ps, "Amino acid", ["Unit that ribosomes link into a protein chain."], "20 kinds, each coded by one or more codons.")
x(Ps, "Protein", ["Folded chain of amino acids that does a job in the cell."], "Enzymes, hormones, muscle filaments and transporters are proteins.")
x(Ps, "Gene", ["DNA instructions for one protein."], "About 20,000 protein-coding genes in the human genome.")
x(Ps, "Transcription", ["DNA → mRNA, in the nucleus."], "Transcribe = copy in the same language (nucleotides to nucleotides).", conf={"translation": "Translation reads mRNA to build protein. Transcription copies DNA into mRNA."})
x(Ps, "Translation", ["mRNA → protein, at the ribosome."], "Translate = change language (nucleotides to amino acids).", conf={"transcription": "Transcription copies DNA into mRNA. Translation builds the protein."})
x(Ps, "mRNA", ["Messenger copy of a gene that travels to the ribosome."], "m = messenger.", conf={"trna": "tRNA carries amino acids. mRNA carries the message."})
x(Ps, "tRNA", ["Adapter RNA that brings amino acids to the ribosome."], "t = transfer; its anticodon matches the codon.", conf={"mrna": "mRNA carries the message. tRNA brings amino acids."})
x(Ps, "rRNA", ["RNA that forms part of the ribosome."], "r = ribosomal.")
x(Ps, "RNA polymerase", ["Enzyme that reads DNA and builds mRNA."], "It binds at the promoter.", conf={"dnapolymerase": "DNA polymerase copies DNA. RNA polymerase makes RNA."})
x(Ps, "Promoter", ["DNA start signal where transcription begins."], "RNA polymerase lands here.")
x(Ps, "Codon", ["Three mRNA bases that stand for one amino acid."], "Codon on mRNA, anticodon on tRNA.", conf={"anticodon": "The anticodon is on tRNA. The codon is on mRNA."})
x(Ps, "Anticodon", ["Three tRNA bases that match an mRNA codon."], "Anti = opposite: it pairs with the codon.", conf={"codon": "The codon is on mRNA. The anticodon is on tRNA."})
x(Ps, "Start codon", ["AUG, the 'begin here' signal for translation."], "AUG also codes for methionine.")
x(Ps, "Stop codon", ["UAA, UAG or UGA: the 'end here' signal."], "No tRNA matches them, so the chain is released.")
x(Ps, "Genetic code", ["Codon-to-amino-acid dictionary used by almost all life."], "64 codons code for 20 amino acids plus stop signals.")
x(Ps, "Intron", ["Pre-mRNA section that gets removed."], "Introns intrude; exons exit the nucleus.", conf={"exon": "Exons are kept. Introns are cut out."})
x(Ps, "Exon", ["Pre-mRNA section that stays in the final mRNA."], "Exons are expressed.", conf={"intron": "Introns are cut out. Exons are kept."})
x(Ps, "Splicing", ["Cutting out introns and stitching exons together."], "Done by spliceosomes before mRNA leaves the nucleus.")
x(Ps, "Spliceosome", ["Complex that does the splicing of pre-mRNA."], "Splice-o-some: the splicing body.")
x(Ps, "Ribosome", ["Protein factory that reads mRNA."], "Free in the cytosol or bound to the rough ER.")
x(Ps, "Polypeptide", ["Amino acid chain before or as it folds into a protein."], "Poly = many, peptide = linked amino acids.")
x(Ps, "Nuclear pores", ["Exits in the nuclear envelope used by mRNA."], "mRNA leaves the nucleus through them to reach ribosomes.")
x(Ps, "Nucleolus", ["Region of the nucleus that makes ribosome subunits."], "No nucleolus, no ribosomes, no protein synthesis.")
x(Ps, "46", ["How many chromosomes are in a typical human body cell?"], "23 pairs; gametes have 23.")

Df = "ch3-diff"
x(Df, "Cellular differentiation", ["When a general cell turns into a specific type, like a muscle cell."], "Every cell has the same DNA; different genes are switched on.")
x(Df, "Stem cell", ["Unspecialized cell that can self-renew and specialize."], "Two traits: it copies itself and it can differentiate.")
x(Df, "Totipotent", ["Can make every cell type, including the placenta."], "Toti = total. Only the zygote and earliest embryo cells.", conf={"pluripotent": "Pluripotent can't make the placenta. Totipotent can."})
x(Df, "Pluripotent", ["Can make any body cell type, but not the placenta."], "Pluri = many. Embryonic stem cells are pluripotent.", conf={"totipotent": "Totipotent also makes the placenta. Pluripotent can't.", "multipotent": "Multipotent is limited to one lineage. Pluripotent makes any body cell."})
x(Df, "Multipotent", ["Can make several cell types of one family, like all blood cells."], "Multi = several, within one lineage.", conf={"pluripotent": "Pluripotent makes any body cell. Multipotent is limited to one family."})
x(Df, "Oligopotent", ["Can make just a few cell types."], "Oligo = few.")
x(Df, "Unipotent", ["Can make only one cell type."], "Uni = one.")
x(Df, "Embryonic stem cell", ["Pluripotent cell from the inner cell mass of a blastocyst."], "Can become any body cell type.", conf={"adultstemcell": "Adult stem cells are multipotent and in mature tissues. Embryonic ones are pluripotent."})
x(Df, "Adult stem cell", ["Multipotent cell in mature tissue that repairs and replaces it."], "Found in bone marrow, skin and gut lining.", conf={"embryonicstemcell": "Embryonic stem cells are pluripotent. Adult stem cells are multipotent."})
x(Df, "Hematopoietic stem cell", ["Bone-marrow stem cell that makes every blood cell type."], "Hema = blood, poiesis = making. Bone marrow transplants restore them.")
x(Df, "Gene expression", ["Using a gene to make its product."], "Different cells express different genes from the same DNA.")
x(Df, "Transcription factor", ["Protein that switches genes on or off."], "They decide which genes a cell expresses.")
x(Df, "Apoptosis", ["Orderly, programmed cell suicide."], "Shapes fingers in the embryo; removes damaged cells.")
x(Df, "Somatic cell", ["Any cell except a sperm or egg."], "Soma = body. Somatic cells have 46 chromosomes.")

NEW = {
    "ch3-mem": ["Carrier protein | carrier proteins; carrier | Integral protein that binds a specific substance and changes shape to move it across the membrane. | -"],
    "ch3-tr": [
        "Vesicle | vesicles | Small membrane sac that carries materials in, out of, or around the cell. | -",
        "Secondary active transport | cotransport; secondary active | Transport that uses the energy of a sodium gradient (made by a pump) instead of ATP directly. | -",
    ],
}

APP = [
    dict(f="clinic", s="A patient gets an IV of normal saline (0.9% NaCl), which has the same solute level as their cells. What happens to their red blood cells?",
         a="Nothing: no net water movement", w=["They swell and may burst", "They shrink", "They pump water out with ATP"], ex="Normal saline is isotonic, so water moves in and out equally."),
    dict(f="clinic", s="Why would giving pure water straight into a vein be dangerous to red blood cells?",
         a="Water rushes in and they can burst", w=["Water rushes out and they shrink", "They stop making ATP", "They lose their nucleus"], ex="Pure water is hypotonic to cells, so osmosis drives water in until they swell and burst."),
    dict(f="clinic", s="In cystic fibrosis, a membrane protein that forms a pore for chloride ions doesn't work, so mucus gets thick. What kind of protein is broken?",
         a="Channel protein", w=["Peripheral protein", "Glycoprotein marker", "Cholesterol"], ex="The CFTR protein is a chloride channel, an integral protein that forms a pore."),
    dict(f="clinic", s="Cyanide stops cells from making ATP. Which of these stops working first?",
         a="Sodium-potassium pump", w=["Osmosis", "Simple diffusion", "Facilitated diffusion"], ex="The pump is active transport and runs on ATP; the others are passive."),
    dict(f="clinic", s="A white blood cell surrounds a bacterium and pulls it inside in a membrane pocket. What is this?",
         a="Phagocytosis", w=["Pinocytosis", "Exocytosis", "Osmosis"], ex="Phagocytosis is 'cell eating' of large particles like bacteria."),
    dict(f="clinic", s="In familial hypercholesterolemia, cells lack working LDL receptors, so cholesterol builds up in the blood. Which uptake process is failing?",
         a="Receptor-mediated endocytosis", w=["Phagocytosis", "Simple diffusion", "Exocytosis"], ex="LDL enters cells only after binding its receptor and being pulled in by endocytosis."),
    dict(f="clinic", s="A bone marrow transplant can rebuild a patient's whole blood system. What cells make that possible?",
         a="Hematopoietic stem cells", w=["Embryonic stem cells", "Mature red blood cells", "Unipotent skin cells"], ex="Hematopoietic stem cells in marrow are multipotent and give rise to every blood cell type."),
    dict(f="clinic", s="Sickle cell disease comes from a single base change in the hemoglobin gene. What is that change called?",
         a="Mutation", w=["Splicing", "Transcription", "Differentiation"], ex="A mutation is a change in the DNA sequence; this one swaps one amino acid in hemoglobin."),
    dict(f="gym", s="After weeks of lifting, muscle fibers build more contractile protein. Which step reads mRNA at the ribosome to link the amino acids?",
         a="Translation", w=["Transcription", "DNA replication", "Splicing"], ex="Translation happens at ribosomes; transcription makes the mRNA first, in the nucleus."),
    dict(f="gym", s="After heavy sweating without drinking, the fluid around cells becomes more concentrated (hypertonic). What happens to the cells?",
         a="Water leaves and they shrink", w=["Water enters and they swell", "Nothing changes", "They pump water in with ATP"], ex="Water follows solute out of the cells by osmosis."),
    dict(f="gym", s="How does oxygen get from the blood into a working muscle cell?",
         a="Simple diffusion", w=["Active transport", "Endocytosis", "Exocytosis"], ex="O2 is small and nonpolar, so it diffuses straight through the bilayer, down its gradient."),
    dict(f="gym", s="A motor neuron releases acetylcholine onto a muscle fiber to start a contraction. How is it released?",
         a="Exocytosis", w=["Endocytosis", "Osmosis", "Phagocytosis"], ex="Vesicles of neurotransmitter fuse with the membrane and release it: exocytosis."),
]

ORD = [
    dict(q="Put the steps of making a protein in order.", seq=["RNA polymerase copies the gene", "Introns are spliced out", "mRNA exits a nuclear pore", "A ribosome translates the mRNA", "The polypeptide folds into a protein"], ex="Transcription and splicing in the nucleus, then translation at a ribosome, then folding."),
    dict(q="Put the steps of translation in order.", seq=["Ribosome finds the start codon (AUG)", "tRNAs bring matching amino acids", "Peptide bonds link the chain", "A stop codon releases the chain"], ex="Start codon, tRNAs deliver, peptide bonds form, stop codon ends it."),
    dict(q="Pack DNA: put these in order from loosest to most condensed.", seq=["DNA double helix", "Nucleosome", "Chromatin", "Chromosome"], ex="DNA wraps histones (nucleosomes), which coil into chromatin, which condenses into chromosomes."),
    dict(q="Put the stem cell types in order from most to least potential.", seq=["Totipotent", "Pluripotent", "Multipotent", "Oligopotent", "Unipotent"], ex="Total, many, several, few, one."),
    dict(q="Cross the membrane from outside to inside.", seq=["Extracellular fluid", "Outer hydrophilic heads", "Hydrophobic tails", "Inner hydrophilic heads", "Intracellular fluid"], ex="Heads face the water on both sides; the tails hide in the middle."),
    dict(q="Put the steps of DNA replication in order.", seq=["Helicase unwinds the helix", "DNA polymerase builds new strands", "Ligase seals the Okazaki fragments", "Two identical DNA molecules"], ex="Unwind, build, seal: each copy keeps one old strand (semiconservative)."),
]
