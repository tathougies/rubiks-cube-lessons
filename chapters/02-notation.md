# Lesson 2: The Secret Language of Turns

```{=latex}
\begin{center}
\movecard{R}\quad\movecard{U}\quad\movecard{R'}\quad\movecard{U2}\par\bigskip
\solvedcube
\end{center}
\workbox{Your mission}{Learn to read the secret code of the cube. You'll be able to tell someone how to turn their cube without touching it yourself.}
\textbf{Name:} \blank[7cm] \hfill \textbf{Date:} \blank[3cm]
```

## Learning goals

Get your cube and a pencil. No solving needed today!

Imagine giving instructions to a robot. If you just say "turn the cube," what might the robot do wrong? How could you make your instruction clearer?

```{=latex}
\worklines{2}
\clearpage
```

## Teaching sequence

### A turn is a fraction of a circle

Imagine the hand of a clock pointing to 12. When it moves to 3, it has traveled one quarter of a circle. That is a **quarter turn**. A half turn takes it to 6.

```{=latex}
\begin{center}
\begin{tabular}{ccc}
\turnclock{0}&\turnclock{-90}&\turnclock{-270}\\
\textbf{Quarter turn}&\textbf{Half turn}&\textbf{Full turn}\\
$\frac14=90^\circ$&$\frac12=180^\circ$&$1=360^\circ$
\end{tabular}
\end{center}
\pageactivity{Try it on your cube}
Look straight at any face. Put a small removable paper marker on the upper-left corner of that face. Make a quarter turn, then another, then another. Watch the marker.
\begin{center}
\begin{tikzpicture}[scale=.72]
\foreach \x/\n in {0/0,4/1,8/2,12/3}{\facegrid{\x}{0}{stGray}\node at (\x+1.5,-.45){\n\ turns};}
\fill[cubeBlue] (.5,2.5) circle(.23);
\end{tikzpicture}
\end{center}
Draw a dot in the other three grids to show where your marker goes after each clockwise turn.
\medskip

What happens when you make one more quarter turn? \worklines{2}
\workbox{Math connection}{Four quarters make one whole. Four quarter turns of the same face bring the cube back to where it started.}
\clearpage
```

### Six faces, six letters

Hold your cube in front of you. Choose a front face and a top face. Keep those two directions fixed while reading a set of moves.

```{=latex}
\begin{center}
\facemap
\end{center}
\begin{center}
\begin{tabular}{lll}
\textbf{U} = Up & \textbf{D} = Down & \textbf{F} = Front\\[5pt]
\textbf{B} = Back & \textbf{L} = Left & \textbf{R} = Right
\end{tabular}
\end{center}
\pageactivity{Point, don't turn}
Put your cube on the table. Have someone call out U, R, F, D, L, B in any order. Point to that face.
\medskip

Write the color of each center on \emph{your} cube:
\begin{center}
\begin{tabular}{lll}
U: \blank[2.6cm]&D: \blank[2.6cm]&F: \blank[2.6cm]\\[13pt]
B: \blank[2.6cm]&L: \blank[2.6cm]&R: \blank[2.6cm]
\end{tabular}
\end{center}
\workbox{Remember}{Letters are directions, not colors. Your front might be green, blue, or another color.}
\clearpage
```

### Which way is clockwise?

A letter by itself means turn that face one quarter turn **clockwise**. Clockwise means the way a clock's hands travel.

```{=latex}
\begin{center}
\begin{tabular}{cc}
\turnface{F}{0}&\turnface{F}{180}\\
\textbf{Clockwise}&\textbf{Counterclockwise}\\
F&F'
\end{tabular}
\end{center}
\workbox{The important rule}{Imagine your eyes looking straight at the named face, from outside the cube. Decide clockwise from there. Turn only that face's layer.}
\pageactivity{Try the back face}
First point to the back face. Lift the cube or move your head so you can see it directly. Trace a clockwise arrow in the air above that face. Return the cube to its original holding position.
\medskip

Would a clockwise back turn look clockwise if you could see it through the cube from the front? \quad YES \quad NO
\medskip

Try a B turn, followed by a B' turn. Did the cube return to its starting state? \blank[2cm]
\clearpage
```

