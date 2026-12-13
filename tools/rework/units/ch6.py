"""Unit 6 content: bone tissue. Data only; tools/rework/build.py writes it."""
from _kit import E

E("ch6-fn", """
Support || Skeleton function of giving the body its frame. || Muscles, organs and skin hang on the skeleton.
Protection || Skeleton function of shielding organs, like the skull around the brain. || The skull, ribs and vertebrae guard vital organs.
Movement || Skeleton function of acting as levers for muscles. || Muscles pull on bones at joints.
Mineral storage || Skeleton function of banking calcium and phosphate. || Bone releases minerals when blood levels fall.
Hematopoiesis || Making blood cells. || Hemato = blood, poiesis = making. Happens in red marrow.
Red bone marrow || Blood-making tissue in spongy bone. || In adults, mostly in flat bones, vertebrae and the ends of long bones. || conf: yellowbonemarrow=Yellow marrow is fat storage. Red marrow makes blood.
Yellow bone marrow || Fatty marrow that fills the shaft of long bones. || Can turn back into red marrow after severe blood loss. || conf: redbonemarrow=Red marrow makes blood cells. Yellow marrow stores fat.
Calcium || Mineral most stored in bone. || Over 98% of the body's calcium is in bone.
""")

E("ch6-cls", """
Axial skeleton || The skull, spine, ribs and sternum division. || Around the body's axis. || conf: appendicularskeleton=That's the limbs and girdles.
Appendicular skeleton || The limbs-and-girdles division. || Appendages attach to the axis. || conf: axialskeleton=That's the skull, spine and ribcage.
206 || How many bones does a typical adult have? || 80 axial + 126 appendicular.
Long bone || Bone shape that's longer than wide with a shaft. || Femur, humerus, and even finger bones. || conf: shortbone=Short bones are cube-shaped.
Short bone || Cube-shaped bone type. || Carpals and tarsals. || conf: longbone=Long bones are longer than wide.
Flat bone || Thin, often curved plate-like bone type. || Skull, sternum, ribs and scapulae.
Irregular bone || Bone type with an odd, complex shape. || Vertebrae and some facial bones.
Sesamoid bone || Small bone that forms within a tendon. || Sesamoid = like a sesame seed.
@8 || How is the humerus classified? // How are the phalanges of the fingers classified? || Long bones have a shaft and two ends; size doesn't matter.
@9 || How are the tarsal bones of the ankle classified? || Short bones are about as wide as they are long.
@10 || How is a vertebra classified by shape? // How are the bones of the face like the ethmoid classified? || Irregular bones don't fit the other shape groups.
@11 || What type of bone forms inside the quadriceps tendon at the knee? || The patella grows inside a tendon, so it's a sesamoid bone.
""")

