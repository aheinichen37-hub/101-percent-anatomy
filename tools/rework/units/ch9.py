"""Unit 9 content: joints. Data only; tools/rework/build.py writes it."""
from _kit import E

E("ch9-cls", """
Joint || Place where bones meet. || Also called an articulation.
Synarthrosis || Joint class that doesn't move at all. || Syn = together: the bones are locked, like skull sutures. || conf: diarthrosis=Diarthroses move freely. Synarthroses don't move.
Amphiarthrosis || Joint class that moves only a little. || Amphi = on both sides: in between. The pubic symphysis and intervertebral discs.
Diarthrosis || Joint class that moves freely. || All diarthroses are synovial joints. || conf: synarthrosis=Synarthroses are immovable. Diarthroses move freely.
Fibrous joint || Joint held by dense connective tissue with no cavity. || Sutures, syndesmoses and gomphoses. || conf: cartilaginousjoint=Cartilaginous joints use cartilage.
Cartilaginous joint || Joint held by cartilage with no cavity. || Synchondroses and symphyses. || conf: fibrousjoint=Fibrous joints use dense connective tissue.
Synovial joint || Joint with a fluid-filled cavity between the bones. || The most common and most movable joints. || close: synovial=Close. Synovial what?
Uniaxial joint || Joint that moves around one axis only. || Hinges and pivots. || conf: multiaxialjoint=Multiaxial joints move in all planes.
Biaxial joint || Joint that moves around two axes. || Condyloid and saddle joints.
Multiaxial joint || Joint that moves around all three axes. || Ball-and-socket joints. || conf: uniaxialjoint=Uniaxial joints move in one plane.
""")

E("ch9-fib", """
Suture || Tight, wavy joint between skull bones. || Immovable; fuses with age. || conf: synostosis=A synostosis is a fully fused joint. A suture is still a joint.
Syndesmosis || Fibrous joint where a ligament or membrane joins bones. || Desmos = band. The radius-ulna and distal tibia-fibula. || conf: gomphosis=A gomphosis holds a tooth.
Gomphosis || Peg-in-socket joint that holds a tooth. || Gomphos = bolt.
Periodontal ligament || Fibers that anchor a tooth in its socket. || Perio = around, dont = tooth.
Interosseous membrane || Broad sheet joining the forearm bones. || A type of syndesmosis.
Fontanelle || Baby's soft spot between skull bones. || Lets the skull flex during birth and grow after.
Synostosis || Two bones fused into one. || Os = bone: the bones become one.
Synchondrosis || Joint joined by hyaline cartilage, like a growth plate. || Chondro = cartilage. Usually temporary. || conf: symphysis=A symphysis uses fibrocartilage. A synchondrosis uses hyaline cartilage.
Symphysis || Joint joined by a fibrocartilage pad, like the one between the pubic bones. || Also the intervertebral discs. || conf: synchondrosis=A synchondrosis uses hyaline cartilage. A symphysis uses fibrocartilage.
""")

