#!/usr/bin/env python3
"""Build the FIZ 101 final exam package from a private data file, in the format of the midterm.

Usage
  python3 build_final.py --data FILE.py --out DIR [--class-list FILE.csv] [--date TEXT]
                         [--duration TEXT] [--instructor] [--png] [--tex]
  python3 build_final.py --data FILE.py --check

The questions are NOT in this repository: FILE.py lives in the gitignored _private/ folder
(_private/physics-1-final/final_data.py), and so does the class list. Neither they nor the PDFs may
ever be committed.

Output, in DIR
  FIZ101_final_group_<G>.pdf    the question booklet of group G: cover page, then the questions with
                                space for working
  FIZ101_final_answer_sheet.pdf one page, the same for every group: name, student number and group with
                                bubbles, one row of bubbles per question, corner squares for scanning.
                                Every bubble is where it was on the midterm's sheet (rows 1-10 there),
                                so the midterm's reader needs only the number of questions and
                                groups changed.
  FIZ101_final_signatures.pdf   with --class-list: the signature sheet. The CSV has the columns
                                student_number,name (UTF-8), in the order to print
  FIZ101_final_instructor.pdf   with --instructor: the answer keys of all groups, then every question
                                in every group with its answer, solution and the mistake behind each
                                wrong choice

Data: a Python file that defines EXAM, a dict with
  groups      list of group names, e.g. ["A", "B"]
  pages       the questions on each page after the cover, e.g. [[1, 2], [3, 4]]
  topics      {topic number: title}, for the table on the cover
  cover_note  optional: a sentence added to the instruction about values and calculators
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
Every question carries the same number of points, 100 in all; a wrong answer costs nothing.
--check also reports where the right answers fall, and warns when a question has the right answer
at the same letter in two groups.

Needs pdflatex and latexmk; the style comes from ../physics-1-notes/fiz101notes.sty.
"""
import argparse, concurrent.futures, csv, os, re, runpy, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.normpath(os.path.join(HERE, '..', 'physics-1-notes'))
KINDS = ('numerical', 'symbolic', 'conceptual')
LET = 'ABCDE'

PREAMBLE = r"""\documentclass[11pt,a4paper]{article}
\usepackage{fiz101notes}
\usepackage{needspace}
\usepackage{tabularx}
\usepackage{longtable,lastpage,colortbl}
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
\newenvironment{bookproblem}{\par\refstepcounter{prob}%
  \tcolorbox[blank,before skip=0pt,after skip=0pt]}{\endtcolorbox}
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
% Boxes on the cover, and the rule between two questions of a page (as in the midterm)
\newcommand\digitboxes[1]{\begin{tikzpicture}[x=1mm,y=1mm]
  \foreach \i in {1,...,#1} \draw[fzboard,line width=0.5pt] ({(\i-1)*7.5},0) rectangle ++(6.5,8);
  \end{tikzpicture}}
\newcommand\field[2]{\begin{tikzpicture}[x=1mm,y=1mm]
  \draw[fzboard,line width=0.5pt] (0,0) rectangle (#1,10);
  \node[anchor=north west,inner sep=1.2mm,font=\scriptsize\sffamily,text=fzmuted] at (0,10) {#2};
  \end{tikzpicture}}
\newcommand\gap{\par\vfill\noindent{\color{fzrule}\rule{\linewidth}{0.4pt}}\par\vspace{0.8em}}
% Instructor notes under a question
\newtcolorbox{instr}{enhanced,breakable,colback=fzpaper,colframe=fzpaper,arc=1.5mm,boxrule=0pt,
  left=3mm,right=3mm,top=1.5mm,bottom=1.5mm,fontupper=\small,borderline west={2pt}{0pt}{fzlink}}
\newcommand{\grouptag}[1]{\par\medskip\needspace{8\baselineskip}%
  {\sffamily\bfseries\small\color{white}\colorbox{fzboard}{\strut\ Group #1\ }}\par\nopagebreak}
\makeatother
\begin{document}
"""

