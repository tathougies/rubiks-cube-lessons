# Lesson 1: The Cube Is Not What It Seems

```{=latex}
\begin{center}
\solvedcube
\end{center}
\workbox{Your mission}{Become a cube detective. By the end of this lesson, you will be able to look at any little piece and tell where it belongs, even on a completely scrambled cube.}
\textbf{Name:} \blank[7cm] \hfill \textbf{Date:} \blank[3cm]
```

## Learning goals

Get your cube, a pencil, and some colored pencils. You do not need to know how to solve the cube yet!

Pick up the cube. Look closely. Is it a puzzle made from **54 colored squares**? Or is it a puzzle made from **26 visible pieces**?

Make a prediction. You can change your mind later.

```{=latex}
\worklines{2}
\clearpage
```

## Teaching sequence

### A cube has more than one kind of edge

A cube is a solid shape. A **face** is one flat side. An **edge** is where two faces meet. A **vertex** is a point where three edges meet. (We often call it a corner.)

```{=latex}
\begin{center}
\begin{tikzpicture}[scale=1.25,line join=round,line width=1.2pt]
\filldraw[fill=stGreen!35,draw=cubeGray] (0,0) rectangle (2.3,2.3);
\filldraw[fill=stRed!30,draw=cubeGray] (2.3,0)--(3.3,.65)--(3.3,2.95)--(2.3,2.3)--cycle;
\filldraw[fill=stYellow!55,draw=cubeGray] (0,2.3)--(1,.65+2.3)--(3.3,.65+2.3)--(2.3,2.3)--cycle;
\draw[cubeBlue,very thick,-{Stealth}] (-1.6,1.0) node[left]{Face} --(.9,1.0);
\draw[cubeBlue,very thick,-{Stealth}] (4.4,1.65) node[right]{Edge}--(3.3,1.65);
\draw[cubeBlue,very thick,-{Stealth}] (4.1,3.6) node[right]{Vertex}--(3.3,2.95);
\fill[cubeBlue] (3.3,2.95) circle(2pt);
\end{tikzpicture}
\end{center}
\pageactivity{Count it yourself}
\begin{tabular}{@{}p{.42\linewidth}p{.46\linewidth}@{}}
Faces: \blank & Edges: \blank \\[12pt]
Vertices: \blank & Stickers on one face: \blank
\end{tabular}
\par\medskip
A flat diagram of all six faces is called a \textbf{net}. Here is a blank cube net. Look at your cube and color each whole face with its center color. Use opposite colors that actually appear on your cube.
\begin{center}
\begin{tikzpicture}[scale=.77]
\facegrid{3}{6}{white}
\facegrid{0}{3}{white}
\facegrid{3}{3}{white}
\facegrid{6}{3}{white}
\facegrid{9}{3}{white}
\facegrid{3}{0}{white}
\end{tikzpicture}
\end{center}
\textbf{How many stickers are there?} \blank[1.4cm] $\times$ \blank[1.4cm] $=$ \blank[2cm]
\clearpage
```

### Meet the three families

If you slide your finger over a corner of your cube, you can touch three colors on the same little piece. Turn the cube slowly and look at where those three colors go.

```{=latex}
\begin{center}
\begin{tabular}{ccc}
\piecediagram{stGreen}{stGray}{stGray}&\piecediagram{stGreen}{stGray}{stYellow}&\piecediagram{stGreen}{stRed}{stYellow}\\
\textbf{CENTER}&\textbf{EDGE}&\textbf{CORNER}\\
1 colored side&2 colored sides&3 colored sides
\end{tabular}
\end{center}
\smallskip
Gray sides show hidden, non-sticker surfaces in these drawings. You do not need to take your cube apart.
\pageactivity{Find the families}
\begin{center}
\begin{tikzpicture}[scale=.78]
\facegrid{0}{0}{stGray}
\foreach \x/\y in {0/0,0/2,2/0,2/2}{\filldraw[fill=stOrange,draw=cubeGray] (\x+.035,\y+.035) rectangle (\x+.965,\y+.965);\node at (\x+.5,\y+.5){K};}
\foreach \x/\y in {1/0,0/1,2/1,1/2}{\filldraw[fill=stBlue!55,draw=cubeGray] (\x+.035,\y+.035) rectangle (\x+.965,\y+.965);\node at (\x+.5,\y+.5){E};}
\filldraw[fill=stGreen,draw=cubeGray] (1.035,1.035) rectangle (1.965,1.965);\node at(1.5,1.5){C};
\node[anchor=west] at (3.5,2.5){K = corner piece};
\node[anchor=west] at (3.5,1.5){E = edge piece};
\node[anchor=west] at (3.5,.5){C = center piece};
\end{tikzpicture}
\end{center}
These colors mark the three families, not an actual cube state.
Find each kind on your own cube. Now turn a face three times. Can a center ever become an edge? Can an edge become a corner?
\worklines{2}
\workbox{A mathematical word: invariant}{An invariant is something that stays the same while other things change. A piece's number of colored sides stays the same when you turn the cube!}
\clearpage
```

