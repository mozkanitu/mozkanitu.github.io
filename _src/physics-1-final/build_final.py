#!/usr/bin/env python3
"""Build the FIZ 101 final exam (multiple choice, one paper per group) from a private data file.

Usage
  python3 build_final.py --data FILE.py --out DIR [--date TEXT] [--duration TEXT] [--png]
  python3 build_final.py --data FILE.py --check

The questions are NOT in this repository: FILE.py lives in the gitignored _private/ folder
(_private/physics-1-final/final_data.py) and must never be committed, and neither must the PDFs.

Output, in DIR
  FIZ101_final_<G>.pdf          the exam paper of group G (one per group: cover with the answer table,
                                then the questions)
  FIZ101_final_instructor.pdf   the answer keys of all groups, then every question in every group with
                                its answer, solution and the mistake behind each wrong choice

Data: a Python file that defines EXAM, a dict with
  groups      list of group names, e.g. ["A", "B"]
  rules       optional: the list of rules printed on the cover (LaTeX; @@N@@ is the number of questions)
  newpage_before  optional: numbers of the questions that start a new page in the papers, e.g. [3, 6, 9]
              (the free space of each page is shared out between its questions, as room to work)
  questions   list of questions, each a dict with
    id        short name
    topic     topic number on the course page
    section   the section of the lecture notes it is based on
    kind      "numerical" | "symbolic" | "conceptual"
    figure    "" or a complete tikzpicture environment (optional; a group can have its own)
    layout    "right" (default: text left, figure right) or "below"
    groups    {group name: version}, each version a dict with
      stem      LaTeX text of the question
      choices   five [LaTeX, note] pairs: the right answer FIRST (note: how it comes out), then four
                wrong ones (note: the mistake that leads to each)
      order     the order in which the choices are printed: a permutation of 0..4, where 0 is the
                right answer, e.g. [3, 0, 4, 1, 2] prints it as (B)
      solution  short worked solution, LaTeX
      figure    optional: replaces the question's figure in this group
--check also reports where the right answers fall, and warns when a question has the right answer
at the same letter in two groups.

Needs pdflatex and latexmk; the style comes from ../physics-1-notes/fiz101notes.sty.
"""
import argparse, os, re, runpy, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, '..', 'physics-1-notes'))
KINDS = ('numerical', 'symbolic', 'conceptual')
LET = 'ABCDE'

