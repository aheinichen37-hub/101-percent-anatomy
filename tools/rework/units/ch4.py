"""Unit 4 content: tissues. Data only; tools/rework/build.py writes it."""
from _kit import E

E("ch4-typ", """
Tissue || Cells of one kind cooperating on a shared job. || Four types: epithelial, connective, muscle, nervous. || conf: organ=An organ combines several tissues. A tissue is one kind of cell group.
Epithelial tissue || Sheets of cells that cover, line and form glands. || Skin surface, gut lining and glands are epithelium. || close: epithelial=Close. Give the full name.
Connective tissue || Tissue with cells spread out in a lot of matrix; it binds and supports. || Bone, blood, cartilage, fat and tendons are all connective tissue. || close: connective=Close. Give the full name.
Muscle tissue || Tissue built to shorten and create movement. || Skeletal, cardiac and smooth. || close: muscle=Close. Give the full name.
Nervous tissue || Tissue of neurons and glia that carries signals. || Brain, spinal cord and nerves. || close: nervous=Close. Give the full name.
Germ layers || Ectoderm, mesoderm and endoderm as a group. || Every tissue traces back to one of the three.
Ectoderm || Outermost embryo layer: skin surface and nervous system. || Ecto = outside. || conf: endoderm=Endoderm is the inner layer. Ectoderm is outer.; mesoderm=Mesoderm is the middle layer.
Mesoderm || Middle embryo layer: muscle, bone, blood, connective tissue. || Meso = middle. || conf: ectoderm=Ectoderm is outer. Mesoderm is middle.
Endoderm || Innermost embryo layer: lining of gut and airways. || Endo = inside. || conf: ectoderm=Ectoderm is the outer layer. Endoderm is inner.
Mucous membrane || Membrane lining tracts that open to the outside, like the gut and airways. || Also called mucosa; it secretes mucus. || conf: serousmembrane=Serous membranes line closed cavities. Mucous membranes line open passages.
Serous membrane || Membrane lining closed cavities, like the pleura. || Serous fluid lets organs glide. || conf: mucousmembrane=Mucous membranes line passages open to the outside. Serous ones line closed cavities.
Cutaneous membrane || The skin, the body's outer membrane. || Cutis = skin.
Synovial membrane || Membrane lining freely movable joints. || It makes synovial fluid that lubricates the joint.
""")

