import os
HERE=os.path.dirname(os.path.abspath(__file__))
P=lambda *a: os.path.join(HERE,*a)
import json, re, html, base64
d=json.load(open(P('courses.json'),encoding='utf-8'))
LINK=re.compile(r'\[([^\]]*)\]\(([^)]+)\)')
import importlib.util

# reuse url() without rerunning: copy minimal
def url(u):
    if u.startswith('yt:'):
        v=u[3:];t=None
        if '@' in v: v,t=v.split('@')
        return f'https://www.youtube.com/watch?v={v}'+(f'&t={t}' if t else '')
    if u.startswith('ytl:'): return 'https://www.youtube.com/playlist?list='+u[4:]
    if u.startswith('gd:'): return f'https://drive.google.com/file/d/{u[3:]}/view'
    if u.startswith('gf:'): return f'https://docs.google.com/forms/d/e/{u[3:]}/viewform'
    return u
def md(s):
    out='';pos=0
    for m in LINK.finditer(s):
        out+=html.escape(s[pos:m.start()])+f'<a href="{html.escape(url(m.group(2)))}" target="_blank" rel="noopener">{html.escape(m.group(1))}</a>';pos=m.end()
    out+=html.escape(s[pos:])
    return re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',out)  # **énfasis**
SRC='https://sites.google.com/view/arilinsmathworld/cursos/'
META={
 'as1':dict(slug='algebra-superior-1',area='alg',ico='ℤ',tag='Álgebra',level='Licenciatura en Matemáticas · Facultad de Ciencias, UNAM',
   by='Arilín Haro y Luis Jorge Sánchez Saldaña',
   intro='Lógica y demostraciones, conjuntos, funciones, inducción, combinatoria y sistemas de ecuaciones. Para más ejemplos y ejercicios se sugiere consultar <em>A Transition to Advanced Mathematics</em> (7.ª ed.) de Douglas Smith, Maurice Eggen y Richard St. Andre.',
   src=SRC+'álgebra-superior-1'),
 'as2':dict(slug='algebra-superior-2',area='alg',ico='ℚ',tag='Álgebra',level='Licenciatura en Matemáticas · Facultad de Ciencias, UNAM',by='',
   intro='La diversión continúa: números enteros, divisibilidad, congruencias, números complejos y polinomios. Cada tema incluye videos, notas y un cuestionario.',
   src=SRC+'álgebra-superior-2'),
 'afc':dict(slug='algebra-fisica',area='alg',ico='ℝ',tag='Álgebra · Física',level='Licenciatura en Física · Facultad de Ciencias, UNAM',by='Arilín Haro',
   intro='Curso de álgebra del programa de la Licenciatura en Física: conjuntos, funciones, matrices y sistemas de ecuaciones, determinantes, números complejos y polinomios.',
   src=SRC+'álgebra-fc'),
 'ga1':dict(slug='geometria-analitica-1',area='geo',ico='△',tag='Geometría',level='Licenciatura · Facultad de Ciencias, UNAM',by='Arilín Haro',
   intro='Material separado en cinco unidades. Para cada tema hay notas, videos y cuestionario, y al final de cada unidad una lista de ejercicios y actividades con GeoGebra y Python. Útil para estudiar o para dar clase 😊.',
   src=SRC+'geometría-analítica-1',
   credits=['Cuestionarios: Sergio Arturo Armendariz Trejo','Listas de ejercicios: Antonio Romero Téllez','Actividades de autoevaluación: Nidia Elizabeth Gómez Ortega','Autoevaluación por unidad (guías, ejercicios y respuestas): Vanessa Álvarez Navarro','Actividades, preguntas y retos: Sabino Cano']),
 'grupos':dict(slug='teoria-de-grupos',area='alg',ico='G',tag='Álgebra moderna',level='Álgebra Moderna I · En colaboración con el Dr. Luis Jorge Sánchez Saldaña',by='',
   intro='Introducción a la teoría de grupos: permutaciones, grupos, teoremas de isomorfismo, acciones de grupos y teoremas de Sylow. Bibliografía: <em>An Introduction to the Theory of Groups</em>, de Joseph J. Rotman.',
   src='https://sites.google.com/im.unam.mx/luisjorgesanchezsaldana/teaching/teoría-de-grupos',
   credits=['Videos: Luis Jorge Sánchez Saldaña','Notas y videos complementarios: Daniel Guardado Cabral','Cuestionarios: Víctor Eduardo San Martín Macías']),
 'ed1':dict(slug='ecuaciones-diferenciales-1',area='an',ico='∂',tag='Análisis',level='Licenciatura · Facultad de Ciencias, UNAM',by='',
   intro='Material de clase de Ecuaciones Diferenciales I, hecho en tiempo real: notas de clase y ejercicios.',
   src=SRC+'ecuaciones-diferenciales-1',credits=['Material realizado por Alejandro Legaspe']),
  'eval':dict(slug='evaluacion',area='edu',ico='✓',tag='Matemática educativa',level='Licenciatura · Facultad de Ciencias, UNAM',by='Arilín Haro',
   intro='Curso de la materia optativa Seminario sobre la enseñanza de las matemáticas. No es un curso de matemáticas, sino de educación: trata de cómo evaluar el aprendizaje matemático. Incluye tipos de evaluación, teorías para identificar niveles de aprendizaje, la autoevaluación como herramienta metacognitiva y el diseño de actividades evaluativas alineadas al currículo y al contexto, con notas, ejemplos, cuestionarios, glosario y mapa del curso.',
   src=''),
'tfme':dict(slug='fundamentos-matematica-educativa',area='edu',ico='🎓',tag='Matemática educativa',level='Curso de educación, no de matemáticas · Lecturas y notas',by='Arilín Haro',
   intro='Curso sobre educación, no sobre matemáticas: reúne las ideas, teorías y métodos con que la matemática educativa estudia cómo se enseña y se aprende matemáticas. Tiene siete unidades: la matemática educativa como disciplina científica; sus fundamentos epistemológicos y filosóficos; las principales teorías (situaciones didácticas, teoría antropológica, educación matemática realista, enfoque ontosemiótico, socioepistemología, campos conceptuales y teoría de la actividad); los procesos cognitivos y el aprendizaje matemático; el conocimiento matemático en los procesos de enseñanza; la metodología de investigación; y las tendencias contemporáneas (perspectivas críticas, socioculturales e inclusivas, género, etnomatemática, justicia social, divulgación, entornos digitales e inteligencia artificial). Cada tema tiene notas con explicaciones y ejemplos, un juego, un cuestionario de práctica y referencias; además hay un glosario con mapa del curso.',
   src=''),
'iime':dict(slug='introduccion-investigacion-matematica-educativa',area='edu',ico='🔬',tag='Matemática educativa',level='Curso de educación, no de matemáticas · Con artículos de ejemplo',by='Arilín Haro',
   intro='Curso para iniciarse en la investigación en matemática educativa. Recorre qué es el campo, sus líneas de investigación y dónde se publica, los tipos de investigación, cómo formular preguntas y responderlas con un diseño metodológico, cómo hacer una revisión bibliográfica y cómo se estructura un artículo de investigación. Cada tema trae notas y un artículo real como ejemplo, con una guía para leerlo.',
   src=''),
'aing':dict(slug='algebra-ingenieria',area='alg',ico='Σ',tag='Álgebra · Ingeniería',level='Temario de Álgebra · Facultad de Ingeniería, UNAM',by='Arilín Haro',
   intro='Curso de Álgebra que sigue el temario de la Facultad de Ingeniería de la UNAM: trigonometría, números reales, números complejos, polinomios, sistemas de ecuaciones y matrices con determinantes. Cada tema reúne los videos, notas y cuestionarios que ya están en esta página (Álgebra Superior, Álgebra para Física y Geometría analítica) y notas nuevas para los temas que faltaban.',
   src=''),
'latex':dict(slug='latex-en-overleaf',area='tool',ico='TeX',tag='Herramientas',level='Para quien empieza a escribir matemáticas',by='Arilín Haro, Luis Jorge Sánchez Saldaña y Leonardo (Nekomath)',
   intro='Más que un curso completo, una ayuda para quienes están aprendiendo a escribir en LaTeX. Los dos primeros videos son un minicurso con lo básico para escribir una tarea bonita; los demás explican cada tema con más detalle.',
   src=SRC+'latex-en-overleaf'),
}
TITLES={'iime':'Introducción a la investigación en matemática educativa','afc':'Álgebra para Física','eval':'Evaluación en la enseñanza de las matemáticas','tfme':'Fundamentos de la matemática educativa'}
EN={
 'as1':dict(title='Higher Algebra I',tag='Algebra',level="Bachelor's in Mathematics · Faculty of Sciences, UNAM",by='Arilín Haro and Luis Jorge Sánchez Saldaña',
   intro='Logic and proofs, sets, functions, induction, combinatorics and systems of equations. For more examples and exercises, see <em>A Transition to Advanced Mathematics</em> (7th ed.) by Douglas Smith, Maurice Eggen and Richard St. Andre.',
   credits=['Videos and notes by Arilín Haro and Luis Jorge Sánchez Saldaña.','Quizzes by Samuel Restoy Berganza and Arilín Haro.','Practice exercise sheets written by Brenda Navarro Flores.','Worked examples written by Arilín Haro, Luis Jorge Sánchez Saldaña, Brenda Navarro Flores, Luis Fernando García Mora, Antonio Romero Téllez, Porfirio León Álvarez and Samuel Restoy Berganza.','Self-assessment guides, exercise sheets and answers for each unit were written by Vanessa Álvarez Navarro as part of her degree project.']),
 'as2':dict(title='Higher Algebra II',tag='Algebra',level="Bachelor's in Mathematics · Faculty of Sciences, UNAM",
   intro='The fun continues: integers, divisibility, congruences, complex numbers and polynomials. Each topic includes videos, notes and a quiz.',credits=['Quizzes: José Antonio Quiroz']),
 'afc':dict(title='Algebra for Physics',tag='Algebra · Physics',level="Bachelor's in Physics · Faculty of Sciences, UNAM",by='Arilín Haro',
   intro='Algebra course for the Bachelor of Physics program: sets, functions, matrices and systems of equations, determinants, complex numbers and polynomials.',
   credits=['Videos and notes by Arilín Haro and Luis Jorge Sánchez Saldaña.','Quizzes by Samuel Restoy Berganza, Pablo Adrian Hernandez Munguia and Arilín Haro.','Practice exercise sheets written by Antonio Romero Tellez, Brenda Navarro Flores and Arilín Haro.','Worked examples written by Arilín Haro, Luis Jorge Sánchez Saldaña, Brenda Navarro Flores, Luis Fernando García Mora, Antonio Romero Téllez, Porfirio León Álvarez and Samuel Restoy Berganza.']),
 'ga1':dict(title='Analytic Geometry I',tag='Geometry',level='Undergraduate · Faculty of Sciences, UNAM',by='Arilín Haro',
   intro='Materials organized into five units. Each topic has notes, videos and a quiz, and each unit ends with an exercise sheet and activities in GeoGebra and Python. Useful for studying or for teaching 😊.',
   credits=['Quizzes: Sergio Arturo Armendariz Trejo','Exercise sheets: Antonio Romero Téllez','Self-assessment activities: Nidia Elizabeth Gómez Ortega','Self-assessment by unit (guides, exercises and answers): Vanessa Álvarez Navarro','Activities, questions and challenges: Sabino Cano']),
 'grupos':dict(title='Group Theory',tag='Modern algebra',level='Modern Algebra I · In collaboration with Dr. Luis Jorge Sánchez Saldaña',by='',
   intro='Introduction to group theory: permutations, groups, isomorphism theorems, group actions and the Sylow theorems. Bibliography: <em>An Introduction to the Theory of Groups</em> by Joseph J. Rotman.',
   credits=['Videos: Luis Jorge Sánchez Saldaña','Notes and supplementary videos: Daniel Guardado Cabral','Quizzes: Víctor Eduardo San Martín Macías']),
 'eval':dict(title='Assessment in Mathematics Teaching',tag='Mathematics education',level="Bachelor's · Faculty of Sciences, UNAM",by='Arilín Haro',
   intro='A course for the elective Seminar on Teaching Mathematics. It is not a mathematics course but an education course: it is about how to assess mathematical learning. It covers types of assessment, theories for identifying levels of learning, self-assessment as a metacognitive tool and the design of assessment activities aligned with the curriculum and its context, with notes, examples, quizzes, a glossary and a course map.'),
 'tfme':dict(title='Foundations of Mathematics Education',tag='Mathematics education',level='An education course, not a mathematics course · Readings and notes',by='Arilín Haro',
   intro='A course about education, not about mathematics: it gathers the ideas, theories and methods that mathematics education uses to study how mathematics is taught and learned. It has seven units: mathematics education as a scientific discipline; its epistemological and philosophical foundations; the main theories (didactic situations, the anthropological theory, realistic mathematics education, the onto-semiotic approach, socioepistemology, conceptual fields and activity theory); cognitive processes and mathematical learning; mathematical knowledge in teaching; research methodology; and contemporary trends (critical, sociocultural and inclusive perspectives, gender, ethnomathematics, social justice, outreach, digital environments and artificial intelligence). Each topic has notes with explanations and examples, a game, a practice quiz and references; there is also a glossary with a course map.'),
 'iime':dict(title='Introduction to Research in Mathematics Education',tag='Mathematics education',level='An education course, not a mathematics course · With example articles',by='Arilín Haro',
   intro='A course for getting started in mathematics education research. It covers what the field is, its research lines and where it is published, types of research, how to formulate research questions and answer them with a methodological design, how to do a literature review and how a research article is structured. Each topic has notes and a real article as an example, with a reading guide.'),
'aing':dict(title='Algebra for Engineering',tag='Algebra · Engineering',level='Algebra syllabus · Faculty of Engineering, UNAM',by='Arilín Haro',
   intro='An algebra course that follows the syllabus of the Faculty of Engineering at UNAM: trigonometry, real numbers, complex numbers, polynomials, systems of equations, and matrices with determinants. Each topic gathers the videos, notes and quizzes already on this page (Higher Algebra, Algebra for Physics and Analytic Geometry), plus new notes for the topics that were missing.',
   credits=['Syllabus: Faculty of Engineering, UNAM.','Videos, notes and quizzes come from the courses Higher Algebra I and II, Algebra for Physics and Analytic Geometry I; see the credits of each course.']),
 'latex':dict(title='LaTeX in Overleaf',tag='Tools',level='For anyone starting to write mathematics',by='Arilín Haro, Luis Jorge Sánchez Saldaña and Leonardo (Nekomath)',
   intro='More than a full course, this is a helping hand for anyone learning to write in LaTeX. The first two videos are a mini course with the basics for writing a nice-looking homework assignment; the rest explain each topic in more detail.',credits=[]),
}
d=[c for c in d if c['id']!='ed1']
if os.path.exists(P('extra_courses.json')):d+=json.load(open(P('extra_courses.json'),encoding='utf-8'))  # cursos sin fuente en raw/ (se editan a mano)
# Enlaces de Drive que ya no existen o no son públicos (revisados con el conector de Google Drive).
# Se eliminan de los cursos; ver enlaces_rotos.txt
BROKEN=set(l.strip() for l in open(P('enlaces_rotos.txt'),encoding='utf-8') if l.strip() and not l.startswith('#'))
def _ok(r):
    m=re.search(r'drive\.google\.com/file/d/([\w-]+)',r['u'])
    return not (m and m.group(1) in BROKEN)
