"""Content rework pilot, Unit 7 (v1.0.0).

Writes the 4.1.0 extras block into index.html between /*EX*/ and /*END EX*/:
  EXTRAS  "deck|Answer" -> {v: extra clue wordings, ex: why, acc: more accepted answers,
                            close: {typed: free-retry message}, conf: {typed: message on a wrong try}}
  SPECIAL Application (Clinic / Gym scenario) and Put-in-order decks.
Run: python3 tools/rework/ch7_content.py   (idempotent)
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
INDEX = os.path.join(HERE, "..", "..", "index.html")

X = {}
def x(deck, ans, v=(), ex=None, acc=(), close=None, conf=None):
    e = {}
    if v: e["v"] = list(v)
    if ex: e["ex"] = ex
    if acc: e["acc"] = list(acc)
    if close: e["close"] = close
    if conf: e["conf"] = conf
    X[deck + "|" + ans] = e

D = "ch7-div"
x(D, "Axial skeleton", ["The 80 bones along the midline: skull, spine, ribs and sternum.", "Which division holds the bones that protect the brain, spinal cord, heart and lungs?"],
  "Axial = axis. These bones sit on the body's central line.", conf={"appendicularskeleton": "That's the limbs and girdles. This division runs down the middle."})
x(D, "Appendicular skeleton", ["Arms, legs, the shoulder girdle and the pelvic girdle together.", "Which division holds the 126 bones that move you around?"],
  "Appendicular comes from appendage: the parts hanging off the axis.", conf={"axialskeleton": "That's the skull, spine and rib cage. This division is the limbs and girdles."})
x(D, "80", ["How many bones make up the skull, vertebral column and thoracic cage?"], "80 axial + 126 appendicular = 206 bones.")
x(D, "126", ["How many bones are in the limbs plus their girdles?"], "126 appendicular + 80 axial = 206 bones.")
x(D, "Skull", ["The 22 bones of the head: cranium plus facial bones.", "Which axial structure protects the brain and holds the face?"], "The skull = cranial bones (8) + facial bones (14).")
x(D, "206", ["How many bones does a typical adult have?"], "80 axial + 126 appendicular. Babies start with more; many fuse.")

S = "ch7-skull"
x(S, "Cranium", ["The 8 bones that make the brain case.", "Part of the skull above the face that holds the brain."], "Cranial bones: frontal, 2 parietal, 2 temporal, occipital, sphenoid, ethmoid.",
  conf={"skull": "Skull includes the face too. Name the part that holds just the brain.", "facialbones": "Those make the face. This part surrounds the brain."})
x(S, "Facial bones", ["The 14 bones of the face and jaws.", "Group of skull bones that includes the maxillae, zygomatics and mandible."], "14 facial bones: 2 maxillae, 2 zygomatic, 2 nasal, 2 lacrimal, 2 palatine, 2 inferior conchae, vomer, mandible.")
x(S, "Frontal bone", ["The forehead bone.", "Single bone that forms the roof of both eye sockets."], "Frontal = front of the cranium; it meets the parietals at the coronal suture.",
  conf={"parietalbone": "The parietals are behind it, on top of the head. This one is the forehead."})
x(S, "Parietal bone", ["Paired bones that form the roof and upper sides of the head.", "Which bones meet each other at the sagittal suture?"], "Parietal comes from paries, 'wall'. They are the walls of the cranium.",
  conf={"temporalbone": "The temporal bones sit lower, by the ears. These form the roof."})
x(S, "Temporal bone", ["Paired bones at the sides of the skull by the ears.", "Bone that carries the mastoid process, styloid process and ear canal."], "Temporal ties to 'time': grey hair shows first at the temples.",
  conf={"parietalbone": "The parietals are above it on the roof. This bone holds the ear."})
x(S, "Occipital bone", ["Bone at the back of the head with a large hole in its base.", "Which bone holds the foramen magnum?"], "The occipital bone sits over the back (occiput) of the head.")
x(S, "Sphenoid bone", ["Bat- or butterfly-shaped bone that touches every other cranial bone.", "Bone with the saddle that holds the pituitary gland."], "Sphenoid = wedge. It locks the cranial bones together, so it's called the keystone.",
  conf={"ethmoidbone": "The ethmoid is smaller and sits in front, between the eyes. This one is the butterfly."})
x(S, "Ethmoid bone", ["Light, spongy bone between the eye sockets.", "Bone with the crista galli and the cribriform plate."], "Ethmoid = sieve: its cribriform plate is full of holes for smell nerves.",
  conf={"sphenoidbone": "The sphenoid is the butterfly behind it. This one sits between the eyes."})
x(S, "Maxilla", ["The upper jaw bone.", "Bone that holds the upper teeth and forms most of the hard palate."], "The two maxillae fuse in the midline; every facial bone except the mandible touches them.",
  conf={"mandible": "The mandible is the lower jaw. This is the upper jaw."})
x(S, "Mandible", ["The lower jaw bone.", "The only skull bone that moves."], "Mandible comes from mandere, 'to chew'.",
  conf={"maxilla": "The maxilla is the upper jaw and doesn't move. This is the lower jaw."})
x(S, "Zygomatic bone", ["The cheekbone.", "Bone that forms the front half of the zygomatic arch."], "Zygoma means 'yoke': it yokes the face to the side of the skull.")
x(S, "Nasal bone", ["Small paired bones forming the bony bridge of the nose."], "Only the top of the nose is bone; the rest is cartilage.")
x(S, "Lacrimal bone", ["The smallest facial bones, in the inner wall of each orbit.", "Bone with a groove for the tear duct."], "Lacrima = tear.")
x(S, "Palatine bone", ["L-shaped bones at the back of the roof of the mouth."], "Front of the hard palate = maxillae; back = palatine bones.",
  conf={"maxilla": "The maxillae form the front of the palate. Name the bone at the back."})
x(S, "Vomer", ["Thin bone forming the lower back part of the nasal septum."], "Vomer = plowshare, from its shape. The ethmoid's perpendicular plate forms the upper septum.",
  conf={"perpendicularplate": "That forms the upper septum. Name the bone forming the lower part."})
x(S, "Inferior nasal concha", ["Scroll-shaped bone on the side wall of the nasal cavity.", "The only concha that is its own separate bone."], "Superior and middle conchae belong to the ethmoid; the inferior concha is a separate bone.")
x(S, "Hyoid bone", ["Horseshoe-shaped bone above the larynx.", "The only bone that doesn't join another bone."], "Hangs from ligaments off the styloid processes; it anchors the tongue.")
x(S, "Foramen magnum", ["The large hole in the base of the skull.", "Opening where the brainstem becomes the spinal cord."], "Magnum = large. It's the biggest foramen in the body.",
  conf={"vertebralforamen": "That's the hole in each vertebra. This one is in the skull base."}, close={"foramen": "Close. Which foramen? It's the big one in the occipital bone."})
x(S, "Occipital condyles", ["Knobs beside the big hole in the skull base that sit on the atlas.", "Where the skull rocks on the first vertebra when you nod yes."], "They rest on the atlas: the 'yes' joint.",
  conf={"mandibularcondyle": "That's on the jaw. These knobs sit on the first vertebra."})
x(S, "External acoustic meatus", ["The ear canal opening in the temporal bone."], "Meatus = passage. External opens outside; internal opens toward the brain.", acc=["ear canal"],
  conf={"internalacousticmeatus": "That one opens inside the skull. This one opens to the outside."})
x(S, "Mastoid process", ["Bump you can feel behind your ear.", "Temporal-bone lump where the sternocleidomastoid attaches."], "Mastoid = breast-shaped. It's full of air cells.",
  conf={"styloidprocess": "The styloid is the thin spike. This is the rounded bump behind the ear."})
x(S, "Styloid process", ["Thin spike pointing down from the temporal bone.", "Needle-like projection that anchors ligaments of the hyoid."], "Stylus = pen. Thin and pointed.",
  conf={"mastoidprocess": "The mastoid is the rounded bump. This is the thin spike."})
x(S, "Zygomatic arch", ["Bony bar along the side of the face, made by two bones.", "Arch formed where the temporal and zygomatic bones meet."], "Temporal process of zygomatic + zygomatic process of temporal = the arch.",
  close={"zygomatic": "Close. Is it the bone or the arch it helps build?", "zygomaticbone": "That's half of it. Name the whole bar both bones make."})
x(S, "Sella turcica", ["Saddle-shaped part of the sphenoid that holds the pituitary gland.", "The pituitary gland sits in which sphenoid depression?"], "Sella turcica = Turkish saddle; the pituitary rides in the saddle.", acc=["turkish saddle"])
x(S, "Crista galli", ["Ridge on the ethmoid that sticks up into the cranial cavity.", "Rooster-comb ridge where the brain's outer membrane attaches."], "Crista galli = rooster's comb.",
  conf={"cribriformplate": "The plate is the flat sieve on each side. This is the ridge between them."})
x(S, "Cribriform plate", ["Sieve-like part of the ethmoid that smell nerves pass through.", "Holey shelf of the ethmoid under the frontal lobes."], "Cribrum = sieve. A hit here can affect smell.",
  conf={"cristagalli": "That's the ridge between the plates. Name the sieve."})
x(S, "Coronal suture", ["Joint across the top of the head from ear to ear.", "Suture where the frontal bone meets both parietals."], "Coronal: where a crown would sit.", close={"suture": "Close. Which suture?"},
  conf={"sagittalsuture": "The sagittal runs front to back. This one runs side to side."})
x(S, "Sagittal suture", ["Joint running front to back along the top of the skull.", "Suture between the two parietal bones."], "Sagittal like the sagittal plane: front to back down the middle.", close={"suture": "Close. Which suture?"},
  conf={"coronalsuture": "The coronal runs side to side. This one runs front to back."})
x(S, "Lambdoid suture", ["Upside-down V suture at the back of the skull.", "Suture where the parietals meet the occipital bone."], "Shaped like the Greek letter lambda (Λ).", close={"suture": "Close. Which suture?"})
x(S, "Squamous suture", ["Curved joint on the side of the skull above the ear.", "Suture where the parietal meets the temporal bone."], "Squama = scale: the flat part of the temporal bone overlaps like a scale.", close={"suture": "Close. Which suture?"})
x(S, "Hard palate", ["The bony roof of the mouth.", "Shelf formed by the maxillae in front and palatine bones behind."], "Hard palate = bone; the soft palate behind it is muscle.", close={"palate": "Close. Hard or soft?"},
  conf={"softpalate": "The soft palate is muscle. Name the bony part."})
x(S, "Nasal septum", ["The midline wall between the two nasal passages.", "Wall made of the vomer, the ethmoid's perpendicular plate and cartilage."], "A deviated septum is this wall bent to one side.", close={"septum": "Close. Which septum?"})
x(S, "Paranasal sinuses", ["Air spaces in four skull bones around the nose.", "Mucus-lined cavities that lighten the skull and warm air."], "Frontal, maxillary, sphenoid and ethmoid bones hold them.", close={"sinus": "Close. Give the full name of the group."})
x(S, "Orbit", ["The eye socket.", "Bony cavity formed by seven bones that holds the eye."], "Seven bones: frontal, sphenoid, ethmoid, lacrimal, maxilla, zygomatic, palatine.", acc=["eye socket"])
x(S, "Alveolar process", ["Ridge of the jaws holding the tooth sockets."], "Alveolus = small cavity, here a tooth socket.")
x(S, "Mental foramen", ["Small hole on the front of the lower jaw under the premolars.", "Opening dentists numb near for the chin and lower lip."], "Mental = chin (mentum), not mind.", close={"foramen": "Close. Which foramen? It's on the chin."})
x(S, "Mandibular condyle", ["Knob at the back top of the jaw that forms the jaw joint.", "Part of the mandible that sits in the temporal bone's fossa."], "Condyle = rounded knob at a joint.", close={"condyle": "Close. Which condyle?"},
  conf={"occipitalcondyles": "Those sit on the atlas. This knob is on the jaw.", "coronoidprocess": "The coronoid is the pointed front projection. This is the rounded back knob."})
x(S, "Coronoid process", ["Pointed front projection on the jaw's ramus.", "Part of the mandible where the temporalis pulls to close the jaw."], "Corone = crow's beak: pointed.",
  conf={"mandibularcondyle": "The condyle is the rounded back knob. This is the pointed front one."})
x(S, "Mandibular fossa", ["Socket on the temporal bone for the jaw joint.", "Depression just in front of the ear canal that holds the jaw's condyle."], "Fossa = shallow pit. Condyle + fossa = TMJ.", close={"fossa": "Close. Which fossa?"})
x(S, "Supraorbital foramen", ["Hole or notch above each eye socket in the frontal bone."], "Supra = above, orbital = eye socket.", close={"foramen": "Close. Which foramen? It's above the eye."},
  conf={"infraorbitalforamen": "Infra means below. This one is above the eye."})
x(S, "Infraorbital foramen", ["Hole below each eye socket in the maxilla."], "Infra = below.", close={"foramen": "Close. Which foramen? It's below the eye."},
  conf={"supraorbitalforamen": "Supra means above. This one is below the eye."})
x(S, "Jugular foramen", ["Opening in the skull base where the internal jugular vein exits."], "Jugular = throat; the vein drains the brain down the neck.", close={"foramen": "Close. Which foramen?"},
  conf={"carotidcanal": "The carotid canal brings blood in. This opening lets the vein out."})
x(S, "Carotid canal", ["Tunnel in the temporal bone that brings the internal carotid artery in."], "Artery in through the carotid canal; vein out through the jugular foramen.", close={"canal": "Close. Which canal?"},
  conf={"jugularforamen": "That's where the vein leaves. Name the tunnel the artery uses."})
x(S, "Optic canal", ["Opening in the sphenoid for the optic nerve.", "Passage from the orbit into the skull that carries vision fibers."], "Optic = eye/vision.", close={"canal": "Close. Which canal?"})
x(S, "Perpendicular plate", ["Thin downward plate of the ethmoid in the nasal septum."], "It meets the vomer below to build the bony septum.", close={"plate": "Close. Which plate?"},
  conf={"vomer": "The vomer is the lower part. Name the ethmoid's piece above it.", "cribriformplate": "That's the flat sieve. This plate hangs straight down."})
x(S, "Fontanelles", ["Membrane-covered soft spots on a newborn's skull.", "Gaps that let a baby's skull squeeze through birth and grow."], "They close as bone fills in; the anterior one closes last, around age 2.")
x(S, "Internal acoustic meatus", ["Opening on the inner temporal bone for the facial and hearing nerves."], "Internal opens toward the brain; external opens to the ear.",
  conf={"externalacousticmeatus": "That one opens outside. This one opens inside the skull."})

V = "ch7-vert"
x(V, "Vertebral column", ["The spine as a whole.", "26 bones in the adult that hold up the head and trunk."], "24 separate vertebrae + sacrum + coccyx = 26.", acc=["backbone"])
x(V, "Cervical vertebrae", ["The 7 neck vertebrae.", "Vertebrae with holes in their transverse processes."], "Breakfast at 7, lunch at 12, dinner at 5: cervical 7, thoracic 12, lumbar 5.", close={"cervical vertebra": "Plural: name the group."},
  conf={"thoracicvertebrae": "Those are in the chest and join ribs. These are the neck."})
x(V, "Thoracic vertebrae", ["The 12 chest vertebrae that join the ribs.", "Vertebrae with facets for the ribs."], "12 thoracic vertebrae, 12 pairs of ribs.",
  conf={"lumbarvertebrae": "Lumbar are the big low-back ones. These carry the ribs.", "cervicalvertebrae": "Cervical are the neck. These are the chest."})
x(V, "Lumbar vertebrae", ["The 5 big vertebrae of the lower back.", "Vertebrae with the largest bodies, built to carry weight."], "They carry the most weight, so they have the biggest bodies.",
  conf={"thoracicvertebrae": "Thoracic carry the ribs. These are the big low-back ones."})
x(V, "Sacrum", ["Triangle of 5 fused vertebrae at the back of the pelvis.", "Bone that joins the hip bones at the sacroiliac joints."], "Sacrum = 'sacred bone'.", conf={"coccyx": "The coccyx is the tiny tailbone below it."})
x(V, "Coccyx", ["The tailbone.", "Small fused vertebrae at the very bottom of the spine."], "Coccyx = cuckoo, from the beak-like shape.", conf={"sacrum": "The sacrum is the bigger triangle above it."})
x(V, "Atlas", ["C1, the ring that holds up the skull.", "Vertebra with no body that the occipital condyles rest on."], "Named for the Titan who held up the world. Atlas-skull joint = nodding yes.",
  conf={"axis": "The axis is C2 with the peg. The atlas is C1, the ring above it."})
x(V, "Axis", ["C2, the vertebra with the upward peg.", "Vertebra the atlas pivots on when you shake your head no."], "Axis = the pivot. Atlas turns around it for 'no'.",
  conf={"atlas": "The atlas is C1, the ring. The axis is C2 with the peg."})
x(V, "Dens", ["The tooth-shaped peg on C2.", "Projection of the axis that the atlas turns around."], "Dens = tooth (think dentist).")
x(V, "Body", ["Weight-bearing front block of a vertebra."], "Bodies get bigger going down the spine because they carry more weight.", close={"vertebra": "Close. Which part of the vertebra?"})
x(V, "Vertebral arch", ["Bony ring behind the body made of pedicles and laminae."], "Arch = pedicles + laminae. It shields the spinal cord.", close={"arch": "Close. Give its full name."},
  conf={"vertebralforamen": "That's the hole. Name the bony ring around it."})
x(V, "Vertebral foramen", ["Hole in a vertebra for the spinal cord.", "Stacked together, these make the vertebral canal."], "All vertebral foramina stacked = vertebral canal.", close={"foramen": "Close. Which foramen?"},
  conf={"intervertebralforamen": "That's the gap between vertebrae for nerves. This hole carries the cord.", "transverseforamen": "That's in the transverse process. This is the big central hole."})
x(V, "Spinous process", ["Single backward projection you can feel down your back."], "Spine-like and single. The bumps you feel down your back.", close={"process": "Close. Which process?"},
  conf={"transverseprocess": "Those stick out to the sides in pairs. This one points straight back."})
x(V, "Transverse process", ["Paired side projections of a vertebra.", "Projections that anchor back muscles and, in the chest, the ribs."], "Transverse = across: they stick out sideways.", close={"process": "Close. Which process?"},
  conf={"spinousprocess": "That one points straight back. These stick out to the sides."})
x(V, "Pedicle", ["Short stalk joining the body to the arch.", "Part of the arch next to the body."], "Pedicle = little foot; it's the arch's foot on the body.",
  conf={"lamina": "The laminae are the flat back plates. The pedicles are the stalks next to the body."})
x(V, "Lamina", ["Flat plate of the arch between the transverse and spinous processes.", "Part removed in a laminectomy."], "Lamina = thin plate.",
  conf={"pedicle": "The pedicles join the body. The laminae are the flat plates behind."})
x(V, "Intervertebral foramen", ["Gap between two vertebrae where a spinal nerve exits."], "Inter = between.", close={"foramen": "Close. Which foramen?"},
  conf={"vertebralforamen": "That's the big hole for the cord. This gap is between vertebrae."})
x(V, "Transverse foramen", ["Hole in a cervical transverse process for the vertebral artery."], "Only cervical vertebrae have it; it's how you tell them apart.", close={"foramen": "Close. Which foramen?"})
x(V, "Intervertebral disc", ["Fibrocartilage cushion between two vertebral bodies."], "Outer ring + gel center. A herniated disc is the center pushing out.", close={"disk": "Close. Which disc?"})
x(V, "Nucleus pulposus", ["Gel-like center of a disc."], "Pulposus = pulpy. It squeezes out in a herniation.",
  conf={"anulusfibrosus": "That's the tough outer ring. This is the gel center."})
x(V, "Anulus fibrosus", ["Tough fiber ring around the outside of a disc."], "Anulus = ring, fibrosus = fibers.",
  conf={"nucleuspulposus": "That's the gel center. This is the outer ring."})
x(V, "Primary curves", ["Spine curves a baby is born with.", "Thoracic and sacral curves."], "Present at birth. They bend backward like the curl of a fetus.",
  conf={"secondarycurves": "Those develop later, when lifting the head and walking."})
x(V, "Secondary curves", ["Spine curves that form after birth.", "Neck and low-back curves that come with lifting the head and walking."], "Cervical forms when a baby holds its head up; lumbar when it stands and walks.",
  conf={"primarycurves": "Those are there at birth. These form later."})
x(V, "Kyphosis", ["Hunchback: too much upper-back curve."], "Kyphos = hump.", conf={"lordosis": "Lordosis is the low-back swayback. This is the upper-back hump.", "scoliosis": "Scoliosis bends sideways. This curve is front to back."})
x(V, "Lordosis", ["Swayback: too much low-back curve."], "Seen in late pregnancy and with a big belly pulling forward.", conf={"kyphosis": "Kyphosis is the upper-back hump. This is the low back."})
x(V, "Scoliosis", ["Sideways S- or C-curve of the spine."], "Skoliosis = crooked. Checked in teens with the forward-bend test.", conf={"kyphosis": "Kyphosis curves front to back. This bends sideways."})
x(V, "Superior articular process", ["Upward joint projection that meets the vertebra above."], "Superior = upper. Its facet faces the inferior process above.", close={"articularprocess": "Close. Superior or inferior?"},
  conf={"inferiorarticularprocess": "Inferior points down. This one points up."})
x(V, "Inferior articular process", ["Downward joint projection that meets the vertebra below."], "Inferior = lower.", close={"articularprocess": "Close. Superior or inferior?"},
  conf={"superiorarticularprocess": "Superior points up. This one points down."})
x(V, "Vertebra prominens", ["C7, the bump you feel at the base of the neck.", "Cervical vertebra with the longest spinous process."], "A handy landmark for counting vertebrae down the back.", acc=["seventh cervical vertebra"])
x(V, "Costal facet", ["Smooth spot on a thoracic vertebra for a rib."], "Costa = rib. Only thoracic vertebrae have them.")
x(V, "Sacral foramina", ["Paired holes on the sacrum for sacral nerves."], "They're the fused versions of intervertebral foramina.", close={"foramina": "Close. Which foramina?"})
x(V, "Sacral promontory", ["Bulging front edge of the top of the sacrum."], "A landmark for pelvic measurements in childbirth.")
x(V, "Sacral hiatus", ["Opening at the bottom of the sacral canal."], "Used for caudal epidural injections.")
x(V, "Auricular surface", ["Ear-shaped joint surface on the side of the sacrum."], "Auricle = ear. Meets the ilium at the sacroiliac joint.")

T = "ch7-thor"
x(T, "Thoracic cage", ["Sternum, ribs, cartilages and thoracic vertebrae together.", "Bony cage around the heart and lungs."], "It also moves for breathing.", acc=["ribcage"])
x(T, "Sternum", ["The breastbone.", "Flat bone of three parts in the middle of the chest."], "Manubrium + body + xiphoid. CPR presses on its lower half.")
x(T, "Manubrium", ["Top part of the sternum where the clavicles attach."], "Manubrium = handle: the sternum looks like a sword, and this is its grip.",
  conf={"xiphoidprocess": "The xiphoid is the bottom tip. This is the top."})
x(T, "Body of the sternum", ["Long middle part of the sternum."], "Sword-shaped sternum: handle (manubrium), blade (body), tip (xiphoid).", close={"body": "Close. Body of what?", "sternum": "Close. Which part of the sternum?"})
x(T, "Xiphoid process", ["Small tip at the bottom of the sternum.", "Cartilage tip that bones over in middle age."], "Xiphos = sword: the sword's point. Keep CPR hands above it.", close={"sternum": "Close. Which part of the sternum?"},
  conf={"manubrium": "The manubrium is the top. This is the bottom tip."})
x(T, "Jugular notch", ["Dip at the top of the sternum between the clavicles."], "You can feel it at the base of your throat.", close={"notch": "Close. Which notch?"})
x(T, "Sternal angle", ["Ridge between the manubrium and the body of the sternum.", "Landmark used to find the second rib."], "Find it, slide sideways, and you're on rib 2: the start for counting ribs.", close={"angle": "Close. Which angle?"})
x(T, "True ribs", ["Ribs 1 to 7.", "Ribs that each join the sternum by their own cartilage."], "True = direct connection to the sternum.",
  conf={"falseribs": "False ribs (8-12) don't join the sternum directly."})
x(T, "False ribs", ["Ribs 8 to 12.", "Ribs that don't attach straight to the sternum."], "Includes the floating ribs 11 and 12.",
  conf={"trueribs": "True ribs (1-7) join the sternum directly.", "floatingribs": "Those are only 11-12. Name the larger group 8-12."})
x(T, "Floating ribs", ["Ribs 11 and 12.", "Ribs with no front attachment."], "They float: no connection in front.", conf={"falseribs": "That's the bigger group 8-12. Name the last two."})
x(T, "Costal cartilage", ["Hyaline cartilage joining a rib to the sternum."], "It flexes so the chest can expand when you breathe.")
x(T, "12", ["How many pairs of ribs do most people have?"], "One pair per thoracic vertebra.")
x(T, "Head of the rib", ["Back end of a rib that joins a vertebral body."], "Head meets the body; tubercle meets the transverse process.", close={"head": "Close. Head of what?"},
  conf={"tubercleoftherib": "The tubercle meets the transverse process. The head meets the body."})
x(T, "Tubercle of the rib", ["Bump near the back of a rib that meets a transverse process."], "Tubercle = small bump.", close={"tubercle": "Close. Tubercle of what?"},
  conf={"headoftherib": "The head meets the vertebral body. The tubercle meets the transverse process."})
x(T, "Costal groove", ["Groove on the lower inner edge of a rib for nerves and vessels."], "Needles go above a rib, not below, to miss this bundle.")
x(T, "Angle of the rib", ["Where a rib bends most sharply forward."], "The weakest spot; a common place for rib fractures.", close={"angle": "Close. Which angle?"})
x(T, "Vertebrochondral ribs", ["Ribs 8 to 10, joined to the sternum through the cartilage above.", "False ribs that do reach the sternum, indirectly."], "Vertebro (spine) + chondral (cartilage): spine to cartilage.")

NEW = {
    "ch7-div": ["206 | two hundred six | Number of bones in a typical adult skeleton. | -"],
    "ch7-skull": [
        "Mental foramen | | Opening on the front of the mandible below the premolars that passes nerves to the chin. | -",
        "Mandibular condyle | condylar process | Rounded knob at the back of the mandible that forms the jaw joint. | -",
        "Coronoid process | | Pointed front projection on the mandible where the temporalis attaches. | -",
        "Mandibular fossa | | Depression on the temporal bone that holds the mandibular condyle. | -",
        "Supraorbital foramen | supraorbital notch | Opening above each orbit on the frontal bone. | -",
        "Infraorbital foramen | | Opening below each orbit on the maxilla. | -",
        "Jugular foramen | | Opening between the temporal and occipital bones where the internal jugular vein leaves the skull. | -",
        "Carotid canal | | Passage in the temporal bone that carries the internal carotid artery into the skull. | -",
        "Optic canal | optic foramen | Opening in the sphenoid bone that carries the optic nerve. | -",
        "Perpendicular plate | perpendicular plate of the ethmoid | Downward plate of the ethmoid that forms the upper nasal septum. | -",
        "Fontanelles | fontanelle; fontanels; fontanel; soft spots | Soft, membrane-covered gaps between the skull bones of a baby. | -",
        "Internal acoustic meatus | internal auditory meatus | Opening on the inner temporal bone for the facial and vestibulocochlear nerves. | -",
    ],
    "ch7-vert": [
        "Superior articular process | superior articular processes | Projection on top of a vertebra that joins the vertebra above. | -",
        "Inferior articular process | inferior articular processes | Projection under a vertebra that joins the vertebra below. | -",
        "Vertebra prominens | c7 | Seventh cervical vertebra, whose long spinous process you can feel at the base of the neck. | -",
        "Costal facet | costal facets; rib facet | Smooth spot on a thoracic vertebra where a rib attaches. | -",
        "Sacral foramina | sacral foramen | Paired openings on the sacrum that pass the sacral spinal nerves. | -",
        "Sacral promontory | | Front edge of the top of the sacrum, a landmark for measuring the pelvis. | -",
        "Sacral hiatus | | Opening at the lower end of the sacral canal. | -",
        "Auricular surface | | Ear-shaped surface on the side of the sacrum that joins the hip bone. | -",
    ],
    "ch7-thor": [
        "Head of the rib | rib head | Back end of a rib that joins the body of a thoracic vertebra. | -",
        "Tubercle of the rib | rib tubercle | Bump near the back of a rib that joins the transverse process of a vertebra. | -",
        "Costal groove | | Groove on the inner lower edge of a rib that shelters intercostal nerves and vessels. | -",
        "Angle of the rib | rib angle | Point where the shaft of a rib bends most sharply forward. | -",
        "Vertebrochondral ribs | vertebrochondral | Ribs 8-10, whose cartilage joins the cartilage of the rib above. | -",
    ],
}

# Application deck: f = clinic | gym; a = right answer; w = three wrong answers; ex = why
APP = [
    dict(f="clinic", s="A patient takes a hard hit to the back of the head and now has trouble with the brainstem. Which opening does the brainstem pass through as it becomes the spinal cord?",
         a="Foramen magnum", w=["Jugular foramen", "Vertebral foramen", "Optic canal"], ex="The foramen magnum in the occipital bone is where the brainstem continues as the spinal cord."),
    dict(f="clinic", s="After a blow to the forehead, clear fluid drips from a patient's nose and they lose their sense of smell. Which thin, holey bone surface was most likely broken?",
         a="Cribriform plate", w=["Crista galli", "Sella turcica", "Hard palate"], ex="Smell nerves pass through the cribriform plate of the ethmoid; a fracture can leak cerebrospinal fluid into the nose."),
    dict(f="clinic", s="A pituitary tumor grows inside the skull. Which sphenoid structure is it sitting in?",
         a="Sella turcica", w=["Crista galli", "Foramen magnum", "Mandibular fossa"], ex="The pituitary gland rests in the sella turcica, the 'Turkish saddle' of the sphenoid."),
    dict(f="clinic", s="A dentist numbs the chin and lower lip on one side. Near which opening on the mandible does the nerve come out?",
         a="Mental foramen", w=["Infraorbital foramen", "Supraorbital foramen", "Jugular foramen"], ex="The mental foramen sits below the premolars; 'mental' here means chin."),
    dict(f="clinic", s="A lifter feels sharp low-back pain shooting down one leg. Scans show the gel center of a disc pushing out onto a nerve. Which part pushed out?",
         a="Nucleus pulposus", w=["Anulus fibrosus", "Spinous process", "Lamina"], ex="In a herniated disc the nucleus pulposus pushes through a tear in the anulus fibrosus."),
    dict(f="clinic", s="A teen bends forward and one side of the upper back sits higher than the other. Which spinal curve problem does this screen for?",
         a="Scoliosis", w=["Kyphosis", "Lordosis", "Primary curve"], ex="The forward-bend test shows the rib hump of a sideways (scoliotic) curve."),
    dict(f="clinic", s="An older woman with thinning bones develops a forward hump in her upper back. What is this curve called?",
         a="Kyphosis", w=["Lordosis", "Scoliosis", "Secondary curve"], ex="Collapsing thoracic vertebrae (often from osteoporosis) exaggerate the upper-back curve: kyphosis."),
    dict(f="clinic", s="During CPR, why do rescuers keep their hands above the very bottom tip of the sternum?",
         a="The xiphoid process can break and injure the liver", w=["The manubrium is too thick to compress", "The floating ribs attach there", "The jugular notch protects the heart"], ex="Pressing on the xiphoid process can snap it into the liver; compress the lower half of the sternum's body instead."),
    dict(f="clinic", s="A clinician finds the ridge on the upper sternum and slides sideways to count ribs. Which rib are they on?",
         a="Rib 2", w=["Rib 1", "Rib 4", "Rib 7"], ex="The sternal angle lines up with the second rib's cartilage, the standard starting point for counting ribs."),
    dict(f="gym", s="A client nods yes during a neck mobility warm-up. Which joint does most of this nodding?",
         a="Between the occipital condyles and the atlas", w=["Between the atlas and the axis", "Between C7 and T1", "At the temporomandibular joint"], ex="Nodding yes happens where the occipital condyles rock on the atlas (C1)."),
    dict(f="gym", s="Shaking the head no during a warm-up mostly happens where the atlas pivots around which structure?",
         a="Dens", w=["Spinous process of C7", "Mastoid process", "Occipital condyles"], ex="The atlas (C1) rotates around the dens of the axis (C2) when you shake your head no."),
    dict(f="gym", s="A coach tells a lifter to keep a 'neutral spine' under the bar. Which two curves of a healthy spine bend forward (toward the belly)?",
         a="Cervical and lumbar", w=["Thoracic and sacral", "Cervical and thoracic", "Lumbar and sacral"], ex="The secondary curves (cervical and lumbar) bend forward; neutral spine keeps them, not a flat back."),
    dict(f="gym", s="Which vertebrae carry the most body weight in a heavy deadlift, and so have the largest bodies?",
         a="Lumbar vertebrae", w=["Thoracic vertebrae", "Cervical vertebrae", "Sacrum"], ex="Lumbar vertebrae bear the most load above the pelvis, so their bodies are the biggest."),
    dict(f="gym", s="During deep breathing drills the ribs lift and the chest expands. What lets the front of the rib cage flex instead of snapping?",
         a="Costal cartilage", w=["Intervertebral discs", "Floating ribs", "Xiphoid process"], ex="Hyaline costal cartilage bends, letting the ribs swing up and out with each breath."),
    dict(f="gym", s="A trainer runs a finger down a client's back to count vertebrae. Which bump at the base of the neck is the usual starting landmark?",
         a="Vertebra prominens", w=["Atlas", "Dens", "Sacral promontory"], ex="C7, the vertebra prominens, has the longest spinous process you can feel at the base of the neck."),
    dict(f="gym", s="A client's lower ribs have no bony or cartilage link to the sternum in front. Which ribs are these?",
         a="Floating ribs", w=["True ribs", "Vertebrochondral ribs", "First ribs"], ex="Ribs 11 and 12 float: they attach only to the vertebrae."),
]

ORD = [
    dict(q="Put the regions of the spine in order from top to bottom.", seq=["Cervical", "Thoracic", "Lumbar", "Sacrum", "Coccyx"], ex="7 cervical, 12 thoracic, 5 lumbar, then the fused sacrum and coccyx."),
    dict(q="Put the parts of the sternum in order from top to bottom.", seq=["Manubrium", "Body", "Xiphoid process"], ex="Handle, blade, tip: manubrium, body, xiphoid."),
    dict(q="Trace a line along the top of the skull from front to back.", seq=["Frontal bone", "Coronal suture", "Parietal bones", "Lambdoid suture", "Occipital bone"], ex="Frontal, cross the coronal suture, parietals, cross the lambdoid suture, occipital."),
    dict(q="Follow a vertebra from front to back.", seq=["Body", "Pedicle", "Lamina", "Spinous process"], ex="The body is in front; the pedicles join it to the laminae, which meet at the spinous process."),
    dict(q="Put the rib groups in order from top to bottom.", seq=["True ribs", "Vertebrochondral ribs", "Floating ribs"], ex="Ribs 1-7 true, 8-10 vertebrochondral, 11-12 floating."),
    dict(q="Put the spine's curves in the order they appear in life.", seq=["Thoracic and sacral (at birth)", "Cervical (holding the head up)", "Lumbar (standing and walking)"], ex="Primary curves come first; the cervical curve forms when a baby lifts its head, the lumbar when it walks."),
    dict(q="Order these from the inside of a disc outward.", seq=["Nucleus pulposus", "Anulus fibrosus", "Vertebral body"], ex="Gel center, fiber ring, then the vertebral body the disc sits against."),
]

SPECIAL = [
    {"id": "ch7-app", "unit": "ch7", "name": "Application: Clinic & Gym", "q": "Pick the best answer.", "kind": "app",
     "cards": [{"f": c["f"], "s": c["s"], "a": c["a"], "w": c["w"], "ex": c["ex"]} for c in APP]},
    {"id": "ch7-ord", "unit": "ch7", "name": "Put It in Order", "q": "Tap in order.", "kind": "order",
     "cards": ORD},
]

def main():
    s = open(INDEX, encoding="utf-8").read()
    # new cards: append to the end of their deck text (IDs stay locked)
    for deck, lines in NEW.items():
        m = re.search(r'D\("' + re.escape(deck) + r'",[^`]*`\n(.*?)\n`\)', s, re.S)
        body = m.group(1)
        have = {ln.split("|")[0].strip() for ln in body.split("\n")}
        add = [ln for ln in lines if ln.split("|")[0].strip() not in have]
        if add:
            s = s[:m.end(1)] + "\n" + "\n".join(add) + s[m.end(1):]
    block = "/*EX*/" + json.dumps({"extras": X, "special": SPECIAL}, ensure_ascii=False, separators=(",", ":")) + "/*END EX*/"
    s, n = re.subn(r"/\*EX\*/.*?/\*END EX\*/", lambda _: block, s, flags=re.S)
    if n != 1:
        raise SystemExit("extras marker not found")
    open(INDEX, "w", encoding="utf-8").write(s)
    print(f"extras: {len(X)} cards, special decks: {len(SPECIAL)}, new cards: {sum(len(v) for v in NEW.values())}")

if __name__ == "__main__":
    main()