E("ch4-epi", """
Avascular || Having no blood vessels of its own. || Epithelium gets nutrients by diffusion from the connective tissue below.
Apical surface || The top, free side of an epithelial cell. || Apex = tip. Cilia and microvilli sit here. || conf: basalsurface=The basal surface faces down. The apical surface faces out.
Basal surface || The bottom side of an epithelial cell, toward the connective tissue. || Basal = base. || conf: apicalsurface=The apical surface faces out. The basal surface faces down.
Basement membrane || Glue layer between epithelium and the tissue under it. || Cancer that breaks through it is called invasive.
Polarity || When a cell has a top that differs from its bottom. || Epithelial cells have apical and basal surfaces.
Tight junction || Seal between cells that stops leaks. || Keeps stomach acid and gut contents from seeping between cells. || conf: desmosome=Desmosomes anchor cells. Tight junctions seal them.; gapjunction=Gap junctions let ions pass. Tight junctions seal.
Desmosome || Rivet-like junction that anchors cells against pulling. || Common in skin and heart muscle, which get stretched. || conf: tightjunction=Tight junctions seal. Desmosomes anchor.
Gap junction || Junction with channels that let neighboring cells share ions. || Lets heart cells pass signals and beat together. || conf: tightjunction=Tight junctions seal. Gap junctions connect.
Simple epithelium || Epithelium only one cell thick. || Simple = one layer, good for absorption and filtration. || conf: stratifiedepithelium=Stratified has many layers. Simple has one.
Stratified epithelium || Epithelium several cells thick. || Strata = layers; good for protection. || conf: simpleepithelium=Simple is one layer. Stratified is many.
Pseudostratified epithelium || Single layer that falsely looks like several. || Pseudo = false.
Squamous || Flat, scale-like cell shape. || Squama = scale. || conf: cuboidal=Cuboidal cells are boxy. Squamous are flat.
Cuboidal || Cube-like cell shape. || Like a box: as tall as wide.
Columnar || Tall, column-like cell shape. || Like a column: taller than wide.
Simple squamous epithelium || One layer of flat cells in air sacs and capillary walls. || Thin enough for gases to diffuse through fast. || close: squamousepithelium=Close. Simple or stratified?
Simple cuboidal epithelium || One layer of boxy cells in kidney tubules. || Built for secretion and absorption.
Simple columnar epithelium || One layer of tall cells lining the stomach and intestines. || Often has microvilli and goblet cells. || close: columnarepithelium=Close. Simple or pseudostratified?
Pseudostratified columnar epithelium || Ciliated lining of the trachea that sweeps mucus up. || Smoking paralyzes these cilia (the 'mucus escalator').
Stratified squamous epithelium || Many layers, flat on top, in skin and the mouth. || The skin's version is keratinized; the mouth's is not. || close: squamousepithelium=Close. Simple or stratified?
Transitional epithelium || Stretchy layered lining of the bladder. || Its surface cells flatten as the bladder fills.
Goblet cell || Mucus-making cell shaped like a wine glass. || Found in the gut and airway linings.
Endocrine gland || Gland with no duct that releases hormones into blood. || Endo = inside, crine = secrete. || conf: exocrinegland=Exocrine glands use ducts. Endocrine glands release into blood.
Exocrine gland || Gland that empties through a duct, like a sweat gland. || Exo = outside. || conf: endocrinegland=Endocrine glands are ductless. Exocrine glands use ducts.
Merocrine secretion || Release by exocytosis with no cell damage. || Most sweat and salivary glands. || conf: holocrinesecretion=Holocrine destroys the whole cell. Merocrine leaves it intact.
Apocrine secretion || Release by pinching off the top of the cell. || Apo = off: the tip comes off.
Holocrine secretion || Release by the whole cell bursting. || Holo = whole. Sebaceous (oil) glands work this way. || conf: merocrinesecretion=Merocrine keeps the cell intact. Holocrine bursts the whole cell.
Endothelium || Simple squamous lining inside blood vessels and the heart. || Smooth so blood flows without clotting.
Mesothelium || Simple squamous layer of serous membranes. || It lines the pleura, pericardium and peritoneum.
""")