# Page style of the booklets and the signature sheet: #1 left head, #2 right head, #3 foot.
PAPER_HEAD = r"""\newgeometry{top=24mm,bottom=22mm,left=20mm,right=20mm,headheight=14pt,headsep=8mm}
\setlength\headwidth{\textwidth}
\colorlet{fzgray}{black!62}   % darker than in the notes: the labels must survive a black-and-white copy
\pagestyle{fancy}\fancyhf{}\renewcommand{\headrulewidth}{0.4pt}
\fancyhead[L]{\small\sffamily\color{fzmuted}FIZ 101 \textperiodcentered\ Final exam@@DOTDATE@@}
\fancyhead[R]{\small\sffamily @@RIGHT@@\color{fzmuted}Page \thepage\ of \pageref*{LastPage}}
\fancyfoot[C]{\footnotesize\sffamily\color{fzmuted}@@FOOT@@}
"""

COVER = r"""\thispagestyle{empty}
\noindent\begin{minipage}[t]{0.70\linewidth}\vspace{0pt}
  {\sffamily\small\color{fzmuted}FIZ 101 \textperiodcentered\ Physics I: Mechanics \textperiodcentered\ Fall 2026\par}
  \vspace{2mm}
  {\sffamily\bfseries\LARGE\color{fzboard}Final exam\par}
  \vspace{2mm}
@@DATELINE@@  {\sffamily\small\color{fzmuted}Mehmet \"Ozkan \textperiodcentered\ Istanbul Technical University\par}
\end{minipage}\hfill
\begin{minipage}[t]{0.22\linewidth}\vspace{0pt}\raggedleft
  \begin{tikzpicture}[x=1mm,y=1mm]
    \draw[line width=1.6pt,fzboard] (0,0) rectangle (30,30);
    \node[font=\sffamily\small,text=fzmuted] at (15,25) {Group};
    \node[font=\sffamily\bfseries\fontsize{54}{54}\selectfont] at (15,11.5) {@@G@@};
  \end{tikzpicture}
\end{minipage}

\vspace{3mm}
{\color{fzyellow}\rule{\linewidth}{2.5pt}}

\vspace{6mm}
\noindent\field{110}{Name and surname}\hfill\field{56}{Signature}

\vspace{4mm}
\noindent{\sffamily\small\color{fzmuted}Student number}\par\vspace{1.5mm}
\noindent\digitboxes{9}

\vspace{8mm}
{\sffamily\bfseries\large\color{fzboard}Instructions\par}
\vspace{2mm}
\begin{enumerate}[leftmargin=1.6em,itemsep=0.55em,label=\textsf{\small\arabic*.}]
\item This booklet has \textbf{@@N@@ multiple-choice questions} on Topics @@TOPICS@@. Each has five choices,
  exactly one of which is right. Each question is worth @@EACH@@ points, 100 points in all.
  A wrong answer costs nothing.
\item \textbf{Mark your answers on the separate answer sheet.} Only the answer sheet is graded;
  answers circled in this booklet do not count. Use the space in this booklet for your working.
\item On the answer sheet, write your name and student number, mark the bubbles for your student
  number, and mark your \textbf{exam group, @@G@@}, which is printed at the top of every page of
  this booklet. A sheet without a group cannot be graded.
\item Use a pencil on the answer sheet, and rub out completely to change an answer.
\item No calculators, phones or notes. The numbers are chosen so that the arithmetic can be done by
  hand. @@NOTE@@
\item You have \textbf{@@DURATION@@}. At the end, hand in the answer sheet \emph{and} this booklet.
\end{enumerate}

\vspace{6mm}
{\sffamily\bfseries\large\color{fzboard}Questions by topic\par}
\vspace{2mm}
{\small
\begin{tabular}{@{}>{\sffamily}l l@{}}
\toprule
\multicolumn{1}{@{}l}{\sffamily Questions} & \sffamily Topic\\
\midrule
@@TOPICROWS@@\bottomrule
\end{tabular}\par}

\vfill
\begin{center}\sffamily\small\color{fzmuted}Do not turn the page until you are told to start.\end{center}
"""