E("ch6-str", """
Diaphysis || Shaft of a long bone. || Dia = through: the part running through the middle. || conf: epiphysis=The epiphysis is the end. The diaphysis is the shaft.
Epiphysis || End of a long bone. || Epi = upon: it sits on the shaft. || conf: diaphysis=The diaphysis is the shaft. The epiphysis is the end.
Metaphysis || Zone between the shaft and the end of a long bone. || Meta = between. Holds the growth plate in children.
Medullary cavity || Marrow-filled hollow in the shaft. || Medulla = inner part.
Epiphyseal plate || Growth plate of cartilage in a child's long bone. || It closes after puberty. || conf: epiphyseal line=That's what's left once growth stops. The plate is still cartilage.
Epiphyseal line || Leftover line where a growth plate used to be. || Seen in adult bones. || conf: epiphysealplate=The plate is the active cartilage in children. The line is its adult remnant.
Periosteum || Tough membrane wrapping the outside of a bone. || Peri = around, osteum = bone. It holds nerves, so bone injuries hurt. || conf: endosteum=The endosteum lines the inside. The periosteum covers the outside.
Endosteum || Membrane lining the inside of a bone. || Endo = inside. || conf: periosteum=The periosteum covers the outside.
Articular cartilage || Smooth hyaline cap on bone ends at a joint. || It wears away in osteoarthritis.
Compact bone || Solid, dense outer bone tissue. || Built from osteons; strong along the shaft. || conf: spongybone=Spongy bone is a lattice. Compact bone is solid.
Spongy bone || Honeycomb-like bone tissue full of spaces. || Light but strong; red marrow fills its spaces. || conf: compactbone=Compact bone is solid. Spongy bone is a lattice.
Diploe || Spongy bone layer inside a flat bone. || Sandwiched between two plates of compact bone.
Nutrient foramen || Hole in a bone shaft for its blood vessels. || Bones are living tissue with a blood supply.
Articulation || A joint. || Where bones meet.
Process || Bone marking that projects outward. || Processes give tendons and ligaments something to grip.
Foramen || Bone marking that's a hole. || Foramen = opening. || conf: fossa=A fossa is a depression. A foramen is a hole all the way through.
Fossa || Bone marking that's a shallow dip. || Fossa = ditch. || conf: foramen=A foramen is a hole. A fossa is just a dip.
Condyle || Rounded knob at a joint. || Like the femoral condyles at the knee.
Tuberosity || Big rough patch where a tendon attaches. || Like the tibial tuberosity under the knee.
""")

E("ch6-cell", """
Osteoblast || Bone-building cell. || Blast = build. || conf: osteoclast=Osteoclasts break bone down. Osteoblasts build it.
Osteocyte || Mature bone cell locked in its lacuna. || The most common bone cell; it senses stress. || conf: osteoblast=Osteoblasts are the builders. Osteocytes are the mature, trapped cells.
Osteogenic cell || Bone stem cell that turns into osteoblasts. || Found in the periosteum and endosteum.
Osteoclast || Big multi-nucleus cell that dissolves bone. || Clast = break. || conf: osteoblast=Osteoblasts build bone. Osteoclasts break it down.
Lacuna || Pocket in bone matrix that holds an osteocyte. || Lacuna = little lake.
Canaliculi || Tiny canals linking osteocytes. || They pass nutrients and signals between cells.
Osteon || Basic unit of compact bone. || Also called a Haversian system: rings around a central canal.
Central canal || Channel in the middle of an osteon. || Also called the Haversian canal. || conf: perforatingcanal=Perforating canals run sideways. The central canal runs lengthwise.
Perforating canal || Sideways canal linking central canals. || Also called Volkmann's canal. || conf: centralcanal=The central canal runs lengthwise in each osteon.
Lamellae || Rings of hard matrix in an osteon. || Like tree rings.
Trabeculae || Thin struts that make up spongy bone. || They line up along lines of stress.
Hydroxyapatite || Calcium phosphate crystals that harden bone. || Minerals give bone hardness; collagen gives it flexibility.
Collagen || Protein that keeps bone from being brittle. || Without collagen, bone would shatter like chalk.
Resorption || Osteoclasts breaking down bone to free minerals. || Balanced by osteoblasts making new bone.
""")