E("ch4-ct", """
Extracellular matrix || Ground substance plus fibers, between connective tissue cells. || The matrix gives each connective tissue its character: fluid in blood, hard in bone.
Ground substance || Gel that fills the matrix between cells and fibers. || Made of water, proteins and polysaccharides.
Fibroblast || Cell that makes collagen and ground substance. || Fibro = fiber, blast = builder. || conf: macrophage=Macrophages eat debris. Fibroblasts build fibers.
Adipocyte || Fat cell. || Adipo = fat, cyte = cell.
Macrophage || Big eater cell that cleans up microbes and debris. || Macro = big, phage = eat.
Mast cell || Connective tissue cell full of histamine. || Mast cells drive allergy and inflammation.
Collagen fiber || Tough, rope-like fiber that resists pulling. || Tendons and ligaments are mostly collagen. || conf: elasticfiber=Elastic fibers stretch and recoil. Collagen resists pulling.
Elastic fiber || Rubbery fiber that snaps back after stretching. || Abundant in arteries, lungs and skin. || conf: collagenfiber=Collagen resists stretch. Elastic fibers recoil.
Reticular fiber || Fine mesh fiber that holds soft organs' cells. || Reticulum = little net.
Areolar tissue || Loose filler tissue under the skin and around organs. || Contains all three fiber types and many cell types.
Adipose tissue || Fat tissue. || Stores energy, insulates and cushions.
Reticular tissue || Mesh framework inside lymph nodes and the spleen. || Built from reticular fibers.
Dense regular connective tissue || Parallel collagen bundles in tendons and ligaments. || Parallel fibers resist pulling in one direction. || conf: denseirregularconnectivetissue=Irregular fibers run every way. Regular fibers run parallel.
Dense irregular connective tissue || Tangled collagen in the dermis. || Resists pulling from many directions. || conf: denseregularconnectivetissue=Regular fibers run parallel. Irregular run every way.
Hyaline cartilage || Smooth, glassy cartilage covering joint surfaces. || Hyalos = glass. Also in the trachea, nose and rib cartilages. || conf: fibrocartilage=Fibrocartilage is in discs and menisci. Hyaline covers joint ends.
Fibrocartilage || Cartilage in discs and the knee meniscus. || Thick collagen makes it the toughest cartilage. || conf: hyalinecartilage=Hyaline covers joint ends. Fibrocartilage is in discs and menisci.
Elastic cartilage || Bendy cartilage in the ear and epiglottis. || Fold your ear and it springs back.
Chondrocyte || Cartilage cell. || Chondro = cartilage.
Lacuna || Little pocket in the matrix that holds a cell. || Lacuna = small lake.
Bone || Hard connective tissue with a mineral matrix. || Calcium phosphate crystals make it hard.
Blood || Liquid connective tissue. || Its matrix is plasma.
Erythrocyte || Red blood cell. || Erythro = red. || conf: leukocyte=Leukocytes are white blood cells. Erythrocytes are red.
Leukocyte || White blood cell. || Leuko = white. || conf: erythrocyte=Erythrocytes carry oxygen. Leukocytes fight infection.
Mesenchyme || Embryonic tissue that all connective tissue comes from. || Formed from mesoderm.
Tendon || Connective tissue cord joining muscle to bone. || Tendons connect muscle to bone; ligaments connect bone to bone. || conf: ligament=Ligaments join bone to bone. Tendons join muscle to bone.
Ligament || Connective tissue band joining bone to bone. || Ligaments stabilize joints; a sprain is a ligament injury. || conf: tendon=Tendons join muscle to bone. Ligaments join bone to bone.
Plasma || Fluid matrix of blood. || About 55% of blood volume.
""")

E("ch4-mus", """
Skeletal muscle || Striped, voluntary muscle that moves bones. || Cells are long fibers with many nuclei. || conf: cardiacmuscle=Cardiac muscle is in the heart and involuntary. Skeletal moves bones.; smoothmuscle=Smooth muscle has no stripes. Skeletal is striated.
Cardiac muscle || Striped, involuntary muscle of the heart. || Branched cells joined by intercalated discs. || conf: skeletalmuscle=Skeletal muscle is voluntary. Cardiac is the heart.
Smooth muscle || Unstriped, involuntary muscle in hollow organs and vessels. || Spindle-shaped cells with one nucleus. || conf: skeletalmuscle=Skeletal muscle is striped and voluntary.
Striations || Light and dark bands in skeletal and cardiac muscle. || Lined-up actin and myosin create them.
Intercalated discs || Cell-to-cell junctions unique to cardiac muscle. || They hold gap junctions and desmosomes.
Myocyte || Any muscle cell. || Myo = muscle.
Actin || Thin muscle filament. || Thin = actin, thick = myosin. || conf: myosin=Myosin is the thick filament. Actin is thin.
Myosin || Thick muscle filament with heads that pull. || Myosin heads pull actin to shorten the muscle. || conf: actin=Actin is the thin filament. Myosin is thick.
""")

E("ch4-nerv", """
Neuron || Cell that sends nerve signals. || Neurons don't divide in adults, so damage is hard to repair. || conf: neuroglia=Neuroglia support neurons. Neurons send signals.
Neuroglia || Helper cells of nervous tissue. || Glia = glue; they outnumber neurons. || conf: neuron=Neurons send signals. Neuroglia support them.
Cell body || Neuron's central part with the nucleus. || Also called the soma.
Dendrite || Branch that brings signals into the neuron. || Dendron = tree. || conf: axon=The axon carries signals away. Dendrites bring them in.
Axon || Long fiber that carries signals out of the neuron. || Axon = away. || conf: dendrite=Dendrites bring signals in. The axon carries them away.
Synapse || Meeting point where a neuron passes a signal on. || Usually by releasing neurotransmitter.
Myelin || Fatty wrap that insulates axons and speeds signals. || Multiple sclerosis destroys CNS myelin.
Astrocyte || Star-shaped CNS glial cell that helps build the blood-brain barrier. || Astro = star.
Oligodendrocyte || Glial cell that myelinates CNS axons. || Oligodendrocytes are CNS; Schwann cells are PNS. || conf: schwanncell=Schwann cells myelinate PNS axons. Oligodendrocytes are CNS.
Schwann cell || Glial cell that myelinates PNS axons. || Schwann cells are PNS; oligodendrocytes are CNS. || conf: oligodendrocyte=Oligodendrocytes are CNS. Schwann cells are PNS.
Microglia || Tiny immune cells of the CNS. || They eat debris and microbes in the brain.
""")