PREAMBLE = r"""\documentclass[11pt,a4paper]{article}
\usepackage{fiz101notes}
\usepackage{needspace}
\usepackage{tabularx}
\usetikzlibrary{shadings}
\geometry{top=24mm,bottom=24mm,left=24mm,right=24mm}
\makeatletter
\titleformat{\section}{\normalfont\Large\bfseries\color{fzboard}\raggedright}{\thesection}{0.8em}{}
\hypersetup{pdftitle={@@PDFTITLE@@},pdfauthor={Mehmet \"Ozkan}}
\fancyhead[L]{\small\sffamily\color{fzmuted}FIZ 101 \textperiodcentered\ Final exam}
\fancyhead[R]{\small\sffamily\color{fzmuted}@@HEADR@@}
\fancypagestyle{plain}{\fancyhf{}\fancyfoot[C]{\small\sffamily\thepage}%
  \fancyfoot[R]{\small\sffamily\color{fzmuted}@@HEADR@@}\renewcommand{\headrulewidth}{0pt}}
\fancyfoot[R]{\small\sffamily\color{fzmuted}@@HEADR@@}
% Title box: #1 title, #2 line under it, #3 what stands at the right (the group letter)
\newcommand{\examtitle}[3]{%
  \thispagestyle{plain}%
  \begin{tcolorbox}[enhanced,colback=fzboard,colframe=fzboard,coltext=white,arc=2mm,boxrule=0pt,
      left=7mm,right=7mm,top=5mm,bottom=5mm,borderline south={2.5pt}{0pt}{fzyellow}]
    \begin{minipage}[c]{0.74\linewidth}
    {\small\sffamily FIZ 101 \textperiodcentered\ Physics I: Mechanics \textperiodcentered\ Fall 2026}\par\vspace{2.5mm}
    {\sffamily\bfseries\LARGE\raggedright #1\par}\vspace{2.5mm}
    {\small\sffamily #2}
    \end{minipage}\hfill
    \begin{minipage}[c]{0.22\linewidth}\raggedleft #3\end{minipage}
  \end{tcolorbox}\vspace{1mm}}
\newcommand{\groupmark}[1]{{\small\sffamily Group}\par\vspace{0.5mm}{\sffamily\bfseries\fontsize{38}{38}\selectfont\color{fzyellow}#1}}
% Figure styles (the same as in the weekly notes and the midterm pool).
\tikzset{
  vec/.style={->,very thick,fzvec}, sum/.style={->,very thick,fzcomp},
  force/.style={->,very thick,fzcomp}, velo/.style={->,very thick,fzvec},
  accel/.style={->,very thick,fzaux}, disp/.style={->,very thick,fzvec},
  comp/.style={->,thick,dashed,fzcomp!80}, dim/.style={<->,fzgray!90!black},
  track/.style={very thick,fzboard},
  ground/.style={pattern=north east lines,pattern color=fzgray,draw=none},
  axis/.style={->,thin,fzgray!90!black},
  body/.style={fill=fzvec!22}, outline/.style={draw=fzvec!70!black},
  rotaxis/.style={fzaux,thick,dash pattern=on 5pt off 2pt on 1pt off 2pt},
}
% Questions
\newcounter{prob}
\newcommand{\plabel}{{\sffamily\bfseries\color{fzboard}\theprob.}\enspace\ignorespaces}
\newenvironment{problem}{\par\needspace{6\baselineskip}\refstepcounter{prob}%
  \tcolorbox[blank,before skip=1.25em plus 0.5em,after skip=0.5em]}{\endtcolorbox}
\newenvironment{probfig}{\par\nopagebreak\begin{center}\vspace{-0.4em}}{\vspace{-0.6em}\end{center}}
% Five choices: one row, rows of three or two, or one per line, whichever fits the longest choice.
\newlength\pc@w \newlength\pc@max \newlength\pc@col
\newcommand\pc@m[1]{\settowidth\pc@w{#1}\ifdim\pc@w>\pc@max\global\pc@max\pc@w\fi}
\newcommand\pc@i[2]{\makebox[\pc@col][l]{\textsf{\small(#1)}\hspace{0.5em}#2}}
\newcommand{\choices}[5]{\par\nopagebreak\vspace{0.3em}{\setlength\parskip{0.6em}%
  \global\pc@max=0pt\pc@m{#1}\pc@m{#2}\pc@m{#3}\pc@m{#4}\pc@m{#5}%
  \global\advance\pc@max by 2.6em\relax
  \ifdim\pc@max<0.2\linewidth
    \setlength\pc@col{0.2\linewidth}%
    \noindent\pc@i{A}{#1}\pc@i{B}{#2}\pc@i{C}{#3}\pc@i{D}{#4}\pc@i{E}{#5}\par
  \else\ifdim\pc@max<0.3333\linewidth
    \setlength\pc@col{0.3333\linewidth}%
    \noindent\pc@i{A}{#1}\pc@i{B}{#2}\pc@i{C}{#3}\par\nopagebreak
    \noindent\pc@i{D}{#4}\pc@i{E}{#5}\par
  \else\ifdim\pc@max<0.5\linewidth
    \setlength\pc@col{0.5\linewidth}%
    \noindent\pc@i{A}{#1}\pc@i{B}{#2}\par\nopagebreak
    \noindent\pc@i{C}{#3}\pc@i{D}{#4}\par\nopagebreak
    \noindent\pc@i{E}{#5}\par
  \else
    \begin{enumerate}[label=\textsf{\small(\Alph*)},leftmargin=2.4em,itemsep=0.1em,parsep=0pt,topsep=0.1em]
    \item #1 \item #2 \item #3 \item #4 \item #5
    \end{enumerate}
  \fi\fi\fi}}
% The answer table on the cover: ten rows of five circles, in two blocks.
\newcommand{\answertable}[1]{%
  \begin{tikzpicture}[x=8.6mm,y=7.6mm,font=\sffamily\small]
    \foreach \q in {1,...,#1} {
      \pgfmathtruncatemacro\col{(\q-1)/5}
      \pgfmathtruncatemacro\row{\q-5*\col}
      \node[anchor=east,text=fzboard] at (7.4*\col+0.35,-\row) {\bfseries\q.};
      \foreach \l [count=\i] in {A,B,C,D,E}
        \node[draw=fzboard,circle,inner sep=0pt,minimum size=5.6mm,text=fzmuted] at (7.4*\col+\i,-\row) {\footnotesize\l};
    }
  \end{tikzpicture}}
% Instructor notes under a question
\newtcolorbox{instr}{enhanced,breakable,colback=fzpaper,colframe=fzpaper,arc=1.5mm,boxrule=0pt,
  left=3mm,right=3mm,top=1.5mm,bottom=1.5mm,fontupper=\small,borderline west={2pt}{0pt}{fzlink}}
\newcommand{\grouptag}[1]{\par\medskip\needspace{8\baselineskip}%
  {\sffamily\bfseries\small\color{white}\colorbox{fzboard}{\strut\ Group #1\ }}\par\nopagebreak}
\makeatother
\begin{document}
"""

