"""Unit 21 content: lymphatic and immune systems. Data only."""
from _kit import E

E("ch21-lym", """
Lymph || Leftover tissue fluid carried back toward the blood in its own vessels. || Returns about 3 L a day to the blood.
Lymphatic capillaries || Dead-end lymph vessels that soak up extra tissue fluid. || Overlapping cells act like one-way flaps.
Lacteal || Lymph capillary in an intestinal villus that takes up fat. || Its milky lymph is called chyle.
Thoracic duct || Main lymph duct, draining most of the body. || Empties into the left subclavian vein. || conf: rightlymphaticduct=The right lymphatic duct drains only the upper right body.
Right lymphatic duct || Duct draining the upper right quarter of the body. || Empties into the right subclavian vein. || conf: thoracicduct=The thoracic duct drains the rest.
Cisterna chyli || Sac at the start of the thoracic duct. || Collects lymph from the legs and gut.
Lymph node || Bean-shaped filter along lymph vessels. || Swells when fighting infection.
Thymus || Organ above the heart where T cells mature. || T for thymus; shrinks after puberty. || conf: bonemarrow=B cells mature in the bone marrow.
Bone marrow || Where B cells mature and all blood cells start. || B for bone marrow. || conf: thymus=T cells mature in the thymus.
Spleen || Blood filter that removes old red cells. || Upper left abdomen; can rupture in contact sports.
Red pulp || Spleen tissue that clears old red cells. || Red = red cells. || conf: whitepulp=White pulp holds the lymphocytes.
White pulp || Spleen tissue packed with lymphocytes. || The immune part of the spleen. || conf: redpulp=Red pulp clears old red cells.
Tonsils || Lymph tissue in the throat. || Pharyngeal (adenoids), palatine and lingual.
MALT || Lymph tissue in mucous linings. || Mucosa-associated lymphoid tissue.
Peyer's patches || Lymph nodules in the small intestine wall. || Mostly in the ileum.
Primary lymphoid organs || Where lymphocytes are made and trained. || Bone marrow and thymus. || conf: secondarylymphoidorgans=Secondary organs are where lymphocytes meet germs.
Secondary lymphoid organs || Where mature lymphocytes meet germs. || Lymph nodes, spleen, tonsils, MALT. || conf: primarylymphoidorgans=Primary organs train the lymphocytes.
""")

E("ch21-inn", """
Innate immunity || Built-in, fast, general defense. || Same response every time; no memory. || conf: adaptiveimmunity=Adaptive immunity is specific and has memory.
Adaptive immunity || Targeted defense that remembers. || T and B cells; takes days the first time. || conf: innateimmunity=Innate immunity is fast and general.
Physical barriers || Skin and mucous membranes. || The first line of defense.
Phagocytosis || A cell eating a germ. || Phago = eat, cyto = cell.
Macrophage || Big eating cell made from a monocyte. || Also presents antigens to T cells.
Neutrophil || First eating cell to reach an infection. || Short-lived; makes up pus.
Natural killer cell || Lymphocyte that kills infected or cancer cells with no prior exposure. || Part of innate immunity. || conf: cytotoxictcell=Cytotoxic T cells are adaptive and need activation.
Complement || Plasma proteins that punch holes in germs and tag them. || Complements antibodies.
Opsonization || Coating a germ so eating cells grab it easily. || Opsonin = 'sauce' that makes it tasty.
Membrane attack complex || Complement ring that pokes holes in a germ. || The germ bursts.
Interferons || Warning proteins from virus-infected cells. || Interfere with viral spread.
Inflammation || Redness, heat, swelling and pain at an injury. || Brings in blood and immune cells.
Fever || Raised body temperature that slows germ growth. || Set higher by the hypothalamus.
Pyrogen || Fever-causing substance. || Pyro = fire.
Pattern recognition receptor || Receptor that spots common germ parts. || Like Toll-like receptors.
Chemotaxis || Cells moving toward a chemical signal. || How neutrophils find an infection.
Mast cell || Tissue cell that releases histamine. || Key player in allergies and inflammation.
""")