E("ch4-inj", """
Inflammation || Tissue's built-in response to injury. || Five signs: redness, heat, swelling, pain, loss of function.
Redness || Sign of inflammation from extra blood flow. || Vessels widen near the injury. || conf: heat=Heat comes from blood flow too, but this sign is a color.
Swelling || Sign of inflammation from leaking fluid. || Leaky capillaries let fluid into the tissue.
Heat || Sign of inflammation that you feel as warmth. || Extra blood warms the area.
Pain || Sign of inflammation from irritated nerve endings. || Swelling pressure and chemicals stimulate nerves.
Loss of function || Inflammation sign when the injured part can't work normally. || The fifth sign.
Histamine || Mast cell chemical that makes vessels wide and leaky. || Antihistamines block it.
Acute inflammation || Brief inflammation that clears up. || Lasts days. || conf: chronicinflammation=Chronic lasts weeks or more. Acute is short.
Chronic inflammation || Long-lasting inflammation that harms tissue. || Linked to heart disease and arthritis. || conf: acuteinflammation=Acute is short. Chronic lasts weeks or more.
Regeneration || Repair with the same type of tissue. || Skin and liver regenerate well. || conf: fibrosis=Fibrosis makes scar tissue. Regeneration rebuilds the same tissue.
Fibrosis || Repair with scar tissue. || Heart muscle heals by fibrosis. || conf: regeneration=Regeneration rebuilds the same tissue. Fibrosis makes scar.
Necrosis || Messy cell death from injury that triggers inflammation. || Necro = death. || conf: apoptosis=Apoptosis is programmed and tidy. Necrosis is accidental.
Apoptosis || Tidy, planned cell death with no inflammation. || Programmed cell death. || conf: necrosis=Necrosis is accidental and messy. Apoptosis is planned.
Cancer || Disease where cells divide out of control. || Caused by mutations in genes that control division.
Tumor || Lump of abnormally dividing cells. || Can be benign or malignant.
Metastasis || When cancer spreads to distant sites. || Usually through blood or lymph.
Benign tumor || Tumor that stays in place and doesn't spread. || Benign = kind. || conf: malignanttumor=Malignant tumors invade and spread. Benign ones stay put.
Malignant tumor || Tumor that invades and spreads. || Malignant = harmful. || conf: benigntumor=Benign tumors stay put. Malignant ones spread.
""")

NEW = {
    "ch4-epi": [
        "Endothelium | | Simple squamous epithelium that lines the inside of blood vessels and the heart. | -",
        "Mesothelium | | Simple squamous epithelium of the serous membranes. | -",
    ],
    "ch4-ct": [
        "Tendon | tendons | Cord of dense regular connective tissue that joins a muscle to a bone. | -",
        "Ligament | ligaments | Band of dense regular connective tissue that joins one bone to another. | -",
        "Plasma | blood plasma | Liquid matrix of blood. | -",
    ],
}