# The answer sheet, in millimetres from the lower left corner of an A4 page. The corner squares, the
# student number, the group and the rows 1-10 are where they were on the midterm's sheet.
SHEET = r"""\thispagestyle{empty}\mbox{}
\begin{tikzpicture}[remember picture,overlay,x=1mm,y=1mm,shift={(current page.south west)},
    lab/.style={font=\scriptsize\sffamily,text=fzmuted,anchor=north west,inner sep=1.2mm},
    head/.style={font=\sffamily\bfseries\small,text=fzboard,anchor=base west,inner sep=0},
    bub/.style={draw=fzboard!70,line width=0.55pt,fill=white},
    bubtxt/.style={font=\fontsize{6.5}{6.5}\selectfont\sffamily,text=fzgray}]
  \foreach \x/\y in {10/10,194/10,10/281,194/281} \fill[black] (\x,\y) rectangle ++(6,6);
  \node[anchor=base west,inner sep=0,font=\sffamily\small,text=fzmuted] at (22,280) {FIZ 101 \textperiodcentered\ Physics I: Mechanics \textperiodcentered\ Fall 2026};
  \node[anchor=base west,inner sep=0,font=\sffamily\bfseries\Large,text=fzboard] at (22,270.5) {Final exam: answer sheet};
  \node[anchor=base east,inner sep=0,font=\sffamily\small] at (188,270.5) {@@DATE@@};
  \fill[fzyellow] (22,265) rectangle (188,266.2);
  \draw[fzboard,line width=0.5pt] (22,247) rectangle (128,259);
  \node[lab] at (22,259) {Name and surname};
  \draw[fzboard,line width=0.5pt] (134,247) rectangle (188,259);
  \node[lab] at (134,259) {Signature};
  \node[head] at (22,239) {Student number};
  \foreach \i in {0,...,8} {
    \draw[fzboard,line width=0.5pt] ({22+\i*8},228) rectangle ++(7,8.5);
    \foreach \d in {0,...,9} {
      \draw[bub] ({25.5+\i*8},{222-\d*5.2}) circle (2.1);
      \node[bubtxt] at ({25.5+\i*8},{222-\d*5.2}) {\d};
    }
  }
  \node[head] at (110,239) {Exam group};
  \foreach \g [count=\j from 0] in {@@GROUPS@@} {
    \draw[bub,line width=0.7pt] ({113+\j*10},232.2) circle (2.9);
    \node[font=\fontsize{8}{8}\selectfont\sffamily,text=fzgray] at ({113+\j*10},232.2) {\g};
  }
  \node[anchor=north west,font=\scriptsize\sffamily,inner sep=0,text width=76mm,align=flush left] at (110,226)
    {The group letter is printed at the top of every page of your booklet. A sheet without a group cannot be graded.};
  \node[head] at (110,206) {How to mark};
  \fill[black] (113,197) circle (2.6);
  \node[anchor=west,font=\scriptsize\sffamily] at (117,197) {Like this: fill the bubble completely};
  \foreach \k in {0,1,2,3} \draw[bub] ({113+\k*8},187) circle (2.6);
  \draw[black,line width=0.9pt] (111.6,187.2) -- (112.6,185.9) -- (114.6,188.6);
  \draw[black,line width=0.9pt] (119.3,185.3) -- (122.7,188.7) (119.3,188.7) -- (122.7,185.3);
  \fill[black] (129,187) circle (0.8);
  \fill[black] (137,187) -- ++(0,2.6) arc[start angle=90,end angle=270,radius=2.6] -- cycle;
  \node[anchor=west,font=\scriptsize\sffamily] at (142,187) {Not like this};
  \node[anchor=north west,font=\scriptsize\sffamily,text width=76mm,align=flush left,inner sep=0] at (110,181)
    {One bubble per question, in pencil. Rub out completely to change an answer.
     A question with two bubbles marked counts as blank.};
  \node[head] at (22,160) {Answers};
  \fill[fzrule] (22,157) rectangle (188,157.4);
  \foreach \L [count=\k from 0] in {A,B,C,D,E}
    \node[font=\scriptsize\sffamily\bfseries,text=fzmuted] at ({45+\k*11},150) {\L};
  \foreach \q in {1,...,@@N@@} {
    \pgfmathsetmacro\yy{142-(\q-1)*9-(\q>5?4:0)}
    \node[anchor=east,font=\sffamily\bfseries] at (36,\yy) {\q};
    \foreach \L [count=\k from 0] in {A,B,C,D,E} {
      \draw[bub] ({45+\k*11},\yy) circle (2.9);
      \node[font=\fontsize{8}{8}\selectfont\sffamily,text=fzgray] at ({45+\k*11},\yy) {\L};
    }
  }
  \draw[fzrule,line width=0.8pt] (110,148) -- (110,48);
  \node[head] at (120,149) {Before you hand in};
  \foreach \t [count=\k from 0] in {
      {My name is written and the sheet is signed.},
      {My student number is written, and its nine bubbles are marked.},
      {My exam group is marked.},
      {Each question has at most one bubble marked.}} {
    \draw[fzboard,line width=0.5pt] (120,{137-\k*13}) rectangle ++(4,4);
    \node[anchor=north west,font=\footnotesize\sffamily,inner sep=0,text width=58mm,align=flush left] at (128,{140.6-\k*13}) {\t};
  }
  \fill[fzpaper] (22,22) rectangle (188,40);
  \node[anchor=north west,font=\scriptsize\sffamily,text=fzmuted,inner sep=1.5mm] at (22,40) {For the instructor};
  \foreach \lbl [count=\k from 0] in {Right,Wrong,Blank} {
    \node[anchor=base west,font=\small\sffamily] at ({28+\k*38},27) {\lbl};
    \draw[fzboard,fill=white] ({44+\k*38},25) rectangle ++(14,8);
  }
  \node[anchor=base west,font=\small\sffamily\bfseries] at (142,27) {Score};
  \draw[fzboard,line width=0.8pt,fill=white] (156,25) rectangle ++(16,8);
  \node[anchor=base west,font=\small\sffamily] at (173,27) {/\,100};
\end{tikzpicture}
\end{document}
"""

