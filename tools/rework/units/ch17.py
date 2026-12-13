"""Unit 17 content: endocrine system. Data only."""
from _kit import E

E("ch17-horm", """
Endocrine gland || Gland with no duct that secretes into blood. || Pituitary, thyroid, adrenal, pancreatic islets. || conf: exocrinegland=Exocrine glands use ducts.
Exocrine gland || Gland that empties through a duct. || Sweat, salivary and digestive glands. || conf: endocrinegland=Endocrine glands are ductless.
Hormone || Chemical signal carried by the blood. || Acts on distant target cells.
Target cell || Cell that responds to a hormone because it has the receptor. || No receptor, no response.
Autocrine || Signal that acts on the cell that made it. || Auto = self. || conf: paracrine=Paracrine acts on neighbors.
Paracrine || Signal that acts on nearby cells. || Para = beside. || conf: autocrine=Autocrine acts on itself.
Amine hormone || Hormone built from one amino acid. || Epinephrine, thyroid hormones, melatonin.
Peptide hormone || Hormone built from an amino acid chain. || Insulin, ADH, growth hormone. Water-soluble; uses surface receptors. || conf: steroidhormone=Steroids are made from cholesterol.
Steroid hormone || Hormone built from cholesterol. || Lipid-soluble; crosses the membrane to inside receptors. || conf: peptidehormone=Peptide hormones are amino acid chains.
Intracellular receptor || Receptor inside the cell for lipid-soluble hormones. || Often switches genes on or off.
Second messenger || Inside messenger that relays a surface hormone's signal. || Like cAMP.
cAMP || Common second messenger. || Cyclic AMP, made from ATP by adenylyl cyclase.
G protein || Membrane switch that links a receptor to a second messenger. || Activated when the hormone binds.
Up-regulation || Cell adds receptors when a hormone is scarce. || More sensitive. || conf: downregulation=Down-regulation removes receptors.
Down-regulation || Cell removes receptors when a hormone is plentiful. || Less sensitive; part of insulin resistance. || conf: upregulation=Up-regulation adds receptors.
Humoral stimulus || Hormone release triggered by a blood level change. || High blood glucose → insulin.
Hormonal stimulus || Hormone release triggered by another hormone. || TSH → thyroid hormone.
Neural stimulus || Hormone release triggered by nerves. || Sympathetic nerves → epinephrine.
""")

E("ch17-pit", """
Hypothalamus || Brain area that runs the pituitary. || The link between the nervous and endocrine systems.
Pituitary gland || Pea-sized 'master gland' under the brain. || Sits in the sella turcica.
Infundibulum || Stalk from the hypothalamus to the pituitary. || Infundibulum = funnel.
Anterior pituitary || Front pituitary lobe that makes its own hormones. || GH, TSH, ACTH, FSH, LH, prolactin. || conf: posteriorpituitary=The posterior lobe only stores ADH and oxytocin.
Posterior pituitary || Back pituitary lobe that stores and releases ADH and oxytocin. || Made by the hypothalamus. || conf: anteriorpituitary=The anterior lobe makes its own hormones.
Hypophyseal portal system || Blood link from the hypothalamus to the anterior pituitary. || Carries releasing and inhibiting hormones.
Antidiuretic hormone || Hormone that makes the kidneys hold water. || Anti-diuresis = less urine. Alcohol blocks it.
Oxytocin || Hormone for labor contractions and milk letdown. || Positive feedback in childbirth.
Growth hormone || Hormone that builds tissue and breaks down fat. || Released mostly during deep sleep.
Thyroid-stimulating hormone || Hormone that tells the thyroid to release its hormones. || TSH. || conf: adrenocorticotropichormone=ACTH targets the adrenal cortex.
Adrenocorticotropic hormone || Hormone that tells the adrenal cortex to release cortisol. || ACTH: adreno-cortico-tropic.
Follicle-stimulating hormone || Hormone that drives egg and sperm development. || FSH. || conf: luteinizinghormone=LH triggers ovulation and testosterone.
Luteinizing hormone || Hormone that triggers ovulation and testosterone. || LH surge = ovulation. || conf: folliclestimulatinghormone=FSH drives gamete development.
Prolactin || Hormone that makes breast milk. || Oxytocin releases it; prolactin makes it.
Insulin-like growth factor || Liver hormone that does much of growth hormone's work. || IGF-1.
""")