APP = [
    dict(f="gym", s="Why does a bad ankle sprain often take longer to heal than a muscle strain?", a="Ligaments are dense connective tissue with a poor blood supply",
         w=["Ligaments have no cells at all", "Ligaments are made of hyaline cartilage", "Ligaments are a type of epithelium"], ex="Dense regular connective tissue has few blood vessels, so nutrients and repair cells arrive slowly."),
    dict(f="gym", s="A soccer player tears the C-shaped shock-absorbing pad inside the knee (the meniscus). What tissue is it made of?", a="Fibrocartilage",
         w=["Hyaline cartilage", "Elastic cartilage", "Dense irregular connective tissue"], ex="Menisci and intervertebral discs are fibrocartilage, the toughest cartilage."),
    dict(f="gym", s="The Achilles tendon joins the calf muscles to the heel bone. Which tissue type is it?", a="Dense regular connective tissue",
         w=["Dense irregular connective tissue", "Areolar tissue", "Hyaline cartilage"], ex="Tendons have parallel collagen bundles that resist pulling along one line."),
    dict(f="gym", s="A rolled ankle is red, warm, swollen and painful. What causes the redness and warmth?", a="More blood flowing into the area",
         w=["Fluid leaking out of capillaries", "Damaged nerve endings", "Scar tissue forming"], ex="Histamine widens vessels, bringing extra warm blood: redness and heat."),
    dict(f="gym", s="Endurance training grows more capillaries in muscle. Why can oxygen pass through capillary walls so quickly?", a="They're made of simple squamous epithelium",
         w=["They're made of stratified squamous epithelium", "They're made of simple columnar epithelium", "They're made of transitional epithelium"], ex="One layer of flat cells is the thinnest barrier, ideal for diffusion."),
    dict(f="clinic", s="Smoking paralyzes the cilia that sweep mucus out of the trachea. Which epithelium lines the trachea?", a="Pseudostratified columnar epithelium",
         w=["Stratified squamous epithelium", "Simple cuboidal epithelium", "Transitional epithelium"], ex="Ciliated pseudostratified columnar epithelium with goblet cells forms the mucus escalator."),
    dict(f="clinic", s="A bee sting quickly turns red and puffy. Which cell released the chemical that caused it?", a="Mast cell",
         w=["Fibroblast", "Adipocyte", "Chondrocyte"], ex="Mast cells release histamine, which widens vessels and makes them leaky."),
    dict(f="clinic", s="After a heart attack, the dead heart muscle is replaced by what?", a="Scar tissue (fibrosis)",
         w=["New cardiac muscle (regeneration)", "Hyaline cartilage", "Adipose tissue"], ex="Cardiac muscle regenerates poorly, so collagen scar fills the gap and doesn't contract."),
    dict(f="clinic", s="A skin cancer is found to have spread to the lungs. What is this spread called?", a="Metastasis",
         w=["Fibrosis", "Apoptosis", "Regeneration"], ex="Metastasis is cancer spreading to distant organs, usually through blood or lymph."),
    dict(f="clinic", s="Osteoarthritis wears away the smooth, glassy tissue covering the ends of bones in a joint. Which tissue is lost?", a="Hyaline cartilage",
         w=["Fibrocartilage", "Elastic cartilage", "Dense regular connective tissue"], ex="Articular cartilage is hyaline cartilage."),
    dict(f="clinic", s="Multiple sclerosis destroys myelin in the brain and spinal cord. Which glial cells make that myelin?", a="Oligodendrocytes",
         w=["Schwann cells", "Astrocytes", "Microglia"], ex="Oligodendrocytes myelinate CNS axons; Schwann cells do it in the PNS."),
]

ORD = [
    dict(q="Put the germ layers in order from outside to inside.", seq=["Ectoderm", "Mesoderm", "Endoderm"], ex="Ecto = outer, meso = middle, endo = inner."),
    dict(q="Go from the free surface of an epithelium down into the body.", seq=["Apical surface", "Basal surface", "Basement membrane", "Connective tissue"], ex="Apical faces out, basal faces in, and the basement membrane glues it to connective tissue."),
    dict(q="Follow a signal through a neuron.", seq=["Dendrite", "Cell body", "Axon", "Synapse"], ex="Dendrites receive, the cell body integrates, the axon sends, the synapse passes it on."),
    dict(q="Put the stages of healing a deep cut in order.", seq=["Bleeding and clotting", "Inflammation", "Regeneration or scar formation", "Remodeling"], ex="Clot first, then inflammation clears debris, then new tissue fills in and matures."),
    dict(q="Put the steps of cancer in order.", seq=["A mutated cell divides out of control", "A tumor forms", "It invades nearby tissue", "It metastasizes to distant organs"], ex="Malignant tumors invade locally before they spread."),
]