### Three ways to write a turn

A little mark called a **prime** (') means turn the other way. The number 2 means turn halfway around.

```{=latex}
\begin{center}
\begin{tabular}{ccc}
\turnface{R}{0}&\turnface{R}{180}&\turnface{R}{-90}\\
\movecard{R}&\movecard{R'}&\movecard{R2}\\
clockwise & counterclockwise & half turn
\end{tabular}
\end{center}
\pageactivity{Read and try}
For each instruction, say what it means aloud. Then do it on your cube.
\begin{center}
\renewcommand{\arraystretch}{1.75}
\begin{tabular}{cl}
\movecard{U}&\blank[9cm]\\
\movecard{F'}&\blank[9cm]\\
\movecard{L2}&\blank[9cm]
\end{tabular}
\end{center}
Does it matter which way you go for a half turn? Try it on a cube; compare the two directions.
\worklines{2}
\clearpage
```

### Be a programmer

A list of moves is called a **sequence**. Read it from left to right, just like a sentence. Keep the same front and top.

```{=latex}
\begin{center}
\movecard{R}\quad$\longrightarrow$\quad\movecard{U'}\quad$\longrightarrow$\quad\movecard{F2}
\end{center}
\begin{enumerate}
\item Turn the right face clockwise.
\item Turn the up face counterclockwise.
\item Turn the front face halfway around.
\end{enumerate}
\pageactivity{You are the robot}
Ask someone to read the moves above, one at a time. Try them on your cube.
\medskip

Now try this short sequence, starting from any cube position.
\begin{center}
\movecard{F}\quad\movecard{F'}\quad\movecard{U2}\quad\movecard{U2}
\end{center}
Predict: will the cube look the same as it did before? \blank[3cm]
\medskip

What actually happened? \worklines{2}
\workbox{A new discovery}{Some sequences change the cube. Others return every piece to its starting position. We'll investigate this mystery in the next lessons.}
\clearpage
```

## Written workbook questions

1. Write the number of degrees in a quarter turn and a half turn.

```{=latex}
\worklines{1}
```

2. Write the code for "up counterclockwise, then right halfway around."

```{=latex}
\worklines{1}
```

3. Draw a clockwise arrow around one face and a counterclockwise arrow around the other.

```{=latex}
\begin{center}
\begin{tikzpicture}[scale=.95]
\facegrid{0}{0}{stGray}\facegrid{5}{0}{stGray}
\node at (1.5,-.45){Clockwise};\node at (6.5,-.45){Counterclockwise};
\end{tikzpicture}
\end{center}
```

4. If a half turn is worth two quarter turns, how many quarter turns are in the sequence R2 U R2 U?

```{=latex}
\worklines{2}
\clearpage
```

## Mathematician’s challenge

Now you are the programmer. Can you write instructions that someone else can follow?

```{=latex}
\pageactivity{The secret message}
Start with two solved cubes held with the same top and front. (If you have only one cube, ask a grown-up to reset it to the same starting state between attempts.)
\medskip

Write four moves here:
\begin{center}
\movecard{\phantom{R}}\quad\movecard{\phantom{R}}\quad\movecard{\phantom{R}}\quad\movecard{\phantom{R}}
\end{center}
Follow your instructions yourself. Then give the same instructions to your partner.
\medskip

Compare all six faces, not just the top. Did you get the same result? \blank[2cm]
\worklines{1}
```

Optional extra code: (R U)3 means do R U three times. Write out all six moves.

```{=latex}
\worklines{1}
```

## Completion check

Can you point to the six named faces, read a prime and a 2, and perform a short sequence without changing the front or top? Show someone!

```{=latex}
\workbox{Next adventure}{You have learned the cube's language. Next we'll use repeating turns to explore patterns, and begin solving the white cross.}
```