E("ch17-thy", """
Thyroid gland || Butterfly gland in the front of the neck. || Below the larynx.
Thyroid follicle || Hollow ball of thyroid cells holding colloid. || The functional unit of the thyroid.
Colloid || Thick fluid stored inside thyroid follicles. || Packed with thyroglobulin.
Thyroglobulin || Protein that thyroid hormones are built on. || Stored in the colloid.
Iodine || Mineral needed for thyroid hormones. || Added to table salt to prevent goiter.
Thyroxine || T4, thyroid hormone with four iodines. || Converted to the more active T3. || conf: triiodothyronine=T3 has three iodines and is more active.
Triiodothyronine || T3, the more active thyroid hormone. || Tri = three iodines. || conf: thyroxine=T4 has four iodines.
Basal metabolic rate || Body's resting energy use, raised by thyroid hormone. || More thyroid hormone = more heat and calories burned.
Parafollicular cells || Thyroid cells between follicles that make calcitonin. || Also called C cells.
Calcitonin || Hormone that lowers blood calcium. || Tones down calcium. || conf: parathyroidhormone=PTH raises calcium.
Goiter || Swollen thyroid gland. || Classic cause: iodine deficiency.
Hypothyroidism || Underactive thyroid: tired, cold, gaining weight. || Hypo = too little. || conf: hyperthyroidism=Hyperthyroidism causes weight loss and heat intolerance.
Hyperthyroidism || Overactive thyroid: jittery, hot, losing weight. || Graves' disease is a common cause. || conf: hypothyroidism=Hypothyroidism causes fatigue and weight gain.
Parathyroid glands || Four tiny glands behind the thyroid. || They make PTH.
Parathyroid hormone || Hormone that raises blood calcium. || Pulls calcium from bone, saves it in the kidneys. || conf: calcitonin=Calcitonin lowers calcium.
""")

E("ch17-adr", """
Adrenal glands || Glands that sit on top of the kidneys. || Ad-renal = near the kidney.
Adrenal cortex || Outer adrenal layer that makes steroid hormones. || Aldosterone, cortisol, androgens. || conf: adrenalmedulla=The medulla makes epinephrine.
Adrenal medulla || Inner adrenal core that makes epinephrine. || Part of the sympathetic system. || conf: adrenalcortex=The cortex makes steroids.
Zona glomerulosa || Outer cortex zone that makes aldosterone. || Salt. Outside to inside: salt, sugar, sex (GFR). || conf: zonafasciculata=The fasciculata makes cortisol.
Zona fasciculata || Middle cortex zone that makes cortisol. || Sugar. || conf: zonaglomerulosa=The glomerulosa makes aldosterone.
Zona reticularis || Inner cortex zone that makes androgens. || Sex.
Aldosterone || Hormone that makes kidneys save sodium (and water). || Raises blood volume and pressure.
Cortisol || Long-term stress hormone that raises blood sugar. || Also suppresses inflammation and immunity.
Epinephrine || Adrenaline: the fight-or-flight hormone. || Raises heart rate and blood sugar fast.
General adaptation syndrome || Three-stage stress response: alarm, resistance, exhaustion. || Long-term stress can wear the body down.
Cushing's disease || Too much cortisol. || Rounded face, belly fat, high blood sugar. || conf: addisonsdisease=Addison's is too little cortisol.
Addison's disease || Too little cortisol and aldosterone. || Fatigue, low blood pressure, darker skin. || conf: cushingsdisease=Cushing's is too much cortisol.
Pineal gland || Small brain gland that makes melatonin. || Pinecone-shaped.
Melatonin || Hormone of darkness that makes you sleepy. || Screen light at night suppresses it.
""")

E("ch17-panc", """
Pancreatic islets || Hormone-making cell clusters in the pancreas. || Also called islets of Langerhans; only about 1% of the pancreas.
Alpha cells || Islet cells that make glucagon. || Alpha = glucagon (raise sugar). || conf: betacells=Beta cells make insulin.
Beta cells || Islet cells that make insulin. || Beta = insulin; destroyed in type 1 diabetes. || conf: alphacells=Alpha cells make glucagon.
Delta cells || Islet cells that make somatostatin. || It slows other islet hormones.
Insulin || Hormone that lowers blood sugar. || Moves glucose into muscle and fat cells. || conf: glucagon=Glucagon raises blood sugar.
Glucagon || Hormone that raises blood sugar. || Breaks down liver glycogen. || conf: insulin=Insulin lowers blood sugar.
Diabetes mellitus || Chronic high blood sugar from insulin trouble. || Mellitus = sweet: sugar spills into urine.
Type 1 diabetes || Autoimmune diabetes with no insulin made. || Usually starts young; needs insulin shots. || conf: type2diabetes=Type 2 is insulin resistance.
Type 2 diabetes || Diabetes from cells ignoring insulin. || Exercise improves insulin sensitivity. || conf: type1diabetes=Type 1 is autoimmune loss of insulin.
Testosterone || Main male sex hormone from the testes. || Builds muscle and bone.
Estrogen || Main female sex hormone from the ovaries. || Also protects bone density.
Progesterone || Hormone that readies the uterus for pregnancy. || From the corpus luteum.
Thymosin || Thymus hormone that matures T cells. || T for thymus.
Erythropoietin || Kidney hormone that boosts red blood cell production. || EPO; abused in blood doping.
Atrial natriuretic peptide || Heart hormone that dumps sodium and water. || Lowers blood pressure; opposes aldosterone.
Leptin || Fat hormone that signals 'full'. || Leptos = thin.
Hypoglycemia || Blood sugar too low. || Shaky, sweaty, confused; can happen with too much insulin. || conf: hyperglycemia=Hyperglycemia is too high.
Hyperglycemia || Blood sugar too high. || The defining sign of diabetes. || conf: hypoglycemia=Hypoglycemia is too low.
""")

