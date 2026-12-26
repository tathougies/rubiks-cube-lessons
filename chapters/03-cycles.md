# Lesson 3: Going Around in Circles

```{=latex}
\begin{center}
\cyclemap\qquad\daisyMixed
\end{center}
\workbox{Your mission}{Discover how a million turns can have the same effect as doing nothing. Then solve your very first part of the cube: the white cross.}
\textbf{Name:} \blank[7cm] \hfill \textbf{Date:} \blank[3cm]
```

## Learning goals

All you need is a cube, pencil and a bit of removable tape. Imagine turning the right face a million times. Would you ever get back to the starting position? Make a guess.

```{=latex}
\worklines{2}
\clearpage
```

## Teaching sequence

### Round and round

Place a little marker on the upper-left corner of the right face, as viewed directly from the right. Make one R turn at a time. Remember: R means clockwise looking directly at the right face.

```{=latex}
\begin{center}
\begin{tabular}{cccc}
\markergrid{0}&\markergrid{1}&\markergrid{2}&\markergrid{3}\\
Start & One R & Two R & Three R
\end{tabular}
\end{center}
```

Make one more R turn. Where is your marker? Is the rest of the cube exactly as it was before?

```{=latex}
\worklines{2}
\pageactivity{Keep counting}
\begin{center}
\cyclemap
\end{center}
Put your finger on 0. Follow the arrows, one space per turn. Count five turns. Where do you land? \blank[1cm]
\workbox{A new word}{A pattern that repeats is a cycle. One R turn has a cycle of length four: four repetitions restore the whole cube.}
\clearpage
```

### The do-nothing move

A mathematician writes $I$ for the **identity**. It means the cube stays as it was. We can get the same effect by doing nothing or by taking four R turns.

```{=latex}
\begin{center}
\movecard{R}\quad\movecard{R}\quad\movecard{R}\quad\movecard{R}
\quad$=$\quad\movecard{I}
\end{center}
```

When we write $R^5$, the little 5 means repeat R five times. Four turns cancel out as a whole cycle, leaving one turn. So $R^5=R$.

```{=latex}
\pageactivity{Cross out the whole cycles}
\begin{center}
\begin{tikzpicture}[scale=.83]
\foreach \i in {0,...,9}{\node[draw=cubeGray,rounded corners,minimum size=.78cm] at (\i,0){R};}
\draw[cubeGreen,thick,rounded corners] (-.48,-.6) rectangle (3.48,.6);
\draw[cubeGreen,thick,rounded corners] (3.52,-.6) rectangle (7.48,.6);
\end{tikzpicture}
\end{center}
Ten R turns contain \blank[1cm] whole cycles and \blank[1cm] extra turns.
\medskip

What single cube instruction has the same effect? \blank[2cm]
\pageactivity{Two at a time}
Try R2, then another R2. The shortest number of repetitions that restores every piece is called the \textbf{order} of a move.
\medskip

The order of R is \blank[1cm]. The order of R2 is \blank[1cm].
\clearpage
```

### The million-turn shortcut

You know how to divide numbers. Use division to count how many groups of four fit, and how many turns are left over.

```{=latex}
\begin{center}
{\Large $101 = 25\times4+1$}\par\medskip
25 complete cycles\quad + \quad 1 extra turn\par\medskip
\cyclemap
\end{center}
\pageactivity{Predict before turning}
\begin{center}
\renewcommand{\arraystretch}{1.7}
\begin{tabular}{c|c|c}
Number of R turns& Remainder after dividing by 4 & Same effect\\\midrule
9 & \blank[1.8cm] & \blank[2cm]\\
27 & \blank[1.8cm] & \blank[2cm]\\
100 & \blank[1.8cm] & \blank[2cm]
\end{tabular}
\end{center}
Use I, R, R2 or R' in the last column. Three clockwise turns have the same effect as one counterclockwise turn.
\medskip

How many R turns would you really need to do to match a million R turns? \blank[2cm]
\workbox{Math connection}{Working only with the remainder after dividing by four is called arithmetic modulo four. It works here because R repeats every four turns.}
\clearpage
```

### A little family of moves

