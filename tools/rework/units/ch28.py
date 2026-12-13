"""Unit 28 content: development and inheritance. Data only."""
from _kit import E

E("ch28-emb", """
Fertilization || Sperm and egg joining. || Makes a diploid zygote.
Capacitation || Changes in the female tract that let sperm fertilize. || Takes several hours.
Acrosomal reaction || Sperm releasing enzymes to get through the egg's coats. || From the acrosome cap.
Zona pellucida || Clear glycoprotein coat around the egg. || Sperm must bind and digest through it.
Cortical reaction || Egg change that blocks extra sperm. || Hardens the zona pellucida.
Polyspermy || More than one sperm fertilizing an egg. || Not viable; the cortical reaction prevents it.
Zygote || First diploid cell after fertilization. || Zygon = yoke, joined.
Cleavage || Fast early cell divisions of the zygote. || Cells get smaller; total size stays the same.
Morula || Solid ball of cells about day 4. || Morula = mulberry. || conf: blastocyst=The blastocyst is the hollow ball.
Blastocyst || Hollow ball of cells that implants. || About day 5-7. || conf: morula=The morula is the solid ball.
Trophoblast || Outer blastocyst layer that helps form the placenta. || Tropho = nourish. || conf: innercellmass=The inner cell mass becomes the embryo.
Inner cell mass || Blastocyst cells that become the embryo. || Source of embryonic stem cells. || conf: trophoblast=The trophoblast forms the placenta.
Implantation || Blastocyst burrowing into the uterine lining. || About a week after fertilization.
Gastrulation || Forming the three germ layers. || Week 3.
Ectoderm || Outer germ layer that forms skin and nerves. || Ecto = outside. || conf: endoderm=Endoderm forms the gut and lung linings.
Mesoderm || Middle germ layer that forms muscle, bone and blood. || Also heart and kidneys.
Endoderm || Inner germ layer that forms gut and lung linings. || Endo = inside. || conf: ectoderm=Ectoderm forms skin and nerves.
Neurulation || Forming the neural tube. || Weeks 3-4; folate helps it close.
Organogenesis || Organs forming. || Weeks 3-8.
Embryo || Developing human from week 3 to week 8. || Most organs form here. || conf: fetus=It's a fetus from week 9.
""")

E("ch28-preg", """
Fetus || Developing human from week 9 to birth. || Mostly growing and maturing. || conf: embryo=It's an embryo in weeks 3-8.
Placenta || Organ swapping nutrients and wastes between mother and fetus. || Blood doesn't mix directly.
Umbilical cord || Cord linking the fetus to the placenta. || Two arteries and one vein.
Amnion || Membrane sac around the fetus. || Holds amniotic fluid. || conf: chorion=The chorion is the outer membrane.
Amniotic fluid || Fluid cushioning the fetus. || 'Water breaking' releases it.
Chorion || Outer membrane that helps form the placenta. || Comes from the trophoblast. || conf: amnion=The amnion is the inner sac.
Chorionic villi || Finger-like bumps that exchange with mother's blood. || Bathed in maternal blood.
Human chorionic gonadotropin || Pregnancy test hormone that keeps the corpus luteum alive. || hCG.
Trimester || One of three three-month stretches of pregnancy. || First trimester is the riskiest for defects.
Teratogen || Something that causes birth defects. || Alcohol, some drugs, some infections.
Fetal alcohol syndrome || Birth defects from drinking during pregnancy. || No safe amount is known.
Relaxin || Hormone that loosens pelvic ligaments. || Helps birth; may loosen other joints too.
Human placental lactogen || Placental hormone that preps breasts and raises mother's blood sugar. || Saves glucose for the fetus.
Gestation || Length of pregnancy. || About 38 weeks from fertilization, 40 from the last period.
""")

E("ch28-birth", """
Parturition || Giving birth. || Partus = birth.
Oxytocin || Hormone that drives labor contractions. || Positive feedback until delivery.
Braxton Hicks contractions || Weak practice contractions late in pregnancy. || Don't open the cervix.
Positive feedback || Loop where the response makes the trigger stronger. || Contractions → more oxytocin → stronger contractions.
Dilation stage || First labor stage, opening the cervix to 10 cm. || The longest stage. || conf: expulsionstage=The expulsion stage pushes the baby out.
Expulsion stage || Second labor stage, pushing the baby out. || From full dilation to birth. || conf: dilationstage=The dilation stage opens the cervix.
Afterbirth || Third labor stage, delivering the placenta. || Also called the placental stage.
Cesarean section || Surgical birth through the belly. || C-section.
Neonate || Newborn up to 28 days. || Neo = new, nate = born.
Apgar score || Quick newborn check at 1 and 5 minutes. || Appearance, pulse, grimace, activity, respiration.
Lactation || Making and releasing milk. || Prolactin makes it; oxytocin releases it.
Prolactin || Hormone that makes milk. || Pro-lactation. || conf: oxytocin=Oxytocin releases the milk.
Milk ejection reflex || Oxytocin pushing milk out when the baby suckles. || Also called letdown.
Colostrum || First milk, rich in antibodies. || Thick and yellowish; IgA protects the baby.
""")