E("ch6-form", """
Ossification || Bone formation. || Os = bone.
Intramembranous ossification || Bone made straight from mesenchyme sheets, as in the skull. || Makes flat skull bones and the clavicle. || conf: endochondralossification=Endochondral replaces a cartilage model. Intramembranous skips cartilage.
Endochondral ossification || Bone made by replacing a cartilage model. || Endo = within, chondral = cartilage. Most bones form this way. || conf: intramembranousossification=Intramembranous skips the cartilage step.
Perichondrium || Membrane around the cartilage model. || It becomes the periosteum.
Primary ossification center || First spot in the shaft where bone appears. || Forms before birth. || conf: secondaryossificationcenter=Secondary centers form in the ends after birth.
Secondary ossification center || Spot in the bone ends where bone forms after birth. || Leaves cartilage only at the growth plate and joint surface. || conf: primaryossificationcenter=The primary center is in the shaft.
Interstitial growth || Lengthening at the growth plate. || Interstitial = from within. || conf: appositionalgrowth=Appositional growth widens bone. Interstitial lengthens it.
Appositional growth || Widening by adding bone to the outside. || Continues through life. || conf: interstitialgrowth=Interstitial growth lengthens bone. Appositional widens it.
Zone of reserve cartilage || Resting zone of the growth plate near the epiphysis. || Anchors the plate.
Zone of proliferation || Growth plate zone where cartilage cells multiply. || Proliferate = multiply.
Zone of maturation and hypertrophy || Growth plate zone where cartilage cells enlarge. || Hypertrophy = growing larger.
Zone of calcified matrix || Growth plate zone where cells die and matrix hardens. || Closest to the shaft; bone replaces it.
Epiphyseal closure || Growth plate turning fully into bone. || After closure, bones can't get longer.
Remodeling || Lifelong cycle of breaking down and rebuilding bone. || About 10% of the skeleton is replaced each year.
""")

E("ch6-frac", """
Fracture || A broken bone. || Any break or crack counts.
Closed fracture || Break that stays under intact skin. || Also called a simple fracture. || conf: openfracture=An open fracture breaks the skin.
Open fracture || Break that pokes through the skin. || Also called compound; high infection risk. || conf: closedfracture=A closed fracture keeps the skin intact.
Transverse fracture || Straight-across break. || Transverse = across. || conf: obliquefracture=Oblique breaks run at an angle.
Oblique fracture || Diagonal break. || Oblique = slanted. || conf: spiralfracture=Spiral fractures twist around the bone.
Spiral fracture || Corkscrew break from a twist. || Common in skiing and sports twisting injuries. || conf: obliquefracture=Oblique is a straight diagonal. Spiral winds around.
Comminuted fracture || Shattered break with many pieces. || Comminuted = crushed into pieces.
Impacted fracture || Break where the ends are jammed together. || One fragment is pushed into the other.
Greenstick fracture || Partial break like bending a green twig. || Children's bones are more flexible.
Reduction || Putting a broken bone back in line. || Closed or open.
Closed reduction || Setting a bone by hand, no surgery. || Manipulated through the skin. || conf: openreduction=Open reduction is surgical.
Open reduction || Setting a bone surgically. || Often with plates, screws or rods. || conf: closedreduction=Closed reduction is done by hand without surgery.
Fracture hematoma || Blood clot that forms first at a break. || Step 1 of repair.
Internal callus || Fibrocartilage bridge between broken ends. || Step 2 of repair, with the external callus.
External callus || Cartilage-and-bone collar around a break. || Stabilizes the break like a splint.
Bony callus || Spongy bone that replaces the cartilage callus. || Step 3 of repair.
Remodeling || Last step of fracture repair, reshaping the bone. || Compact bone replaces spongy bone; the bulge smooths out.
Stress fracture || Hairline crack from repeated loading. || Common in runners who add mileage too fast.
""")