SIGN = r"""{\sffamily\bfseries\LARGE\color{fzboard}Final exam: signature sheet\par}
\vspace{1mm}
{\sffamily\small\color{fzmuted}FIZ 101 \textperiodcentered\ Physics I: Mechanics \textperiodcentered\ Fall 2026 \textperiodcentered\ @@COUNT@@ students\par}
\vspace{2mm}
{\small Please sign next to your name. If your name is not on the list, write your student number
and name in an empty row at the end.\par}
@@DATELINE@@\vspace{4mm}
\arrayrulecolor{fzgray}
\setlength\LTpre{0pt}\setlength\LTpost{0pt}
\newcommand\signhead{\hline & \sffamily\bfseries\small Student number & \sffamily\bfseries\small Name and surname
  & \sffamily\bfseries\small Signature\rule[-1.5mm]{0pt}{6mm}\\ \hline}
\begin{longtable}{|>{\raggedleft\arraybackslash}p{8mm}|p{27mm}|p{66mm}|p{51mm}|}
\signhead\endfirsthead
\signhead\endhead
@@ROWS@@\end{longtable}
\end{document}
"""
EMPTY_ROWS = 4     # at the end of the signature sheet, for students who are not on the list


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
    if [n for pg in exam.get('pages', []) for n in pg] != list(range(1, len(qs) + 1)):
        errs.append('pages must list every question once, in order')
    if len(qs) and 100 % len(qs):
        errs.append('100 points cannot be shared equally among %d questions' % len(qs))
    for t in sorted(set(q.get('topic') for q in qs) - set(exam.get('topics', {}))):
        errs.append('topic %s has no title in "topics"' % t)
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
                   '\\begin{minipage}[t]{0.35\\linewidth}\\vspace{0pt}\\centering\n%s\n\\end{minipage}\\par\\vspace{0.4em}'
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