def _renum(lst):
    cnt={}
    for r in lst:
        m=re.fullmatch(r'(.*\D) (\d+)',r['t'])
        if m:
            cnt[m.group(1)]=cnt.get(m.group(1),0)+1
            r['t']=f"{m.group(1)} {cnt[m.group(1)]}"
    return lst
REMOVED=0
for c in d:
    for u in c['units']:
        for t in u['topics']:
            n=len(t['res']); t['res']=_renum([r for r in t['res'] if _ok(r)]); REMOVED+=n-len(t['res'])
        for k in ('material','activities'):
            n=len(u[k]); u[k]=_renum([r for r in u[k] if _ok(r)]); REMOVED+=n-len(u[k])
print('enlaces eliminados:',REMOVED)
FIX={'Triángulo de Pasca':'Triángulo de Pascal','EJERCICIOS DE PRÁCTICA':'Ejercicios de práctica','Cuest1':'Cuestionario 1','Cuest2':'Cuestionario 2','notas':'Más notas','ejercicios':'Más ejercicios','Acvt. Geogebra':'GeoGebra','+Ejercicios':'Más ejercicios'}
for c in d:
    for u in c['units']:
        for r in [r for t in u['topics'] for r in t['res']]+u['material']+u['activities']:
            r['t']=FIX.get(r['t'],r['t'])