E("ch6-ex", """
Weight-bearing exercise || Exercise that loads bones, like running or lifting. || Bones get denser where they're stressed.
Osteoporosis || Brittle, thin bones from lost bone mass. || Common in older women after menopause; leads to hip and spine fractures.
Calcium || Dietary mineral that hardens bone. || Most comes from dairy and leafy greens.
Vitamin D || Vitamin that lets the gut absorb calcium. || Made in the skin in sunlight. || conf: vitaminc=Vitamin C is for collagen. Vitamin D is for calcium absorption.
Vitamin K || Vitamin that helps mineralize bone. || Also needed for blood clotting.
Vitamin C || Vitamin needed to make collagen. || Lack of it causes scurvy. || conf: vitamind=Vitamin D is for calcium. Vitamin C is for collagen.
Phosphorus || Mineral paired with calcium in bone crystals. || Calcium phosphate = hydroxyapatite.
Magnesium || Mineral that helps calcium uptake. || A minor bone mineral.
Fluoride || Mineral that steadies bone and tooth crystals. || Added to water and toothpaste.
Growth hormone || Pituitary hormone that lengthens bones. || Acts at the growth plate.
Thyroxine || Thyroid hormone that supports bone growth. || Works with growth hormone.
Sex hormones || Estrogen and testosterone at puberty. || They cause the growth spurt and then close the growth plates.
Gigantism || Too much growth hormone in childhood. || Plates are still open, so bones grow very long. || conf: acromegaly=Acromegaly happens after plates close, so bones thicken instead.
Acromegaly || Too much growth hormone in adulthood. || Hands, feet and jaw thicken. || conf: gigantism=Gigantism happens before plates close, so people grow very tall.
Dwarfism || Too little growth hormone in childhood. || Pituitary dwarfism; short but proportionate.
Wolff's law || Bone gets stronger where it's loaded and weaker where it isn't. || Why lifters have denser bones and astronauts lose bone.
""")

E("ch6-ca", """
Calcium homeostasis || Keeping blood calcium in its normal range. || Run by PTH and calcitonin.
Parathyroid hormone || Hormone that raises low blood calcium. || PTH pulls calcium out of bone, saves it in the kidneys and boosts vitamin D. || conf: calcitonin=Calcitonin lowers calcium. PTH raises it.
Calcitonin || Hormone that lowers high blood calcium. || Calcitonin 'tones down' calcium. || conf: parathyroidhormone=PTH raises calcium. Calcitonin lowers it.
Calcitriol || Active vitamin D made in the kidneys. || Boosts calcium absorption from the gut.
Parathyroid glands || Four tiny glands behind the thyroid. || They make PTH.
Thyroid gland || Neck gland whose C cells make calcitonin. || Also makes thyroid hormone.
Osteoclast || Bone cell PTH activates to free calcium. || Breaking bone releases its calcium into blood.
Kidneys || Organs that keep calcium in the blood under PTH. || They also make calcitriol.
Small intestine || Where calcium from food is absorbed. || Needs calcitriol (vitamin D) to do it well.
Hypocalcemia || Blood calcium too low. || Hypo = under. Can cause muscle spasms. || conf: hypercalcemia=Hyper means too high.
Hypercalcemia || Blood calcium too high. || Hyper = over. || conf: hypocalcemia=Hypo means too low.
Muscle contraction || Body process that needs calcium to start. || Calcium unblocks actin so myosin can bind.
Blood clotting || Body process that needs calcium as a factor. || Calcium is clotting factor IV.
Negative feedback || Loop that reverses a change. || Low calcium → PTH → calcium rises → PTH falls.
""")

NEW = {
    "ch6-frac": ["Stress fracture | stress fractures | Tiny crack from repeated loading, common in runners who increase mileage quickly. | -"],
    "ch6-ex": ["Wolff's law | wolffs law; wolff law | Principle that bone remodels to become stronger where it is stressed and weaker where it is not. | -"],
}