### How many pieces are hiding in plain sight?

Imagine building a solid cube from three layers of nine little cubes. The puzzle is not exactly solid inside: it has a mechanism that holds its pieces together.

```{=latex}
\begin{center}
\begin{tikzpicture}[scale=.95]
\foreach \x/\title in {0/Top layer,4/Middle layer,8/Bottom layer}{
 \facegrid{\x}{0}{stGray}
 \node[font=\bfseries] at (\x+1.5,3.35){\title};}
\foreach \x/\y in {0/0,0/2,2/0,2/2,8/0,8/2,10/0,10/2}{\filldraw[fill=stOrange,draw=cubeGray] (\x+.035,\y+.035) rectangle (\x+.965,\y+.965);\node at (\x+.5,\y+.5){K};}
\foreach \x/\y in {1/0,1/2,0/1,2/1,9/0,9/2,8/1,10/1,4/0,4/2,6/0,6/2}{\filldraw[fill=stBlue!55,draw=cubeGray] (\x+.035,\y+.035) rectangle (\x+.965,\y+.965);\node at (\x+.5,\y+.5){E};}
\foreach \x/\y in {1/1,9/1,5/0,5/2,4/1,6/1}{\filldraw[fill=stGreen,draw=cubeGray] (\x+.035,\y+.035) rectangle (\x+.965,\y+.965);\node at (\x+.5,\y+.5){C};}
\node at (5.5,1.5){$\times$};
\end{tikzpicture}
\end{center}
The middle square marked $\times$ is hidden inside. Count the letters, not the colors of your actual cube.
\pageactivity{Fill the inventory}
\renewcommand{\arraystretch}{1.6}
\begin{center}
\begin{tabular}{lccc}
\toprule Family & Pieces & Stickers per piece & Total stickers \\
\midrule Centers (C)&\blank&1&\blank\\
Edges (E)&\blank&2&\blank\\
Corners (K)&\blank&3&\blank\\
\midrule Total&\blank&&\blank\\
\bottomrule
\end{tabular}
\end{center}
\pageactivity{Check your work in two different ways}
Number of visible pieces: $3\times3\times3-1=$ \blank[2cm]
\par Number of stickers: $6\times9=$ \blank[2cm]
\workbox{Think like a mathematician}{If two different methods give the same answer, that is a useful check. Why are there more stickers than pieces?}
\worklines{2}
\clearpage
```

### The address of a piece

The yellow, green, and red corner in the picture has a permanent name: **yellow-green-red**. Its home is where the yellow, green, and red faces meet.

The centers are like street signs. Even after you scramble the cube with ordinary face turns, the centers tell you where the other pieces belong.

```{=latex}
\begin{center}
\begin{tikzpicture}[scale=.88]
\node[inner sep=0] at (0,0){\solvedcube};
\node[inner sep=0] at (6.4,0){\piecediagram{stGreen}{stRed}{stYellow}};
\draw[very thick,cubeBlue,-{Stealth}] (5.4,.05)--(2.45,.05);
\node[font=\small,align=center] at (6.4,-1.55){The yellow-green-red\\corner};
\node[font=\small,align=center] at (0,-2.5){Its home is where these\\three faces meet.};
\end{tikzpicture}
\end{center}
\pageactivity{Find a home}
\textbf{A.} Choose an edge on your own cube. Write its two colors. Find the two center faces that meet at its home.\\
Colors: \blank[3cm] and \blank[3cm]
\par Is it home now? \blank[2cm] How can you tell?\worklines{1}
\textbf{B.} Choose a corner. Write its three colors.\\
\blank[3cm] \quad \blank[3cm] \quad \blank[3cm]
\par Point to the place where all three matching faces meet.
\workbox{Remember}{A piece's colors tell you its identity. They do not necessarily tell you which position it currently occupies.}
\clearpage
```

### Identity, position, and orientation

These three words will help you solve the cube.

**Identity** means *which piece*. **Position** means *where it is*. **Orientation** means *which way it faces*.