# Notas de los videos (../notas/notas.json, ver ../notas/CONVENCIONES.md): se agregan como t['nb'] al tema
NB=json.load(open(P('../notas/notas.json'),encoding='utf-8')) if os.path.exists(P('../notas/notas.json')) else []
NB_USADAS=0
# Cuestionarios propios (fuente/cuestionarios_evaluacion.json): se agregan como t['qz'] a los temas del curso Evaluación (5 preguntas por tema)
STUDY_COURSES=None  # None = todos los cursos con modo estudio
QZ=json.load(open(P('cuestionarios_evaluacion.json'),encoding='utf-8')) if os.path.exists(P('cuestionarios_evaluacion.json')) else {}
QZ_USADOS=0
out=[]
for c in d:
    m=META[c['id']]
    for e in NB:
        if e['curso']!=m['slug'] or c['id'] in ('ed1',):continue
        us=c['units']
        ts=[t for t in us[e['unidad']-1]['topics'] if t['title']==e['tema']] if e['unidad']<=len(us) else []
        if len(ts)!=1:raise SystemExit('notas.json: no encuentro el tema %r en %s unidad %d'%(e['tema'],e['curso'],e['unidad']))
        ruta='notas/%s/%s'%(e['curso'],e['slug'])
        for ext in ('html','pdf'):
            if not os.path.exists(P('../'+ruta+'.'+ext)):raise SystemExit('Falta '+ruta+'.'+ext)
        ts[0].setdefault('nb',[]).append({'video':e['video'],'src':ruta+'.html','pdf':ruta+'.pdf'})
        ts[0]['nb'].sort(key=lambda x:x['video']);NB_USADAS+=1
    GL=None
    if c['id']=='tfme':
        GL=json.load(open(P('glosario_fundamentos.json'),encoding='utf-8'))  # glosario y mapa del curso
        QZF=json.load(open(P('cuestionarios_fundamentos.json'),encoding='utf-8'))
        _n=0
        for u in c['units']:
            for t in u['topics']:
                if t['title'] in QZF:t['qz']=QZF[t['title']];_n+=1
        if _n!=len(QZF):raise SystemExit('cuestionarios_fundamentos.json: hay temas que no existen en el curso')
    if c['id']=='iime':
        GL=json.load(open(P('glosario_iime.json'),encoding='utf-8'))
        QZI=json.load(open(P('cuestionarios_iime.json'),encoding='utf-8'));_n=0
        for u in c['units']:
            for t in u['topics']:
                if t['title'] in QZI:t['qz']=QZI[t['title']];_n+=1
        if _n!=len(QZI):raise SystemExit('cuestionarios_iime.json: hay temas que no existen en el curso')
    if c['id']=='aing':
        QZA=json.load(open(P('cuestionarios_aing.json'),encoding='utf-8'));_n=0
        for u in c['units']:
            for t in u['topics']:
                if t['title'] in QZA:t['qz']=QZA[t['title']];_n+=1
        if _n!=len(QZA):raise SystemExit('cuestionarios_aing.json: hay temas que no existen en el curso')
    if c['id']=='eval':
        GL=json.load(open(P('glosario_evaluacion.json'),encoding='utf-8'))  # glosario y mapa del curso
        for u in c['units']:
            for t in u['topics']:
                if t['title'] in QZ:t['qz']=QZ[t['title']];QZ_USADOS+=1
        if QZ_USADOS!=len(QZ):raise SystemExit('cuestionarios_evaluacion.json: hay temas que no existen en el curso')
    # juegos (sopa de letras y crucigrama) por tema
    import juegos as _jg, juegos_preg as _jp
    _J=json.load(open(P('juegos_src.json'),encoding='utf-8')) if os.path.exists(P('juegos_src.json')) else {}
    _jc=_J.get(c['id'],{});_nj=0
    for u in c['units']:
        for t in u['topics']:
            if t['title'] in _jc:
                t['gm']=_jg.juego([tuple(x) for x in _jc[t['title']]],1000+_nj,_jp.P[c['id']][t['title']]);_nj+=1
    if _nj!=len(_jc):raise SystemExit('juegos_src.json: hay temas que no existen en el curso '+c['id'])
    import juegos2_src as _j2
    _g2=_j2.G2.get(c['id'],{});_n2=0
    for u in c['units']:
        for t in u['topics']:
            if t['title'] in _g2 and 'gm' not in t:
                t['gm']=_jg.nuevo(_g2[t['title']],2000+_n2);_n2+=1
    if _n2!=len(_g2):raise SystemExit('juegos2_src.py: temas que no existen en el curso '+c['id'])
    _tot=sum(len(u['topics']) for u in c['units']);_con=sum(1 for u in c['units'] for t in u['topics'] if 'gm' in t)
    print('juegos',c['id'],_con,'/',_tot)
    units=[]
    for u in c['units']:
        notes=[md(n) for n in u['notes'] if not (c['id']=='ed1')]
        auto=[]
        if c['id']=='as1':
            n=len(units)+1;ruta='recursos/autoevaluacion-algebra-superior-1/unidad-%d/U%d_'%(n,n)
            for f,lab,k in (('1_Guia','Autoevaluación: guía','a'),('2_Ejercicios','Autoevaluación: ejercicios','e'),('3_Respuestas','Autoevaluación: respuestas','q')):
                if not os.path.exists(P('../'+ruta+f+'.pdf')):raise SystemExit('Falta '+ruta+f+'.pdf')
                auto.append({'t':lab,'u':ruta+f+'.pdf','k':k})
        ex=[]
        if c['id'] in ('ga1','aing','as2','as1','afc','grupos'):
            n=len(units)+1;carpeta={'ga1':'geometria-analitica-1','aing':'algebra-ingenieria','as2':'algebra-superior-2','as1':'algebra-superior-1','afc':'algebra-fisica','grupos':'teoria-de-grupos'}[c['id']];ruta='examenes/%s/unidad-%d-'%(carpeta,n)
            for f,lab,k in (('examen','Examen de la unidad','ex'),('respuestas','Respuestas del examen','rs')):
                for ext in ('html','pdf'):
                    if not os.path.exists(P('../'+ruta+f+'.'+ext)):raise SystemExit('Falta '+ruta+f+'.'+ext+' (python3 examenes/construir.py '+carpeta+')')
                ex.append({'t':lab,'k':k,'src':ruta+f+'.html','pdf':ruta+f+'.pdf'})
            for ext in ('html','pdf'):
                if not os.path.exists(P('../examenes/guia-colores-taxonomia-math.'+ext)):raise SystemExit('Falta examenes/guia-colores-taxonomia-math.'+ext+' (python3 examenes/guia-colores.py)')
            ex.append({'t':'Guía de colores','k':'gc','src':'examenes/guia-colores-taxonomia-math.html','pdf':'examenes/guia-colores-taxonomia-math.pdf'})
        units.append({'title':re.sub(r'^Unidad \d+\.\s*','',u['title']),'topics':u['topics'],'mat':u['material'],'act':u['activities'],'notes':notes,'auto':auto,**({'ex':ex} if ex else {})})
    out.append({'id':m['slug'],'title':TITLES.get(c['id'],c['title']),'area':m['area'],'ico':m['ico'],'tag':m['tag'],'level':m['level'],'by':m['by'],
      'study':True,'intro':m['intro'],'video':c['video'],'src':m['src'],'credits':m.get('credits') or [md(x) for x in c['credits']],'units':units,'en':EN[c['id']],**({'gl':GL} if GL else {})})