The four effects I, R, R2 and R' are a tiny family. If you do two of them in a row, the result is still one of the four.

```{=latex}
\begin{center}
\renewcommand{\arraystretch}{1.8}
\begin{tabular}{c|cccc}
First $\downarrow$ / next $\rightarrow$ & I & R & R2 & R'\\\hline
I & I & R & R2 & R'\\
R & R & R2 & \blank & \blank\\
R2 & R2 & \blank & \blank & \blank\\
R' & R' & \blank & \blank & \blank
\end{tabular}
\end{center}
```

Fill the empty spots by adding the numbers of quarter turns and keeping the remainder. Use 0 for I and 3 for R' when you count.

Which move brings R back to I? Which move brings R2 back to I?

```{=latex}
\worklines{2}
\workbox{A peek ahead}{Mathematicians call this little family a group. We will learn more about groups as we solve the cube.}
\clearpage
```

### Make a daisy

Now let's solve! Put the yellow center on top and the white center on bottom. Find the four **white edge pieces** (two colors each). We want their white stickers to point up around the yellow center. Ignore the corners for now.

```{=latex}
\begin{center}
\daisyMixed
\end{center}
{\small View from above. Gray stickers are not important here. The small outside squares show the side centers; the bigger squares next to them are edge side stickers. Your colors may be arranged differently.}
\pageactivity{Find the empty parking spaces}
Each white edge needs one of the four spaces beside yellow. Before lifting a white edge to the top, turn U until the space where it will land is free of a white petal. U means clockwise viewed from above.
\medskip

Find a white sticker on the bottom of the cube. If it is on an edge, hold its other sticker at the front. Make room above F and turn F2. This brings the white sticker up.
\begin{center}
\petalDown\qquad\movecard{F2}
\end{center}
{\small The W marks white on the bottom edge; this picture is viewed from underneath.}
\clearpage
```

### Find the other white edges

For a white sticker on a side, rotate the whole cube sideways (yellow still up) until that white sticker faces you. Now this is F. Look straight at each named face to choose its clockwise direction.

```{=latex}
\begin{center}
\petaltable
\end{center}
\workbox{Don't lose your petals}{Make room above the face you are about to turn whenever the table says so. Turn U only until that top edge spot is not white. In the top case it is already free because the white points toward you.}
\pageactivity{Collect four}
Do one case at a time until you have four petals. Stop and count each time.
\begin{center}
$\square$ First\qquad$\square$ Second\qquad$\square$ Third\qquad$\square$ Fourth
\end{center}
\clearpage
```

### Send the petals home

The daisy is only a parking lot. A white edge belongs between the white center and its other matching center.

```{=latex}
\begin{center}
\daisyMixed\quad$\longrightarrow$\quad\daisyAligned\par
\small Turn U until the chosen petal matches its side center.
\end{center}
```

Choose any petal. Look at its side sticker (not the white sticker). Turn just U until that sticker matches the center directly below it. Hold that side facing you, yellow still up. Turn F2. The white edge goes straight to its home on the bottom.

```{=latex}
\begin{center}
\crossFirst\quad$\longrightarrow$\quad\crossFinished\par
\small View from underneath. One home edge, then four home edges.
\end{center}
```

Repeat with each remaining petal. Do not turn the bottom layer. Keep yellow up and white down when you finish.

```{=latex}
\clearpage
```

## Written workbook questions

1. Simplify $R^9$, $R^{27}$, $R^{100}$ and $R^{1001}$. Use I, R, R2 or R'.

```{=latex}
\worklines{2}
```

2. What is the order of R2? Why?

```{=latex}
\worklines{1}
```

3. Find the remainder when 243 is divided by 4.

```{=latex}
\worklines{1}
```

4. Why is a white plus on the bottom not enough if the side stickers do not match their centers?

```{=latex}
\worklines{2}
```

## Mathematician’s challenge

Imagine a magic move that brings everything home every seven repeats (not four). If you repeat it 1,000 times, how many extra moves are left after removing the complete cycles?

```{=latex}
\worklines{1}
```

## Completion check

Show your white cross to someone. Check all four side centers, not just the white face. Leave the cube with white down for our next lesson!
