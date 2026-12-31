(function(){
  /* ---------- papers (single source for home, research and publications) ---------- */
  var PAPERS=[
    {"y": 2026, "t": "The Yang–Mills Map in Five-Dimensional Gauged Supergravity", "a": "C. Okyay and M. Ozkan", "j": "", "x": "2612.47932", "k": "sugra", "s": 1},
    {"y": 2026, "t": "A Flat Limit of N=2 de Sitter Supergravity and its Asymptotic Symmetries", "a": "M. Ozkan and M. S. Zog", "j": "", "x": "2612.42056", "k": "carroll", "s": 1},
    {"y": 2026, "t": "Spectra and Central Charges of Gauged Curvature Squared Supergravities in Five Dimensions", "a": "E. Aksoy, C. Okyay, M. Ozkan and C. B. Senisik", "j": "", "x": "2611.15444", "k": "sugra", "s": 1},
    {"y": 2026, "t": "A Common Type II Origin of Galilean and Carroll Superstrings", "a": "M. Ozkan and U. Zorba", "j": "", "x": "2610.41582", "k": "carroll", "s": 1},
    {"y": 2026, "t": "A Twisted Origin for Magnetic Carroll Supersymmetry", "a": "I. Bulunur, O. Ergec, O. Kasikci, M. Ozkan and M. S. Zog", "j": "", "x": "2603.28269", "k": "carroll", "s": 1},
    {"y": 2026, "t": "Chern–Simons-Like Formulation of 3D MMG-Like Massive Gravity Models", "a": "B. Dedeoğlu, M. Ozkan and Ö. Sarıoğlu", "j": "Eur. Phys. J. C 86 (2026) 600", "x": "2601.03936", "k": "3d", "s": 1},
    {"y": 2026, "t": "On Five-Dimensional Curvature Squared Supergravity and Holography", "a": "G. Gold, P.-J. Hu, J. Hutomo, S. Khandelwal, M. Ozkan, Y. Pang and G. Tartaglino-Mazzucchelli", "j": "MATRIX Book Ser. 7 (2026) 457–481", "x": "2504.10856", "k": "sugra", "s": 0},
    {"y": 2025, "t": "Supersymmetric Carroll Galileons in Three Dimensions", "a": "U. Zorba, I. Bulunur, O. Kasikci, M. Ozkan, Y. Pang and M. S. Zog", "j": "Phys. Rev. D 111 (2025) 085008", "x": "2409.15428", "k": "carroll", "s": 1},
    {"y": 2024, "t": "Chern–Simons-Like Formulation of Exotic Massive 3D Gravity Models", "a": "B. Dedeoğlu, M. Ozkan and Ö. Sarıoğlu", "j": "Eur. Phys. J. C 84 (2024) 1225", "x": "2407.16799", "k": "3d", "s": 1},
    {"y": 2024, "t": "Higher Derivative Supergravities in Diverse Dimensions", "a": "M. Ozkan, Y. Pang and E. Sezgin", "j": "Phys. Rept. 1086 (2024) 1–95", "x": "2401.08945", "k": "sugra", "s": 1},
    {"y": 2024, "t": "Carrollian Supersymmetry and SYK-like Models", "a": "O. Kasikci, M. Ozkan, Y. Pang and U. Zorba", "j": "Phys. Rev. D 110 (2024) L021702", "x": "2311.00039", "k": "carroll", "s": 1},
    {"y": 2023, "t": "All Gauged Curvature Squared Supergravities in Five Dimensions", "a": "G. Gold, J. Hutomo, S. Khandelwal, M. Ozkan, Y. Pang and G. Tartaglino-Mazzucchelli", "j": "Phys. Rev. Lett. 131 (2023) 251603", "x": "2309.07637", "k": "sugra", "s": 1},
    {"y": 2023, "t": "Carrollian Origin of Spacetime Subsystem Symmetry", "a": "O. Kasikci, M. Ozkan and Y. Pang", "j": "Phys. Rev. D 108 (2023) 045020", "x": "2304.11331", "k": "carroll", "s": 1},
    {"y": 2022, "t": "Non-Relativistic and Ultra-Relativistic Scaling Limits of Multimetric Gravity", "a": "E. Ekiz, O. Kasikci, M. Ozkan, C. B. Senisik and U. Zorba", "j": "JHEP 10 (2022) 151", "x": "2207.07882", "k": "carroll", "s": 1},
    {"y": 2022, "t": "Lie Algebra Expansions, Non-Relativistic Matter Multiplets and Actions", "a": "O. Kasikci and M. Ozkan", "j": "JHEP 01 (2022) 081", "x": "2111.14568", "k": "nr", "s": 0},
    {"y": 2022, "t": "The Holographic c-Theorem and Infinite-Dimensional Lie Algebras", "a": "E. A. Bergshoeff, M. Ozkan and M. S. Zog", "j": "JHEP 01 (2022) 010", "x": "2110.09542", "k": "other", "s": 0},
    {"y": 2020, "t": "Off-Shell N=(1,0) Linear Multiplets in Six Dimensions", "a": "U. Atli, O. Guleryuz and M. Ozkan", "j": "Eur. Phys. J. C 80 (2020) 1199", "x": "2010.14655", "k": "sugra", "s": 0},
    {"y": 2020, "t": "Three-Dimensional Higher-Order Schrödinger Algebras and Lie Algebra Expansions", "a": "O. Kasikci, N. Ozdemir, M. Ozkan and U. Zorba", "j": "JHEP 04 (2020) 067", "x": "2002.03558", "k": "3d", "s": 0},
    {"y": 2020, "t": "Superconformal Generalizations of Auxiliary Vector Modified Polynomial f(R) Theories", "a": "S. Boran, E. O. Kahya, N. Ozdemir, M. Ozkan and U. Zorba", "j": "JCAP 04 (2020) 005", "x": "1912.01919", "k": "cosmo", "s": 0},
    {"y": 2019, "t": "Three-Dimensional Extended Lifshitz, Schrödinger and Newton–Hooke Supergravity", "a": "N. Ozdemir, M. Ozkan and U. Zorba", "j": "JHEP 11 (2019) 052", "x": "1909.10745", "k": "3d", "s": 0},
    {"y": 2019, "t": "A Unitary Extension of Exotic Massive 3D Gravity from Bigravity", "a": "M. Ozkan, Y. Pang and U. Zorba", "j": "Phys. Rev. Lett. 123 (2019) 031303", "x": "1905.00438", "k": "3d", "s": 1},
    {"y": 2019, "t": "Three-Dimensional Extended Newtonian (Super)Gravity", "a": "N. Ozdemir, M. Ozkan, O. Tunca and U. Zorba", "j": "JHEP 05 (2019) 130", "x": "1903.09377", "k": "3d", "s": 1},
    {"y": 2019, "t": "Curvature Squared Invariants in Six-Dimensional N=(1,0) Supergravity", "a": "D. Butter, J. Novak, M. Ozkan, Y. Pang and G. Tartaglino-Mazzucchelli", "j": "JHEP 04 (2019) 013", "x": "1808.00459", "k": "sugra", "s": 1},
    {"y": 2018, "t": "Exotic Massive 3D Gravity", "a": "M. Ozkan, Y. Pang and P. K. Townsend", "j": "JHEP 08 (2018) 035", "x": "1806.04179", "k": "3d", "s": 1},
    {"y": 2018, "t": "Scale Invariance in Newton–Cartan and Hořava–Lifshitz Gravity", "a": "D. O. Devecioglu, N. Ozdemir, M. Ozkan and U. Zorba", "j": "Class. Quant. Grav. 35 (2018) 115016", "x": "1801.08726", "k": "nr", "s": 0},
    {"y": 2017, "t": "Gauss–Bonnet Supergravity in Six Dimensions", "a": "J. Novak, M. Ozkan, Y. Pang and G. Tartaglino-Mazzucchelli", "j": "Phys. Rev. Lett. 119 (2017) 111602", "x": "1706.09330", "k": "sugra", "s": 1},
    {"y": 2017, "t": "Broken Scale Invariance, α-Attractors and Vector Impurity", "a": "O. Akarsu, S. Boran, E. O. Kahya, N. Ozdemir and M. Ozkan", "j": "Eur. Phys. J. C 77 (2017) 306", "x": "1606.05308", "k": "cosmo", "s": 0},
    {"y": 2016, "t": "Off-Shell N=2 Linear Multiplets in Five Dimensions", "a": "M. Ozkan", "j": "JHEP 11 (2016) 157", "x": "1608.00349", "k": "sugra", "s": 0},
    {"y": 2016, "t": "Galileons as the Scalar Analogue of General Relativity", "a": "R. Klein, M. Ozkan and D. Roest", "j": "Phys. Rev. D 93 (2016) 044053", "x": "1510.08864", "k": "cosmo", "s": 0},
    {"y": 2015, "t": "Supersymmetric Backgrounds and Black Holes in N=(1,1) Cosmological New Massive Supergravity", "a": "G. Alkaç, L. Basanisi, E. A. Bergshoeff, D. O. Devecioglu and M. Ozkan", "j": "JHEP 10 (2015) 141", "x": "1507.06928", "k": "3d", "s": 0},
    {"y": 2015, "t": "Universality Classes of Scale Invariant Inflation", "a": "M. Ozkan and D. Roest", "j": "", "x": "1507.03603", "k": "cosmo", "s": 0},
    {"y": 2015, "t": "Planck Constraints on Inflation in Auxiliary Vector Modified f(R) Theories", "a": "M. Ozkan, Y. Pang and S. Tsujikawa", "j": "Phys. Rev. D 92 (2015) 023530", "x": "1502.06341", "k": "cosmo", "s": 0},
    {"y": 2015, "t": "Massive N=2 Supergravity in Three Dimensions", "a": "G. Alkaç, L. Basanisi, E. A. Bergshoeff, M. Ozkan and E. Sezgin", "j": "JHEP 02 (2015) 125", "x": "1412.3118", "k": "3d", "s": 0},
    {"y": 2014, "t": "3D Born–Infeld Gravity and Supersymmetry", "a": "E. A. Bergshoeff and M. Ozkan", "j": "JHEP 08 (2014) 149", "x": "1405.6212", "k": "3d", "s": 0},
    {"y": 2014, "t": "Rⁿ Extension of the Starobinsky Model in Old Minimal Supergravity", "a": "M. Ozkan and Y. Pang", "j": "Class. Quant. Grav. 31 (2014) 205004", "x": "1402.5427", "k": "cosmo", "s": 0},
    {"y": 2013, "t": "All Off-Shell R² Invariants in Five Dimensional N=2 Supergravity", "a": "M. Ozkan and Y. Pang", "j": "JHEP 08 (2013) 042", "x": "1306.1540", "k": "sugra", "s": 1},
    {"y": 2013, "t": "Supersymmetric Completion of Gauss–Bonnet Combination in Five Dimensions", "a": "M. Ozkan and Y. Pang", "j": "JHEP 03 (2013) 158", "x": "1301.6622", "k": "sugra", "s": 0},
    {"y": 2013, "t": "An Off-Shell Formulation for Internally Gauged D=5, N=2 Supergravity from Superconformal Methods", "a": "F. Coomans and M. Ozkan", "j": "JHEP 01 (2013) 099", "x": "1210.4704", "k": "sugra", "s": 0}
  ];
  function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');}
  function url(p){return p.x?'https://arxiv.org/abs/'+p.x:'https://inspirehep.net/literature?q='+encodeURIComponent('t "'+p.t+'"');}
  function ref(p){
    var parts=[];
    if(p.j) parts.push('<em>'+esc(p.j.split(/ (?=\d)/)[0])+'</em> '+esc(p.j.slice(p.j.split(/ (?=\d)/)[0].length+1)));
    if(p.x) parts.push('<a href="https://arxiv.org/abs/'+p.x+'">arXiv:'+p.x+'</a>');
    return parts.join(', ');
  }
  function item(p,cont){
    return '<li'+(cont?' class="cont"':'')+'><span class="year">'+p.y+'</span><div>'+
      '<a class="p-title" href="'+url(p)+'">'+esc(p.t)+'</a>'+
      '<p class="authors">'+esc(p.a).replace('M. Ozkan','<span class="me">M. Ozkan</span>')+'</p>'+
      (ref(p)?'<p class="ref">'+ref(p)+'</p>':'')+'</div></li>';
  }
  var home=document.getElementById('home-papers');
  if(home) home.innerHTML=PAPERS.slice(0,3).map(function(p){return item(p,false);}).join('');
  var all=document.getElementById('all-papers');
  if(all) all.innerHTML=PAPERS.map(function(p,i){return item(p,i>0&&PAPERS[i-1].y===p.y);}).join('');
  [].forEach.call(document.querySelectorAll('[data-papers]'),function(ul){
    var k=ul.getAttribute('data-papers');
    ul.innerHTML=PAPERS.filter(function(p){return p.k===k&&p.s;}).map(function(p){
      return '<li><a href="'+url(p)+'">'+esc(p.t)+'</a><span class="sel-ref">'+(p.j?esc(p.j):'arXiv:'+p.x+' ('+p.y+')')+'</span></li>';
    }).join('');
  });


  /* ---------- teaching ---------- */
  var ICON={
    notes:'<path d="M4 1.5h5.5l3 3v10H4Z"/><path d="M9.5 1.5v3h3M6 8h4.5M6 10.5h4.5"/>',
    reading:'<path d="M8 4C6.5 2.7 4.5 2.2 2 2.5v10c2.5-.3 4.5.2 6 1.5 1.5-1.3 3.5-1.8 6-1.5v-10c-2.5-.3-4.5.2-6 1.5Z"/><path d="M8 4v10"/>',
    homework:'<path d="M2.5 13.5l.7-3 7.3-7.3 2.3 2.3-7.3 7.3Z"/><path d="M9.2 4.5l2.3 2.3"/>',
    quiz:'<circle cx="8" cy="8" r="6"/><path d="M5.3 8.2l1.8 1.8 3.6-3.8"/>',
    solutions:'<circle cx="5.5" cy="8" r="3"/><path d="M8.5 8h6M12.5 8v2.5M14.5 8v2"/>',
    video:'<rect x="1.5" y="3" width="13" height="10" rx="2"/><path d="M6.5 6v4l3.5-2Z"/>',
    simulation:'<path d="M3 2.5h10M8 2.5l3 8"/><circle cx="11.5" cy="12" r="1.8"/>',
    exam:'<path d="M3 1.5h10v13H3Z"/><path d="M5.5 5h5M5.5 8h5M5.5 11h3"/>'
  };
  function chip(c){
    var ic='<svg viewBox="0 0 16 16" aria-hidden="true">'+(ICON[c.t]||'')+'</svg>';
    var cls='chip'+(c.t==='exam'?' event':'')+(c.main?' main':'');
    if(c.url) return '<a class="'+cls+'" data-t="'+c.t+'" href="'+c.url+'"'+(c.ext?' target="_blank" rel="noopener"':'')+'>'+ic+esc(c.label)+'</a>';
    return '<span class="'+cls+'" data-t="'+c.t+'">'+ic+esc(c.label)+'</span>';
  }
  var MON=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
  function addDays(d,n){var x=new Date(d.getTime());x.setDate(x.getDate()+n);return x;}
  function fmt(a,b){return a.getMonth()===b.getMonth()? a.getDate()+'–'+b.getDate()+' '+MON[a.getMonth()] : a.getDate()+' '+MON[a.getMonth()]+' – '+b.getDate()+' '+MON[b.getMonth()];}
  var TERM_START=new Date(2026,8,28), BREAK_AFTER=7; // Fall 2026 starts Monday 28 September; mid-term break 16–20 November
  function weekStart(n){return addDays(TERM_START,7*(n-1)+(n>BREAK_AFTER?7:0));}
  var today=new Date(); today.setHours(0,0,0,0);
  function isNow(a){return today>=a && today<addDays(a,7);}

  var GT=[
    {n:1,title:"Symmetry and groups",lec:"Symmetry as the motivation. Group axioms, order, Abelian and non-Abelian groups. Zₙ, Dₙ, S₃.",read:"Zee I.1, Bünemann Ch. 2",notes:"notes/GT_W1.pdf",sims:[["Symmetry explorer","symmetry-explorer.html"],["Multiplication-table builder","table-builder.html"],["Same group, different clothes","same-group.html"]]},
    {n:2,title:"Subgroups, homomorphisms and cosets",lec:"Subgroups, cyclic groups, generators. Homomorphisms, isomorphisms, kernels. Direct products. Cosets and Lagrange's theorem.",read:"Zee I.1–I.2, Bünemann Ch. 2",notes:"notes/GT_W2.pdf",hw:"problem-sets/ps1.html",hwDue:"due Wednesday 14 Oct"},
    {n:3,title:"Normal subgroups and the symmetric group",lec:"Normal subgroups, quotient groups. Conjugacy classes. Sₙ: cycle notation, parity, Aₙ.",read:"Zee I.2, Bünemann Ch. 2",notes:"notes/GT_W3.pdf",quiz:1,quizUrl:"quizzes/quiz1.html",solUrl:"quizzes/quiz1-solutions.html",quizWhen:"Monday 12 Oct, 14:30"},
    {n:4,title:"The linear algebra bridge",notes:"notes/GT_W4.pdf",hw:"problem-sets/ps2.html",hwDue:"due Wednesday 4 Nov",solUrl:"problem-sets/ps2-solutions.html",lec:"Matrices as linear maps, eigenvectors, diagonalization, trace and determinant under change of basis, unitary and orthogonal matrices, O(n), U(n) and SU(n) as groups, invariant subspaces.",read:"Zee II.1, Bünemann Ch. 4"},
    {n:5,title:"Schur's lemmas and characters",notes:"notes/GT_W5.pdf",hw:"problem-sets/ps3.html",hwDue:"due Wednesday 25 Nov",lec:"Unitarity of finite-group representations. Schur's lemmas. The great orthogonality theorem. Characters as class functions.",read:"Zee II.2–II.3, Bünemann Ch. 4–5"},
    {n:6,title:"Character tables in practice",notes:"notes/GT_W6.pdf",lec:"Character tables of D₄ and Z₂ × Z₂. Decomposing reducible representations with characters. Product representations.",read:"Zee IV.i1, III.2 (molecule example), Bünemann Ch. 5",quiz:2,quizUrl:"quizzes/quiz2.html",quizWhen:"Wednesday 4 Nov, 13:30"},
    {n:7,title:"Point groups",lec:"Schoenflies notation and the 32 point groups. Subgroup restriction and crystal-field splitting.",read:"Zee II.i1, IV.i2, Bünemann Ch. 3, 7"},
    {n:8,title:"Continuous groups: SO(3) and its Lie algebra",notes:"notes/GT_W8.pdf",lec:"SO(2) and SO(3) as matrices; one-parameter subgroups, generators, the exponential map. The Lie algebra so(3) and its commutators.",read:"Zee I.3, IV.1"},
    {n:9,title:"SU(2) and the double cover",notes:"notes/GT_W9.pdf",lec:"Pauli matrices, su(2) ≅ so(3) as algebras. The two-to-one map SU(2) → SO(3). SU(2) as a 3-sphere.",read:"Zee IV.5, IV.4"},
    {n:10,title:"Irreducible representations of su(2)",notes:"notes/GT_W10.pdf",hw:"problem-sets/ps4.html",hwDue:"due Tuesday 12 Jan",quiz:3,quizUrl:"quizzes/quiz3.html",quizWhen:"Wednesday 9 Dec, 13:30",lec:"Finite-dimensional irreps from the algebra: Casimir, J₃, ladder operators, highest weight, dimension 2j + 1. Integer and half-integer j and the double cover.",read:"Zee IV.2"},
    {n:11,title:"Tensor products and Clebsch–Gordan",notes:"notes/GT_W11.pdf",quiz:4,quizUrl:"quizzes/quiz4.html",quizWhen:"Wednesday 16 Dec, 13:30",lec:"Tensor products of su(2) irreps. The Clebsch–Gordan decomposition j₁ ⊗ j₂ via characters and weights; ½ ⊗ ½ = 0 ⊕ 1 in detail.",read:"Zee IV.3, ★ Bünemann Ch. 10"},
    {n:12,title:"Lie algebras and SU(3)",quiz:5,quizUrl:"quizzes/quiz5.html",quizWhen:"Wednesday 23 Dec, 13:30",lec:"Structure constants, the Jacobi identity, Cartan generators, weights. SU(3): Gell-Mann matrices, T₃ and T₈, weight diagrams of 3, 3̄ and 8. The Eightfold Way as a picture.",read:"Zee V.2, selected VI.1, lecture notes"},
    {n:13,title:"Noether and the Lorentz algebra",lec:"Rotations and angular momentum, translations and momentum. The Lorentz algebra: [J, J], [J, K], [K, K]; A = (J + iK)/2 and B = (J − iK)/2 give su(2) ⊕ su(2). Synthesis.",read:"Zee III.3, selected VII.2, lecture notes"}
  ];
  // a label ends with its source, "Title (Source)", or starts with it, "PhET: Title"
  function mediaItem(label,href){
    var m=label.match(/^(.*) \(([^()]*)\)$/), n=label.match(/^(PhET|oPhysics): (.*)$/);
    var title=m?m[1]:n?n[2]:label, src=m?m[2]:n?n[1]:'';
    return '<li><a href="'+href+'" target="_blank" rel="noopener">'+esc(title)+'</a>'+(src?' <span class="src">'+esc(src)+'</span>':'')+'</li>';
  }
  function mediaList(t,name,items){
    return items.length?'<div class="media-list" data-t="'+t+'"><h4>'+name+'</h4><ul>'+items.join('')+'</ul></div>':'';
  }
  function count(n,one){return n?n+' '+one+(n>1?'s':''):'';}
  // One row of a course page: title, description, reading, buttons (notes, problem sets, quizzes, posted solutions),
  // and one line that opens the videos and simulations. o.side is the left column.
  function row(o){
    var sum=[count(o.vids.length,'video'),count(o.sims.length,'simulation')].filter(Boolean).join(', ');
    return '<article class="wk res'+(o.current?' current':'')+'"'+(o.current?' id="this-week"':'')+'><div>'+o.side+'</div><div>'+
      '<h3>'+esc(o.title)+'</h3>'+(o.lec?'<p class="lec">'+esc(o.lec)+'</p>':'')+'<p class="reading" data-t="reading">'+esc(o.read)+'</p>'+
      (o.btns.length?'<div class="chips">'+o.btns.map(chip).join('')+'</div>':'')+
      ((o.later||[]).length?'<p class="later" data-t="quiz">'+o.later.map(esc).join('<br>')+'</p>':'')+
      (sum?'<details class="media"><summary>'+sum+'</summary><div class="media-cols">'+mediaList('video','Videos',o.vids)+mediaList('simulation','Simulations',o.sims)+'</div></details>':'')+
      '</div></article>';
  }
  function notesBtn(u){return {t:'notes',label:'Lecture notes (PDF)',url:u,ext:1,main:1};}
  var hwN=0;
  function weekRow(w){
    var start=weekStart(w.n), cur=isNow(start), b=w.notes?[notesBtn(w.notes)]:[], sol=[];
    if(w.hw){hwN++; b.push({t:'homework',label:'Problem set '+hwN+(w.hwDue?', '+w.hwDue:''),url:w.hw,ext:1}); sol.push('Problem set '+hwN);}
    if(w.quiz){b.push({t:'quiz',label:'Quiz '+w.quiz+(w.quizWhen?', '+w.quizWhen:''),url:w.quizUrl}); sol.push('Quiz '+w.quiz);}
    // solutions appear once posted; in a week with both, the address says which they belong to
    if(w.solUrl) b.push({t:'solutions',label:(sol.length>1?sol[/quiz/.test(w.solUrl)?1:0]:sol[0])+' solutions',url:w.solUrl});
    return row({title:w.title,lec:w.lec,read:'Reading: '+w.read,btns:b,vids:[],current:cur,
      sims:(w.sims||[]).map(function(x){return mediaItem(x[0],x[1]);}),
      side:'<span class="wk-n">Week '+w.n+'</span><span class="wk-d">'+fmt(start,addDays(start,4))+'</span>'+(cur?'<span class="now-tag">This week</span>':'')});
  }
  var gtEl=document.getElementById('gt-sched');
  if(gtEl){
    var h='<p class="part-h">Part I. Finite groups and their representations</p>';
    GT.forEach(function(w){
      if(w.n===8){
        var bs=addDays(TERM_START,49), cur=isNow(bs);
        h+='<div class="brk'+(cur?' current':'')+'"'+(cur?' id="this-week"':'')+'><div><span class="wk-n">Fall break</span><span class="wk-d">'+fmt(bs,addDays(bs,4))+'</span></div><p class="lec">No classes. The midterm is on Saturday 5 December, 10:00–13:00.</p></div>';
        h+='<p class="part-h">Part II. Continuous groups</p>';
      }
      h+=weekRow(w);
    });
    h+='<article class="wk"><div><span class="wk-n">Final exam</span><span class="wk-d">2–17 Jan 2027</span></div><div><h3>Whole course, weighted toward Weeks 8–13</h3><p class="lec">The exact date is set by the Registrar\u2019s Office.</p></div></article>';
    gtEl.innerHTML=h;
  }
  var gtJump=document.getElementById('gt-jump');
  if(gtJump){
    var jw=null; GT.forEach(function(w){ if(isNow(weekStart(w.n))) jw='Week '+w.n+', '+w.title; });
    if(!jw && isNow(addDays(TERM_START,49))) jw='Fall break';
    if(jw){
      gtJump.querySelector('a').textContent='Go to this week: '+jw; gtJump.hidden=false;
      // a filter may be hiding this week's row: show everything first
      gtJump.querySelector('a').addEventListener('click',function(){ var all=document.querySelector('.filters[data-for="gt-sched"] button'); if(all) all.click(); });
    }
  }
  var gtNow=document.getElementById('gt-now');
  if(gtNow){
    GT.forEach(function(w){ if(isNow(weekStart(w.n))){ gtNow.textContent='This week: Week '+w.n+', '+w.title; gtNow.hidden=false; } });
  }

  var PHET='https://phet.colorado.edu/en/simulations/';
  var PHYS=[
    {title:"Units, physical quantities and vectors",read:"Young & Freedman, Ch. 1",notes:"notes/FIZ101_W1.pdf",
      videos:[["Powers of Ten (Eames, 1977)","https://www.youtube.com/watch?v=0fKBhvDjuy0"],["Feathers and a bowling ball in a vacuum chamber","https://www.youtube.com/watch?v=E43-CfukEgs"],["The kg is dead, long live the kg (Veritasium)","https://www.youtube.com/watch?v=c_e1wITe_ig"],["Vectors (3Blue1Brown)","https://www.youtube.com/watch?v=fNk_zzaMoSs"],["Scalar product properties (MIT OpenCourseWare)","https://www.ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/resources/21"],["Cross products (3Blue1Brown)","https://www.youtube.com/watch?v=eu6i7WJeinw"],["Vectors in multiple dimensions (Yale lecture, optional)","https://oyc.yale.edu/physics/phys-200/lecture-2"]],sims:[["PhET: Vector Addition","vector-addition"]]},
    {title:"Kinematics: motion in one, two and three dimensions",read:"Young & Freedman, Ch. 2–3",notes:"notes/FIZ101_W2.pdf",
      videos:[["The paradox of the derivative (3Blue1Brown)","https://www.youtube.com/watch?v=9vKqVkMQHKk"],["Hammer and feather dropped on the Moon (NASA, Apollo 15)","https://nssdc.gsfc.nasa.gov/planetary/lunar/apollo_15_feather_drop.html"],["The monkey and the hunter (Harvard demo)","https://www.youtube.com/watch?v=0jGZnMf3rPo"],["The relative motion gun (MIT demo)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/resources/demo-relative-motion-gun/"],["Why the acceleration points to the center (MIT OpenCourseWare)","https://www.ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/resources/9-1"],["Tangential and radial acceleration (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/resources/10"]],sims:[["PhET: The Moving Man","moving-man"],["PhET: Projectile Motion","projectile-motion"]]},
    {title:"Newton's laws of motion",read:"Young & Freedman, Ch. 4",notes:"notes/FIZ101_W3.pdf",quizzes:[["Practice quiz 1","Tuesday 13 Oct, not graded","quizzes/practice.html","quizzes/practice-solutions.html"]],
      videos:[["The tablecloth pull (Harvard demo)","https://www.youtube.com/watch?v=1E6Zp5dptQ4"],["Frames of Reference (PSSC film, 1960)","https://archive.org/details/frames_of_reference"],["Planck reveals an almost perfect Universe (ESA)","https://www.esa.int/esatv/Videos/2013/03/Planck_reveals_an_almost_perfect_Universe"],["Newton's second law on the Space Station (NASA)","https://plus.nasa.gov/video/stemonstrations-newtons-2nd-law-of-motion"],["Newton's third law on the Space Station (NASA)","https://plus.nasa.gov/video/stemonstrations-newtons-third-law-of-motion/"],["Why are astronauts weightless? (Veritasium)","https://www.youtube.com/watch?v=iQOHRKKNNLQ"],["Newton's laws (Crash Course Physics #5)","https://www.youtube.com/watch?v=kKKM8Y-u7ds"],["Newton's laws of motion (Yale lecture, optional)","https://oyc.yale.edu/node/1553"]],sims:[]},
    {title:"Applying Newton's laws",read:"Young & Freedman, Ch. 5",notes:"notes/FIZ101_W4.pdf",quizzes:[["Practice quiz 2","Tuesday 20 Oct, not graded","quizzes/practice2.html","quizzes/practice2-solutions.html"],["Quiz 1","Tuesday 27 Oct, 14:30","quizzes/quiz1.html"]],
      videos:[["Parabolic flight campaign (ESA)","https://www.esa.int/ESA_Multimedia/Videos/2024/09/Parabolic_Flight_Campaign_instructions"],["The history of parabolic flights (ESA)","https://www.esa.int/ESA_Multimedia/Videos/2002/05/The_History_of_Parabolic_Flights"],["Car on a banked turn (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-3-circular-motion/11-2-worked-example-car-on-a-banked-turn/"],["Friction and inclined planes (Yale lecture, optional)","https://oyc.yale.edu/physics/phys-200/lecture-4"]],sims:[]},
    {title:"Work and kinetic energy",read:"Young & Freedman, Ch. 6",notes:"notes/FIZ101_W5.pdf",
      videos:[["Work, energy and power (Crash Course Physics #9)","https://www.youtube.com/watch?v=w4QFJb9a8vo"],["Work by a non-constant force (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-7-kinetic-energy-and-work/20-3-work-by-a-non-constant-force/"],["Power (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-7-kinetic-energy-and-work/20-6-power/"],["Bowling-ball pendulum (UT Austin demo)","https://lecturedemos.ph.utexas.edu/demo/47"],["Noether's theorem and the symmetries of reality (PBS Space Time)","https://www.pbs.org/video/noethers-theorem-and-the-symmetries-of-reality-tf9sqz"],["Work-energy theorem and conservation of energy (Yale lecture, optional)","https://oyc.yale.edu/node/1555"]],sims:[["PhET: Hooke's Law","hookes-law"],["PhET: Masses and Springs","masses-and-springs"],["PhET: Pendulum Lab","pendulum-lab"]]},
    {title:"Potential energy and energy conservation",read:"Young & Freedman, Ch. 7",notes:"notes/FIZ101_W6.pdf",quizzes:[["Quiz 2","Tuesday 10 Nov, 14:30","quizzes/quiz2.html"]],
      videos:[["Mechanical energy and its conservation (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-8-potential-energy-and-energy-conservation/24-1-mechanical-energy-and-energy-conservation/"],["Block sliding down a circular slope (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/resources/24-2/"],["Loop-the-loop (Harvard demo)","https://sciencedemonstrations.fas.harvard.edu/presentations/loop-loop"],["Bowling-ball pendulum (Harvard demo)","https://sciencedemonstrations.fas.harvard.edu/presentations/pendulum-and-nose"],["Reading potential energy diagrams (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-8-potential-energy-and-energy-conservation/25-3-reading-potential-energy-diagrams/"],["Conservation of energy in higher dimensions (Yale lecture, optional)","https://oyc.yale.edu/physics/phys-200/lecture-6"]],sims:[["PhET: Energy Skate Park","energy-skate-park"],["PhET: Energy Skate Park: Basics","energy-skate-park-basics"]]},
    {title:"Momentum, impulse and collisions",read:"Young & Freedman, Ch. 8",notes:"notes/FIZ101_W7.pdf",quizzes:[["Quiz 3","Tuesday 8 Dec, 14:30","quizzes/quiz3.html"]],
      videos:[["Worked example: bouncing ball (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-5-momentum-and-impulse/15-3-worked-example-bouncing-ball/"],["Velocity and acceleration of the center of mass (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-5-momentum-and-impulse/17-6-velocity-and-acceleration-of-the-center-of-mass/"],["Multiple-body systems and conservation of momentum (Yale lecture, optional)","https://oyc.yale.edu/physics/phys-200/lecture-8"],["Collisions (Crash Course Physics #10)","https://www.youtube.com/watch?v=Y-QOfc2XqOk"],["1D elastic collision in the center-of-mass frame (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-9-collision-theory/dd-2-4-worked-example-1d-elastic-collision-in-cm/"],["Bouncing collision (Harvard demo)","https://sciencedemonstrations.fas.harvard.edu/presentations/bouncing-collision"],["Special bouncing collisions (Harvard demo)","https://sciencedemonstrations.fas.harvard.edu/presentations/special-bouncing-collisions"],["Rocket equation with no external forces (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-6-continuous-mass-transfer/19-6-rocket-problem-6-solution-for-no-external-forces/"]],sims:[["PhET: Collision Lab","collision-lab"]]},
    {title:"Rotation of rigid bodies",read:"Young & Freedman, Ch. 9",notes:"notes/FIZ101_W8.pdf",docs:[["Worked examples: integrals for mass and moment of inertia (PDF)","practice/FIZ101_integrals.pdf"]],quizzes:[["Quiz 4","Tuesday 15 Dec, 14:30","quizzes/quiz4.html"]],
      videos:[["Rotations, part I: dynamics of rigid bodies (Yale lecture, optional)","https://oyc.yale.edu/physics/phys-200/lecture-9"],["Rotational motion (Crash Course Physics #11)","https://www.youtube.com/watch?v=fmXFWi-WfyU"],["Kinetic energy of rotation (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/resources/29/"],["Moment of inertia: wands (UT Austin demo)","https://lecturedemos.ph.utexas.edu/demo/68"],["Moment of inertia of a disc (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-10-rotational-motion/29-3-moment-of-inertia-of-a-disc/"],["Derivation of the parallel axis theorem (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-10-rotational-motion/29-6-derivation-of-the-parallel-axis-theorem"]],sims:[["oPhysics: Rotational Inertia and Torque","https://ophysics.com/r4.html"]]},
    {title:"Dynamics of rotational motion",read:"Young & Freedman, Ch. 10",notes:"notes/FIZ101_W9.pdf",
      videos:[["Angular momentum of a point particle (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/resources/32/"],["Torque (Yale lecture, optional)","https://oyc.yale.edu/physics/phys-200/lecture-11"],["Falling faster than g (Harvard demo)","https://sciencedemonstrations.fas.harvard.edu/presentations/falling-faster-g"],["Rotations, part II: parallel axis theorem (Yale lecture, optional)","https://oyc.yale.edu/physics/phys-200/lecture-10"],["Wheel rolling without slipping down an inclined plane (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/resources/36-1/"],["Wheel rolling down an inclined plane, with energy (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/resources/37-1/"],["Rolling down an incline (Harvard demo)","https://sciencedemonstrations.fas.harvard.edu/presentations/rolling-down-incline"],["Torque (Crash Course Physics #12)","https://www.youtube.com/watch?v=b-HZ1SZPaQw"],["Moment of inertia on the Space Station (NASA)","https://plus.nasa.gov/video/stemonstrations-moment-of-inertia/"]],sims:[["PhET: Kepler's Laws","keplers-laws"],["PhET: Balancing Act","balancing-act"]]},
    {title:"Gravitation",read:"Young & Freedman, Ch. 13",notes:"notes/FIZ101_W10.pdf",
      videos:[["Newtonian gravity (Crash Course Physics #8)","https://www.youtube.com/watch?v=7gf6YpdvtE0"],["Universal law of gravitation (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-2-newtons-laws/5-1-universal-law-of-gravitation/"],["The Cavendish experiment (Harvard demo)","https://sciencedemonstrations.fas.harvard.edu/presentations/cavendish-experiment"],["Where the pulls of two planets cancel (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-2-newtons-laws/5-2-worked-example-gravity-superposition/"],["Potential energy of gravitation (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/resources/23-4/"],["Orbital circular motion (MIT OpenCourseWare)","https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-3-circular-motion/ps-3-1-worked-example-orbital-circular-motion/"],["Kepler's laws (Yale lecture, optional)","https://oyc.yale.edu/physics/phys-200/lecture-7"],["Stars orbiting the black hole at the center of the Milky Way (ESO)","https://www.eso.org/public/videos/eso1825e/"],["The first image of a black hole (ESO, Event Horizon Telescope)","https://www.eso.org/public/videos/eso1907b/"]],sims:[["PhET: Gravity Force Lab","gravity-force-lab"],["PhET: Gravity and Orbits","gravity-and-orbits"],["PhET: Kepler's Laws","keplers-laws"]]}
  ];
  var phEl=document.getElementById('phys-sched');
  function topicRow(p,i){
    var r=p.notes?[notesBtn(p.notes)]:[], later=[];
    // other documents for the topic: [label, url]
    (p.docs||[]).forEach(function(d){r.push({t:'notes',label:d[0],url:d[1],ext:1});});
    // quiz entry: [name, when, page url (once it exists), solutions url (once posted)]
    (p.quizzes||[]).forEach(function(q){
      if(q[2]) r.push({t:'quiz',label:q[0]+', '+q[1],url:q[2]}); else later.push(q[0]+', '+q[1]);
      if(q[3]) r.push({t:'solutions',label:q[0]+' solutions',url:q[3]});
    });
    return row({side:'<span class="wk-n">Topic '+(i+1)+'</span>',title:p.title,read:p.read,btns:r,later:later,
      vids:p.videos.map(function(v){return mediaItem(v[0],v[1]);}),
      // a simulation is [label, PhET slug] or [label, full URL] for one from another site
      sims:p.sims.map(function(v){return mediaItem(v[0],/^https?:/.test(v[1])?v[1]:PHET+v[1]);})});
  }
  if(phEl) phEl.innerHTML=PHYS.map(topicRow).join('');

  var FILTERS={'gt-sched':[['','All'],['notes','Lecture notes'],['reading','Readings'],['simulation','Simulations'],['homework','Problem sets'],['quiz','Quizzes'],['solutions','Solutions']],
               'phys-sched':[['','All'],['notes','Lecture notes'],['reading','Readings'],['video','Videos'],['simulation','Simulations'],['quiz','Quizzes'],['solutions','Solutions']]};
  [].forEach.call(document.querySelectorAll('.filters[data-for]'),function(bar){
    var id=bar.getAttribute('data-for'), sched=document.getElementById(id);
    bar.innerHTML=FILTERS[id].map(function(f,i){return '<button type="button" data-f="'+f[0]+'" aria-pressed="'+(i===0)+'">'+f[1]+'</button>';}).join('');
    bar.addEventListener('click',function(e){
      var btn=e.target.closest('button'); if(!btn) return;
      var f=btn.getAttribute('data-f');
      [].forEach.call(bar.querySelectorAll('button'),function(b){b.setAttribute('aria-pressed',String(b===btn));});
      if(f) sched.setAttribute('data-show',f); else sched.removeAttribute('data-show');
      [].forEach.call(sched.querySelectorAll('[data-t]'),function(c){c.classList.toggle('match',c.getAttribute('data-t')===f);});
      [].forEach.call(sched.querySelectorAll('.wk'),function(w){w.classList.toggle('nomatch',!!f && !w.querySelector('[data-t="'+f+'"]'));});
      // choosing Videos or Simulations opens the lists; the next choice closes them again
      [].forEach.call(sched.querySelectorAll('.media'),function(d){d.open=!!d.querySelector('.match');});
    });
  });


  /* ---------- teaching menu on touch screens: first tap opens it, links inside navigate ---------- */
  var hs=document.querySelector('.has-sub');
  if(hs && window.matchMedia('(hover:none)').matches){
    var hsTop=hs.querySelector('a'), hsBox=hs.querySelector('.sub-box');
    var allC=document.createElement('a'); allC.href=hsTop.getAttribute('href'); allC.textContent='All courses';
    hsBox.insertBefore(allC,hsBox.firstChild);
    hsTop.setAttribute('aria-expanded','false');
    var setOpen=function(o){
      hs.classList.toggle('open',o); hs.classList.remove('flip'); hsTop.setAttribute('aria-expanded',String(o));
      if(o && hsBox.getBoundingClientRect().right>document.documentElement.clientWidth-8) hs.classList.add('flip');
    };
    hsTop.addEventListener('click',function(e){ e.preventDefault(); setOpen(!hs.classList.contains('open')); });
    document.addEventListener('click',function(e){ if(!hs.contains(e.target)) setOpen(false); });
  }

  /* ---------- email, assembled only when clicked so it never sits in the page source ---------- */
  var MP=['itu','edu','tr'], MU=['ozkan','mehm'];
  [].forEach.call(document.querySelectorAll('.mail-btn'),function(btn){
    btn.addEventListener('click',function(){
      var addr=MU.join('')+String.fromCharCode(64)+MP.join('.');
      btn.textContent=addr;
      window.location.href='mai'+'lto:'+addr;
    });
  });

  /* ---------- placeholder links stay put ---------- */
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href="#"]');
    if(a) e.preventDefault();
  });

  /* ---------- Penrose diagram (built the first time home is shown) ---------- */
  var diagramReady=false;
  function initDiagram(){
    if(diagramReady) return; diagramReady=true;
    var svg=document.getElementById('penrose'); if(!svg) return;
    var NS='http://www.w3.org/2000/svg', S=70, X0=44, TOP=28, PI=Math.PI, H=PI/2, Y0=TOP+PI*S;
    var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var canAnimate=!reduce && typeof Element.prototype.animate==='function';
    function P(R,T){return [X0+S*R, Y0-S*T];}
    function TR(t,r){var U=Math.atan(t-r),V=Math.atan(t+r);return P(V-U,U+V);}
    function D(pts){return 'M'+pts.map(function(p){return p[0].toFixed(2)+' '+p[1].toFixed(2);}).join(' L');}
    function mk(tag,a,parent){var e=document.createElementNS(NS,tag);for(var k in a)e.setAttribute(k,a[k]);parent.appendChild(e);return e;}
    var grid=svg.querySelector('#grid'), edges=svg.querySelector('#edges'), rays=svg.querySelector('#rays'), marks=svg.querySelector('#marks');
    var N=160, eps=1e-4, i, pts;
    [0.35,1,2.2,5].forEach(function(r){pts=[];for(i=0;i<=N;i++){pts.push(TR(Math.tan(-H+eps+i*(PI-2*eps)/N),r));}mk('path',{d:D(pts)},grid);});
    [-2.4,-0.9,-0.3,0.3,0.9,2.4].forEach(function(t){pts=[];for(i=0;i<=N;i++){pts.push(TR(t,Math.tan(i*(H-eps)/N)));}mk('path',{d:D(pts)},grid);});
    function draw(path,delay){
      if(!canAnimate) return Promise.resolve();
      var len=path.getTotalLength();
      path.style.strokeDasharray=len; path.style.strokeDashoffset=len;
      var an=path.animate([{strokeDashoffset:len},{strokeDashoffset:0}],{duration:len*4.4,delay:delay||0,easing:'linear',fill:'forwards'});
      return an.finished.then(function(){path.style.strokeDasharray='';path.style.strokeDashoffset='';an.cancel();},function(){});
    }
    function flash(p){
      if(!canAnimate) return;
      var c=mk('circle',{cx:p[0],cy:p[1],r:3.2,'class':'flash'},marks);
      c.animate([{transform:'scale(1)',opacity:1},{transform:'scale(3.6)',opacity:0}],{duration:950,easing:'ease-out',fill:'forwards'}).finished.then(function(){c.remove();},function(){c.remove();});
    }
    var iP=P(0,PI), iM=P(0,-PI), i0=P(PI,0);
    [mk('path',{d:D([iM,iP]),'class':'edge'},edges),mk('path',{d:D([iM,i0]),'class':'edge'},edges),mk('path',{d:D([i0,iP]),'class':'edge scri'},edges)].forEach(function(e){draw(e,0);});
    function signal(R,T,delay,fromPastNull){
      var U=(T-R)/2, V=(T+R)/2, g=mk('g',{},rays);
      var inPts=[P(R,T),P(0,2*V),P(H-V,H+V)];
      draw(mk('path',{d:D(inPts),'class':'ray'},g),delay).then(function(){flash(inPts[2]);});
      if(!fromPastNull){
        var outPts=[P(R,T),P(H-U,H+U)];
        draw(mk('path',{d:D(outPts),'class':'ray'},g),delay).then(function(){flash(outPts[1]);});
        var o=P(R,T); mk('circle',{cx:o[0],cy:o[1],r:2.8,'class':'emit'},marks);
        while(marks.querySelectorAll('.emit').length>6) marks.querySelector('.emit').remove();
      }
      while(rays.children.length>9) rays.firstElementChild.remove();
    }
    [-0.95,-0.22,0.52].forEach(function(v,k){signal(v+H,v-H,1300+k*650,true);});
    svg.addEventListener('click',function(e){
      var pt=svg.createSVGPoint(); pt.x=e.clientX; pt.y=e.clientY;
      var p=pt.matrixTransform(svg.getScreenCTM().inverse());
      var R=(p.x-X0)/S, T=(Y0-p.y)/S;
      if(R<0 && R>-0.12) R=0;
      if(R<0 || R+Math.abs(T)>=PI-0.03) return;
      signal(R,T,0,false);
    });
    document.getElementById('send').addEventListener('click',function(){
      var R=0.15+Math.random()*1.5, T=(Math.random()*2-1)*(PI-R-0.35)*0.85;
      signal(R,T,0,false);
    });
  }

  /* ---------- page start-up ---------- */
  if(document.body.getAttribute('data-page')==='home') initDiagram();
})();