E("ch9-syn", """
Joint cavity || Space inside a synovial joint filled with fluid. || Only synovial joints have one.
Articular capsule || Sleeve that encloses a synovial joint. || Outer fibrous layer + inner synovial membrane.
Synovial membrane || Lining of the joint capsule that makes the fluid. || It doesn't cover the articular cartilage. || conf: synovialfluid=That's the fluid. Name the lining that makes it.
Synovial fluid || Slippery fluid inside a synovial joint. || Like egg white; movement circulates it to feed the cartilage. || conf: synovialmembrane=That's the lining. Name the fluid.
Articular cartilage || Smooth cartilage on bone ends inside a joint. || Hyaline cartilage with no blood vessels.
Ligament || Band joining bone to bone. || Ligaments stabilize joints; tendons join muscle to bone. || conf: tendon=Tendons join muscle to bone. Ligaments join bone to bone.
Bursa || Small fluid sac that cushions tendons over bone. || Bursitis is an inflamed bursa. || conf: tendonsheath=A tendon sheath wraps all the way around a tendon.
Tendon sheath || Tube-shaped bursa around a tendon. || Common at the wrist and ankle.
Pivot joint || Joint where one bone spins around another. || Atlas on the dens of the axis; radius on the ulna.
Hinge joint || Joint that only bends and straightens. || Elbow, knee, ankle, finger joints.
Condyloid joint || Oval-in-cup joint that moves in two planes, like the wrist. || Also the knuckles (metacarpophalangeal joints). || conf: saddlejoint=Saddle joints are at the thumb's base.
Saddle joint || Joint at the base of the thumb. || Two saddle shapes interlock, allowing opposition. || conf: condyloidjoint=Condyloid joints are oval-in-cup, like the wrist.
Plane joint || Joint whose flat surfaces slide. || Between carpals, tarsals, and vertebral facets.
Ball-and-socket joint || Joint with a ball in a cup, moving in every direction. || The shoulder and the hip.
Osteoarthritis || Wear-and-tear loss of joint cartilage. || Bone rubs on bone; most common arthritis. || conf: rheumatoidarthritis=Rheumatoid is autoimmune. Osteoarthritis is wear and tear.
Rheumatoid arthritis || Autoimmune attack on the synovial membrane. || Often hits small joints of the hands on both sides. || conf: osteoarthritis=Osteoarthritis is wear and tear. Rheumatoid is autoimmune.
Bursitis || Inflamed bursa. || Common at the shoulder, elbow and knee from overuse.
Sprain || Stretched or torn ligament. || Sprain = ligament; strain = muscle or tendon.
Dislocation || Bones forced out of their normal joint position. || The shoulder dislocates most often.
""")

E("ch9-mov", """
Flexion || Bending a joint to make its angle smaller. || A biceps curl flexes the elbow. || conf: extension=Extension straightens. Flexion bends.
Extension || Straightening a joint to make its angle larger. || Standing up from a squat extends the knees and hips. || conf: flexion=Flexion bends. Extension straightens.
Hyperextension || Extending past the straight, anatomical position. || Tilting the head back to look up.
Lateral flexion || Bending the spine to the side. || Side bends.
Abduction || Moving a limb out away from the body's midline. || Abduct = take away (like a kidnapping). || conf: adduction=Adduction brings it back in. Abduction moves it out.
Adduction || Moving a limb in toward the midline. || Add = add it back to the body. || conf: abduction=Abduction moves it out. Adduction brings it in.
Circumduction || Moving a limb in a cone-shaped circle. || Arm circles.
Rotation || Twisting a bone around its long axis. || Turning the head to say no.
Medial rotation || Turning a limb so its front faces inward. || Also called internal rotation. || conf: lateralrotation=Lateral rotation turns it outward.
Lateral rotation || Turning a limb so its front faces outward. || Also called external rotation. || conf: medialrotation=Medial rotation turns it inward.
Pronation || Turning the palm down or back. || Pronate = prone, face down. || conf: supination=Supination turns the palm up.
Supination || Turning the palm up or forward. || You can hold a bowl of soup when supinated. || conf: pronation=Pronation turns the palm down.
Dorsiflexion || Pulling the toes up toward the shin. || Walking on your heels. || conf: plantarflexion=Plantar flexion points the toes down.
Plantar flexion || Pointing the toes down, like a calf raise. || Standing on tiptoe. || conf: dorsiflexion=Dorsiflexion pulls the toes up.
Inversion || Tilting the sole inward. || Most ankle sprains happen in inversion. || conf: eversion=Eversion tilts the sole outward.
Eversion || Tilting the sole outward. || Ex = out. || conf: inversion=Inversion tilts the sole inward.
Protraction || Pushing a body part forward, like the jaw or shoulder blades. || Reaching forward protracts the scapulae. || conf: retraction=Retraction pulls back.
Retraction || Pulling a body part back, like squeezing the shoulder blades. || Rows retract the scapulae. || conf: protraction=Protraction pushes forward.
Elevation || Lifting a body part up, like a shrug. || Closing the mouth elevates the mandible. || conf: depression=Depression lowers it.
Depression || Lowering a body part, like dropping the shoulders. || Opening the mouth depresses the mandible. || conf: elevation=Elevation lifts it.
Opposition || Thumb pad meeting a fingertip. || Lets humans grip and use tools.
Horizontal abduction || Moving a raised arm backward in the horizontal plane. || A reverse fly. || conf: horizontaladduction=Horizontal adduction brings the arm forward across the body.
Horizontal adduction || Moving a raised arm forward across the body. || A chest fly or bench press. || conf: horizontalabduction=Horizontal abduction moves it backward.
Radial deviation || Bending the wrist toward the thumb side. || Also called wrist abduction. || conf: ulnardeviation=Ulnar deviation bends toward the pinky.
Ulnar deviation || Bending the wrist toward the pinky side. || Also called wrist adduction. || conf: radialdeviation=Radial deviation bends toward the thumb.
""")