def fill(tex, **kw):
    for k, v in kw.items():
        tex = tex.replace('@@%s@@' % k, str(v))
    left = re.findall(r'@@\w+@@', tex)
    assert not left, 'not filled in: %s' % left
    return tex


def runs(ns):
    """[7, 7, 8] -> '7--8'; one number stays one number"""
    ns = sorted(set(ns))
    assert ns == list(range(ns[0], ns[-1] + 1)), 'numbers with a gap: %s' % ns
    return str(ns[0]) if len(ns) == 1 else '%d--%d' % (ns[0], ns[-1])


def paper_head(right, foot, date):
    return fill(PAPER_HEAD, RIGHT=right, FOOT=foot,
                DOTDATE=' \\textperiodcentered\\ ' + date if date else '')


def booklet_tex(exam, g, date='', duration='two hours'):
    qs = exam['questions']
    by_topic = {}
    for n, q in enumerate(qs, 1):
        by_topic.setdefault(q['topic'], []).append(n)
    rows = ''.join('%s & %d.\\ %s\\\\\n' % (runs(ns), t, exam['topics'][t]) for t, ns in by_topic.items())
    body = [preamble('FIZ 101 Physics I: Mechanics -- Final exam, group %s' % g, ''),
            paper_head('\\textbf{Group %s}\\quad ' % g,
                       'Mark your answers on the answer sheet. Use this booklet for your working.', date),
            fill(COVER, G=g, N=len(qs), EACH=100 // len(qs), TOPICS=runs(by_topic), TOPICROWS=rows,
                 DURATION=duration, NOTE=exam.get('cover_note', ''),
                 DATELINE='  {\\sffamily\\large %s\\par}\n  \\vspace{1mm}\n' % date if date else '')]
    for page in exam['pages']:
        body.append('\\clearpage')
        for k, n in enumerate(page):
            if k:
                body.append('\\gap')
            body.append('%% ---- question %d (%s), group %s ----' % (n, qs[n - 1]['id'], g))
            body.append('\\setcounter{prob}{%d}\\begin{bookproblem}\n%s\n\\end{bookproblem}'
                        % (n - 1, question_tex(qs[n - 1], g)))
        body.append('\\vfill')
    body.append('\\end{document}\n')
    return '\n'.join(body)


def sheet_tex(exam, date=''):
    assert len(exam['questions']) <= 10, 'the answer sheet has room for ten questions'
    return preamble('FIZ 101 Physics I: Mechanics -- Final exam, answer sheet', '') + fill(
        SHEET, DATE=date, GROUPS=','.join(exam['groups']), N=len(exam['questions']))


def tex_text(t):
    for a, b in (('\\', r'\textbackslash{}'), ('&', r'\&'), ('%', r'\%'), ('$', r'\$'), ('#', r'\#'), ('_', r'\_')):
        t = t.replace(a, b)
    return t