COVER = r"""\examtitle{Final exam}{@@SUB@@}{\groupmark{@@G@@}}

{\renewcommand{\arraystretch}{2.1}\noindent
\begin{tabularx}{\linewidth}{@{}l@{\hspace{3mm}}X@{\hspace{8mm}}l@{\hspace{3mm}}X@{}}
  {\sffamily\small Name and surname} & \hrulefill & {\sffamily\small Student number} & \hrulefill \\
  {\sffamily\small Signature} & \hrulefill & &
\end{tabularx}}

\medskip
\begin{itemize}[leftmargin=1.4em,itemsep=0.15em]
@@RULES@@
\end{itemize}

\begin{center}
\vspace{1mm}
\answertable{@@N@@}
\end{center}
\vspace{1mm}
{\color{fzrule}\hrule height 0.6pt}
"""


# The rules on the cover; the data file can replace them with its own list, EXAM["rules"].
RULES = [
    r"The exam has @@N@@ multiple-choice questions. Each question has five choices, and exactly one of "
    r"them is correct.",
    r"Mark your answer to each question in the table below, by filling in one circle.",
    r"No calculators are allowed, and none are needed: the numbers are chosen so that the arithmetic "
    r"can be done by hand.",
]


def load(path):
    d = runpy.run_path(path)
    if 'EXAM' not in d:
        sys.exit('%s does not define EXAM' % path)
    return d['EXAM']


def norm(s):
    return re.sub(r'\s+', '', s)


def letter(v):
    return LET[v['order'].index(0)]