E("ch21-tc", """
Antigen || Molecule the adaptive immune system recognizes. || Antibody generator. || conf: antibody=An antibody is the protein that binds an antigen.
Epitope || The exact part of an antigen a receptor binds. || One antigen can have many epitopes.
T cell || Lymphocyte trained in the thymus. || Cell-mediated immunity. || conf: bcell=B cells make antibodies.
T cell receptor || T cell's antigen sensor. || Only reads antigen shown on MHC.
MHC || Surface proteins that show antigen pieces to T cells. || Major histocompatibility complex.
MHC class I || MHC on every cell with a nucleus. || Read by cytotoxic (CD8) T cells. || conf: mhcclassii=Class II is on antigen-presenting cells.
MHC class II || MHC on antigen-presenting cells. || Read by helper (CD4) T cells. || conf: mhcclassi=Class I is on all nucleated cells.
Antigen-presenting cell || Cell that shows antigen to T cells. || Dendritic cells, macrophages, B cells.
Dendritic cell || Best antigen-presenting cell. || Carries antigen from tissues to lymph nodes.
Helper T cell || T cell that directs the immune response with cytokines. || CD4; the target of HIV. || conf: cytotoxictcell=Cytotoxic T cells kill infected cells.
Cytotoxic T cell || T cell that kills infected cells. || CD8; uses perforin. || conf: helpertcell=Helper T cells coordinate.
Regulatory T cell || T cell that calms the immune response. || Helps prevent autoimmunity.
Memory T cell || Long-lived T cell for faster repeat responses. || Why reinfection is milder.
Clonal selection || The matching lymphocyte being picked and copied. || One clone becomes thousands.
Cytokine || Messenger protein between immune cells. || Interleukins and interferons.
Perforin || Hole-punching protein from killer cells. || Lets enzymes in to kill the target.
Thymic selection || Thymus weeding out T cells that would attack the body. || Most T cells fail and die.
""")

E("ch21-ab", """
B cell || Lymphocyte trained in bone marrow that makes antibodies. || Humoral immunity. || conf: tcell=T cells mature in the thymus.
Plasma cell || Activated B cell that pumps out antibodies. || Thousands per second. || conf: memorybcell=Memory B cells wait for a repeat exposure.
Memory B cell || Long-lived B cell for a faster repeat response. || Vaccines build these. || conf: plasmacell=Plasma cells pump out antibodies now.
Humoral immunity || Defense by antibodies in body fluids. || Humors = body fluids. || conf: cellmediatedimmunity=Cell-mediated immunity uses T cells.
Antibody || Y-shaped protein that grabs a specific antigen. || Also called immunoglobulin (Ig).
Variable region || Antibody arm tips that bind antigen. || Different in every antibody. || conf: constantregion=The constant region is the stem.
Constant region || Antibody stem that sets its class. || IgG, IgA, IgM, IgE, IgD. || conf: variableregion=The variable region binds antigen.
IgM || First antibody made in a new response. || A five-unit pentamer. M for 'make first'.
IgG || Most common blood antibody; crosses the placenta. || Protects newborns.
IgA || Antibody in tears, saliva and breast milk. || Guards mucous membranes.
IgE || Antibody behind allergies and parasite defense. || Triggers mast cells.
IgD || Antibody mostly sitting on B cells as a receptor. || Helps activate B cells.
Neutralization || Antibodies blocking a germ from attaching. || Also blocks toxins.
Primary response || Slow first immune response to a new antigen. || Peaks after about 1-2 weeks. || conf: secondaryresponse=The secondary response is faster.
Secondary response || Fast, strong response to a repeat antigen. || Memory cells make it quick. || conf: primaryresponse=The primary response is the first, slower one.
Active immunity || Immunity from making your own antibodies. || After infection or vaccination; long-lasting. || conf: passiveimmunity=Passive immunity uses borrowed antibodies.
Passive immunity || Immunity from borrowed antibodies. || Mother to baby, or antibody shots; short-lived. || conf: activeimmunity=Active immunity means making your own.
Vaccine || Harmless antigen given to build memory. || Artificial active immunity.
""")

E("ch21-dis", """
Hypersensitivity || Immune response that damages the body. || Allergies are one kind.
Immediate hypersensitivity || IgE allergy reaction within minutes. || Mast cells release histamine. || conf: delayedhypersensitivity=Delayed reactions take a day or more.
Anaphylaxis || Life-threatening whole-body allergic reaction. || Treated with epinephrine.
Allergen || Antigen that triggers an allergy. || Pollen, peanuts, bee venom.
Delayed hypersensitivity || T cell reaction showing up a day or more later. || Poison ivy, TB skin test. || conf: immediatehypersensitivity=Immediate reactions are IgE and fast.
Autoimmune disease || Immune system attacking the body's own tissue. || Type 1 diabetes, MS, RA, lupus.
Rheumatoid arthritis || Autoimmune joint inflammation. || Usually symmetrical, in hands and wrists.
Lupus || Autoimmune disease hitting many organs. || Often a butterfly-shaped face rash.
Immunodeficiency || Immune system too weak or missing parts. || Infections hit often and hard.
HIV || Virus that kills helper T cells. || Human immunodeficiency virus.
AIDS || Late-stage HIV with very low helper T cells. || Acquired immunodeficiency syndrome.
SCID || Born without working T and B cells. || 'Bubble boy' disease.
Transplant rejection || Immune system attacking a donated organ. || Reduced by matching MHC.
Immunosuppressive drugs || Drugs that calm the immune system. || Raise infection risk.
Graft-versus-host disease || Donor immune cells attacking the recipient. || A risk of bone marrow transplants.
Cell-mediated immunity || Defense carried out by T cells directly. || Kills infected cells; contrast humoral immunity. || conf: humoralimmunity=Humoral immunity uses antibodies.
""")

