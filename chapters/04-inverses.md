# Lesson 4: The Magic Undo Button

```{=latex}
\begin{center}
\raisebox{-.5\height}{\turnface{R}{0}}\quad$+$\quad\raisebox{-.5\height}{\turnface{R}{180}}\quad$=$\quad\raisebox{-.5\height}{\movecard{I}}
\end{center}
\workbox{Your mission}{Discover how to undo any list of cube moves. Then use a four-move pattern to finish the entire white layer.}
\textbf{Name:} \blank[7cm] \hfill \textbf{Date:} \blank[3cm]
```

## Learning goals

Imagine you have a magic button that undoes the last thing you did. On a cube, what would the magic button for one R turn do? Try it.

```{=latex}
\worklines{2}
\clearpage
```

## Teaching sequence

### The opposite action

You already know how to undo some things in math. Add 7, then subtract 7. Multiply by 3, then divide by 3. You get back to the number you started with.

```{=latex}
\begin{center}
\begin{tikzpicture}[x=2.1cm,y=1.3cm]
\foreach \x/\a in {0/12,1/19,2/12}{\node[circle,draw=cubeBlue,minimum size=10mm,font=\Large] at (\x,0){\a};}
\draw[cubeBlue,thick,-{Stealth}] (.29,0)--(.71,0) node[midway,above]{$+7$};
\draw[cubeGreen,thick,-{Stealth}] (1.29,0)--(1.71,0) node[midway,above]{$-7$};
\end{tikzpicture}
\end{center}
```

An operation that undoes another operation is called its **inverse**.

```{=latex}
\begin{center}
\begin{tabular}{ccc}
\turnface{R}{0}&\turnface{R}{180}&\turnface{R}{-90}\\
R& R'& R2\\
\end{tabular}
\end{center}
\pageactivity{Make an undo pair}
Always look directly at the named face to decide clockwise. Try R, then R'. Remember I means no change. What is the effect of R R'? \blank
\medskip

Fill in the inverse move for each:
\begin{center}
\begin{tabular}{ccc}
U & F' & L2\\[6pt]
\blank[2cm]&\blank[2cm]&\blank[2cm]
\end{tabular}
\end{center}
\workbox{Think about it}{A half turn is its own inverse: another half turn finishes the circle.}
\clearpage
```

### Undo a whole list

You put on socks, then shoes. To undo both actions, you take off shoes first, then socks. A cube works the same way.

```{=latex}
\undoexample
```

To undo a list, reverse the order **and** change every move to its inverse. Read both lists from left to right. Keep the front and top in the same positions.

```{=latex}
\pageactivity{Try a tiny scramble}
Start with any cube. Write down or photograph its starting state. Follow R U F. Then follow F' U' R'. Compare all six faces.
\medskip

Did you get back to your starting state? \blank[2cm]
\pageactivity{Write the undo code}
\begin{center}
\begin{tabular}{cccc}
\movecard{U}&\movecard{F2}&\movecard{R'}&\movecard{L}\\[6pt]
\movecard{\phantom{R}}&\movecard{\phantom{R}}&\movecard{\phantom{R}}&\movecard{\phantom{R}}
\end{tabular}
\end{center}
\workbox{Why this works}{Undo the last thing first. Then undo the new last thing. Keep going until there is nothing left to undo.}
\clearpage
```

### Cancel a pair

When two neighboring moves undo each other, you can cross them out. Look for the inside pair first.

```{=latex}
\begin{center}
\begin{tikzpicture}[x=1.55cm]
\foreach \i/\a in {0/R,1/U,2/U',3/R'}{\node[draw=cubeGray,rounded corners,minimum width=1.2cm,minimum height=.9cm,font=\large] at (\i,0){\a};}
\draw[cubeGreen,very thick,rounded corners] (.55,-.58) rectangle (2.45,.58);
\draw[cubeGreen,thick] (.64,-.3)--(2.36,.3);
\end{tikzpicture}\par\medskip
\movecard{R}\quad\movecard{R'}\quad$=$\quad\movecard{I}
\end{center}
```

What remains after you cancel the pair in R U U' R'? Try it.