def validate(exam):
    errs, warns = [], []
    groups = exam.get('groups') or []
    if not groups:
        errs.append('no groups')
    qs = exam.get('questions') or []
    for n, q in enumerate(qs, 1):
        w = 'question %d (%s)' % (n, q.get('id', '?'))
        for k in ('id', 'topic', 'section', 'kind', 'groups'):
            if k not in q:
                errs.append('%s: missing "%s"' % (w, k))
        if q.get('kind') not in KINDS:
            errs.append('%s: kind must be one of %s' % (w, KINDS))
        if q.get('layout', 'right') not in ('right', 'below'):
            errs.append('%s: layout must be "right" or "below"' % w)
        stems = set()
        for g in groups:
            v = q.get('groups', {}).get(g)
            gw = '%s group %s' % (w, g)
            if v is None:
                errs.append('%s: missing' % gw)
                continue
            for k in ('stem', 'choices', 'order', 'solution'):
                if k not in v:
                    errs.append('%s: missing "%s"' % (gw, k))
            if 'choices' not in v or 'order' not in v:
                continue
            ch = v['choices']
            if len(ch) != 5 or any(len(c) != 2 for c in ch):
                errs.append('%s: needs five [text, note] choices' % gw)
            elif len(set(norm(c[0]) for c in ch)) != 5:
                errs.append('%s: two choices are the same' % gw)
            if sorted(v['order']) != [0, 1, 2, 3, 4]:
                errs.append('%s: order must be a permutation of 0..4' % gw)
            fig = v.get('figure', q.get('figure', ''))
            if fig and '\\begin{tikzpicture}' not in fig:
                errs.append('%s: figure must be a tikzpicture environment' % gw)
            stems.add(norm(v.get('stem', '')))
        if len(groups) > 1 and len(stems) == 1 and q.get('kind') == 'numerical':
            warns.append('%s: numerical question with the same text in every group' % w)
        try:
            lets = [letter(q['groups'][g]) for g in groups]
            if len(set(lets)) < len(lets):
                warns.append('%s: the right answer is at the same letter in two groups (%s)' % (w, ''.join(lets)))
        except Exception:
            pass
    return errs, warns


def question_tex(q, g, mark=False):
    v = q['groups'][g]
    fig = v.get('figure', q.get('figure', '')).strip()
    out = []
    if fig and q.get('layout', 'right') == 'right':
        out.append('\\begin{minipage}[t]{0.62\\linewidth}\\vspace{0pt}\n\\plabel %s\n\\end{minipage}\\hfill'
                   '\\begin{minipage}[t]{0.35\\linewidth}\\vspace{0pt}\\centering\n%s\n\\end{minipage}\\par'
                   % (v['stem'].strip(), fig))
    else:
        out.append('\\plabel ' + v['stem'].strip())
        if fig:
            out.append('\\begin{probfig}\n%s\n\\end{probfig}' % fig)
    shown = [v['choices'][i][0] for i in v['order']]
    if mark:
        k = v['order'].index(0)
        shown[k] = '\\fcolorbox{fzlink}{white}{%s}' % shown[k]
    out.append('\\choices' + ''.join('{%s}' % c for c in shown))
    return '\n'.join(out)


def preamble(title, headr):
    return PREAMBLE.replace('@@PDFTITLE@@', title).replace('@@HEADR@@', headr)


def paper_tex(exam, g, date='', duration=''):
    qs = exam['questions']
    sub = [x for x in (date, duration) if x] + ['Mehmet \\"Ozkan, Istanbul Technical University']
    body = [preamble('FIZ 101 Physics I: Mechanics -- Final exam, group %s' % g, 'Group %s' % g)]
    rules = '\n'.join('  \\item ' + r for r in exam.get('rules', RULES))
    body.append(COVER.replace('@@RULES@@', rules).replace('@@SUB@@', ' \\textperiodcentered\\ '.join(sub))
                .replace('@@G@@', g).replace('@@N@@', str(len(qs))))
    for n, q in enumerate(qs, 1):
        if n in exam.get('newpage_before', []):
            body.append('\\clearpage')
        body.append('%% ---- question %d (%s), group %s ----' % (n, q['id'], g))
        body.append('\\begin{problem}\n%s\n\\end{problem}' % question_tex(q, g))
        body.append('\\par\\vspace{0pt plus 1fill}')   # the free space of a page is shared out as room to work
    body.append('\\end{document}\n')
    return '\n'.join(body)