APP = [
    dict(f="clinic", s="An older woman falls from standing and breaks her hip. A scan shows thin, porous bones. What condition does she likely have?", a="Osteoporosis",
         w=["Acromegaly", "Gigantism", "Hypercalcemia"], ex="Osteoporosis lowers bone mass, so minor falls cause fractures."),
    dict(f="clinic", s="A child's forearm bends and cracks on one side only, like a fresh twig. What fracture is this?", a="Greenstick fracture",
         w=["Comminuted fracture", "Impacted fracture", "Transverse fracture"], ex="Children's flexible bones often break partway: a greenstick fracture."),
    dict(f="clinic", s="What forms first at a fracture site, starting the repair process?", a="Fracture hematoma",
         w=["Bony callus", "Internal callus", "Remodeled compact bone"], ex="Torn vessels bleed and clot; the hematoma is step one."),
    dict(f="clinic", s="A pituitary tumor makes too much growth hormone in a 40-year-old. His hands, feet and jaw slowly thicken. What is this?", a="Acromegaly",
         w=["Gigantism", "Dwarfism", "Osteoporosis"], ex="After growth plates close, extra growth hormone thickens bones instead of lengthening them."),
    dict(f="clinic", s="Blood tests show low blood calcium. Which hormone will the body release to raise it?", a="Parathyroid hormone",
         w=["Calcitonin", "Growth hormone", "Thyroxine"], ex="PTH raises blood calcium by freeing it from bone and saving it at the kidneys."),
    dict(f="clinic", s="A patient with kidney failure absorbs very little calcium from food. Which molecule can their kidneys no longer make?", a="Calcitriol",
         w=["Calcitonin", "Collagen", "Hydroxyapatite"], ex="The kidneys make calcitriol, the active vitamin D that drives calcium absorption."),
    dict(f="clinic", s="A doctor draws a sample of blood-forming tissue from the hip bone. Which tissue is being sampled?", a="Red bone marrow",
         w=["Yellow bone marrow", "Articular cartilage", "Periosteum"], ex="In adults, red marrow sits in spongy bone of flat bones like the hip."),
    dict(f="gym", s="A skier's leg twists when the ski catches. The X-ray shows a break winding around the tibia. What fracture is this?", a="Spiral fracture",
         w=["Transverse fracture", "Greenstick fracture", "Impacted fracture"], ex="Twisting force creates a spiral fracture."),
    dict(f="gym", s="A new runner doubles weekly mileage and gets a hairline crack in a foot bone. What is it?", a="Stress fracture",
         w=["Comminuted fracture", "Open fracture", "Greenstick fracture"], ex="Repeated loading faster than bone can remodel causes stress fractures."),
    dict(f="gym", s="Why do people who lift weights for years tend to have denser bones?", a="Bone remodels to get stronger where it's loaded (Wolff's law)",
         w=["Lifting adds red marrow", "Muscle turns into bone", "Lifting makes growth plates reopen"], ex="Wolff's law: load stimulates osteoblasts to build bone along stress lines."),
    dict(f="gym", s="A 25-year-old asks if growth hormone could make him taller. Why won't it work?", a="His growth plates have already closed",
         w=["Adults have no growth hormone receptors", "Bones stop remodeling at 18", "Growth hormone only affects muscle"], ex="Once the epiphyseal plates become epiphyseal lines, bones can't lengthen."),
]

ORD = [
    dict(q="Put the steps of fracture repair in order.", seq=["Fracture hematoma", "Fibrocartilage callus", "Bony callus", "Remodeling"], ex="Clot, cartilage bridge, spongy bone, then reshaping."),
    dict(q="Go through the growth plate from the epiphysis toward the shaft.", seq=["Zone of reserve cartilage", "Zone of proliferation", "Zone of maturation and hypertrophy", "Zone of calcified matrix"], ex="Resting, dividing, enlarging, then dying and calcifying next to the shaft."),
    dict(q="Follow a bone cell from stem cell to mature cell.", seq=["Osteogenic cell", "Osteoblast", "Osteocyte"], ex="Stem cell becomes a builder, which gets trapped in matrix as an osteocyte."),
    dict(q="Cut through the shaft of a long bone from outside to the center.", seq=["Periosteum", "Compact bone", "Endosteum", "Medullary cavity"], ex="Outer membrane, solid bone, inner lining, marrow cavity."),
    dict(q="Put the response to low blood calcium in order.", seq=["Blood calcium drops", "Parathyroid glands release PTH", "Osteoclasts free calcium and kidneys save it", "Blood calcium rises back to normal"], ex="A negative feedback loop run by parathyroid hormone."),
    dict(q="Go along a long bone from its end to the middle of the shaft.", seq=["Articular cartilage", "Epiphysis", "Metaphysis", "Diaphysis"], ex="Joint cap, end, transition zone, shaft."),
]