E("ch28-gen", """
Genetics || Study of how traits are inherited. || Heredity.
Gene || DNA segment that codes for a trait. || Usually codes for a protein.
Allele || One version of a gene. || You get one from each parent.
Locus || A gene's address on a chromosome. || Plural loci.
Genotype || The alleles someone has. || Like Bb. || conf: phenotype=Phenotype is the visible trait.
Phenotype || The trait that shows. || Like brown eyes. || conf: genotype=Genotype is the allele pair.
Homozygous || Two matching alleles. || BB or bb. || conf: heterozygous=Heterozygous is two different alleles.
Heterozygous || Two different alleles. || Bb. || conf: homozygous=Homozygous is two matching alleles.
Dominant || Allele that shows with just one copy. || Capital letter. || conf: recessive=Recessive needs two copies.
Recessive || Allele that shows only with two copies. || Lowercase letter. || conf: dominant=Dominant shows with one copy.
Carrier || Person with one hidden recessive allele. || Doesn't show the trait but can pass it on.
Punnett square || Grid for predicting offspring genotypes. || Bb × Bb gives 1 BB : 2 Bb : 1 bb.
Incomplete dominance || Blended trait in heterozygotes. || Red × white flowers make pink. || conf: codominance=In codominance both show fully.
Codominance || Both alleles showing fully. || Type AB blood. || conf: incompletedominance=Incomplete dominance blends.
X-linked || Trait carried on the X chromosome. || More common in males: hemophilia, color blindness.
Autosome || Any chromosome other than X or Y. || 22 pairs.
Sex chromosomes || The X and Y chromosomes. || XX female, XY male.
Karyotype || Picture of chromosomes lined up in pairs. || Used to spot extra or missing chromosomes.
Nondisjunction || Chromosomes failing to separate in meiosis. || Causes an extra or missing chromosome.
Down syndrome || Extra copy of chromosome 21. || Trisomy 21; risk rises with maternal age.
""")

APP = [
    dict(f="gym", s="A pregnant athlete notices her joints feel looser. Which hormone is a likely contributor?", a="Relaxin",
         w=["Prolactin", "Inhibin", "Calcitonin"], ex="Relaxin loosens pelvic ligaments and may affect other joints."),
    dict(f="clinic", s="A home pregnancy test turns positive. Which hormone did it detect?", a="Human chorionic gonadotropin",
         w=["Luteinizing hormone", "Oxytocin", "Prolactin"], ex="hCG is made by the trophoblast and placenta."),
    dict(f="clinic", s="Doctors recommend folic acid before and early in pregnancy. Which process does it protect?", a="Neural tube closure (neurulation)",
         w=["Lactation", "Placenta delivery", "Capacitation"], ex="Folate helps prevent spina bifida and other neural tube defects."),
    dict(f="clinic", s="Labor contractions grow stronger as oxytocin rises, which strengthens contractions further. What kind of loop is this?", a="Positive feedback",
         w=["Negative feedback", "Autoregulation", "Reciprocal inhibition"], ex="The loop builds until the baby is born."),
    dict(f="clinic", s="Two parents without a condition both carry its recessive allele. What's the chance their child has it?", a="25%",
         w=["50%", "75%", "0%"], ex="Bb × Bb gives 1 in 4 bb."),
    dict(f="clinic", s="Why is red-green color blindness much more common in males?", a="It's X-linked and males have only one X",
         w=["It's on the Y chromosome", "It's dominant in males only", "Males have extra autosomes"], ex="One recessive X allele is enough to show in XY males."),
    dict(f="clinic", s="A karyotype shows three copies of chromosome 21. What causes this?", a="Nondisjunction during meiosis",
         w=["Crossing over", "Codominance", "Polyspermy"], ex="Chromosomes failed to separate, giving trisomy 21."),
    dict(f="clinic", s="Why is the first trimester the most sensitive time for teratogens?", a="That's when organs form (organogenesis)",
         w=["The fetus is largest then", "The placenta is fully mature", "Labor begins then"], ex="Weeks 3-8 are when organs develop."),
    dict(f="clinic", s="A newborn's first milk is thick and yellow. What is it, and why is it valuable?", a="Colostrum; it's rich in antibodies",
         w=["Amniotic fluid; it cushions", "Bile; it digests fat", "Plasma; it carries clotting factors"], ex="Colostrum gives passive immunity through IgA."),
]

ORD = [
    dict(q="Put early development in order.", seq=["Fertilization", "Zygote", "Cleavage", "Morula", "Blastocyst", "Implantation"], ex="Join, divide, solid ball, hollow ball, burrow in."),
    dict(q="Put the stages of labor in order.", seq=["Dilation stage", "Expulsion stage", "Afterbirth (placental stage)"], ex="Open the cervix, push out the baby, deliver the placenta."),
    dict(q="Put the stages of prenatal life in order.", seq=["Zygote", "Embryo (weeks 3-8)", "Fetus (week 9 to birth)", "Neonate"], ex="One cell, organ formation, growth, newborn."),
    dict(q="Put the steps of fertilization in order.", seq=["Capacitation", "Acrosomal reaction", "Sperm reaches the egg membrane", "Cortical reaction blocks other sperm", "Zygote forms"], ex="Prepare, digest through, fuse, block, combine."),
    dict(q="Put the germ layers in order from outside to inside.", seq=["Ectoderm", "Mesoderm", "Endoderm"], ex="Outer (skin and nerves), middle (muscle and bone), inner (gut lining)."),
]