NEW = {
    "ch17-panc": [
        "Hypoglycemia | low blood sugar | Abnormally low blood glucose. | -",
        "Hyperglycemia | high blood sugar | Abnormally high blood glucose. | -",
    ],
}

APP = [
    dict(f="gym", s="Partway through a long fasted workout, blood sugar starts to drop. Which hormone does the pancreas release to raise it?", a="Glucagon",
         w=["Insulin", "Calcitonin", "Melatonin"], ex="Alpha cells release glucagon, which breaks down liver glycogen."),
    dict(f="gym", s="Why can regular exercise help people with type 2 diabetes?", a="It makes muscle cells more sensitive to insulin",
         w=["It destroys beta cells", "It stops glucagon completely", "It turns fat into insulin"], ex="Exercise boosts glucose uptake by muscle and improves insulin sensitivity."),
    dict(f="gym", s="Most growth hormone is released at what time, which is one reason sleep matters for recovery?", a="During deep sleep",
         w=["Right after eating sugar", "Only during exercise", "First thing in the morning only"], ex="The biggest growth hormone pulses come in deep (slow-wave) sleep."),
    dict(f="gym", s="Some endurance athletes illegally inject a hormone to make more red blood cells. Which one?", a="Erythropoietin (EPO)",
         w=["Insulin", "Oxytocin", "Calcitonin"], ex="EPO from the kidneys drives red blood cell production; injecting it is blood doping."),
    dict(f="clinic", s="A patient with type 1 diabetes takes insulin and then skips a meal. They become shaky, sweaty and confused. What is happening?", a="Hypoglycemia",
         w=["Hyperglycemia", "Hyperthyroidism", "Addison's disease"], ex="Too much insulin without food drops blood sugar too low."),
    dict(f="clinic", s="A woman is always cold, tired and gaining weight, and her neck looks swollen. Which gland is underactive?", a="Thyroid gland",
         w=["Adrenal medulla", "Pineal gland", "Pancreatic islets"], ex="Hypothyroidism lowers metabolic rate; goiter can occur."),
    dict(f="clinic", s="After drinking alcohol, people urinate more. Which hormone does alcohol block?", a="Antidiuretic hormone",
         w=["Aldosterone", "Oxytocin", "Glucagon"], ex="Less ADH means the kidneys keep less water."),
    dict(f="clinic", s="Long-term high-dose steroid medicine gives a patient a round face, belly fat and high blood sugar. Which hormone's excess does this mimic?", a="Cortisol (Cushing's)",
         w=["Aldosterone (Addison's)", "Melatonin", "Thyroxine"], ex="Excess cortisol causes Cushing's syndrome."),
    dict(f="clinic", s="Type 1 diabetes destroys which islet cells?", a="Beta cells",
         w=["Alpha cells", "Delta cells", "Parafollicular cells"], ex="Autoimmune attack on beta cells means no insulin is made."),
]

ORD = [
    dict(q="Follow the thyroid hormone chain.", seq=["Hypothalamus releases TRH", "Anterior pituitary releases TSH", "Thyroid releases T3 and T4", "Metabolic rate rises", "High T3/T4 shuts down TRH and TSH"], ex="A hormonal cascade with negative feedback."),
    dict(q="Put the adrenal cortex zones in order from outside to inside.", seq=["Zona glomerulosa", "Zona fasciculata", "Zona reticularis"], ex="GFR: salt, sugar, sex."),
    dict(q="Put the blood sugar response after a meal in order.", seq=["Blood glucose rises", "Beta cells release insulin", "Cells take up glucose", "Blood glucose falls back to normal"], ex="Humoral stimulus, insulin release, uptake, negative feedback."),
    dict(q="Put the general adaptation syndrome in order.", seq=["Alarm", "Resistance", "Exhaustion"], ex="Epinephrine first, cortisol to cope, then wear-down if stress goes on."),
]