js=json.dumps(out,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
img='data:image/webp;base64,'+base64.b64encode(open(P('retrato.webp'),'rb').read()).decode()
t=open(P('template.html'),encoding='utf-8').read()
t=t.replace('__DATA__',js).replace('__RETRATO__',img)
import sys; sys.path.insert(0,HERE)
from tr_en import TR
a=t.index('<main data-lang="es" lang="es">');b=t.index('</main>',a)+7
es=t[a:b]
en=es.replace('<main data-lang="es" lang="es">','<main data-lang="en" lang="en" hidden>')
en=re.sub(r'\bid="([^"]+)"',lambda m:f'id="{m.group(1)}-en"',en)
def sub_text(m):
    pre,txt,post=m.group(1),m.group(2),m.group(3)
    k=txt.strip()
    if k in TR: return pre+txt.replace(k,TR[k])+post
    return m.group(0)
en=re.sub(r'(>)([^<>]+)(<)',sub_text,en)
def sub_attr(m):
    v=m.group(2); return m.group(1)+'="'+TR.get(v,v)+'"'
en=re.sub(r'\b(alt|aria-label|placeholder)="([^"]*)"',sub_attr,en)
en=en.replace('Materials to <em>teaching</em>','Materials to <em>teach</em>').replace('href="https://museoarilinsmath.com/prensa"','href="https://museoarilinsmath.com/en/prensa"')
for x,y in [('Clases de GeoGebra','GeoGebra lessons'),('Actividades de Geometría Analítica','Analytic Geometry activities'),('Matemáticas con Python','Mathematics with Python'),('Finanzas con propósito','Finance with Purpose')]:
    en=en.replace('&nbsp;/&nbsp; '+x,'&nbsp;/&nbsp; '+y)
t=t[:b]+'\n'+en+t[b:]
open(P('..','index.html'),'w',encoding='utf-8').write(t)
tot=lambda k:sum(1 for c in out for u in c['units'] for tp in u['topics'] for r in tp['res'] if r['k']==k)
print(len(t), 'videos',tot('v'),'notas',tot('n'),'cuest',tot('q'))