NEW = {
    "ch21-dis": [
        "Cell-mediated immunity | cellular immunity | Adaptive immunity carried out directly by T cells rather than antibodies. | -",
    ],
}

APP = [
    dict(f="gym", s="A football player takes a hard hit to the upper left abdomen and has internal bleeding. Which lymphoid organ most likely ruptured?", a="Spleen",
         w=["Thymus", "Tonsils", "Appendix"], ex="The spleen sits under the left ribs and is full of blood."),
    dict(f="gym", s="After mono, athletes are told to avoid contact sports for weeks. Why?", a="The spleen is enlarged and could rupture",
         w=["The thymus is swollen", "Bone marrow stops working", "Lymph nodes burst"], ex="Mononucleosis often enlarges the spleen."),
    dict(f="gym", s="A runner gets a sore, swollen lump in the groin after a blister on the foot gets infected. What is the lump?", a="A lymph node filtering the infection",
         w=["A blood clot", "A torn muscle", "A swollen vein valve"], ex="Inguinal lymph nodes drain the leg and swell during infection."),
    dict(f="clinic", s="A child stung by a bee has trouble breathing and swelling of the face within minutes. What is happening, and what's the treatment?", a="Anaphylaxis; give epinephrine",
         w=["Delayed hypersensitivity; wait a day", "Autoimmune disease; give insulin", "Graft-versus-host; give antibiotics"], ex="IgE-driven anaphylaxis is treated with an epinephrine auto-injector."),
    dict(f="clinic", s="A breastfed baby is protected from some infections by antibodies in the milk. What kind of immunity is this?", a="Natural passive immunity",
         w=["Natural active immunity", "Artificial active immunity", "Innate immunity only"], ex="Borrowed antibodies (IgA in milk) give passive immunity."),
    dict(f="clinic", s="Why do people get a booster shot for some vaccines?", a="To trigger a faster, stronger secondary response and more memory cells",
         w=["To destroy memory cells", "To give passive antibodies only", "To cause an allergy"], ex="Repeat exposure strengthens immune memory."),
    dict(f="clinic", s="HIV leaves a patient prone to unusual infections. Which cells does it destroy?", a="Helper T cells",
         w=["Red blood cells", "Platelets", "Plasma cells only"], ex="HIV infects CD4 helper T cells, weakening both arms of adaptive immunity."),
    dict(f="clinic", s="A blood test shows high IgM against a virus. What does this suggest?", a="A new, recent infection",
         w=["An infection years ago", "A food allergy", "An autoimmune disease"], ex="IgM is the first antibody made in a primary response."),
    dict(f="clinic", s="A kidney transplant patient takes daily drugs to avoid rejection. What is the main risk of these drugs?", a="More infections",
         w=["Higher red blood cell counts", "Stronger allergies", "Faster wound healing"], ex="Immunosuppressants weaken defenses against germs."),
]

ORD = [
    dict(q="Follow excess tissue fluid back to the blood.", seq=["Tissue fluid", "Lymphatic capillary", "Lymph vessel", "Lymph node", "Thoracic duct", "Left subclavian vein"], ex="Picked up, filtered, then returned near the heart."),
    dict(q="Put the steps of a primary immune response in order.", seq=["Dendritic cell presents antigen", "Helper T cell is activated", "Matching B cell is selected and copied", "Plasma cells release antibodies", "Memory cells remain"], ex="Present, activate, clone, attack, remember."),
    dict(q="Put the steps of phagocytosis in order.", seq=["Chemotaxis toward the germ", "Germ attaches to the phagocyte", "Germ is engulfed", "Germ is digested", "Debris is released"], ex="Find, stick, swallow, digest, dump."),
    dict(q="Put an allergy reaction in order.", seq=["First exposure: B cells make IgE", "IgE coats mast cells", "Second exposure: allergen binds IgE", "Mast cells release histamine", "Allergy symptoms"], ex="Sensitize first, react on the second exposure."),
]