```{=latex}
\worklines{1}
\pageactivity{A tricky one}
\begin{center}
\movecard{R}\quad\movecard{U}\quad\movecard{R'}
\end{center}
Can you simply cross out R and R' when U is between them? Test both lists, R U R' and U, from the same starting cube.
\worklines{2}
\workbox{Important}{You may cancel neighboring inverse moves. Moves that are separated are not necessarily safe to cancel.}
\clearpage
```

### A corner's address

Start solving again! Put yellow on top and the completed white cross on the bottom. Find a white corner. It has three colors, so its home is where all three matching centers meet.

```{=latex}
\begin{center}
\raisebox{-.5\height}{\piecediagram{stGreen}{stRed}{stWhite}}\qquad\cornerHome
\end{center}
{\small The example is the white-green-red corner. Its home is the bottom-front-right slot when green is front and red is right. White points down and is hidden in the cube picture. Gray hides stickers we do not need to look at.}
\pageactivity{Find a home}
Point to the two nonwhite centers that match one white corner on your cube. Where do they meet the white face?
\worklines{1}
\workbox{Two different checks}{A corner may be in the correct location but twisted. It is solved only when all three stickers face their matching centers.}
\begin{center}
\cornerTwist\qquad\cornerHome\par
In its home, but twisted\qquad In its home and solved
\end{center}
\clearpage
```

### Park the corner above its home

Choose an unsolved white corner. Find its home first.

- If the corner is in the bottom layer, but wrong or twisted, hold its current slot at bottom-front-right (keep yellow up). Do the four moves below once to bring it up.
- Now turn the whole cube sideways until its HOME is at bottom-front-right.
- Turn only U until the corner is directly above its home, at top-front-right.

```{=latex}
\begin{center}
\cornerFront\qquad\cornerHome\par
\small Above its home \qquad\qquad Home
\end{center}
\cornerpattern
\workbox{Keep your grip}{The front and right names are fixed during these four moves. Look directly at each named face to decide clockwise. After turning U, look for the corner again, not just its white sticker.}
\clearpage
```

### The four-move pattern

Your corner is now at top-front-right above its home. Keep yellow up. Do all four moves, then stop and check.

```{=latex}
\cornerpattern
\begin{center}
\cornercases
\end{center}
{\small These pictures show the three ways the corner can be twisted at the starting spot. Each example has green front, red right. Your colors may differ.}
```

The corner may move up and down while you repeat the pattern. That is normal. Do not change your grip, turn U separately, or stop halfway through the four moves. After each complete pattern, check whether the corner is in its home with white down. Stop as soon as it is solved.

```{=latex}
\begin{center}
\cornerHome
\end{center}
\workbox{The neat part}{The white cross and the other solved bottom corners are restored at the end of each four-move pattern.}
\clearpage
```

### Four corners make a layer

Repeat the setup and pattern for each unsolved white corner. Regrip only between corners, keeping yellow up. Skip corners that are already solved.

```{=latex}
\begin{center}
\scalebox{1.3}{\layerDone}
\end{center}
\pageactivity{Check your first layer}
\begin{center}
$\square$ White cross is still solved.\par\medskip
$\square$ All four white corners are home, white down.\par\medskip
$\square$ The entire bottom row of every side matches its center.
\end{center}
\workbox{You solved a layer!}{Look at all four sides. A white face alone is not enough. A solved first layer has matching side colors all the way around. Keep white on the bottom.}
\clearpage
```

## Written workbook questions

1. Write the inverse of R U F.

```{=latex}
\worklines{1}
```

2. Simplify R R' U U'.

```{=latex}
\worklines{1}
```

3. Why do you take shoes off before socks?

```{=latex}
\worklines{2}
```

4. What is wrong with a corner that is in its home but twisted?

```{=latex}
\worklines{2}
```

## Mathematician’s challenge

Write ten cube moves. Without touching the cube, write their inverse. Then test the two lists.

```{=latex}
\worklines{2}
```

## Completion check

Show someone your solved first layer, including all four side rows. Next we will learn why the order of moves matters and solve the middle layer.