def instructor_tex(exam, date='', duration=''):
    qs, groups = exam['questions'], exam['groups']
    body = [preamble('FIZ 101 Physics I: Mechanics -- Final exam, instructor copy', 'Instructor copy')]
    body.append('\\examtitle{Final exam: instructor copy}{Private: answer keys, solutions and the mistake '
                'behind each wrong choice}{}\n')
    body.append('This copy is for the instructor only; do not publish it. The %d questions are the same in '
                'every group, but each group has its own numbers or its own version of the set-up, and the '
                'choices are in a different order. The right choice is framed.%s\n'
                % (len(qs), (' Exam: ' + ', '.join(x for x in (date, duration) if x) + '.') if (date or duration) else ''))
    body.append('\\section*{Answer keys}\n\\begin{center}\\renewcommand{\\arraystretch}{1.25}\\sffamily\n'
                '\\begin{tabular}{l' + 'c' * len(qs) + '}\n\\toprule\nQuestion & '
                + ' & '.join(str(n) for n in range(1, len(qs) + 1)) + ' \\\\\n\\midrule')
    for g in groups:
        body.append('Group %s & ' % g + ' & '.join('\\textbf{%s}' % letter(q['groups'][g]) for q in qs) + ' \\\\')
    body.append('\\bottomrule\n\\end{tabular}\\end{center}\n')
    body.append('\\begin{center}\\small\\renewcommand{\\arraystretch}{1.2}\n'
                '\\begin{tabularx}{\\linewidth}{@{}r >{\\raggedright\\arraybackslash}X '
                + ' '.join('l' for _ in groups) + '@{}}\n\\toprule\n & Topic and section of the notes & '
                + ' & '.join('Group %s' % g for g in groups) + ' \\\\\n\\midrule')
    for n, q in enumerate(qs, 1):
        body.append('%d & %s & ' % (n, '%d \\textperiodcentered\\ %s' % (q['topic'], q['section']))
                    + ' & '.join('(%s) %s' % (letter(q['groups'][g]), q['groups'][g]['choices'][0][0]) for g in groups)
                    + ' \\\\[2.2ex]')
    body.append('\\bottomrule\n\\end{tabularx}\\end{center}\n\\clearpage')
    for n, q in enumerate(qs, 1):
        body.append('\n\\needspace{16\\baselineskip}\n\\section*{Question %d \\textperiodcentered\\ %s}\n'
                    '{\\small\\color{fzmuted}Topic %d \\textperiodcentered\\ notes: %s \\textperiodcentered\\ %s}\\par'
                    % (n, q.get('title', q['id']), q['topic'], q['section'], q['kind']))
        for g in groups:
            v = q['groups'][g]
            body.append('%% ---- question %d (%s), group %s ----' % (n, q['id'], g))
            body.append('\\grouptag{%s}\\setcounter{prob}{%d}' % (g, n - 1))
            body.append('\\begin{problem}\n%s\n\\end{problem}' % question_tex(q, g, mark=True))
            notes = []
            for k, i in enumerate(v['order']):
                notes.append('(%s) %s' % (LET[k], ('\\textbf{right}: ' if i == 0 else '') + v['choices'][i][1]))
            body.append('\\begin{instr}\n\\textbf{Answer:} (%s) %s\\par\\vspace{0.6ex}\n\\textbf{Solution.} %s\\par\n'
                        '\\textbf{Choices.} %s.\n\\end{instr}'
                        % (letter(v), v['choices'][0][0], v['solution'].strip(), '; '.join(notes)))
    body.append('\\end{document}\n')
    return '\n'.join(body)