def signatures_tex(path, date=''):
    with open(path, encoding='utf-8-sig', newline='') as fh:
        students = list(csv.DictReader(fh))
    nums = [r['student_number'] for r in students]
    assert students and all(re.fullmatch(r'\d{9}', n) for n in nums), 'every student number must have 9 digits'
    assert len(set(nums)) == len(nums), 'a student number is on the list twice'
    end = '\\rule[-2.9mm]{0pt}{9.6mm}\\\\ \\hline\n'
    rows = ''.join('\\sffamily %d & \\sffamily %s & %s & %s' % (n, r['student_number'], tex_text(r['name'].strip()), end)
                   for n, r in enumerate(students, 1))
    rows += ''.join('\\sffamily\\textcolor{fzmuted}{%d} & & & %s' % (n, end)
                    for n in range(len(students) + 1, len(students) + EMPTY_ROWS + 1))
    return (preamble('FIZ 101 Physics I: Mechanics -- Final exam, signature sheet', '')
            + paper_head('Signature sheet\\quad ', '', date) + fill(SIGN, COUNT=len(students), ROWS=rows,
                   DATELINE='' if date else '\\vspace{3mm}{\\small\\sffamily Date: \\rule[-0.5mm]{50mm}{0.4pt}\\par}\n'))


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


def compile_tex(tex, out_pdf, png=False, say=print):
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
            say('%s: LaTeX failed:' % out_pdf)
            lines = log.splitlines()
            for i, l in enumerate(lines):
                if l.startswith('!'):
                    say('\n'.join(lines[i:i + 8]))
                    m = re.search(r'l\.(\d+)', '\n'.join(lines[i:i + 12]))
                    if m:
                        say('  in the generated file at line %s%s' % (m.group(1), owner(int(m.group(1)))))
                    break
            return False
        os.makedirs(os.path.dirname(os.path.abspath(out_pdf)), exist_ok=True)
        shutil.copy(os.path.join(tmp, 'exam.pdf'), out_pdf)
        over = re.findall(r'Overfull \\hbox \(([\d.]+)pt too wide\)[^\n]*lines? (\d+)', log)
        pages = re.search(r'Output written on exam.pdf \((\d+) page', log)
        say('%s: %s pages, %d overfull boxes, %d undefined references'
              % (out_pdf, pages.group(1) if pages else '?', len(over), len(re.findall(r'undefined', log))))
        for pt, ln in over[:20]:
            say('  overfull by %spt at line %s%s' % (pt, ln, owner(int(ln))))
        if png:
            base = os.path.splitext(out_pdf)[0]
            subprocess.run(['pdftoppm', '-r', '100', '-png', out_pdf, base], check=True)
            say('  page images: %s-*.png' % base)
        return True
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--data', required=True, help='the private data file (Python, defines EXAM)')
    ap.add_argument('--out', help='output folder (keep it inside _private/)')
    ap.add_argument('--date', default='', help='printed on the cover, e.g. "Tuesday 12 January 2027, 14:30"')
    ap.add_argument('--duration', default='two hours', help='printed on the cover (default: two hours)')
    ap.add_argument('--class-list', help='CSV with student_number,name: also build the signature sheet')
    ap.add_argument('--instructor', action='store_true', help='also build the instructor copy (keys, solutions)')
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
    jobs = [('FIZ101_final_group_%s.pdf' % g, booklet_tex(exam, g, a.date, a.duration)) for g in exam['groups']]
    jobs.append(('FIZ101_final_answer_sheet.pdf', sheet_tex(exam, a.date)))
    if a.class_list:
        jobs.append(('FIZ101_final_signatures.pdf', signatures_tex(a.class_list, a.date)))
    if a.instructor:
        jobs.append(('FIZ101_final_instructor.pdf', instructor_tex(exam, a.date, a.duration)))
    os.makedirs(a.out, exist_ok=True)
    def build(job):
        """compile one PDF; returns (ok, report)"""
        name, tex = job
        out, rep = os.path.join(a.out, name), []
        if a.tex:
            with open(os.path.splitext(out)[0] + '.tex', 'w', encoding='utf-8') as fh:
                fh.write(tex)
        good = compile_tex(tex, out, a.png, rep.append)
        return good, rep

    # each PDF is compiled in its own temporary folder, so they can be built side by side
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as pool:
        for good, rep in pool.map(build, jobs):
            print('\n'.join(rep))
            ok = ok and good
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