E("ch9-sel", """
Atlantoaxial joint || Pivot joint for shaking the head no. || Atlas turns on the dens of the axis. || conf: atlantooccipitaljoint=That's the yes joint. This is the no joint.
Atlanto-occipital joint || Joint for nodding yes. || Occipital condyles on the atlas. || conf: atlantoaxialjoint=That's the no joint. This is the yes joint.
Temporomandibular joint || The jaw joint. || TMJ: the mandibular condyle in the temporal bone's fossa.
Glenohumeral joint || The shoulder joint proper. || Most mobile, least stable joint.
Glenoid labrum || Cartilage rim that deepens the shoulder socket. || Labrum = lip. Tears cause clicking and instability.
Elbow joint || Hinge joint of the arm and forearm. || Humerus with ulna (and radius).
Hip joint || Deep ball-and-socket joint of the thigh. || Deep socket = stable but less mobile than the shoulder.
Knee joint || Biggest joint, hinging the femur and tibia. || Mostly a hinge with a little rotation.
Anterior cruciate ligament || Knee ligament that stops the tibia sliding forward. || ACL tears happen with planting and twisting. || conf: posteriorcruciateligament=The PCL stops the tibia sliding backward.
Posterior cruciate ligament || Knee ligament that stops the tibia sliding backward. || Often injured hitting the dashboard in a car crash. || conf: anteriorcruciateligament=The ACL stops forward sliding.
Medial collateral ligament || Inner-side knee ligament. || Hurt by a blow to the outside of the knee. || conf: lateralcollateralligament=The LCL is on the outer side.
Lateral collateral ligament || Outer-side knee ligament. || Hurt by a blow to the inside of the knee. || conf: medialcollateralligament=The MCL is on the inner side.
Menisci || Two C-shaped cartilage pads in the knee. || Fibrocartilage shock absorbers.
Unhappy triad || ACL, MCL and medial meniscus torn together. || From a blow to the outside of a planted knee.
Talocrural joint || The ankle joint proper. || A hinge for dorsiflexion and plantar flexion.
Acetabular labrum || Cartilage rim that deepens the hip socket. || Like the shoulder's glenoid labrum.
Patellar ligament || Ligament from the kneecap to the tibial tuberosity. || The quadriceps pull runs through it; the knee-jerk reflex is tested here.
""")

NEW = {
    "ch9-syn": [
        "Bursitis | | Inflammation of a bursa. | -",
        "Sprain | sprains | Stretching or tearing of a ligament. | -",
        "Dislocation | luxation | Bones forced out of their normal position at a joint. | -",
    ],
    "ch9-mov": [
        "Horizontal abduction | | Moving a raised arm backward in the horizontal plane, away from the midline. | -",
        "Horizontal adduction | | Moving a raised arm forward across the body in the horizontal plane. | -",
        "Radial deviation | wrist abduction | Bending the wrist toward the thumb side. | -",
        "Ulnar deviation | wrist adduction | Bending the wrist toward the little-finger side. | -",
    ],
    "ch9-sel": [
        "Acetabular labrum | hip labrum | Fibrocartilage rim that deepens the hip socket. | -",
        "Patellar ligament | patellar tendon | Ligament that runs from the patella to the tibial tuberosity. | -",
    ],
}