def compile_tex(tex, out_pdf, png=False):
    tmp = tempfile.mkdtemp(prefix='final-')
    try:
        with open(os.path.join(tmp, 'exam.tex'), 'w', encoding='utf-8') as fh:
            fh.write(tex)
        env = dict(os.environ, TEXINPUTS=NOTES + ':')
        r = subprocess.run(['latexmk', '-pdf', '-interaction=nonstopmode', '-halt-on-error', 'exam.tex'],
                           cwd=tmp, env=env, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        logf = os.path.join(tmp, 'exam.log')
        log = open(logf, encoding='latin-1').read() if os.path.exists(logf) else ''
        tl = tex.splitlines()

        def owner(ln):
            o = [x for x in tl[:ln] if x.startswith('% ---- question')]
            return (', ' + o[-1][7:-5]) if o else ''
        if r.returncode != 0 or not os.path.exists(os.path.join(tmp, 'exam.pdf')):
            print('%s: LaTeX failed:' % out_pdf)
            lines = log.splitlines()
            for i, l in enumerate(lines):
                if l.startswith('!'):
                    print('\n'.join(lines[i:i + 8]))
                    m = re.search(r'l\.(\d+)', '\n'.join(lines[i:i + 12]))
                    if m:
                        print('  in the generated file at line %s%s' % (m.group(1), owner(int(m.group(1)))))
                    break
            return False
        os.makedirs(os.path.dirname(os.path.abspath(out_pdf)), exist_ok=True)
        shutil.copy(os.path.join(tmp, 'exam.pdf'), out_pdf)
        over = re.findall(r'Overfull \\hbox \(([\d.]+)pt too wide\)[^\n]*lines? (\d+)', log)
        pages = re.search(r'Output written on exam.pdf \((\d+) page', log)
        print('%s: %s pages, %d overfull boxes, %d undefined references'
              % (out_pdf, pages.group(1) if pages else '?', len(over), len(re.findall(r'undefined', log))))
        for pt, ln in over[:20]:
            print('  overfull by %spt at line %s%s' % (pt, ln, owner(int(ln))))
        if png:
            base = os.path.splitext(out_pdf)[0]
            subprocess.run(['pdftoppm', '-r', '100', '-png', out_pdf, base], check=True)
            print('  page images: %s-*.png' % base)
        return True
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--data', required=True, help='the private data file (Python, defines EXAM)')
    ap.add_argument('--out', help='output folder (keep it inside _private/)')
    ap.add_argument('--date', default='', help='printed on the cover, e.g. "Tuesday 12 January 2027, 14:30"')
    ap.add_argument('--duration', default='', help='printed on the cover, e.g. "100 minutes"')
    ap.add_argument('--png', action='store_true', help='also render every page as a PNG image')
    ap.add_argument('--tex', action='store_true', help='also keep the generated LaTeX next to each PDF')
    ap.add_argument('--check', action='store_true', help='only validate the data')
    a = ap.parse_args()
    exam = load(a.data)
    errs, warns = validate(exam)
    for w in warns:
        print('warning:', w)
    for e in errs:
        print('error:', e)
    if a.check or errs:
        qs = exam.get('questions', [])
        kinds = {}
        for q in qs:
            kinds[q.get('kind')] = kinds.get(q.get('kind'), 0) + 1
        print('%d questions %s; %d errors, %d warnings' % (len(qs), kinds, len(errs), len(warns)))
        if not errs:
            for g in exam['groups']:
                key = ''.join(letter(q['groups'][g]) for q in qs)
                print('group %s key: %s   (%s)' % (g, key, ' '.join('%s:%d' % (l, key.count(l)) for l in LET)))
        sys.exit(1 if errs else 0)
    if not a.out:
        sys.exit('--out is needed to build')
    ok = True
    jobs = [('FIZ101_final_%s.pdf' % g, paper_tex(exam, g, a.date, a.duration)) for g in exam['groups']]
    jobs.append(('FIZ101_final_instructor.pdf', instructor_tex(exam, a.date, a.duration)))
    os.makedirs(a.out, exist_ok=True)
    for name, tex in jobs:
        out = os.path.join(a.out, name)
        if a.tex:
            with open(os.path.splitext(out)[0] + '.tex', 'w', encoding='utf-8') as fh:
                fh.write(tex)
        ok = compile_tex(tex, out, a.png) and ok
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
