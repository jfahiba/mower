// Série « La vie est fragile » — Notaire Carenne Ahiba · Lexia Notaires
// Chaque épisode : hook animé + scènes + CTA commun. `vo` = texte de la voix off de la scène.
// `cue` = mot de la voix off où l'élément apparaît à l'écran (synchro automatique).
// Droit québécois — information générale, à faire valider par la notaire avant publication.

const CTA = {
  vo: "La vie est fragile. Protège ceux que tu aimes : écris PROTÈGE en commentaire, ou appelle Lexia Notaires.",
  cap: "Protège <em>ceux que tu aimes</em>."
};

const EPISODES = [
// ───────────── 1
{ n:1, slug:"union-parentale", topic:"Union parentale",
  hook:{ icon:"baby", anim:"drop", l1:"Bébé né depuis", l2:"le 30 juin 2025 ?", stamp:"NOUVELLES RÈGLES", cue:"changer",
    vo:"Ton bébé est né depuis le 30 juin 2025 ? Tes règles de couple viennent de changer." },
  scenes:[
    { type:"myth", cap:"Pas mariés, <em>pas concernés</em> ?",
      myth:"« On n'est pas mariés : chacun garde ses affaires. »", stamp:"FAUX", cue:"Faux",
      real:"Conjoints de fait avec un enfant né ou adopté depuis le 30 juin 2025 : vous êtes <b>automatiquement en union parentale</b>.", cueReal:"Avec",
      vo:"Pas mariés, chacun garde ses affaires ? Faux. Avec un enfant né depuis cette date, vous êtes automatiquement en union parentale." },
    { type:"checks", cap:"Ce qui <em>se partage</em> :", label:"PATRIMOINE D'UNION PARENTALE",
      items:[ {h:"La résidence familiale", p:"Maison, condo ou chalet de la famille.", cue:"maison"},
              {h:"Les meubles", p:"Ceux qui garnissent ces résidences.", cue:"meubles"},
              {h:"Les autos de la famille", p:"Les véhicules des déplacements familiaux.", cue:"autos"},
              {h:"Pas les REER", p:"Ni les régimes de retraite.", cue:"REER", star:true} ],
      vo:"En cas de rupture, la maison, les meubles et les autos de la famille se partagent. Les REER, eux, n'en font pas partie." },
    { type:"duo", cap:"Tout se fait <em>chez le notaire</em>.",
      a:{icon:"baby", h:"Enfant né avant ?", when:"ADHÉRER", p:"Vous pouvez choisir ce régime, par <b>acte notarié</b>.", cue:"avant"},
      b:{icon:"document", h:"D'autres règles ?", when:"SE RETIRER", p:"Vous pouvez vous retirer du patrimoine, par <b>acte notarié</b>.", cue:"ajuster"},
      vo:"Enfant né avant ? Vous pouvez y adhérer. Et pour ajuster ces règles, tout se fait par acte notarié." }
  ]},
// ───────────── 2
{ n:2, slug:"conjoints-de-fait-zero", topic:"Conjoints de fait",
  hook:{ icon:"heartbreak", anim:"split", l1:"10 ans ensemble.", l2:"Pas mariés.", stamp:"0 $", cue:"Zéro",
    vo:"Dix ans ensemble, pas mariés, pas d'enfant. Ton conjoint décède demain. Tu reçois combien ? Zéro." },
  scenes:[
    { type:"myth", cap:"Un mythe <em>qui coûte cher</em> :",
      myth:"« Après 10 ans, on a les mêmes droits que des mariés. »", stamp:"FAUX", cue:"Faux",
      real:"Sans testament, ton <b>conjoint de fait n'hérite de rien</b>. Et en cas de rupture, <b>aucun partage automatique</b>.", cueReal:"Sans",
      vo:"Mêmes droits que des mariés ? Faux. Sans testament, ton conjoint de fait n'hérite de rien. Et en cas de rupture, aucun partage automatique." },
    { type:"checks", cap:"Tes <em>3 protections</em> :", label:"À FAIRE CHEZ LE NOTAIRE",
      items:[ {h:"Un testament chacun", p:"Vous vous nommez l'un l'autre.", cue:"testament"},
              {h:"Tes assurances", p:"Ton conjoint comme bénéficiaire.", cue:"bénéficiaire"},
              {h:"Convention de vie commune", p:"Qui paie quoi, qui garde quoi.", cue:"convention", star:true} ],
      vo:"La solution : un testament chacun, ton conjoint bénéficiaire de tes assurances, et une convention de vie commune." }
  ]},
// ───────────── 3
{ n:3, slug:"marie-au-pays", topic:"Mariés à l'étranger",
  hook:{ icon:"ring", anim:"drop", l1:"Mariés au pays,", l2:"sans contrat ?", stamp:"QUEL RÉGIME ?", cue:"crois",
    vo:"Mariés au pays, sans contrat ? Ton régime n'est peut-être pas celui que tu crois." },
  scenes:[
    { type:"duo", cap:"Deux règles <em>à connaître</em>.",
      a:{icon:"house", h:"Patrimoine familial", when:"INSTALLÉS AU QUÉBEC", p:"Règles québécoises obligatoires : <b>maison, autos, REER</b> se partagent.", cue:"installés"},
      b:{icon:"globe", h:"Régime matrimonial", when:"LE RESTE DES BIENS", p:"Dépend souvent de la loi de votre <b>domicile au moment du mariage</b>.", cue:"Mais"},
      vo:"Ton mariage est reconnu. Une fois installés ici, le patrimoine familial s'applique. Mais pour le reste, tout dépend de la loi de votre domicile au mariage." },
    { type:"checks", cap:"On fait le point <em>ensemble</em>.", label:"APPORTE AU RENDEZ-VOUS",
      items:[ {h:"Ton acte de mariage", p:"Avec sa traduction si besoin.", cue:"acte"},
              {h:"Ton contrat de mariage", p:"S'il en existe un.", cue:"contrat"},
              {h:"Ton adresse au mariage", p:"Où viviez-vous à ce moment-là ?", cue:"vivais", star:true} ],
      vo:"Apporte ton acte de mariage, ton contrat s'il existe, et l'adresse où tu vivais. On vérifie ensemble." }
  ]},
// ───────────── 4
{ n:4, slug:"maison-a-mon-nom", topic:"Patrimoine familial",
  hook:{ icon:"house", anim:"split", l1:"« La maison est", l2:"à MON nom. »", stamp:"ET ALORS ?", cue:"Vraiment",
    vo:"La maison est à mon nom, donc elle est à moi. Vraiment ?" },
  scenes:[
    { type:"myth", cap:"Marié ? <em>Attention.</em>",
      myth:"« Ma maison est à mon nom : elle ne se partage pas. »", stamp:"FAUX", cue:"Faux",
      real:"Marié au Québec, la <b>valeur de la résidence familiale se partage moitié-moitié</b>, peu importe le nom sur le titre.", cueReal:"La valeur",
      vo:"Marié ? Faux. La valeur de la résidence familiale se partage moitié-moitié, peu importe à quel nom elle est." },
    { type:"checks", cap:"Le <em>patrimoine familial</em> :", label:"SE PARTAGE AUSSI",
      items:[ {h:"Les meubles", p:"De la résidence familiale.", cue:"meubles"},
              {h:"Les autos", p:"Utilisées par la famille.", cue:"autos"},
              {h:"REER et rentes", p:"Accumulés pendant le mariage.", cue:"REER"} ],
      vo:"Même chose pour les meubles, les autos, les REER et les rentes accumulés pendant le mariage." },
    { type:"tip", cap:"Garde <em>tes preuves</em>.", label:"LE CONSEIL DE LA NOTAIRE", icon:"money",
      text:"L'argent reçu en <b>don ou en héritage</b> peut être <b>déduit</b> du partage.",
      vo:"Un conseil : l'argent reçu en don ou en héritage peut être déduit. Garde tes preuves." }
  ]},
// ───────────── 5
{ n:5, slug:"acheter-a-deux", topic:"Acheter à deux",
  hook:{ icon:"key", anim:"drop", l1:"Ta mise de fonds : 80 000 $.", l2:"L'autre : 0 $.", stamp:"50/50 ?", cue:"moitié",
    vo:"Tu mets 80 000 dollars de mise de fonds, l'autre zéro. Vous vous séparez : c'est moitié-moitié ?" },
  scenes:[
    { type:"myth", cap:"Ce que dit <em>la loi</em> :",
      myth:"« Le juge verra bien qui a payé quoi. »", stamp:"RISQUÉ", cue:"Si",
      real:"Si l'acte d'achat ne précise rien, chaque copropriétaire est <b>présumé propriétaire de la moitié</b>.", cueReal:"chacun",
      vo:"Si l'acte d'achat dit cinquante-cinquante, chacun est présumé propriétaire de la moitié. Peu importe qui a payé." },
    { type:"checks", cap:"<em>Avant</em> de signer :", label:"CHEZ LE NOTAIRE",
      items:[ {h:"Vos vraies proportions", p:"Inscrites à l'acte : 70/30, 80/20…", cue:"proportions"},
              {h:"Convention d'indivision", p:"Qui paie quoi, rupture, décès.", cue:"convention"},
              {h:"Un testament chacun", p:"Pour protéger l'autre.", cue:"testament", star:true} ],
      vo:"La solution : inscrire vos vraies proportions à l'acte, signer une convention d'indivision, et faire un testament chacun." }
  ]},
// ───────────── 6
{ n:6, slug:"declaration-residence-familiale", topic:"Résidence familiale",
  hook:{ icon:"house", anim:"drop", l1:"Peut-on vendre", l2:"ta maison sans toi ?", stamp:"OUI, SI…", cue:"dire",
    vo:"Ton conjoint peut-il vendre ou hypothéquer la maison sans te le dire ?" },
  scenes:[
    { type:"tip", cap:"Le <em>bouclier</em> méconnu.", label:"DÉCLARATION DE RÉSIDENCE FAMILIALE", icon:"shield",
      text:"Maison à son nom seulement ? Une fois cette déclaration <b>inscrite au registre foncier</b>, il ne peut plus la vendre ni l'hypothéquer <b>sans ton consentement</b>.",
      vo:"Si la maison est seulement à son nom, ça peut arriver. Sauf si une déclaration de résidence familiale est inscrite au registre foncier." },
    { type:"checks", cap:"<em>Qui</em> peut la faire ?", label:"ELLE PROTÈGE",
      items:[ {h:"Les époux mariés", p:"", cue:"Mariés"},
              {h:"Les conjoints unis civilement", p:"", cue:"unis"},
              {h:"Les conjoints en union parentale", p:"Depuis la réforme de 2025.", cue:"union"} ],
      vo:"Mariés, unis civilement ou en union parentale : cette déclaration protège ton toit." }
  ]},
// ───────────── 7
{ n:7, slug:"mise-de-fonds-parents", topic:"Aide des parents",
  hook:{ icon:"money", anim:"drop", l1:"Tes parents te donnent", l2:"50 000 $ ?", stamp:"DON OU PRÊT ?", cue:"prêt",
    vo:"Tes parents t'aident avec 50 000 dollars pour ta maison ? Bravo. Mais c'est un don, ou un prêt ?" },
  scenes:[
    { type:"myth", cap:"Entre famille, <em>on écrit</em>.",
      myth:"« Pas besoin d'écrit, c'est la famille. »", stamp:"FAUX", cue:"Faux",
      real:"Sans écrit, en cas de séparation ou de décès, impossible de prouver <b>si c'était un prêt</b>, ou <b>un don fait à toi seul</b>.", cueReal:"Sans",
      vo:"Pas besoin d'écrit en famille ? Faux. Sans écrit, impossible de prouver si c'était un prêt, ou un don fait à toi seul." },
    { type:"duo", cap:"Un papier, <em>zéro chicane</em>.",
      a:{icon:"heart", h:"C'est un don", when:"ACTE DE DONATION", p:"On précise <b>à qui</b> : toi seul ou le couple.", cue:"don"},
      b:{icon:"document", h:"C'est un prêt", when:"RECONNAISSANCE DE DETTE", p:"Montant, <b>remboursement</b>, garantie.", cue:"prêt ?"},
      vo:"Un don ? On le précise dans un acte. Un prêt ? On signe une reconnaissance de dette." }
  ]},
// ───────────── 8
{ n:8, slug:"compte-conjoint", topic:"Compte conjoint",
  hook:{ icon:"bank", anim:"drop", l1:"Compte conjoint :", l2:"tout à l'autre au décès ?", stamp:"PAS AU QUÉBEC", cue:"Québec",
    vo:"Compte conjoint : si tu décèdes, tout l'argent revient à l'autre ? Pas au Québec." },
  scenes:[
    { type:"myth", cap:"Pas de <em>droit de survie</em>.",
      myth:"« Le cotitulaire récupère tout le compte. »", stamp:"FAUX", cue:"pas de",
      real:"La <b>part du défunt va à sa succession</b>. Le survivant récupère <b>sa propre part</b>, sur demande écrite à la banque.", cueReal:"part",
      vo:"Ici, il n'y a pas de droit de survie. La part du défunt va à sa succession. Le survivant récupère sa propre part." },
    { type:"tip", cap:"Ton testament <em>décide</em>.", label:"ET LA PART DU DÉFUNT ?", icon:"document",
      text:"C'est <b>son testament</b> qui décide où elle va. Pas de testament ? <b>C'est la loi.</b>",
      vo:"Et sa part ? C'est son testament qui décide. Pas de testament : c'est la loi." }
  ]},
// ───────────── 9
{ n:9, slug:"assurance-vie-enfant-mineur", topic:"Assurance vie",
  hook:{ icon:"baby", anim:"drop", l1:"Ton enfant de 5 ans", l2:"reçoit 500 000 $.", stamp:"QUI GÈRE ?", cue:"gère",
    vo:"Ton assurance vie verse 500 000 dollars à ton enfant de cinq ans. Qui gère l'argent ?" },
  scenes:[
    { type:"myth", cap:"Un piège <em>très courant</em>.",
      myth:"« Mon enfant est bénéficiaire, c'est réglé. »", stamp:"FAUX", cue:"Faux",
      real:"Un mineur ne peut pas gérer cet argent : il est administré en <b>tutelle</b>. Et à <b>18 ans</b>, il reçoit tout d'un coup.", cueReal:"Un mineur",
      vo:"C'est réglé ? Faux. Un mineur ne peut pas gérer cet argent. Et à dix-huit ans, il reçoit tout d'un coup." },
    { type:"checks", cap:"La solution : <em>une fiducie</em>.", label:"DANS TON TESTAMENT",
      items:[ {h:"Une fiducie pour tes enfants", p:"Prévue dans ton testament.", cue:"fiducie"},
              {h:"Tu choisis qui gère", p:"Une personne de confiance.", cue:"gère"},
              {h:"Tu choisis l'âge", p:"25 ans, 30 ans… par étapes.", cue:"âge", star:true} ],
      vo:"La solution : une fiducie dans ton testament. Tu choisis qui gère, et à quel âge ton enfant reçoit." }
  ]},
// ───────────── 10
{ n:10, slug:"sans-testament", topic:"Sans testament",
  hook:{ icon:"scale", anim:"drop", l1:"Pas de testament ?", l2:"La loi a écrit le tien.", stamp:"SURPRISE", cue:"plaire",
    vo:"Pas de testament ? La loi en a déjà écrit un pour toi. Et il risque de ne pas te plaire." },
  scenes:[
    { type:"grid", cap:"Ce que <em>la loi</em> décide :", label:"SANS TESTAMENT, AU QUÉBEC",
      cells:[ {icon:"ring", h:"Marié, avec enfants", p:"1/3 à l'époux, 2/3 aux enfants.", cue:"Marié"},
              {icon:"people", h:"Marié, sans enfant", p:"2/3 à l'époux, 1/3 à tes parents.", cue:"Sans enfant"},
              {icon:"heartbreak", h:"Conjoint de fait", p:"Rien du tout.", cue:"Conjoint"},
              {icon:"baby", h:"Enfants mineurs", p:"Leur part est gérée en tutelle.", cue:"mineurs"} ],
      vo:"Marié avec enfants : ton époux reçoit un tiers, tes enfants deux tiers. Sans enfant, tes parents prennent une part. Conjoint de fait : rien. Et la part des enfants mineurs est gérée en tutelle." },
    { type:"tip", cap:"C'est <em>toi</em> qui décides.", label:"LA SOLUTION", icon:"document",
      text:"Un testament <b>remplace ces règles</b> par <b>ta volonté</b>.",
      vo:"Avec un testament, c'est toi qui décides." }
  ]},
// ───────────── 11
{ n:11, slug:"tuteur-enfants", topic:"Tuteur des enfants",
  hook:{ icon:"people", anim:"drop", l1:"Un accident. Vous deux.", l2:"Vos enfants vont où ?", stamp:"QUI DÉCIDE ?", cue:"qui",
    vo:"Un accident vous emporte tous les deux. Vos enfants vont vivre chez qui ?" },
  scenes:[
    { type:"myth", cap:"Pas <em>pour la loi</em>.",
      myth:"« Ma sœur s'en occupera, c'est évident. »", stamp:"FAUX", cue:"Pas pour",
      real:"Sans désignation, c'est le <b>tribunal qui nomme le tuteur</b>, après consultation de la famille.", cueReal:"Sans",
      vo:"Ta sœur, c'est évident ? Pas pour la loi. Sans désignation, c'est un tribunal qui choisit le tuteur." },
    { type:"duo", cap:"Deux rôles, <em>deux personnes</em>.",
      a:{icon:"people", h:"Le tuteur", when:"IL ÉLÈVE", p:"Il <b>élève tes enfants</b> : maison, école, santé.", cue:"tuteur"},
      b:{icon:"money", h:"L'administrateur", when:"IL GÈRE L'ARGENT", p:"Il <b>gère leur argent</b> : héritage, assurance vie.", cue:"administrateur"},
      vo:"Le tuteur élève tes enfants. Mais leur argent, lui, est géré par un administrateur. Ça peut être une autre personne." },
    { type:"checks", cap:"Ta famille <em>saura quoi faire</em>.", label:"DANS TON TESTAMENT",
      items:[ {h:"Le tuteur", p:"La personne qui élèvera tes enfants.", cue:"tuteur"},
              {h:"L'administrateur", p:"La personne qui gérera leur argent.", cue:"administrateur"},
              {h:"Leurs remplaçants", p:"Si l'un d'eux ne peut pas.", cue:"remplaçants", star:true} ],
      vo:"Dans ton testament, tu nommes le tuteur, l'administrateur, et leurs remplaçants. Ici ou au pays, ta famille saura quoi faire." }
  ]},
// ───────────── 12
{ n:12, slug:"testament-whatsapp", topic:"Formes de testament",
  hook:{ icon:"phone", anim:"drop", l1:"« Si je meurs, tout va", l2:"à ma femme. » 🎙", stamp:"PAS VALIDE", cue:"Non",
    vo:"Un vocal WhatsApp : si je meurs, tout va à ma femme. C'est valide ? Non." },
  scenes:[
    { type:"grid", cap:"Les <em>3 formes</em> valides :", label:"TESTAMENT AU QUÉBEC",
      cells:[ {icon:"shield", h:"Notarié", p:"Le plus sûr. Aucune vérification au tribunal.", cue:"notarié", hl:true},
              {icon:"people", h:"Devant témoins", p:"Deux témoins. À faire vérifier.", cue:"témoins"},
              {icon:"document", h:"Olographe", p:"Écrit entièrement à la main et signé.", cue:"olographe"},
              {icon:"phone", h:"Vidéo, vocal, texto", p:"Pas une forme reconnue.", cue:"Vidéo", bad:true} ],
      vo:"Au Québec, trois formes de testament : notarié, devant témoins, ou olographe, écrit entièrement à la main et signé. Vidéo, vocal ou texto : ce n'est pas un testament." },
    { type:"tip", cap:"Zéro <em>doute</em>.", label:"LE PLUS SÛR", icon:"shield",
      text:"Le testament notarié : <b>pas de vérification au tribunal</b>, et inscrit au <b>registre des notaires</b>.",
      vo:"Le notarié est le seul qui évite la vérification au tribunal." }
  ]},
// ───────────── 13
{ n:13, slug:"biens-au-pays", topic:"Biens à l'étranger",
  hook:{ icon:"globe", anim:"drop", l1:"Une maison au pays.", l2:"Un compte ici.", stamp:"1 TESTAMENT ?", cue:"suffit",
    vo:"Une maison au pays, un compte et une auto ici. Un seul testament suffit ?" },
  scenes:[
    { type:"myth", cap:"Pas <em>toujours</em>.",
      myth:"« Mon testament d'ici règle tout, partout. »", stamp:"PAS SÛR", cue:"Pas toujours",
      real:"Un immeuble à l'étranger suit souvent <b>la loi du pays où il se trouve</b>. Ton testament d'ici peut ne pas suffire là-bas.", cueReal:"Les immeubles",
      vo:"Pas toujours. Les immeubles à l'étranger suivent souvent la loi du pays où ils se trouvent. Ton testament d'ici peut ne pas suffire." },
    { type:"checks", cap:"La <em>bonne stratégie</em> :", label:"ICI ET LÀ-BAS",
      items:[ {h:"Un testament ici", p:"Pour tes biens au Québec.", cue:"testament ici"},
              {h:"Vérifié au pays", p:"Avec un juriste local.", cue:"juriste"},
              {h:"Des testaments qui se complètent", p:"Au lieu de s'annuler.", cue:"complètent", star:true} ],
      vo:"La bonne stratégie : un testament ici, vérifié avec un juriste du pays, et des testaments qui se complètent au lieu de s'annuler." }
  ]},
// ───────────── 14
{ n:14, slug:"procuration-vs-mandat", topic:"Procuration ou mandat",
  hook:{ icon:"document", anim:"drop", l1:"Ta procuration", l2:"à la banque…", stamp:"PAS ASSEZ", cue:"Non",
    vo:"J'ai une procuration à la banque, c'est suffisant si je deviens inapte ? Non." },
  scenes:[
    { type:"duo", cap:"Deux outils, <em>deux moments</em>.",
      a:{icon:"key", h:"Procuration", when:"QUAND TU ES APTE", p:"Quelqu'un agit pour toi, pour une tâche ou ton quotidien.", cue:"procuration"},
      b:{icon:"shield", h:"Mandat de protection", when:"SI TU DEVIENS INAPTE", p:"Ta personne de confiance agit <b>après homologation</b>.", cue:"mandat"},
      vo:"Une procuration sert pendant que tu es apte. Pour l'inaptitude, il faut un mandat de protection." },
    { type:"tip", cap:"Évite <em>le tribunal</em>.", label:"SANS MANDAT", icon:"scale",
      text:"Ta famille doit demander au tribunal d'<b>ouvrir une tutelle</b>. Plus long, plus lourd.",
      vo:"Sans mandat, ta famille devra demander au tribunal d'ouvrir une tutelle. C'est plus long, et plus lourd." }
  ]},
// ───────────── 15
{ n:15, slug:"preter-argent-famille", topic:"Prêter de l'argent",
  hook:{ icon:"money", anim:"drop", l1:"Tu prêtes 10 000 $", l2:"à ton cousin.", stamp:"PROUVE-LE", cue:"comment",
    vo:"Tu prêtes 10 000 dollars à ton cousin par Interac. Il ne rembourse pas. Tu fais comment ?" },
  scenes:[
    { type:"myth", cap:"Un virement, <em>ce n'est pas un contrat</em>.",
      myth:"« Mon virement Interac, c'est ma preuve. »", stamp:"FAUX", cue:"Faux",
      real:"Le virement prouve que l'argent est parti, <b>pas que c'est un prêt</b>. Au-delà de <b>1 500 $</b>, la loi exige en principe un écrit.", cueReal:"Il prouve",
      vo:"Ton virement, c'est ta preuve ? Faux. Il prouve que l'argent est parti, pas que c'est un prêt. Au-delà de 1 500 dollars, la loi exige en principe un écrit." },
    { type:"checks", cap:"Simple, et <em>ça sauve des familles</em>.", label:"RECONNAISSANCE DE DETTE",
      items:[ {h:"Le montant et la date", p:"", cue:"montant"},
              {h:"L'échéancier", p:"Quand et comment rembourser.", cue:"échéancier"},
              {h:"Les signatures", p:"Des deux personnes.", cue:"signatures", star:true} ],
      vo:"Une reconnaissance de dette : le montant, l'échéancier, les signatures." }
  ]},
// ───────────── 16
{ n:16, slug:"heriter-des-dettes", topic:"Hériter des dettes",
  hook:{ icon:"document", anim:"drop", l1:"Ton père décède avec", l2:"40 000 $ de dettes.", stamp:"TU PAIES ?", cue:"payer",
    vo:"Ton père décède avec 40 000 dollars de dettes. C'est toi qui dois payer ?" },
  scenes:[
    { type:"myth", cap:"<em>En principe</em>, non.",
      myth:"« Les enfants paient toujours les dettes des parents. »", stamp:"FAUX", cue:"non",
      real:"Au Québec, l'héritier n'est pas tenu <b>au-delà de la valeur des biens reçus</b>. Et tu peux <b>renoncer</b> à la succession.", cueReal:"Au Québec",
      vo:"En principe, non. Au Québec, l'héritier n'est pas tenu au-delà de la valeur des biens reçus. Et tu peux renoncer à la succession." },
    { type:"checks", cap:"<em>Attention</em> :", label:"POUR RESTER PROTÉGÉ",
      items:[ {h:"Ne touche à rien", p:"Avant l'inventaire.", cue:"inventaire"},
              {h:"Ne mélange pas", p:"Ses biens avec les tiens.", cue:"mélange"},
              {h:"Sinon…", p:"Tu pourrais en répondre personnellement.", cue:"Sinon", star:true} ],
      vo:"Attention : ne touche à rien avant l'inventaire, et ne mélange pas ses biens avec les tiens. Sinon, tu pourrais en répondre personnellement." }
  ]},
// ───────────── 17
{ n:17, slug:"voyage-enfant-consentement", topic:"Voyager avec son enfant",
  hook:{ icon:"plane", anim:"fly", l1:"Tu pars au pays", l2:"avec ton enfant ?", stamp:"LETTRE ?", cue:"aéroport",
    vo:"Tu pars au pays avec ton enfant, sans l'autre parent ? On pourrait te poser des questions à l'aéroport." },
  scenes:[
    { type:"myth", cap:"Même <em>marié</em>.",
      myth:"« Je suis le parent, je n'ai besoin de rien. »", stamp:"RISQUÉ", cue:"Le Canada",
      real:"Le Canada recommande fortement une <b>lettre de consentement de l'autre parent</b>. Mariés, séparés ou divorcés.", cueReal:"Mariés",
      vo:"Le Canada recommande fortement une lettre de consentement de l'autre parent. Mariés, séparés ou divorcés." },
    { type:"checks", cap:"La lettre <em>parfaite</em> :", label:"À PRÉVOIR",
      items:[ {h:"Destination et dates", p:"Aller et retour.", cue:"Destination"},
              {h:"Coordonnées", p:"De l'enfant et des deux parents.", cue:"coordonnées"},
              {h:"Signée devant notaire", p:"Fortement recommandé.", cue:"notaire", star:true} ],
      vo:"Destination, dates, coordonnées, et une signature devant notaire pour qu'elle soit reconnue facilement." }
  ]},
// ───────────── 18
{ n:18, slug:"ex-dans-le-testament", topic:"Conjoints de fait : la rupture",
  hook:{ icon:"heartbreak", anim:"split", l1:"Conjoints de fait, séparés.", l2:"Ton ex hérite encore.", stamp:"OUPS", cue:"liquidateur",
    vo:"Conjoints de fait, séparés depuis trois ans. Mais ton ex est toujours ton héritier, et ton liquidateur." },
  scenes:[
    { type:"myth", cap:"Le divorce, <em>oui</em>. La rupture, <em>non</em>.",
      myth:"« On s'est séparés, mon testament ne vaut plus pour mon ex. »", stamp:"FAUX", cue:"rien",
      real:"Mariés, le divorce annule les legs à l'ex. <b>Entre conjoints de fait, la rupture ne change rien</b> : ton ex peut tout recevoir.", cueReal:"Ton ex",
      vo:"Mariés, le divorce annule ce que tu laissais à ton ex. Mais entre conjoints de fait, la rupture ne change rien. Ton ex peut tout recevoir." },
    { type:"checks", cap:"Le jour même, <em>si possible</em>.", label:"CONJOINTS DE FAIT QUI SE SÉPARENT",
      items:[ {h:"Nouveau testament", p:"", cue:"testament,"},
              {h:"Nouveaux bénéficiaires", p:"Assurances et placements.", cue:"bénéficiaires"},
              {h:"Nouveau mandat de protection", p:"", cue:"mandat"} ],
      vo:"Tu te sépares de ton conjoint de fait ? Nouveau testament, nouveaux bénéficiaires, nouveau mandat de protection." }
  ]},
// ───────────── 19
{ n:19, slug:"liquidateur", topic:"Le liquidateur",
  hook:{ icon:"key", anim:"drop", l1:"Tu es nommé", l2:"liquidateur.", stamp:"C'EST UNE JOB", cue:"job",
    vo:"Ta mère t'a nommé liquidateur. Un honneur ? C'est surtout une job." },
  scenes:[
    { type:"steps", cap:"Le travail, <em>étape par étape</em>.",
      items:[ {h:"Trouver le testament", p:"Registres des notaires et du Barreau.", cue:"Trouver"},
              {h:"Faire l'inventaire", p:"Biens et dettes.", cue:"inventaire"},
              {h:"Payer dettes et impôts", p:"Avant tout partage.", cue:"payer"},
              {h:"Partager", p:"Selon le testament.", cue:"partager", last:true} ],
      vo:"Trouver le testament, faire l'inventaire, payer les dettes et les impôts, puis partager." },
    { type:"tip", cap:"Tu n'es <em>pas seul</em>.", label:"BONNE NOUVELLE", icon:"shield",
      text:"Tu n'es <b>pas obligé d'accepter</b>, et tu peux te faire <b>accompagner par un notaire</b>.",
      vo:"Bonne nouvelle : tu n'es pas obligé d'accepter, et tu peux te faire accompagner." }
  ]}
];

if (typeof module !== 'undefined') module.exports = { EPISODES, CTA };
else { window.EPISODES = EPISODES; window.CTA = CTA; }