```{=latex}
\begin{center}
\begin{tikzpicture}[scale=1]
\facegrid{0}{0}{stYellow}
\facegrid{5}{0}{stYellow}
\draw[very thick,cubeBlue,rounded corners] (2.025,.025) rectangle (2.975,.975);
\draw[very thick,cubeBlue,rounded corners] (5.025,.025) rectangle (5.975,.975);
\node[font=\bfseries] at (2.5,.5){A};
\node[font=\bfseries] at (5.5,.5){A};
\node at (1.5,-.35){Before};
\node at (6.5,-.35){After};
\node[font=\small] at (1.5,3.25){Back};
\node[font=\small] at (6.5,3.25){Back};
\node[font=\small] at (1.5,-.7){Front = green};
\node[font=\small] at (6.5,-.7){Front = green};
\draw[very thick,cubeBlue,-{Stealth}] (3.2,1.5) -- node[above,font=\small]{Turn top} (4.8,1.5);
\node[font=\small] at (4,2.95){clockwise};
\end{tikzpicture}
\end{center}
Looking straight down at the top of a solved cube, A is the yellow-green-red corner. A clockwise quarter-turn of the top moves it from front-right to front-left. Its yellow sticker still faces up.
\pageactivity{Predict, then test}
Use a solved cube if you have one (ask an adult for help). Put yellow on top. Choose the corner at the front-right. If your cube is scrambled, choose any corner at the front-right and track its upward-facing sticker instead. Turn just the top face clockwise a quarter-turn, as seen from above.
\par What changed? Circle all that apply.
\begin{center}
\textbf{Identity}\hspace{1.5cm}\textbf{Position}\hspace{1.5cm}\textbf{Direction of its upward-facing sticker}
\end{center}
\textbf{Now try a side turn.} Find a corner on the top layer and note its upward-facing sticker. Turn a side face that contains it. Where did that sticker go? Explain or draw.
\worklines{2}
\clearpage
```

### Cube detective laboratory

You are going to follow one edge and one corner on the same face. Use a cube in any state. Keep the same face pointing toward you during this experiment.

```{=latex}
\pageactivity{1. Record your suspects}
\begin{tabular}{@{}p{.46\linewidth}p{.46\linewidth}@{}}
\textbf{Edge:} \blank[3cm] & \textbf{Corner:} \blank[3cm]\\[12pt]
Colors: \blank[4cm] & Colors: \blank[4cm]\\[12pt]
Home: \blank[4cm] & Home: \blank[4cm]
\end{tabular}
\pageactivity{2. Make one turn}
Choose an edge and corner on the same face. Before turning that face, predict where each piece will go. Sketch the face using E for your edge and K for your corner.
\begin{center}
\begin{tikzpicture}[scale=.9]
\facegrid{0}{0}{white}
\facegrid{4.25}{0}{white}
\facegrid{8.5}{0}{white}
\node[font=\bfseries] at(1.5,3.3){Start};
\node[font=\bfseries] at(5.75,3.3){Prediction};
\node[font=\bfseries] at(10,3.3){Observation};
\end{tikzpicture}
\end{center}
Turn the chosen face one quarter-turn. Draw the result on the last grid. Was your prediction right?
\worklines{2}
\pageactivity{3. Investigate the centers}
Find two adjacent centers. Turn any face. Did the centers trade places?
\worklines{1}
\workbox{Your discovery}{Turning a face rearranges pieces. In mathematics we call a rearrangement a permutation. We will explore permutations more deeply in Lesson 6.}
\clearpage
```

## Written workbook questions

1. On a 3×3 cube, what fraction of the 26 visible pieces are corners? Reduce your answer.

```{=latex}
\worklines{1}
```

2. What fraction of all 54 stickers are on edge pieces? Reduce your answer.

```{=latex}
\worklines{1}
```

3. Could a piece with a yellow sticker and a green sticker ever turn into a yellow-green-red corner? Explain why.

```{=latex}
\worklines{2}
```

4. A friend says, "I solved this face because all nine stickers are yellow." Is she necessarily finished solving all nine pieces on that face? Explain using the other colors of the pieces.

```{=latex}
\worklines{2}
```

## Mathematician’s challenge

Imagine a 4×4 cube made of little cubes. A 2×2×2 block inside is hidden. How many little cubes are visible? Can you generalize the same method to a 5×5 cube?

```{=latex}
\worklines{2}
\pageactivity{Bonus: make a formula}
For an $n\times n\times n$ cube with $n\geq 2$, how many little cubes would be hidden inside? Write your rule in words or symbols.
\worklines{1}
\clearpage
```

## Completion check

Ask someone to scramble your cube and point to any three pieces. For each one:

```{=latex}
\begin{center}
\renewcommand{\arraystretch}{1.7}
\begin{tabular}{lccc}
\toprule Test & Piece 1 & Piece 2 & Piece 3\\
\midrule Named the family & $\square$ & $\square$ & $\square$\\
Named all its colors & $\square$ & $\square$ & $\square$\\
Found its home & $\square$ & $\square$ & $\square$\\
Said whether it is home & $\square$ & $\square$ & $\square$\\
\bottomrule
\end{tabular}
\end{center}
\workbox{You are ready for Lesson 2 when...}{You can find the home of any edge or corner, even if it has been moved or twisted. You do not need to know how to put it there yet.}
```

## Reflection journal

What surprised you most about the cube? What stayed the same no matter how you turned it?

```{=latex}
\worklines{3}
\pageactivity{Make a drawing}
Draw a cube, or draw one piece that you can recognize by its colors. Label its identity and home.
\begin{center}
\begin{tikzpicture}
\draw[cubeGray!45,rounded corners] (0,0) rectangle (14.8,3.1);
\end{tikzpicture}
\end{center}
\workbox{Next lesson}{We'll learn a secret language for writing down turns so someone else can reproduce your exact movements.}
```