APP = [
    dict(f="gym", s="A soccer player plants a foot and twists; the knee pops and the shin slides forward. Which ligament was torn?", a="Anterior cruciate ligament",
         w=["Posterior cruciate ligament", "Medial collateral ligament", "Lateral collateral ligament"], ex="The ACL stops the tibia sliding forward; planting and twisting is the classic tear."),
    dict(f="gym", s="A football player is hit on the outside of a planted knee and tears three structures at once. What is this injury called?", a="Unhappy triad",
         w=["Rotator cuff tear", "Shoulder separation", "Osteoarthritis"], ex="The unhappy triad is the ACL, MCL and medial meniscus."),
    dict(f="gym", s="A runner rolls an ankle so the sole turns inward. Which movement caused the sprain?", a="Inversion",
         w=["Eversion", "Dorsiflexion", "Plantar flexion"], ex="Most ankle sprains happen in inversion, stretching the outer ligaments."),
    dict(f="gym", s="Which movement happens at the ankles during a standing calf raise?", a="Plantar flexion",
         w=["Dorsiflexion", "Inversion", "Eversion"], ex="Rising onto the toes points the foot down: plantar flexion."),
    dict(f="gym", s="During a bench press, the arms move forward across the chest. What is this movement at the shoulder?", a="Horizontal adduction",
         w=["Horizontal abduction", "Elevation", "Lateral rotation"], ex="Bringing the raised arms toward the midline in the horizontal plane is horizontal adduction."),
    dict(f="gym", s="A seated row squeezes the shoulder blades together. What movement are the scapulae doing?", a="Retraction",
         w=["Protraction", "Elevation", "Depression"], ex="Pulling the scapulae back toward the spine is retraction."),
    dict(f="gym", s="Turning a doorknob to open the door, the forearm turns the palm up. Which movement is that?", a="Supination",
         w=["Pronation", "Flexion", "Circumduction"], ex="Supination turns the palm up or forward; the biceps helps power it."),
    dict(f="clinic", s="Why does the shoulder dislocate more often than the hip?", a="The glenoid cavity is shallow; the acetabulum is deep",
         w=["The shoulder has no ligaments", "The hip is a hinge joint", "The shoulder is a fibrous joint"], ex="A shallow socket gives range of motion but less stability."),
    dict(f="clinic", s="An older runner's knee joint shows worn-away cartilage and bone rubbing on bone. What condition is this?", a="Osteoarthritis",
         w=["Rheumatoid arthritis", "Bursitis", "Gout"], ex="Osteoarthritis is wear-and-tear loss of articular cartilage."),
    dict(f="clinic", s="A woman has swollen, painful knuckles on both hands, and tests show her immune system is attacking the joint lining. What is it?", a="Rheumatoid arthritis",
         w=["Osteoarthritis", "Bursitis", "A sprain"], ex="Rheumatoid arthritis is autoimmune inflammation of the synovial membrane, usually on both sides."),
    dict(f="clinic", s="A carpet layer gets a swollen, tender sac over the front of the kneecap from kneeling all day. What is inflamed?", a="A bursa",
         w=["The ACL", "The meniscus", "The synovial fluid"], ex="Kneeling irritates the prepatellar bursa: bursitis."),
]

ORD = [
    dict(q="Put the joint classes in order from least to most movable.", seq=["Synarthrosis", "Amphiarthrosis", "Diarthrosis"], ex="Immovable, slightly movable, freely movable."),
    dict(q="Go from outside a synovial joint into its center.", seq=["Fibrous layer of the capsule", "Synovial membrane", "Synovial fluid in the joint cavity", "Articular cartilage", "Bone"], ex="Capsule, its lining, the fluid-filled space, the cartilage cap, then bone."),
    dict(q="Put the synovial joints in order from fewest to most axes of movement.", seq=["Hinge joint", "Condyloid joint", "Ball-and-socket joint"], ex="Hinge = one axis, condyloid = two, ball-and-socket = three."),
    dict(q="Put the phases of a squat in order.", seq=["Hips and knees flex", "Bottom position", "Hips and knees extend", "Standing tall"], ex="Down is flexion, up is extension."),
]
