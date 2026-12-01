# Answer key (generated)

Every question below passed the automated checks in `tools/build_bank.py`. Questions marked *computed* had their answers re-derived independently by code; questions marked *reasoning* are interpretation questions that were reviewed by hand.

## Algebra

### ALG-01 · Linear equations in one variable · Hard · Desmos · computed

\[\frac{3x-5}{4}-\frac{x+1}{6}=\frac{x}{3}+2\]What value of \(x\) is the solution to the given equation?

**Answer:** 41/3

**Explanation:** Multiply every term by 12 (the least common denominator): \(3(3x-5)-2(x+1)=4x+24\). Expand: \(9x-15-2x-2=4x+24\), so \(7x-17=4x+24\). Then \(3x=41\) and \(x=\frac{41}{3}\). Acceptable entries include 41/3, 13.66, and 13.67.

### ALG-02 · Linear equations in one variable · Very hard · By hand · computed

\[k(3x-4)+2x=11x-(k+2c)\]In the given equation, \(k\) and \(c\) are constants. If the equation has infinitely many solutions, what is the value of \(c\)?

**Answer:** 9/2

**Explanation:** An equation has infinitely many solutions only when both sides are identical. Left side: \((3k+2)x-4k\). Right side: \(11x-k-2c\). Match the \(x\)-coefficients: \(3k+2=11\), so \(k=3\). Match the constants: \(-4k=-k-2c\), so \(-12=-3-2c\), giving \(2c=9\) and \(c=\frac{9}{2}\).

### ALG-03 · Systems of two linear equations in two variables · Very hard · By hand · computed

\[3x+ky=7\]\[kx+12y=14\]In the given system of equations, \(k\) is a constant. For which value of \(k\) does the system have no solution?

- A) \(-36\)
- B) \(-6\)
- C) \(6\)
- D) \(36\)

**Answer:** B

**Explanation:** A linear system has no solution when the lines are parallel but not identical: the coefficient ratios match but the constant ratio does not. \(\frac{3}{k}=\frac{k}{12}\) gives \(k^2=36\), so \(k=6\) or \(k=-6\). If \(k=6\): ratios are \(\frac{3}{6}=\frac{6}{12}=\frac{7}{14}=\frac12\) &mdash; the same line, so infinitely many solutions. If \(k=-6\): \(\frac{3}{-6}=\frac{-6}{12}=-\frac12\), but \(\frac{7}{14}=\frac12\). Parallel, distinct lines &rarr; no solution. So \(k=-6\).

### ALG-04 · Linear functions · Medium · By hand · computed

A water tank is drained at a constant rate. Eight minutes after draining begins, the tank holds 1,340 liters of water. Twenty minutes after draining begins, the tank holds 860 liters. How many liters of water were in the tank when draining began?

- A) 1,020
- B) 1,380
- C) 1,660
- D) 1,820

**Answer:** C

**Explanation:** The rate is \(\frac{860-1340}{20-8}=\frac{-480}{12}=-40\) liters per minute. Going back 8 minutes from 1,340 liters: \(1340+8(40)=1660\) liters.

### ALG-05 · Linear functions · Very hard · By hand · computed

The function \(g\) is linear with a positive slope, and \(g(g(x))=9x-8\) for all values of \(x\). What is the value of \(g(5)\)?

**Answer:** 13

**Explanation:** Write \(g(x)=mx+b\). Then \(g(g(x))=m(mx+b)+b=m^2x+(mb+b)\). Matching \(9x-8\): \(m^2=9\), so \(m=3\) (positive slope), and \(3b+b=-8\), so \(b=-2\). Thus \(g(x)=3x-2\) and \(g(5)=13\).

### ALG-06 · Systems of two linear equations in two variables · Medium · Desmos · computed

\[\tfrac{1}{2}x+\tfrac{2}{3}y=7\]\[0.4x-0.25y=0.9\]If \((x,y)\) is the solution to the given system of equations, what is the value of \(x+y\)?

**Answer:** 12

**Explanation:** Clear the fractions and decimals: multiply the first equation by 6 to get \(3x+4y=42\); multiply the second by 20 to get \(8x-5y=18\). Multiply the first by 5 and the second by 4 and add: \(15x+32x=210+72\), so \(47x=282\) and \(x=6\). Then \(4y=42-18=24\), \(y=6\). So \(x+y=12\).

### ALG-07 · Systems of two linear equations in two variables · Hard · By hand · computed

\[2x-3y=12\]\[(k-1)x+6y=c\]In the given system of equations, \(k\) and \(c\) are constants. The system has infinitely many solutions. What is the value of \(k+c\)?

**Answer:** -27

**Explanation:** For infinitely many solutions the second equation must be a multiple of the first. Since \(6y=-2(-3y)\), the multiplier is \(-2\). Then \(k-1=-2(2)=-4\), so \(k=-3\), and \(c=-2(12)=-24\). So \(k+c=-27\).

### ALG-08 · Systems of two linear equations in two variables · Hard · Desmos · computed

A theater sold 420 tickets for one performance. Adult tickets cost $14 each and student tickets cost $9 each. The total revenue from adult tickets was $590 more than the total revenue from student tickets. How many student tickets were sold?

**Answer:** 230

**Explanation:** Let \(a\) be adult tickets and \(s\) be student tickets: \(a+s=420\) and \(14a-9s=590\). Substitute \(a=420-s\): \(14(420-s)-9s=590\), so \(5880-23s=590\), \(23s=5290\), and \(s=230\).

### ALG-09 · Linear inequalities in one or two variables · Hard · Desmos · computed

\[y \gt 2x+3\]\[y \lt -\tfrac{1}{2}x+k\]In the given system of inequalities, \(k\) is a constant. The point \((-4,-1)\) is a solution to the system. Which of the following could be the value of \(k\)?

- A) \(-5\)
- B) \(-4\)
- C) \(-3\)
- D) \(-2\)

**Answer:** D

**Explanation:** Check the first inequality: \(-1 \gt 2(-4)+3=-5\). True. Second inequality: \(-1 \lt -\tfrac12(-4)+k=2+k\), so \(k \gt -3\). The inequality is strict, so \(k=-3\) does not work. Only \(-2\) is greater than \(-3\).

### ALG-10 · Linear inequalities in one or two variables · Hard · By hand · computed

A delivery van weighs 5,200 pounds when empty. The total weight of the van, the driver, and the cargo must not exceed 9,000 pounds. The driver weighs 180 pounds. The van is carrying 25 crates that each weigh 85 pounds and some boxes that each weigh 40 pounds. What is the maximum number of boxes the van can carry?

- A) \(37\)
- B) \(38\)
- C) \(41\)
- D) \(90\)

**Answer:** A

**Explanation:** \(5200+180+25(85)+40n\le 9000\). The fixed weight is \(5200+180+2125=7505\), so \(40n\le1495\) and \(n\le37.375\). The number of boxes must be a whole number, so the maximum is 37.

### ALG-11 · Linear equations in two variables · Hard · Desmos · computed

In the \(xy\)-plane, line \(\ell\) passes through the point \((-3,7)\) and is perpendicular to the graph of \(4x-6y=5\). What is the \(y\)-coordinate of the \(y\)-intercept of line \(\ell\)?

**Answer:** 5/2

**Explanation:** Rewrite \(4x-6y=5\) as \(y=\frac23x-\frac56\); its slope is \(\frac23\). A perpendicular slope is \(-\frac32\). Line \(\ell\): \(y-7=-\frac32(x+3)\). At \(x=0\): \(y=7-\frac92=\frac52\).

### ALG-12 · Linear equations in two variables · Hard · By hand · computed

In the \(xy\)-plane, line \(k\) has \(x\)-intercept \((a,0)\) and \(y\)-intercept \((0,b)\), where \(a\) and \(b\) are nonzero constants. Line \(k\) is parallel to the graph of \(5x+2y=3\). If \(a+b=21\), what is the value of \(b\)?

**Answer:** 15

**Explanation:** The slope through \((a,0)\) and \((0,b)\) is \(\frac{b-0}{0-a}=-\frac{b}{a}\). The line \(5x+2y=3\) has slope \(-\frac52\). So \(\frac ba=\frac52\), meaning \(b=\frac52a\). Then \(a+\frac52a=21\), so \(\frac72a=21\), \(a=6\), and \(b=15\).

### ALG-13 · Linear inequalities in one or two variables · Medium · Desmos · computed

Gym A charges a one-time fee of $60 plus $35 per month. Gym B charges a one-time fee of $20 plus $43 per month. What is the least number of whole months after which the total amount paid to Gym B is greater than the total amount paid to Gym A?

- A) \(4\)
- B) \(5\)
- C) \(6\)
- D) \(7\)

**Answer:** C

**Explanation:** \(20+43m \gt 60+35m\) gives \(8m \gt 40\), so \(m \gt 5\). At exactly 5 months the totals are equal ($235 each), so the least whole number of months is 6.

### ALG-14 · Linear functions · Medium · Desmos · computed

The height above the ground of a descending weather balloon is a linear function of time. The balloon is 195 meters above the ground 5 seconds after it starts descending and 39 meters above the ground 17 seconds after it starts descending. How many seconds after it starts descending does the balloon reach the ground?

- A) \(15\)
- B) \(17\)
- C) \(20\)
- D) \(23\)

**Answer:** C

**Explanation:** Slope: \(\frac{39-195}{17-5}=-13\) meters per second. Height: \(h(t)=195-13(t-5)=260-13t\). Setting \(h(t)=0\): \(t=20\).

### ALG-15 · Linear equations in two variables · Hard · By hand · computed

In the \(xy\)-plane, line \(p\) has a positive slope and a negative \(y\)-intercept. Line \(q\) is the reflection of line \(p\) across the \(y\)-axis. Which of the following must be true about line \(q\)?

- A) It has a positive slope and a positive \(y\)-intercept.
- B) It has a negative slope and a negative \(y\)-intercept.
- C) It has a negative slope and a positive \(y\)-intercept.
- D) It has a positive slope and a negative \(y\)-intercept.

**Answer:** B

**Explanation:** Reflecting across the \(y\)-axis replaces \(x\) with \(-x\): \(y=mx+b\) becomes \(y=-mx+b\). The slope changes sign (positive &rarr; negative), but the \(y\)-intercept lies on the mirror line, so it does not move and stays negative.

### ALG-16 · Linear equations in one variable · Medium · By hand · computed

\[\tfrac{2}{3}(9x-6)-5=\tfrac{1}{2}(8x+2)+3\]What value of \(x\) satisfies the given equation?

**Answer:** 13/2

**Explanation:** Distribute: \(6x-4-5=4x+1+3\), so \(6x-9=4x+4\). Then \(2x=13\) and \(x=\frac{13}{2}=6.5\).

### ALG-17 · Systems of two linear equations in two variables · Very hard · Desmos · computed

\[\frac{x}{3}+\frac{y}{4}=2\]\[\frac{x}{4}+\frac{y}{3}=\frac{5}{2}\]If \((x,y)\) is the solution to the given system of equations, what is the value of \(x+y\)?

**Answer:** 54/7

**Explanation:** You never need \(x\) and \(y\) separately. Add the two equations: \(x\left(\frac13+\frac14\right)+y\left(\frac14+\frac13\right)=2+\frac52\), so \(\frac{7}{12}(x+y)=\frac92\). Multiply by \(\frac{12}{7}\): \(x+y=\frac{54}{7}\). Acceptable entries include 54/7 and 7.714.

### ALG-18 · Linear inequalities in one or two variables · Hard · By hand · computed

A school has a budget of at most $5,000 to buy laptops and tablets. Each laptop costs $650 and each tablet costs $280. The school must buy at least 10 devices in total. What is the maximum number of laptops the school can buy?

**Answer:** 5

**Explanation:** Let \(L\) be laptops and \(T\) tablets: \(650L+280T\le5000\) and \(L+T\ge10\). To make room for as many laptops as possible, buy the fewest tablets allowed: \(T=10-L\). Then \(650L+280(10-L)\le5000\), so \(370L\le2200\) and \(L\le5.94\). Check \(L=5,T=5\): \(3250+1400=4650\le5000\). \(L=6,T=4\) costs \(5020\), which is too much. Maximum: 5.

### ALG-19 · Linear equations in two variables · Medium · Desmos · computed

In the \(xy\)-plane, a line has an \(x\)-intercept at \((4,0)\) and passes through the point \((-2,9)\). Which of the following is an equation of the line?

- A) \(3x+2y=12\)
- B) \(2x+3y=8\)
- C) \(3x-2y=12\)
- D) \(2x-3y=8\)

**Answer:** A

**Explanation:** Slope: \(\frac{9-0}{-2-4}=-\frac32\). Point-slope: \(y=-\frac32(x-4)\), so \(2y=-3x+12\), or \(3x+2y=12\). Check \((-2,9)\): \(-6+18=12\). ✓

### ALG-20 · Linear equations in two variables · Hard · Desmos · computed

In the \(xy\)-plane, the graph of \(y=kx+6\), where \(k\) is a constant, intersects the graph of \(2x+5y=20\) at a point on the \(x\)-axis. What is the value of \(k\)?

**Answer:** -3/5

**Explanation:** The graph of \(2x+5y=20\) meets the \(x\)-axis where \(y=0\): \(x=10\). So \((10,0)\) is on \(y=kx+6\): \(0=10k+6\), and \(k=-\frac35=-0.6\).

### ALG-21 · Linear functions · Hard · By hand · computed

The graph of the linear function \(f\) passes through the point \((2,-5)\) in the \(xy\)-plane. Through which of the following points must the graph of \(y=f(x-4)+3\) pass?

- A) \((6,-2)\)
- B) \((-2,-2)\)
- C) \((6,-8)\)
- D) \((-2,-8)\)

**Answer:** A

**Explanation:** \(y=f(x-4)+3\) shifts the graph of \(f\) right 4 units and up 3 units. The point \((2,-5)\) moves to \((2+4,-5+3)=(6,-2)\). Check: at \(x=6\), \(f(6-4)+3=f(2)+3=-5+3=-2\).

### ALG-22 · Linear equations in two variables · Medium · By hand · computed

A store sells pens in packs of 12 and pencils in packs of 20. The equation \(12x+20y=640\) represents the situation in which a teacher buys \(x\) packs of pens and \(y\) packs of pencils for a total of 640 writing utensils. If the teacher buys 5 more packs of pens, how must the number of packs of pencils change so that the total number of writing utensils is still 640?

- A) It must decrease by 3.
- B) It must decrease by 5.
- C) It must decrease by 12.
- D) It must increase by 3.

**Answer:** A

**Explanation:** 5 more packs of pens add \(5\times12=60\) utensils. To keep the total the same, remove 60 pencils: \(60\div20=3\) packs. So \(y\) decreases by 3.

### ALG-23 · Linear equations in one variable · Very hard · By hand · computed

\[a(x+3)-2(x-b)=5x+18\]In the given equation, \(a\) and \(b\) are constants. If the equation has infinitely many solutions, what is the value of \(b\)?

**Answer:** -3/2

**Explanation:** Expand the left side: \((a-2)x+(3a+2b)\). For infinitely many solutions it must equal \(5x+18\) exactly. So \(a-2=5\) (\(a=7\)) and \(3a+2b=18\): \(21+2b=18\), \(b=-\frac32=-1.5\).

### ALG-24 · Systems of two linear equations in two variables · Hard · Desmos · computed

\[y=0.5x+3.25\]\[1.75x-2.5y=-4.5\]The solution to the given system of equations is \((x,y)\). What is the value of \(x\)?

- A) \(5.5\)
- B) \(6.75\)
- C) \(7.25\)
- D) \(8.5\)

**Answer:** C

**Explanation:** Substitute: \(1.75x-2.5(0.5x+3.25)=-4.5\), so \(1.75x-1.25x-8.125=-4.5\). Then \(0.5x=3.625\), and \(x=7.25\).

### ALG-25 · Systems of two linear equations in two variables · Hard · By hand · computed

\[3a-2b=11\]\[a+4b=13\]If \((a,b)\) is the solution to the given system of equations, what is the value of \(4a+2b\)?

- A) \(12\)
- B) \(18\)
- C) \(24\)
- D) \(30\)

**Answer:** C

**Explanation:** Look for a shortcut before solving: adding the two equations gives \(4a+2b=24\) directly.

### ALG-26 · Linear equations in two variables · Hard · By hand · computed

The monthly cost \(C\), in dollars, of a phone plan is given by \(C=0.08m+0.12t+25\), where \(m\) is the number of minutes of calls and \(t\) is the number of text messages sent that month. If next month a customer sends 50 more text messages and uses 100 fewer minutes than this month, how will the customer's cost change?

- A) It will decrease by $2.00.
- B) It will increase by $2.00.
- C) It will decrease by $14.00.
- D) It will increase by $14.00.

**Answer:** A

**Explanation:** Change in cost: \(0.12(50)+0.08(-100)=6-8=-2\). The cost decreases by $2.00.

### ALG-27 · Linear functions · Medium · By hand · computed

In the \(xy\)-plane, the graph of the linear function \(f\) passes through the points \((-2,5)\) and \((4,-7)\). If \(f(x)=mx+b\), what is the value of \(m-b\)?

**Answer:** -3

**Explanation:** Slope: \(m=\frac{-7-5}{4-(-2)}=-2\). Using \((-2,5)\): \(5=-2(-2)+b\), so \(b=1\). Then \(m-b=-2-1=-3\).

### ALG-28 · Linear inequalities in one or two variables · Medium · Desmos · computed

\[y\le -2x+10\]\[y\ge \tfrac12x\]\[x\ge0\]In the \(xy\)-plane, the solution region of the given system of inequalities is a triangle. What is the greatest possible \(y\)-coordinate of any point in the solution region?

**Answer:** 10

**Explanation:** The vertices of the triangle are where the boundary lines meet: \((0,0)\) from \(y=\frac12x\) and \(x=0\); \((0,10)\) from \(y=-2x+10\) and \(x=0\); and \((4,2)\) from \(-2x+10=\frac12x\). The greatest \(y\)-value in a triangle occurs at a vertex: 10.

### TOP-04 · Linear inequalities in one or two variables · Very hard · Desmos · computed

\[y\le3x+2\]\[y\le-x+10\]\[y\ge0\]Point \((x,y)\) lies in the solution region of the given system of inequalities. What is the maximum possible value of \(2x+y\)?

**Answer:** 20

**Explanation:** The region is a triangle with vertices \(\left(-\frac23,0\right)\), \((2,8)\), and \((10,0)\). A linear expression like \(2x+y\) is greatest at a vertex: \(-\frac43\), \(12\), and \(20\). The maximum is 20, at \((10,0)\). The trap is assuming the &ldquo;top&rdquo; corner \((2,8)\) wins.

### TOP-11 · Systems of two linear equations in two variables · Hard · Desmos · computed

\[0.35x+1.2y=8.95\]\[2.4x-0.75y=7.5\]If \((x,y)\) is the solution to the given system of equations, what is the value of \(xy\)?

**Answer:** 30

**Explanation:** Solving by elimination works but is slow with these decimals: the solution is \((5,6)\), so \(xy=30\).

### TOP-19 · Linear functions · Very hard · By hand · computed

The function \(f\) is linear, and \(f(3x+1)=6x+11\) for all values of \(x\). What is the value of \(f(7)\)?

**Answer:** 23

**Explanation:** Fast route: find the \(x\) that makes the input equal 7. \(3x+1=7\) gives \(x=2\), so \(f(7)=6(2)+11=23\). (General route: let \(u=3x+1\); then \(x=\frac{u-1}{3}\) and \(f(u)=2(u-1)+11=2u+9\).)

### TOP-24 · Systems of two linear equations in two variables · Hard · Desmos · computed

\[y=\tfrac23x+4\]\[y=kx-2\]In the given system of equations, \(k\) is a constant. The solution to the system has an \(x\)-coordinate of 9. What is the value of \(k\)?

**Answer:** 4/3

**Explanation:** At \(x=9\), the first equation gives \(y=6+4=10\). That point is on the second line: \(10=9k-2\), so \(k=\frac{12}{9}=\frac43\). Acceptable entries include 4/3 and 1.333.

### TOP-25 · Linear inequalities in one or two variables · Hard · By hand · computed

The solutions to the inequality \(4-3x\le k\), where \(k\) is a constant, are all values of \(x\) such that \(x\ge-2\). What is the value of \(k\)?

**Answer:** 10

**Explanation:** \(4-3x\le k\) gives \(-3x\le k-4\). Dividing by \(-3\) flips the inequality: \(x\ge\frac{4-k}{3}\). Setting \(\frac{4-k}{3}=-2\) gives \(k=10\). Check: \(4-3x\le10\) gives \(x\ge-2\). ✓

### TOP-26 · Linear equations in two variables · Hard · Desmos · computed

A line in the \(xy\)-plane passes through the point \((1,-4)\) and through the point where the graphs of \(3x-y=7\) and \(x+2y=7\) intersect. What is the slope of the line?

**Answer:** 3

**Explanation:** Solve the system: \(y=3x-7\), so \(x+2(3x-7)=7\), \(7x=21\), \(x=3\), \(y=2\). Slope from \((1,-4)\) to \((3,2)\): \(\frac{2-(-4)}{3-1}=3\).

### FIG-01 · Systems of two linear equations in two variables · Very hard · Desmos · computed

                                  x  y  -2  2  4  6  8  -4  -2  2  4  6  8  O       The graph of a system of two linear equations is shown. If the equation \(x+4y=15\) is added to the system, how many solutions \((x,y)\) will the resulting system of three equations have?

- A) Zero
- B) Exactly one
- C) Exactly two
- D) Infinitely many

**Answer:** B

**Explanation:** From the graph, the lines are \(y=-x+6\) (through \((0,6)\) and \((6,0)\)) and \(y=2x-3\) (through \((0,-3)\) with slope 2). They intersect at \((3,3)\). A solution to all three equations must be that point. Check \(x+4y=15\): \(3+4(3)=15\). ✓ So the third line passes through \((3,3)\), and the system has exactly one solution.

### FIG-13 · Linear equations in one variable · Hard · Desmos · computed

\[|-4x+9|=31\]What is the sum of the solutions to the given equation?

**Answer:** 9/2

**Explanation:** An absolute value equals 31 when the inside is 31 or \(-31\). \(-4x+9=31\) gives \(x=-5.5\); \(-4x+9=-31\) gives \(x=10\). The sum is \(4.5\).

### HM-03 · Linear functions · Hard · By hand · computed

A plumber charges \(\$95\) for the first hour of a job and \(\$62\) for each additional hour. Which function \(f\) gives the total charge, in dollars, for a job that takes \(x\) hours, where \(x\) is a whole number and \(x\ge1\)?

- A) \(f(x)=62x+33\)
- B) \(f(x)=62x+95\)
- C) \(f(x)=95x+62\)
- D) \(f(x)=62x-33\)

**Answer:** A

**Explanation:** The first hour costs 95 and each of the remaining \(x-1\) hours costs 62: \(f(x)=95+62(x-1)=62x+33\). Check: \(f(1)=95\) ✓, \(f(2)=157\) ✓. \(62x+95\) is the trap: it charges the first hour twice.

### HM-04 · Linear functions · Very hard · By hand · computed

A print shop charges a \(\$35\) setup fee plus \(\$0.18\) per page for the first \(500\) pages of an order and \(\$0.12\) per page for each page after the first \(500\). Which function \(C\) gives the total cost, in dollars, of an order of \(x\) pages, where \(x \gt 500\)?

- A) \(C(x)=0.12x+65\)
- B) \(C(x)=0.12x+125\)
- C) \(C(x)=0.18x+35\)
- D) \(C(x)=0.12x+35\)

**Answer:** A

**Explanation:** Setup: 35. First 500 pages: \(0.18(500)=90\). Remaining \(x-500\) pages: \(0.12(x-500)=0.12x-60\). Total: \(35+90+0.12x-60=0.12x+65\). \(0.12x+125\) forgets to subtract the 500 pages already charged at the higher rate.

### HM-10 · Systems of two linear equations in two variables · Very hard · By hand · computed

\[3x-4y=10\]\[9x-12y=30\]For each real number \(r\), which of the following points lies on the graph of each equation in the \(xy\)-plane for the given system?

- A) \(\left(r,\ \dfrac{3r-10}{4}\right)\)
- B) \(\left(r,\ \dfrac{10-3r}{4}\right)\)
- C) \(\left(\dfrac{4r-10}{3},\ r\right)\)
- D) \(\left(r,\ 3r-10\right)\)

**Answer:** A

**Explanation:** The second equation is 3 times the first, so both describe the same line, and every point on \(3x-4y=10\) works. Let \(x=r\): \(3r-4y=10\), so \(y=\frac{3r-10}{4}\). Check the others: \(\left(\frac{4r-10}{3},r\right)\) gives \(3x-4y=4r-10-4r=-10\), not 10, and the remaining two don't satisfy the equation for every \(r\).

### MM-01 · Linear equations in one variable · Medium · By hand · computed

If \(3(x-4)+2x=23\), what is the value of \(x\)?

- A) \(\dfrac{27}{5}\)
- B) \(5\)
- C) \(7\)
- D) \(35\)

**Answer:** C

**Explanation:** Distribute: \(3x-12+2x=23\), so \(5x-12=23\), \(5x=35\), and \(x=7\). Forgetting to distribute the 3 to the \(-4\) gives \(3x-4+2x=23\) and \(x=\frac{27}{5}\).

### MM-02 · Linear functions · Medium · By hand · computed

For the linear function \(f\), \(f(2)=11\) and \(f(6)=31\). What is the value of \(f(0)\)?

- A) \(-9\)
- B) \(1\)
- C) \(5\)
- D) \(11\)

**Answer:** B

**Explanation:** The slope is \(\frac{31-11}{6-2}=5\). Going from \(x=2\) back to \(x=0\) lowers \(f\) by \(2\times5=10\), so \(f(0)=11-10=1\). Choice 5 is the slope, not \(f(0)\).

### MM-03 · Linear equations in two variables · Medium · By hand · computed

The graph of \(2x-5y=20\) in the \(xy\)-plane crosses the \(y\)-axis at the point \((0,b)\). What is the value of \(b\)?

- A) \(-10\)
- B) \(-4\)
- C) \(4\)
- D) \(10\)

**Answer:** B

**Explanation:** On the \(y\)-axis, \(x=0\): \(-5y=20\), so \(y=-4\). The value 10 is the \(x\)-intercept (set \(y=0\)), a common mix-up.

### MM-04 · Systems of two linear equations in two variables · Medium · Desmos · computed

\[x+y=17\]\[3x-y=11\]What is the value of \(x\) in the solution \((x,y)\) to the given system of equations?

**Answer:** 7

**Explanation:** Add the equations to eliminate \(y\): \(4x=28\), so \(x=7\) (and \(y=10\)).

### MM-05 · Linear inequalities in one or two variables · Hard · By hand · computed

A delivery van can carry at most \(1{,}500\) pounds, including the driver. The driver weighs \(180\) pounds, and each package weighs \(42\) pounds. What is the greatest number of packages the van can carry on one trip?

**Answer:** 31

**Explanation:** \(180+42p\le1{,}500\) gives \(42p\le1{,}320\), so \(p\le31.43\). The number of packages must be a whole number that satisfies the inequality, so the greatest is 31. Check: 31 packages bring the total to \(1{,}482\) pounds, but 32 would make it \(1{,}524\), over the limit.

### MM-06 · Linear functions · Hard · Desmos · computed

   \(x\)  \(-1\)  \(2\)  \(5\)    \(g(x)\)  \(7\)  \(-2\)  \(-11\)   The table shows three values of \(x\) and their corresponding values of \(g(x)\) for the linear function \(g\). Which equation defines \(g\)?

- A) \(g(x)=-3x+4\)
- B) \(g(x)=-3x+7\)
- C) \(g(x)=3x+4\)
- D) \(g(x)=-\frac{1}{3}x+4\)

**Answer:** A

**Explanation:** The slope is \(\frac{-2-7}{2-(-1)}=\frac{-9}{3}=-3\). Using \((2,-2)\): \(-2=-3(2)+b\), so \(b=4\). Check \((5,-11)\): \(-15+4=-11\) ✓. \(-3x+7\) uses the first \(g\)-value as the intercept, but that value is at \(x=-1\), not \(x=0\).

### MM-07 · Systems of two linear equations in two variables · Hard · Desmos · computed

A school sold \(410\) tickets to its spring play. Student tickets cost \(\$6\) each, adult tickets cost \(\$11\) each, and ticket sales totaled \(\$3{,}135\). How many adult tickets were sold?

**Answer:** 135

**Explanation:** Let \(s\) and \(a\) be the numbers of student and adult tickets: \(s+a=410\) and \(6s+11a=3{,}135\). Multiply the first equation by 6: \(6s+6a=2{,}460\). Subtract: \(5a=675\), so \(a=135\) (and \(s=275\)).

### MM-08 · Systems of two linear equations in two variables · Very hard · By hand · computed

\[3x+ky=7\]\[12x-8y=5\]In the given system of equations, \(k\) is a constant. For what value of \(k\) does the system have no solution?

**Answer:** -2

**Explanation:** No solution means parallel lines: the \(x\)- and \(y\)-coefficients are proportional, but the constants are not. The first equation's \(x\)-coefficient is \(\frac{3}{12}=\frac14\) of the second's, so \(k\) must be \(\frac14(-8)=-2\). Then the left side of the first equation is \(\frac14\) of the second's, but \(7\ne\frac14(5)\), so the lines are parallel and distinct. ✓

### MM-09 · Linear inequalities in one or two variables · Very hard · Desmos · computed

Notebooks cost \(\$3.00\) each and pens cost \(\$1.25\) each. Maya wants to buy at least \(20\) items in total and spend no more than \(\$40.00\). What is the greatest number of notebooks she can buy?

**Answer:** 8

**Explanation:** With \(n\) notebooks and \(p\) pens: \(n+p\ge20\) and \(3n+1.25p\le40\). To fit as many notebooks as possible, buy only as many pens as needed to reach 20 items: \(p=20-n\). Then \(3n+1.25(20-n)\le40\), so \(1.75n\le15\) and \(n\le8.57\). The greatest whole number is 8 (8 notebooks and 12 pens cost \(\$39\)). Nine notebooks and 11 pens would cost \(\$40.75\).

### FA-011 · Linear equations in one variable · Hard · Desmos · computed

\[\dfrac{3x+5}{4}-\dfrac{x-2}{6}=2\]What value of \(x\) is the solution to the given equation?

- A) \(-\frac{17}{7}\)
- B) \(\frac{5}{7}\)
- C) \(\frac{7}{8}\)
- D) \(\frac{13}{7}\)

**Answer:** B

**Explanation:** Multiply both sides by \(12\), the least common multiple of \(4\) and \(6\), to clear the fractions: \(3(3x+5)-2(x-2)=24\). Distribute carefully, including the minus sign in front of the second group: \(7 x + 19=24\), so \(x=\frac{5}{7}\). Forgetting to distribute the minus sign to the \(2\) is the most common error.

### FA-012 · Linear equations in one variable · Hard · Desmos · computed

\[\dfrac{2x-3}{5}-\dfrac{x+4}{3}=-1\]What value of \(x\) is the solution to the given equation?

- A) \(-26\)
- B) \(-\frac{2}{5}\)
- C) \(14\)
- D) \(28\)

**Answer:** C

**Explanation:** Multiply both sides by \(15\), the least common multiple of \(5\) and \(3\), to clear the fractions: \(3(2x-3)-5(x+4)=-15\). Distribute carefully, including the minus sign in front of the second group: \(x - 29=-15\), so \(x=14\). Forgetting to distribute the minus sign to the \(4\) is the most common error.

### FA-013 · Linear equations in one variable · Hard · Desmos · computed

\[\dfrac{5x+1}{6}-\dfrac{2x-3}{4}=3\]What value of \(x\) is the solution to the given equation?

- A) \(-2\)
- B) \(\frac{31}{8}\)
- C) \(\frac{25}{4}\)
- D) \(\frac{43}{4}\)

**Answer:** C

**Explanation:** Multiply both sides by \(12\), the least common multiple of \(6\) and \(4\), to clear the fractions: \(2(5x+1)-3(2x-3)=36\). Distribute carefully, including the minus sign in front of the second group: \(4 x + 11=36\), so \(x=\frac{25}{4}\). Forgetting to distribute the minus sign to the \(3\) is the most common error.

### FA-014 · Linear equations in one variable · Hard · Desmos · computed

\[\dfrac{4x-7}{3}-\dfrac{3x+1}{5}=1\]What value of \(x\) is the solution to the given equation?

- A) \(3\)
- B) \(\frac{39}{11}\)
- C) \(\frac{47}{11}\)
- D) \(\frac{53}{11}\)

**Answer:** D

**Explanation:** Multiply both sides by \(15\), the least common multiple of \(3\) and \(5\), to clear the fractions: \(5(4x-7)-3(3x+1)=15\). Distribute carefully, including the minus sign in front of the second group: \(11 x - 38=15\), so \(x=\frac{53}{11}\). Forgetting to distribute the minus sign to the \(1\) is the most common error.

### FA-021 · Linear equations in one variable · Hard · By hand · computed

\[4(3x-2)-5x=7x+k\]In the given equation, \(k\) is a constant. If the equation has infinitely many solutions, what is the value of \(k\)?

**Answer:** -8

**Explanation:** Simplify the left side: \(4(3x-2)-5x=7x-8\). An equation has infinitely many solutions when both sides are identical, so the \(x\)-terms already match (\(7x\)) and the constants must match too: \(k=-8\).

### FA-022 · Linear equations in one variable · Hard · By hand · computed

\[3(2x+5)+4x=10x+k\]In the given equation, \(k\) is a constant. If the equation has infinitely many solutions, what is the value of \(k\)?

**Answer:** 15

**Explanation:** Simplify the left side: \(3(2x+5)+4x=10x+15\). An equation has infinitely many solutions when both sides are identical, so the \(x\)-terms already match (\(10x\)) and the constants must match too: \(k=15\).

### FA-023 · Linear equations in one variable · Very hard · By hand · computed

\[5(-2x+3)+7x=px+9\]In the given equation, \(p\) is a constant. If the equation has no solution, what is the value of \(p\)?

**Answer:** -3

**Explanation:** Simplify the left side: \(-3x+15\). A linear equation has no solution when the \(x\)-coefficients are equal but the constants are different. So \(p=-3\); then the equation becomes \(-3x+15=-3x+9\), and since \(15\ne9\), no value of \(x\) works. (If the constants also matched, there would be infinitely many solutions instead.)

### FA-024 · Linear equations in one variable · Very hard · By hand · computed

\[6(x-4)-2x=px+9\]In the given equation, \(p\) is a constant. If the equation has no solution, what is the value of \(p\)?

**Answer:** 4

**Explanation:** Simplify the left side: \(4x-24\). A linear equation has no solution when the \(x\)-coefficients are equal but the constants are different. So \(p=4\); then the equation becomes \(4x-24=4x+9\), and since \(-24\ne9\), no value of \(x\) works. (If the constants also matched, there would be infinitely many solutions instead.)

### FA-031 · Linear functions · Hard · Desmos · computed

A candle burns at a constant rate. Its height is 22 centimeters 2 hours after it is lit and 14.5 centimeters 7 hours after it is lit. What is the height of the candle, in centimeters, 9 hours after it is lit?

- A) \(8.5\)
- B) \(11.5\)
- C) \(14.5\)
- D) \(32.5\)

**Answer:** B

**Explanation:** The rate of change is \(\frac{14.5-22}{7-2}=-1.5\) per hour. From \(2\) to \(9\) is \(7\) hours, so the value changes by \(7\times(-1.5)=-10.5\): \(22+(-10.5)=11.5\).

### FA-032 · Linear functions · Hard · Desmos · computed

The temperature in a laboratory freezer decreased at a constant rate after it was switched on. The temperature was 38&deg;F 10 minutes after it was switched on and 8&deg;F 25 minutes after it was switched on. What was the temperature, in degrees Fahrenheit, 40 minutes after the freezer was switched on?

- A) \(-42\)
- B) \(-22\)
- C) \(8\)
- D) \(98\)

**Answer:** B

**Explanation:** The rate of change is \(\frac{8-38}{25-10}=-2\) per minute. From \(10\) to \(40\) is \(30\) minutes, so the value changes by \(30\times(-2)=-60\): \(38+(-60)=-22\).

### FA-033 · Linear functions · Hard · Desmos · computed

A hiker descends a mountain trail at a constant rate. She is at an elevation of 2,250 meters 15 minutes after starting and at 1,900 meters 40 minutes after starting. At what elevation, in meters, did she start her descent?

- A) \(1{,}900\)
- B) \(2{,}040\)
- C) \(2{,}250\)
- D) \(2{,}460\)

**Answer:** D

**Explanation:** The rate of change is \(\frac{1{,}900-2{,}250}{40-15}=-14\) per minute. From \(15\) to \(0\) is \(-15\) minutes, so the value changes by \(-15\times(-14)=210\): \(2{,}250+210=2{,}460\).

### FA-034 · Linear functions · Hard · Desmos · computed

The balance in a savings account increases by the same amount each month. The balance is 1,310 dollars after 4 months and 1,640 dollars after 10 months. What will the balance be, in dollars, after 18 months?

- A) \(540\)
- B) \(1{,}640\)
- C) \(2{,}080\)
- D) \(2{,}300\)

**Answer:** C

**Explanation:** The rate of change is \(\frac{1{,}640-1{,}310}{10-4}=55\) per month. From \(4\) to \(18\) is \(14\) months, so the value changes by \(14\times55=770\): \(1{,}310+770=2{,}080\).

### FA-041 · Linear functions · Hard · Desmos · computed

The function \(f\) is defined by \(f(x)=2x-5\). The function \(g\) is defined by \(g(x)=f(x-3)+4\). What is the \(x\)-coordinate of the \(x\)-intercept of the graph of \(y=g(x)\) in the \(xy\)-plane?

- A) \(-\frac{5}{2}\)
- B) \(\frac{5}{2}\)
- C) \(\frac{7}{2}\)
- D) \(\frac{11}{2}\)

**Answer:** C

**Explanation:** Substitute \(x-3\) for \(x\) in \(f\), then add \(4\): \(g(x)=2(x-3)-5+4=2x-7\). Set \(g(x)=0\): \(x=\frac{7}{2}\). A common slip is shifting the graph the wrong way: \(f(x-3)\) moves the graph right by \(3\).

### FA-042 · Linear functions · Hard · Desmos · computed

The function \(f\) is defined by \(f(x)=-3x+7\). The function \(g\) is defined by \(g(x)=f(x+2)-1\). What is the \(x\)-coordinate of the \(x\)-intercept of the graph of \(y=g(x)\) in the \(xy\)-plane?

- A) \(0\)
- B) \(\frac{1}{3}\)
- C) \(\frac{7}{3}\)
- D) \(4\)

**Answer:** A

**Explanation:** Substitute \(x+2\) for \(x\) in \(f\), then add \(-1\): \(g(x)=-3(x+2)+7-1=-3x\). Set \(g(x)=0\): \(x=0\). A common slip is shifting the graph the wrong way: \(f(x+2)\) moves the graph left by \(2\).

### FA-043 · Linear functions · Hard · Desmos · computed

The function \(f\) is defined by \(f(x)=\frac{1}{2}x+4\). The function \(g\) is defined by \(g(x)=f(x-6)-3\). What is the \(x\)-coordinate of the \(x\)-intercept of the graph of \(y=g(x)\) in the \(xy\)-plane?

- A) \(-8\)
- B) \(-2\)
- C) \(4\)
- D) \(5\)

**Answer:** C

**Explanation:** Substitute \(x-6\) for \(x\) in \(f\), then add \(-3\): \(g(x)=\frac{1}{2}(x-6)+4-3=\frac{1}{2}x-2\). Set \(g(x)=0\): \(x=4\). A common slip is shifting the graph the wrong way: \(f(x-6)\) moves the graph right by \(6\).

### FA-051 · Linear equations in two variables · Hard · Desmos · computed

In the \(xy\)-plane, a line passes through the points \((-2,7)\) and \((4,-2)\). What is the \(x\)-coordinate of the point where the line crosses the \(x\)-axis?

- A) \(-\frac{8}{3}\)
- B) \(-\frac{3}{2}\)
- C) \(\frac{8}{3}\)
- D) \(4\)

**Answer:** C

**Explanation:** The slope is \(\frac{-2-7}{4-(-2)}=-\frac{3}{2}\), so the line is \(y-7=-\frac{3}{2}(x+2)\). Set \(y=0\): \(-7=-\frac{3}{2}(x+2)\), so \(x+2=\frac{14}{3}\) and \(x=\frac{8}{3}\).

### FA-052 · Linear equations in two variables · Hard · Desmos · computed

In the \(xy\)-plane, a line passes through the points \((1,-3)\) and \((6,7)\). What is the \(x\)-coordinate of the point where the line crosses the \(x\)-axis?

- A) \(-5\)
- B) \(-\frac{5}{2}\)
- C) \(2\)
- D) \(\frac{5}{2}\)

**Answer:** D

**Explanation:** The slope is \(\frac{7-(-3)}{6-1}=2\), so the line is \(y+3=2(x-1)\). Set \(y=0\): \(3=2(x-1)\), so \(x-1=\frac{3}{2}\) and \(x=\frac{5}{2}\).

### FA-053 · Linear equations in two variables · Hard · Desmos · computed

In the \(xy\)-plane, a line passes through the points \((-5,-4)\) and \((3,2)\). What is the \(x\)-coordinate of the point where the line crosses the \(x\)-axis?

- A) \(-\frac{1}{3}\)
- B) \(-\frac{1}{4}\)
- C) \(\frac{1}{3}\)
- D) \(\frac{3}{4}\)

**Answer:** C

**Explanation:** The slope is \(\frac{2-(-4)}{3-(-5)}=\frac{3}{4}\), so the line is \(y+4=\frac{3}{4}(x+5)\). Set \(y=0\): \(4=\frac{3}{4}(x+5)\), so \(x+5=\frac{16}{3}\) and \(x=\frac{1}{3}\).

### FA-054 · Linear equations in two variables · Hard · Desmos · computed

In the \(xy\)-plane, a line passes through the points \((2,9)\) and \((8,5)\). What is the \(x\)-coordinate of the point where the line crosses the \(x\)-axis?

- A) \(-\frac{31}{2}\)
- B) \(-\frac{2}{3}\)
- C) \(\frac{31}{3}\)
- D) \(\frac{31}{2}\)

**Answer:** D

**Explanation:** The slope is \(\frac{5-9}{8-2}=-\frac{2}{3}\), so the line is \(y-9=-\frac{2}{3}(x-2)\). Set \(y=0\): \(-9=-\frac{2}{3}(x-2)\), so \(x-2=\frac{27}{2}\) and \(x=\frac{31}{2}\).

### FA-061 · Linear equations in two variables · Very hard · By hand · computed

Line \(\ell\) in the \(xy\)-plane is perpendicular to the graph of \(3x-4y=7\) and passes through the point \((6,-1)\). What is the \(y\)-coordinate of the \(y\)-intercept of line \(\ell\)?

- A) \(-9\)
- B) \(-\frac{11}{2}\)
- C) \(\frac{7}{2}\)
- D) \(7\)

**Answer:** D

**Explanation:** Solve the given equation for \(y\) to find its slope: \(y=\frac{3}{4}x-\frac{7}{4}\), so its slope is \(\frac{3}{4}\). A perpendicular line has the negative reciprocal slope, \(-\frac{4}{3}\). Through \((6,-1)\): \(y+1=-\frac{4}{3}(x-6)\), and at \(x=0\), \(y=-1-(-\frac{4}{3})\cdot6=7\). Using the reciprocal without changing the sign (or just changing the sign) is the trap.

### FA-062 · Linear equations in two variables · Very hard · By hand · computed

Line \(\ell\) in the \(xy\)-plane is perpendicular to the graph of \(2x+5y=10\) and passes through the point \((-4,3)\). What is the \(y\)-coordinate of the \(y\)-intercept of line \(\ell\)?

- A) \(-7\)
- B) \(\frac{7}{5}\)
- C) \(\frac{23}{5}\)
- D) \(13\)

**Answer:** D

**Explanation:** Solve the given equation for \(y\) to find its slope: \(y=-\frac{2}{5}x+2\), so its slope is \(-\frac{2}{5}\). A perpendicular line has the negative reciprocal slope, \(\frac{5}{2}\). Through \((-4,3)\): \(y-3=\frac{5}{2}(x+4)\), and at \(x=0\), \(y=3-\frac{5}{2}\cdot(-4)=13\). Using the reciprocal without changing the sign (or just changing the sign) is the trap.

### FA-063 · Linear equations in two variables · Very hard · By hand · computed

Line \(\ell\) in the \(xy\)-plane is perpendicular to the graph of \(5x+2y=-8\) and passes through the point \((10,1)\). What is the \(y\)-coordinate of the \(y\)-intercept of line \(\ell\)?

- A) \(-24\)
- B) \(-3\)
- C) \(5\)
- D) \(26\)

**Answer:** B

**Explanation:** Solve the given equation for \(y\) to find its slope: \(y=-\frac{5}{2}x-4\), so its slope is \(-\frac{5}{2}\). A perpendicular line has the negative reciprocal slope, \(\frac{2}{5}\). Through \((10,1)\): \(y-1=\frac{2}{5}(x-10)\), and at \(x=0\), \(y=1-\frac{2}{5}\cdot10=-3\). Using the reciprocal without changing the sign (or just changing the sign) is the trap.

### FA-064 · Linear equations in two variables · Very hard · By hand · computed

Line \(\ell\) in the \(xy\)-plane is perpendicular to the graph of \(x-3y=6\) and passes through the point \((2,-5)\). What is the \(y\)-coordinate of the \(y\)-intercept of line \(\ell\)?

- A) \(-11\)
- B) \(-\frac{17}{3}\)
- C) \(-\frac{13}{3}\)
- D) \(1\)

**Answer:** D

**Explanation:** Solve the given equation for \(y\) to find its slope: \(y=\frac{1}{3}x-2\), so its slope is \(\frac{1}{3}\). A perpendicular line has the negative reciprocal slope, \(-3\). Through \((2,-5)\): \(y+5=-3(x-2)\), and at \(x=0\), \(y=-5-(-3)\cdot2=1\). Using the reciprocal without changing the sign (or just changing the sign) is the trap.

### FA-071 · Systems of two linear equations in two variables · Hard · Desmos · computed

A test has 30 questions. Each multiple-choice question is worth 2 points and each essay question is worth 5 points, for a total of 81 points. How many essay questions are on the test?

**Answer:** 7

**Explanation:** Let \(a\) be the number of the first kind and \(b\) the number of the second kind: \(a+b=30\) and \(2a+5b=81\). Substitute \(a=30-b\): \(2(30-b)+5b=81\), which gives \(b=7\) and \(a=23\). The question asks for the essay count: \(7\). (Check: \(7+23=30\).)

### FA-072 · Systems of two linear equations in two variables · Hard · Desmos · computed

A florist sold 64 bouquets on Saturday. Small bouquets cost \(\$18\) each and large bouquets cost \(\$32\) each. The florist's total sales of bouquets were \(\$1{,}516\). How many large bouquets were sold?

**Answer:** 26

**Explanation:** Let \(a\) be the number of the first kind and \(b\) the number of the second kind: \(a+b=64\) and \(18a+32b=1{,}516\). Substitute \(a=64-b\): \(18(64-b)+32b=1{,}516\), which gives \(b=26\) and \(a=38\). The question asks for the large count: \(26\). (Check: \(26+38=64\).)

### FA-073 · Systems of two linear equations in two variables · Hard · Desmos · computed

A jar contains only dimes and quarters. There are 52 coins in the jar, and their total value is \(\$8.50\). How many quarters are in the jar?

**Answer:** 22

**Explanation:** Let \(a\) be the number of the first kind and \(b\) the number of the second kind: \(a+b=52\) and \(0.1a+0.25b=8.50\). Substitute \(a=52-b\): \(0.1(52-b)+0.25b=8.50\), which gives \(b=22\) and \(a=30\). The question asks for the quarters count: \(22\). (Check: \(22+30=52\).)

### FA-074 · Systems of two linear equations in two variables · Hard · Desmos · computed

A theater sold 220 tickets for one performance. Adult tickets cost \(\$14.50\) and child tickets cost \(\$9\). Ticket sales totaled \(\$2{,}750\). How many child tickets were sold?

**Answer:** 80

**Explanation:** Let \(a\) be the number of the first kind and \(b\) the number of the second kind: \(a+b=220\) and \(14.5a+9b=2{,}750\). Substitute \(a=220-b\): \(14.5(220-b)+9b=2{,}750\), which gives \(b=80\) and \(a=140\). The question asks for the child count: \(80\). (Check: \(80+140=220\).)

### FA-081 · Systems of two linear equations in two variables · Very hard · Desmos · computed

\[kx+6y=9\]\[2x+3y=5\]In the given system of equations, \(k\) is a constant. For what value of \(k\) does the system have no solution?

**Answer:** 4

**Explanation:** No solution means parallel lines: the coefficients are proportional but the constants are not. \(6\) is \(2\) times \(3\), so \(k\) must be \(2\times2=4\). Then the first equation's left side is twice the second's, but \(9\ne2\times5\), so the lines are parallel and never meet.

### FA-082 · Systems of two linear equations in two variables · Very hard · By hand · computed

\[3x+ay=12\]\[bx-2y=8\]In the given system of equations, \(a\) and \(b\) are constants. If the system has infinitely many solutions, what is the value of \(a+b\)?

**Answer:** -1

**Explanation:** Infinitely many solutions means the two equations describe the same line, so one is a multiple of the other. Compare the constants: \(8=\frac23\times12\). So every coefficient of the second equation is \(\frac23\) of the first's: \(b=\frac23(3)=2\) and \(-2=\frac23a\), so \(a=-3\). Then \(a+b=-1\).

### FA-083 · Systems of two linear equations in two variables · Very hard · By hand · computed

\[4x-ky=10\]\[6x+9y=c\]In the given system of equations, \(k\) and \(c\) are constants. If the system has infinitely many solutions, what is the value of \(kc\)?

**Answer:** -90

**Explanation:** The second equation must be a multiple of the first. The \(x\)-coefficients give the multiplier: \(\frac64=\frac32\). Then \(9=\frac32(-k)\), so \(k=-6\), and \(c=\frac32(10)=15\). So \(kc=(-6)(15)=-90\).

### FA-084 · Systems of two linear equations in two variables · Very hard · Desmos · computed

\[ax+5y=7\]\[3x+10y=11\]In the given system of equations, \(a\) is a constant. For what value of \(a\) does the system have no solution?

**Answer:** 3/2

**Explanation:** For no solution, the lines must be parallel: \(\frac{a}{3}=\frac{5}{10}\), so \(a=\frac32\). The constants aren't in the same ratio (\(\frac{7}{11}\ne\frac12\)), so the lines are distinct parallel lines. Enter 3/2 or 1.5.

### FA-091 · Systems of two linear equations in two variables · Hard · By hand · computed

\[3x+5y=41\]\[5x+3y=39\]If \((x,y)\) is the solution to the given system of equations, what is the value of \(x+y\)?

**Answer:** 10

**Explanation:** Add the equations: \(8x+8y=80\), so \(x+y=\frac{80}{8}=10\). Solving for \(x\) and \(y\) separately (\(x=\frac{9}{2}\), \(y=\frac{11}{2}\)) also works but takes longer; the coefficients are swapped on purpose so that combining the equations is faster.

### FA-092 · Systems of two linear equations in two variables · Very hard · By hand · computed

\[7x+4y=50\]\[4x+7y=38\]If \((x,y)\) is the solution to the given system of equations, what is the value of \(x-y\)?

**Answer:** 4

**Explanation:** Subtract the second equation from the first: \(3x-3y=12\), so \(3(x-y)=12\) and \(x-y=4\). Solving for \(x\) and \(y\) separately (\(x=6\), \(y=2\)) also works but takes longer; the coefficients are swapped on purpose so that combining the equations is faster.

### FA-093 · Systems of two linear equations in two variables · Hard · By hand · computed

\[9x+2y=64\]\[2x+9y=24\]If \((x,y)\) is the solution to the given system of equations, what is the value of \(x+y\)?

**Answer:** 8

**Explanation:** Add the equations: \(11x+11y=88\), so \(x+y=\frac{88}{11}=8\). Solving for \(x\) and \(y\) separately (\(x=\frac{48}{7}\), \(y=\frac{8}{7}\)) also works but takes longer; the coefficients are swapped on purpose so that combining the equations is faster.

### FA-094 · Systems of two linear equations in two variables · Very hard · By hand · computed

\[6x+11y=13\]\[11x+6y=43\]If \((x,y)\) is the solution to the given system of equations, what is the value of \(x-y\)?

**Answer:** 6

**Explanation:** Subtract the second equation from the first: \(-5x+5y=-30\), so \(-5(x-y)=-30\) and \(x-y=6\). Solving for \(x\) and \(y\) separately (\(x=\frac{79}{17}\), \(y=-\frac{23}{17}\)) also works but takes longer; the coefficients are swapped on purpose so that combining the equations is faster.

### FA-101 · Linear inequalities in one or two variables · Hard · By hand · computed

A school has \(\$2{,}400\) to spend on a field trip. The bus costs \(\$650\), and admission is \(\$28.50\) per student. What is the greatest number of students who can go on the trip?

- A) \(60\)
- B) \(61\)
- C) \(62\)
- D) \(84\)

**Answer:** B

**Explanation:** \(\$650+\$28.50n\le\$2{,}400\), so \(28.5n\le1{,}750\) and \(n\le61.4\ldots\) The number of students must be a whole number, so round  down : \(61\). Rounding up would go over budget.

### FA-102 · Linear inequalities in one or two variables · Hard · By hand · computed

A salesperson earns a monthly base salary of \(\$1{,}400\) plus a commission of 6% of her sales. What is the least amount of sales, in dollars, she needs in a month to earn at least \(\$3{,}200\)?

- A) \(3{,}000\)
- B) \(30{,}000\)
- C) \(53{,}334\)
- D) \(76{,}667\)

**Answer:** B

**Explanation:** Earnings are \(1{,}400+0.06s\). Set \(1{,}400+0.06s\ge3{,}200\): \(0.06s\ge1{,}800\), so \(s\ge\frac{1{,}800}{0.06}=30{,}000\). The least amount of sales is \(\$30{,}000\). Using the whole \(\$3{,}200\) instead of subtracting the base salary first is the trap.

### FA-103 · Linear inequalities in one or two variables · Hard · By hand · computed

An elevator can safely carry at most 2,000 pounds. A worker who weighs 205 pounds is moving boxes that each weigh 65 pounds. What is the greatest number of boxes the worker can take in the elevator in one trip?

- A) \(26\)
- B) \(27\)
- C) \(28\)
- D) \(30\)

**Answer:** B

**Explanation:** \(205+65b\le2{,}000\), so \(65b\le1{,}795\) and \(b\le27.62\ldots\) Round down to a whole number of boxes: \(27\). Check: \(27\) boxes bring the total to \(1{,}960\) pounds; one more would make \(2{,}025\).

### FA-104 · Linear inequalities in one or two variables · Hard · By hand · computed

A gym charges a \(\$120\) sign-up fee plus \(\$29\) per month. A second gym charges no sign-up fee and \(\$45\) per month. After how many months will the total cost at the second gym first be greater than at the first gym?

- A) \(4\)
- B) \(7\)
- C) \(8\)
- D) \(9\)

**Answer:** C

**Explanation:** After \(m\) months the first gym costs \(120+29m\) and the second costs \(45m\). The second is greater when \(45m\gt120+29m\), so \(16m\gt120\) and \(m\gt7.5\). The first whole month that works is \(8\). (At \(7\) months the costs are \(323\) and \(315\); at \(8\) they are \(352\) and \(360\).)

### FA-111 · Linear inequalities in one or two variables · Hard · Desmos · computed

\[y\lt -2x+7\]\[y\ge x-5\]Which point \((x,y)\) is a solution to the given system of inequalities?

- A) \((1,3)\)
- B) \((3,2)\)
- C) \((4,1)\)
- D) \((0,-6)\)

**Answer:** A

**Explanation:** Test each point in both inequalities. For \((1,3)\): \(3\lt 5\) ✓ and \(3\ge -4\) ✓. Each of the other points fails at least one inequality. Watch the boundary: a strict inequality (\(\lt\) or \(\gt\)) excludes points on its line.

### FA-112 · Linear inequalities in one or two variables · Hard · Desmos · computed

\[y\gt 3x-4\]\[y\le -x+6\]Which point \((x,y)\) is a solution to the given system of inequalities?

- A) \((2,3)\)
- B) \((2,5)\)
- C) \((4,1)\)
- D) \((-1,-8)\)

**Answer:** A

**Explanation:** Test each point in both inequalities. For \((2,3)\): \(3\gt 2\) ✓ and \(3\le 4\) ✓. Each of the other points fails at least one inequality. Watch the boundary: a strict inequality (\(\lt\) or \(\gt\)) excludes points on its line.

### FA-113 · Linear inequalities in one or two variables · Hard · Desmos · computed

\[y\ge \frac{1}{2}x+1\]\[y\lt -2x+9\]Which point \((x,y)\) is a solution to the given system of inequalities?

- A) \((2,3)\)
- B) \((4,2)\)
- C) \((0,0)\)
- D) \((5,-2)\)

**Answer:** A

**Explanation:** Test each point in both inequalities. For \((2,3)\): \(3\ge 2\) ✓ and \(3\lt 5\) ✓. Each of the other points fails at least one inequality. Watch the boundary: a strict inequality (\(\lt\) or \(\gt\)) excludes points on its line.

### FA-114 · Linear inequalities in one or two variables · Hard · Desmos · computed

\[y\le -x+2\]\[y\gt 2x-7\]Which point \((x,y)\) is a solution to the given system of inequalities?

- A) \((3,-2)\)
- B) \((1,-6)\)
- C) \((5,0)\)
- D) \((0,2)\)

**Answer:** D

**Explanation:** Test each point in both inequalities. For \((0,2)\): \(2\le 2\) ✓ and \(2\gt -7\) ✓. Each of the other points fails at least one inequality. Watch the boundary: a strict inequality (\(\lt\) or \(\gt\)) excludes points on its line.

### FA-121 · Linear equations in two variables · Hard · By hand · computed

The equation \(4x+3y=60\) relates two quantities \(x\) and \(y\). If \(x\) increases by \(6\), by how much does \(y\) decrease?

- A) \(\frac{9}{2}\)
- B) \(8\)
- C) \(20\)
- D) \(24\)

**Answer:** B

**Explanation:** Solve for \(y\): \(y=-\frac{4}{3}x+20\). The slope is \(-\frac{4}{3}\), so each 1-unit increase in \(x\) lowers \(y\) by \(\frac{4}{3}\). An increase of \(6\) lowers \(y\) by \(6\times\frac{4}{3}=8\). The constant \(60\) doesn't matter.

### FA-122 · Linear equations in two variables · Hard · By hand · computed

The equation \(5x+2y=40\) relates two quantities \(x\) and \(y\). If \(x\) increases by \(8\), by how much does \(y\) decrease?

- A) \(\frac{16}{5}\)
- B) \(20\)
- C) \(21\)
- D) \(40\)

**Answer:** B

**Explanation:** Solve for \(y\): \(y=-\frac{5}{2}x+20\). The slope is \(-\frac{5}{2}\), so each 1-unit increase in \(x\) lowers \(y\) by \(\frac{5}{2}\). An increase of \(8\) lowers \(y\) by \(8\times\frac{5}{2}=20\). The constant \(40\) doesn't matter.

### FA-123 · Linear equations in two variables · Hard · By hand · computed

The equation \(3x+7y=84\) relates two quantities \(x\) and \(y\). If \(x\) increases by \(14\), by how much does \(y\) decrease?

- A) \(6\)
- B) \(12\)
- C) \(\frac{98}{3}\)
- D) \(42\)

**Answer:** A

**Explanation:** Solve for \(y\): \(y=-\frac{3}{7}x+12\). The slope is \(-\frac{3}{7}\), so each 1-unit increase in \(x\) lowers \(y\) by \(\frac{3}{7}\). An increase of \(14\) lowers \(y\) by \(14\times\frac{3}{7}=6\). The constant \(84\) doesn't matter.

### FA-131 · Linear inequalities in one or two variables · Hard · By hand · computed

How many integers \(x\) satisfy \(-7\lt 3x-4\le 14\)?

- A) \(6\)
- B) \(7\)
- C) \(8\)
- D) \(9\)

**Answer:** B

**Explanation:** Add \(4\) to all three parts and divide by \(3\): \(-1\lt x\le 6\). The integers that work are \(0\) through \(6\): \(7\) integers. Check each endpoint against the original inequality before counting it.

### FA-132 · Linear inequalities in one or two variables · Hard · By hand · computed

How many integers \(x\) satisfy \(-9\le 2x+5\lt 17\)?

- A) \(12\)
- B) \(13\)
- C) \(14\)
- D) \(15\)

**Answer:** B

**Explanation:** Subtract \(5\) from all three parts and divide by \(2\): \(-7\le x\lt 6\). The integers that work are \(-7\) through \(5\): \(13\) integers. Check each endpoint against the original inequality before counting it.

### FA-133 · Linear inequalities in one or two variables · Very hard · By hand · computed

How many integers \(x\) satisfy \(1\lt -4x+9\lt 25\)?

- A) \(4\)
- B) \(5\)
- C) \(6\)
- D) \(7\)

**Answer:** B

**Explanation:** Subtract \(9\) from all three parts and divide by \(-4\) (dividing by a negative number reverses both inequality signs): \(-4\lt x\lt 2\). The integers that work are \(-3\) through \(1\): \(5\) integers. Check each endpoint against the original inequality before counting it.

### FA-141 · Linear equations in one variable · Medium · By hand · computed

A phone plan charges \(\$35\) per month plus \(\$0.10\) for each text message. One month's bill was \(\$47.40\). How many text messages were sent that month?

- A) \(124\)
- B) \(134\)
- C) \(474\)
- D) \(824\)

**Answer:** A

**Explanation:** Write the equation \(35+0.1x=47.4\). Subtract \(35\): \(0.1x=12.4\). Divide: \(x=124\).

### FA-142 · Linear equations in one variable · Medium · By hand · computed

A plumber charges a \(\$75\) visit fee plus \(\$60\) per hour. A repair cost \(\$255\) in all. How many hours did the repair take?

- A) \(3\)
- B) \(4.25\)
- C) \(5.5\)
- D) \(13\)

**Answer:** A

**Explanation:** Write the equation \(75+60x=255\). Subtract \(75\): \(60x=180\). Divide: \(x=3\).

### FA-143 · Linear equations in one variable · Medium · By hand · computed

A taxi ride costs \(\$3.50\) plus \(\$2.50\) per mile. A ride cost \(\$26.50\). How many miles long was the ride?

- A) \(9.2\)
- B) \(10.6\)
- C) \(12\)
- D) \(19.2\)

**Answer:** A

**Explanation:** Write the equation \(3.5+2.5x=26.5\). Subtract \(3.5\): \(2.5x=23\). Divide: \(x=9.2\).

### FA-144 · Linear equations in one variable · Medium · By hand · computed

A pool holds \(1{,}200\) gallons of water when a hose begins filling it at a rate of \(15\) gallons per minute. After how many minutes will the pool hold \(3{,}000\) gallons?

- A) \(120\)
- B) \(130\)
- C) \(200\)
- D) \(280\)

**Answer:** A

**Explanation:** Write the equation \(1{,}200+15x=3{,}000\). Subtract \(1{,}200\): \(15x=1{,}800\). Divide: \(x=120\).

### FA-151 · Linear functions · Hard · Desmos · computed

For the linear function \(f\), the table shows three values of \(x\) and their corresponding values of \(f(x)\).   \(x\)  \(f(x)\)    \(-2\)  \(-12\)    \(4\)  \(3\)    \(10\)  \(18\)   Function \(f\) is defined by \(f(x)=ax+b\), where \(a\) and \(b\) are constants. What is the value of \(a+b\)?

**Answer:** -9/2

**Explanation:** Write \(f(x)=ax+b\). The slope is \(a=\frac{3-(-12)}{4-(-2)}=\frac{5}{2}\). Substitute a point: \(-12=\frac{5}{2}(-2)+b\), so \(b=-7\). Then \(a+b=\frac{5}{2}+(-7)=-\frac{9}{2}\). Check the third row to make sure the equation fits every point.

### FA-152 · Linear functions · Hard · Desmos · computed

For the linear function \(f\), the table shows three values of \(x\) and their corresponding values of \(f(x)\).   \(x\)  \(f(x)\)    \(1\)  \(19\)    \(5\)  \(7\)    \(9\)  \(-5\)   What is the value of \(f(20)\)?

**Answer:** -38

**Explanation:** Write \(f(x)=ax+b\). The slope is \(a=\frac{7-19}{5-1}=-3\). Substitute a point: \(19=-3(1)+b\), so \(b=22\). Then \(f(20)=-3(20)+22=-38\). Check the third row to make sure the equation fits every point.

### FA-153 · Linear functions · Hard · Desmos · computed

For the linear function \(f\), the table shows three values of \(x\) and their corresponding values of \(f(x)\).   \(x\)  \(f(x)\)    \(-6\)  \(17\)    \(3\)  \(5\)    \(12\)  \(-7\)   Function \(f\) is defined by \(f(x)=ax+b\), where \(a\) and \(b\) are constants. What is the value of \(a+b\)?

**Answer:** 23/3

**Explanation:** Write \(f(x)=ax+b\). The slope is \(a=\frac{5-17}{3-(-6)}=-\frac{4}{3}\). Substitute a point: \(17=-\frac{4}{3}(-6)+b\), so \(b=9\). Then \(a+b=-\frac{4}{3}+9=\frac{23}{3}\). Check the third row to make sure the equation fits every point.

### FA-154 · Linear functions · Hard · Desmos · computed

For the linear function \(f\), the table shows three values of \(x\) and their corresponding values of \(f(x)\).   \(x\)  \(f(x)\)    \(3\)  \(-10\)    \(6\)  \(11\)    \(11\)  \(46\)   What is the value of \(f(20)\)?

**Answer:** 109

**Explanation:** Write \(f(x)=ax+b\). The slope is \(a=\frac{11-(-10)}{6-3}=7\). Substitute a point: \(-10=7(3)+b\), so \(b=-31\). Then \(f(20)=7(20)+(-31)=109\). Check the third row to make sure the equation fits every point.

### FA-161 · Linear functions · Hard · Desmos · computed

A linear model estimates the population of a city from \(1995\) to \(2020\). The model estimates the value was \(64\) thousand in \(1995\), \(231\) thousand in \(2015\), and \(x\) thousand in \(2020\). To the nearest whole number, what is the value of \(x\)?

**Answer:** 273

**Explanation:** The model changes by \(\frac{231-64}{2015-1995}=8.35\) per year. From \(1995\) to \(2020\) is \(25\) years, so \(x=64+25\times8.35\approx272.75\), which rounds to \(273\). Using the change from \(2015\) instead of \(1995\) works too: \(231+5\times8.35\).

### FA-162 · Linear functions · Hard · Desmos · computed

A linear model estimates the number of members of a hiking club from \(2004\) to \(2021\). The model estimates the value was \(312\) in \(2004\), \(579\) in \(2016\), and \(x\) in \(2021\). To the nearest whole number, what is the value of \(x\)?

**Answer:** 690

**Explanation:** The model changes by \(\frac{579-312}{2016-2004}=22.25\) per year. From \(2004\) to \(2021\) is \(17\) years, so \(x=312+17\times22.25\approx690.25\), which rounds to \(690\). Using the change from \(2016\) instead of \(2004\) works too: \(579+5\times22.25\).

### FA-163 · Linear functions · Hard · Desmos · computed

A linear model estimates the average price of a used car in a certain region from \(2010\) to \(2023\). The model estimates the value was \(118\) hundred dollars in \(2010\), \(163\) hundred dollars in \(2018\), and \(x\) hundred dollars in \(2023\). To the nearest whole number, what is the value of \(x\)?

**Answer:** 191

**Explanation:** The model changes by \(\frac{163-118}{2018-2010}=5.625\) per year. From \(2010\) to \(2023\) is \(13\) years, so \(x=118+13\times5.625\approx191.12\), which rounds to \(191\). Using the change from \(2018\) instead of \(2010\) works too: \(163+5\times5.625\).

### FA-171 · Linear functions · Medium · By hand · computed

If \(f(x)=x+5\) and \(g(x)=4x\), what is the value of \(6f(3)-g(3)\)?

- A) \(20\)
- B) \(36\)
- C) \(48\)
- D) \(60\)

**Answer:** B

**Explanation:** \(f(3)=8\) and \(g(3)=12\), so \(6f(3)-g(3)=6(8)-1(12)=36\).

### FA-172 · Linear functions · Medium · By hand · computed

If \(f(x)=3x-4\) and \(g(x)=-2x+5\), what is the value of \(2f(4)+3g(4)\)?

- A) \(5\)
- B) \(7\)
- C) \(16\)
- D) \(25\)

**Answer:** B

**Explanation:** \(f(4)=8\) and \(g(4)=-3\), so \(2f(4)+3g(4)=2(8)+3(-3)=7\).

### FA-173 · Linear functions · Medium · By hand · computed

If \(f(x)=\frac{1}{2}x+8\) and \(g(x)=4x-3\), what is the value of \(6f(6)-g(6)\)?

- A) \(32\)
- B) \(45\)
- C) \(66\)
- D) \(87\)

**Answer:** B

**Explanation:** \(f(6)=11\) and \(g(6)=21\), so \(6f(6)-g(6)=6(11)-1(21)=45\).

### FA-181 · Linear functions · Medium · Desmos · computed

In the \(xy\)-plane, the graph of the linear function \(f\) contains the points \((0,-3)\) and \((6,21)\). Which equation defines \(f\)?

- A) \(f(x)=4x-3\)
- B) \(f(x)=4x+3\)
- C) \(f(x)=\frac{1}{4}x-3\)
- D) \(f(x)=-4x-3\)

**Answer:** A

**Explanation:** The slope is \(\frac{21-(-3)}{6-0}=4\), and substituting \((0,-3)\) gives \(b=-3\): \(f(x)=4x-3\). Check: \(f(6)=21\) ✓.

### FA-182 · Linear functions · Medium · Desmos · computed

In the \(xy\)-plane, the graph of the linear function \(f\) contains the points \((5,17)\) and \((8,26)\). Which equation defines \(f\)?

- A) \(f(x)=3x+2\)
- B) \(f(x)=3x-2\)
- C) \(f(x)=\frac{1}{3}x+2\)
- D) \(f(x)=-3x+32\)

**Answer:** A

**Explanation:** The slope is \(\frac{26-17}{8-5}=3\), and substituting \((5,17)\) gives \(b=2\): \(f(x)=3x+2\). Check: \(f(8)=26\) ✓.

### FA-183 · Linear functions · Medium · Desmos · computed

In the \(xy\)-plane, the graph of the linear function \(f\) contains the points \((-3,11)\) and \((5,-5)\). Which equation defines \(f\)?

- A) \(f(x)=-2x+5\)
- B) \(f(x)=-2x-5\)
- C) \(f(x)=-\frac{1}{2}x+5\)
- D) \(f(x)=2x+17\)

**Answer:** A

**Explanation:** The slope is \(\frac{-5-11}{5-(-3)}=-2\), and substituting \((-3,11)\) gives \(b=5\): \(f(x)=-2x+5\). Check: \(f(5)=-5\) ✓.

### FA-191 · Linear functions · Very hard · Desmos · computed

For line \(h\), the table shows three values of \(x\) and their corresponding values of \(y\).   \(x\)  \(y\)    \(-2\)  \(11\)    \(1\)  \(5\)    \(4\)  \(-1\)   Line \(k\) is the result of translating line \(h\) down \(5\) units in the \(xy\)-plane. What is the \(x\)-coordinate of the \(x\)-intercept of line \(k\)?

**Answer:** 1

**Explanation:** Line \(h\) has slope \(-2\) and \(y\)-intercept \(7\): \(y=-2x+7\). Translating down \(5\) gives line \(k\): \(y=-2x+2\). Set \(y=0\): \(x=1\). Finding line \(h\)'s \(x\)-intercept instead is the trap.

### FA-192 · Linear functions · Very hard · Desmos · computed

For line \(h\), the table shows three values of \(x\) and their corresponding values of \(y\).   \(x\)  \(y\)    \(0\)  \(-8\)    \(3\)  \(-2\)    \(6\)  \(4\)   Line \(k\) is the result of translating line \(h\) up \(7\) units in the \(xy\)-plane. What is the \(x\)-coordinate of the \(x\)-intercept of line \(k\)?

**Answer:** 1/2

**Explanation:** Line \(h\) has slope \(2\) and \(y\)-intercept \(-8\): \(y=2x-8\). Translating up \(7\) gives line \(k\): \(y=2x-1\). Set \(y=0\): \(x=\frac{1}{2}\). Finding line \(h\)'s \(x\)-intercept instead is the trap.

### FA-201 · Linear equations in two variables · Medium · By hand · computed

A line in the \(xy\)-plane has a slope of \(6\) and passes through the point \((0,-11)\). The equation \(y=px+r\) defines the line, where \(p\) and \(r\) are constants. What is the value of \(p+r\)?

**Answer:** -5

**Explanation:** The slope is \(p=6\), and the line passes through \((0,-11)\), which is its \(y\)-intercept, so \(r=-11\). Then \(p+r=-5\).

### FA-202 · Linear equations in two variables · Hard · Desmos · computed

In the \(xy\)-plane, line \(p\) has a slope of \(-\dfrac{4}{3}\) and an \(x\)-intercept of \((-9,0)\). What is the \(y\)-coordinate of the \(y\)-intercept of line \(p\)?

**Answer:** -12

**Explanation:** From \((-9,0)\) to \(x=0\) is 9 units to the right, and the slope says \(y\) falls \(\frac43\) for each unit: \(0-\frac43(9)=-12\).

### FA-203 · Linear equations in two variables · Medium · By hand · computed

A volunteer signed up for \(34\) hours of service at a food bank. The equation \(3x+5y=34\) represents this situation, where \(x\) is the number of weekday shifts and \(y\) is the number of weekend shifts the volunteer signed up for. How many more hours long is each weekend shift than each weekday shift?

**Answer:** 2

**Explanation:** In \(3x+5y=34\), each weekday shift contributes 3 hours and each weekend shift 5 hours (the coefficients). So each weekend shift is \(5-3=2\) hours longer. Solving for \(x\) or \(y\) isn't needed.

### FA-204 · Linear equations in two variables · Hard · By hand · computed

\[24x+60y=300\]The given equation relates the volume of sand \(x\), in cubic feet, and the volume of gravel \(y\), in cubic feet, in a mixture that weighs \(300\) pounds. If the mixture contains \(2\) cubic feet of gravel, how many cubic feet of sand does it contain?

**Answer:** 15/2

**Explanation:** Substitute \(y=2\): \(24x+120=300\), so \(24x=180\) and \(x=7.5\) cubic feet.

### FA-205 · Linear equations in two variables · Very hard · Desmos · computed

\[3x+8y=2\]\[ax+by=2\]In the given pair of equations, \(a\) and \(b\) are constants. The graph of this pair of equations in the \(xy\)-plane is a pair of perpendicular lines. Which of the following pairs of equations also represents a pair of perpendicular lines?

- A) \(6x+8y=2\) and \(ax+2by=2\)
- B) \(6x+8y=2\) and \(ax-2by=2\)
- C) \(3x+8y=2\) and \(2ax+by=2\)
- D) \(3x-8y=2\) and \(ax+by=2\)

**Answer:** A

**Explanation:** Perpendicular slopes multiply to \(-1\). The given lines have slopes \(-\frac38\) and \(-\frac ab\), so \(\left(-\frac38\right)\left(-\frac ab\right)=-1\), which means \(\frac ab=-\frac83\). For \(6x+8y=2\) and \(ax+2by=2\), the slopes are \(-\frac34\) and \(-\frac{a}{2b}=-\frac12\left(-\frac83\right)=\frac43\), and \(\left(-\frac34\right)\left(\frac43\right)=-1\). ✓ In the other choices the product of the slopes is \(1\), \(-2\), or \(1\), so those lines aren't perpendicular.

### FA-206 · Linear equations in two variables · Hard · By hand · reasoning

\[2x+2y=58\]A rectangular garden has a length of \(x\) meters and a width of \(y\) meters. The given equation represents this situation. Which of the following is the best interpretation of \(58\) in this context?

- A) The perimeter, in meters, of the garden
- B) The length, in meters, of the garden
- C) The area, in square meters, of the garden
- D) The combined length, in meters, of one length and one width

**Answer:** A

**Explanation:** \(2x+2y\) is \(x+x+y+y\), the sum of all four side lengths, so \(58\) is the perimeter of the garden in meters. One length plus one width would be half of that, \(29\).

### EA-011 · Linear equations in one variable · Easy · By hand · computed

\[7x+25=88\]What value of \(x\) is the solution to the given equation?

- A) \(-\frac{87}{7}\)
- B) \(9\)
- C) \(\frac{113}{7}\)
- D) \(63\)

**Answer:** B

**Explanation:** Subtract \(25\) from both sides: \(7x=63\). Then divide by \(7\): \(x=9\). Adding \(25\) instead gives \(x=\frac{113}{7}\), a common slip.

### EA-012 · Linear equations in one variable · Easy · By hand · computed

\[4x-15=33\]What value of \(x\) is the solution to the given equation?

- A) \(4.5\)
- B) \(12\)
- C) \(23.25\)
- D) \(48\)

**Answer:** B

**Explanation:** Add \(15\) to both sides: \(4x=48\). Then divide by \(4\): \(x=12\). Subtracting \(15\) instead gives \(x=4.5\), a common slip.

### EA-013 · Linear equations in one variable · Easy · By hand · computed

\[9x+12=-24\]What value of \(x\) is the solution to the given equation?

- A) \(-36\)
- B) \(-\frac{44}{3}\)
- C) \(-4\)
- D) \(-\frac{4}{3}\)

**Answer:** C

**Explanation:** Subtract \(12\) from both sides: \(9x=-36\). Then divide by \(9\): \(x=-4\). Adding \(12\) instead gives \(x=-\frac{4}{3}\), a common slip.

### EA-014 · Linear equations in one variable · Easy · By hand · computed

\[4x+2.5=18.5\]What value of \(x\) is the solution to the given equation?

- A) \(2.125\)
- B) \(4\)
- C) \(5.25\)
- D) \(16\)

**Answer:** B

**Explanation:** Subtract \(2.5\) from both sides: \(4x=16\). Then divide by \(4\): \(x=4\). Adding \(2.5\) instead gives \(x=5.25\), a common slip.

### EA-021 · Linear equations in one variable · Easy · By hand · computed

A gym charges a one-time fee of \$40 plus \$25 per month. Which equation gives the total cost \(C\), in dollars, of a membership for \(m\) months?

- A) \(C=25m+40\)
- B) \(C=40m+25\)
- C) \(C=65m\)
- D) \(C=25m-40\)

**Answer:** A

**Explanation:** The \$25 comes once for each unit of \(m\), so it multiplies \(m\); the \$40 counts only once. That gives \(C=25m+40\). Swapping the two numbers puts the one-time amount on \(m\).

### EA-022 · Linear equations in one variable · Easy · By hand · computed

A plumber charges \$65 for a visit plus \$48 for each hour of work. Which equation gives the total charge \(C\), in dollars, for a job that takes \(h\) hours?

- A) \(C=48h+65\)
- B) \(C=65h+48\)
- C) \(C=113h\)
- D) \(C=48h-65\)

**Answer:** A

**Explanation:** The \$48 comes once for each unit of \(h\), so it multiplies \(h\); the \$65 counts only once. That gives \(C=48h+65\). Swapping the two numbers puts the one-time amount on \(h\).

### EA-023 · Linear equations in one variable · Easy · By hand · computed

A bike rental costs \$12 plus \$7 per hour. Which equation gives the total cost \(C\), in dollars, of renting a bike for \(h\) hours?

- A) \(C=7h+12\)
- B) \(C=12h+7\)
- C) \(C=19h\)
- D) \(C=7h-12\)

**Answer:** A

**Explanation:** The \$7 comes once for each unit of \(h\), so it multiplies \(h\); the \$12 counts only once. That gives \(C=7h+12\). Swapping the two numbers puts the one-time amount on \(h\).

### EA-024 · Linear equations in one variable · Easy · By hand · computed

A school club has \$150 in its account and adds \$20 each week. Which equation gives the amount \(A\), in dollars, in the account after \(w\) weeks?

- A) \(A=20w+150\)
- B) \(A=150w+20\)
- C) \(A=170w\)
- D) \(A=20w-150\)

**Answer:** A

**Explanation:** The \$20 comes once for each unit of \(w\), so it multiplies \(w\); the \$150 counts only once. That gives \(A=20w+150\). Swapping the two numbers puts the one-time amount on \(w\).

### EA-031 · Linear functions · Easy · Desmos · computed

\[y=3x-7\]What is the \(y\)-intercept of the graph of this equation in the \(xy\)-plane?

- A) \((0,-7)\)
- B) \((0,3)\)
- C) \((-7,0)\)
- D) \((3,0)\)

**Answer:** A

**Explanation:** In \(y=mx+b\), the \(y\)-intercept is \((0,b)\). Here \(b=-7\), so the \(y\)-intercept is \((0,-7)\). The slope is \(3\), not part of the intercept.

### EA-032 · Linear functions · Easy · By hand · computed

\[y=-2x+9\]What is the slope of the graph of this equation in the \(xy\)-plane?

- A) \(-2\)
- B) \(9\)
- C) \(2\)
- D) \(7\)

**Answer:** A

**Explanation:** In \(y=mx+b\), the slope is the coefficient of \(x\): \(-2\). The constant \(9\) is the \(y\)-intercept.

### EA-033 · Linear functions · Easy · Desmos · computed

\[y=\frac{1}{2}x+4\]What is the \(y\)-intercept of the graph of this equation in the \(xy\)-plane?

- A) \((0,4)\)
- B) \((0,\frac{1}{2})\)
- C) \((4,0)\)
- D) \((\frac{1}{2},0)\)

**Answer:** A

**Explanation:** In \(y=mx+b\), the \(y\)-intercept is \((0,b)\). Here \(b=4\), so the \(y\)-intercept is \((0,4)\). The slope is \(\frac{1}{2}\), not part of the intercept.

### EA-034 · Linear functions · Easy · By hand · computed

\[y=5x+1\]What is the slope of the graph of this equation in the \(xy\)-plane?

- A) \(5\)
- B) \(1\)
- C) \(-5\)
- D) \(6\)

**Answer:** A

**Explanation:** In \(y=mx+b\), the slope is the coefficient of \(x\): \(5\). The constant \(1\) is the \(y\)-intercept.

### EA-041 · Linear functions · Easy · By hand · computed

The function \(f\) is defined by \(f(x)=4x-9\). What is the value of \(f(5)\)?

**Answer:** 11

**Explanation:** Substitute \(x=5\): \(f(5)=4(5)-9=11\).

### EA-042 · Linear functions · Easy · By hand · computed

The function \(f\) is defined by \(f(x)=-3x+20\). What is the value of \(f(6)\)?

**Answer:** 2

**Explanation:** Substitute \(x=6\): \(f(6)=-3(6)+20=2\).

### EA-043 · Linear functions · Easy · By hand · computed

The function \(f\) is defined by \(f(x)=\frac{1}{2}x+7\). What is the value of \(f(10)\)?

**Answer:** 12

**Explanation:** Substitute \(x=10\): \(f(10)=\frac{1}{2}(10)+7=12\).

### EA-044 · Linear functions · Easy · By hand · computed

The function \(f\) is defined by \(f(x)=6x\). What is the value of \(f(-4)\)?

**Answer:** -24

**Explanation:** Substitute \(x=-4\): \(f(-4)=6(-4)=-24\).

### EA-051 · Linear equations in two variables · Easy · By hand · computed

\[2a+3b=30\]In the given equation, if \(a=6\), what is the value of \(b\)?

**Answer:** 6

**Explanation:** Substitute \(a=6\): \(12+3b=30\), so \(3b=18\) and \(b=6\).

### EA-052 · Linear equations in two variables · Easy · By hand · computed

\[5a+2b=41\]In the given equation, if \(a=7\), what is the value of \(b\)?

**Answer:** 3

**Explanation:** Substitute \(a=7\): \(35+2b=41\), so \(2b=6\) and \(b=3\).

### EA-053 · Linear equations in two variables · Easy · By hand · computed

\[4a+5b=60\]In the given equation, if \(a=10\), what is the value of \(b\)?

**Answer:** 4

**Explanation:** Substitute \(a=10\): \(40+5b=60\), so \(5b=20\) and \(b=4\).

### EA-054 · Linear equations in two variables · Easy · By hand · computed

\[3a+8b=50\]In the given equation, if \(a=6\), what is the value of \(b\)?

**Answer:** 4

**Explanation:** Substitute \(a=6\): \(18+8b=50\), so \(8b=32\) and \(b=4\).

### EA-061 · Systems of two linear equations in two variables · Easy · Desmos · computed

\[x=6\]\[y=2x-3\]The solution to the given system of equations is \((x,y)\). What is the value of \(y\)?

- A) \(-1\)
- B) \(6\)
- C) \(9\)
- D) \(15\)

**Answer:** C

**Explanation:** The first equation gives \(x=6\). Substitute it into the second: \(y=2(6)-3=9\).

### EA-062 · Systems of two linear equations in two variables · Easy · Desmos · computed

\[x=-2\]\[y=3x+10\]The solution to the given system of equations is \((x,y)\). What is the value of \(y\)?

- A) \(-16\)
- B) \(-2\)
- C) \(4\)
- D) \(13\)

**Answer:** C

**Explanation:** The first equation gives \(x=-2\). Substitute it into the second: \(y=3(-2)+10=4\).

### EA-063 · Systems of two linear equations in two variables · Easy · Desmos · computed

\[x=7\]\[y=-x+12\]The solution to the given system of equations is \((x,y)\). What is the value of \(y\)?

- A) \(-19\)
- B) \(5\)
- C) \(7\)
- D) \(11\)

**Answer:** B

**Explanation:** The first equation gives \(x=7\). Substitute it into the second: \(y=-(7)+12=5\).

### EA-064 · Systems of two linear equations in two variables · Easy · Desmos · computed

\[x=3\]\[y=4x-5\]The solution to the given system of equations is \((x,y)\). What is the value of \(y\)?

- A) \(-1\)
- B) \(3\)
- C) \(7\)
- D) \(17\)

**Answer:** C

**Explanation:** The first equation gives \(x=3\). Substitute it into the second: \(y=4(3)-5=7\).

### EA-071 · Linear inequalities in one or two variables · Easy · By hand · computed

A student needs at least 40 volunteer hours to graduate. She has already completed 26 hours. What is the minimum number of additional hours she must complete?

- A) \(14\)
- B) \(26\)
- C) \(40\)
- D) \(66\)

**Answer:** A

**Explanation:** The total must satisfy \(26+n\ge40\), so \(n\ge40-26=14\). The minimum is \(14\).

### EA-072 · Linear inequalities in one or two variables · Easy · By hand · computed

A food drive aims to collect at least 500 cans. So far, 315 cans have been collected. What is the minimum number of additional cans needed to reach the goal?

- A) \(185\)
- B) \(315\)
- C) \(500\)
- D) \(815\)

**Answer:** A

**Explanation:** The total must satisfy \(315+n\ge500\), so \(n\ge500-315=185\). The minimum is \(185\).

### EA-073 · Linear inequalities in one or two variables · Easy · By hand · computed

To qualify for a race, a runner must log at least 120 miles of training. The runner has logged 87 miles. What is the minimum number of additional miles needed?

- A) \(33\)
- B) \(87\)
- C) \(120\)
- D) \(207\)

**Answer:** A

**Explanation:** The total must satisfy \(87+n\ge120\), so \(n\ge120-87=33\). The minimum is \(33\).

### EA-074 · Linear inequalities in one or two variables · Easy · By hand · computed

A library wants at least 75 people at its reading event. So far, 48 people have signed up. What is the minimum number of additional people needed?

- A) \(27\)
- B) \(48\)
- C) \(75\)
- D) \(123\)

**Answer:** A

**Explanation:** The total must satisfy \(48+n\ge75\), so \(n\ge75-48=27\). The minimum is \(27\).

## Advanced Math

### ADV-01 · Nonlinear equations in one variable and systems of equations in two variables · Hard · Desmos · computed

\[(k+2)x^2-6x+3=0\]In the given equation, \(k\) is a constant. For which of the following values of \(k\) does the equation have no real solutions?

- A) \(-2\)
- B) \(0\)
- C) \(1\)
- D) \(2\)

**Answer:** D

**Explanation:** If \(k=-2\), the equation becomes \(-6x+3=0\), which has the solution \(x=\frac12\). Otherwise it is quadratic, with discriminant \(36-4(k+2)(3)=12-12k\). No real solutions requires \(12-12k \lt 0\), so \(k \gt 1\). Of the choices only \(k=2\) works. (When \(k=1\) the discriminant is 0, which gives exactly one solution.)

### ADV-02 · Nonlinear equations in one variable and systems of equations in two variables · Very hard · Desmos · computed

In the \(xy\)-plane, the graph of \(y=4x+c\), where \(c\) is a constant, intersects the graph of \(y=x^2-2x+7\) at exactly one point. What is the value of \(c\)?

**Answer:** -2

**Explanation:** Set the expressions equal: \(x^2-2x+7=4x+c\), so \(x^2-6x+(7-c)=0\). Exactly one intersection means the discriminant is 0: \(36-4(7-c)=0\), so \(36-28+4c=0\) and \(c=-2\). (The line is tangent to the parabola at \(x=3\).)

### ADV-03 · Nonlinear equations in one variable and systems of equations in two variables · Very hard · Desmos · computed

\[\frac{x}{x-3}-\frac{2}{x+3}=\frac{18}{x^2-9}\]What is the solution to the given equation?

**Answer:** -4

**Explanation:** Multiply both sides by \(x^2-9=(x-3)(x+3)\): \(x(x+3)-2(x-3)=18\), so \(x^2+x+6=18\), or \(x^2+x-12=0\). Factor: \((x+4)(x-3)=0\). But \(x=3\) makes denominators 0 in the original equation, so it is extraneous. The only solution is \(x=-4\).

### ADV-04 · Nonlinear equations in one variable and systems of equations in two variables · Hard · Desmos · computed

\[\sqrt{2x+6}=x-1\]What is the solution to the given equation?

**Answer:** 5

**Explanation:** Square both sides: \(2x+6=x^2-2x+1\), so \(x^2-4x-5=0\) and \((x-5)(x+1)=0\). Check \(x=-1\): \(\sqrt{4}=2\) but \(-1-1=-2\), so it is extraneous. Check \(x=5\): \(\sqrt{16}=4=5-1\). ✓ The solution is 5.

### ADV-05 · Nonlinear functions · Very hard · Desmos · computed

The function \(f(t)=2{,}400(0.64)^{t}\) gives the estimated value, in dollars, of a machine \(t\) years after it was purchased. Which of the following functions is equivalent to \(f\) and shows, as a constant or base, the factor by which the value changes every half year?

- A) \(f(t)=2{,}400(0.8)^{2t}\)
- B) \(f(t)=2{,}400(0.8)^{t/2}\)
- C) \(f(t)=2{,}400(0.32)^{2t}\)
- D) \(f(t)=1{,}200(0.64)^{2t}\)

**Answer:** A

**Explanation:** Since \(0.64=0.8^2\), \((0.64)^t=(0.8^2)^t=(0.8)^{2t}\). So \(2{,}400(0.8)^{2t}\) is equivalent to \(f\). In that form, when \(t\) increases by \(\frac12\), the exponent \(2t\) increases by 1, so the value is multiplied by 0.8 (a 20% decrease every half year). The form \(2{,}400(0.8)^{t/2}\) would mean a factor of 0.8 every  2  years (and is not equivalent to \(f\)). The other two forms are not equivalent to \(f\) either.

### ADV-06 · Nonlinear functions · Hard · Desmos · computed

A quantity increases by 25% every 2 years. Which of the following is closest to the percent by which the quantity increases every year?

- A) 6.25%
- B) 11.8%
- C) 12.5%
- D) 25%

**Answer:** B

**Explanation:** Over 2 years the growth factor is 1.25. If the yearly factor is \(r\), then \(r^2=1.25\), so \(r=\sqrt{1.25}\approx1.118\), about 11.8% per year. 12.5% (half of 25%) is the trap: growth compounds, so \(1.125^2\approx1.266\), which is more than 1.25.

### ADV-07 · Nonlinear functions · Very hard · Desmos · computed

\[p(x)=2x^3+kx^2-11x+6\]In the polynomial function \(p\), \(k\) is a constant. If \(x-3\) is a factor of \(p(x)\), what is the sum of all the zeros of \(p\)?

**Answer:** 3/2

**Explanation:** Since \(x-3\) is a factor, \(p(3)=0\): \(54+9k-33+6=0\), so \(9k=-27\) and \(k=-3\). Then \(p(x)=2x^3-3x^2-11x+6=(x-3)(2x^2+3x-2)=(x-3)(2x-1)(x+2)\). The zeros are \(3,\frac12,-2\), and their sum is \(\frac32\). (Shortcut: for a cubic \(ax^3+bx^2+\dots\), the sum of the zeros is \(-\frac ba=\frac32\).)

### ADV-08 · Nonlinear functions · Hard · By hand · computed

For the polynomial function \(p\), \(p(3)=5\). Which of the following must be true?

- A) \(x+3\) is a factor of \(p(x)-5\).
- B) \(x-3\) is a factor of \(p(x)+5\).
- C) \(x-3\) is a factor of \(p(x)-5\).
- D) \(x-5\) is a factor of \(p(x)-3\).

**Answer:** C

**Explanation:** Let \(g(x)=p(x)-5\). Then \(g(3)=p(3)-5=0\), so 3 is a zero of \(g\), and by the factor theorem \(x-3\) is a factor of \(p(x)-5\). (Equivalently: dividing \(p(x)\) by \(x-3\) leaves remainder 5.) The other statements need extra information that is not given.

### ADV-09 · Nonlinear functions · Hard · Desmos · computed

The function \(f\) is defined by \(f(x)=x^2-6x+11\). In the \(xy\)-plane, the graph of \(y=f(x+2)-3\) has its vertex at \((h,k)\). What is the value of \(h+k\)?

**Answer:** 0

**Explanation:** Complete the square: \(f(x)=(x-3)^2+2\), with vertex \((3,2)\). The graph of \(y=f(x+2)-3\) is the graph of \(f\) shifted 2 units  left  and 3 units down, so its vertex is \((1,-1)\), and \(h+k=0\).

### ADV-10 · Nonlinear functions · Medium · Desmos · computed

The function \(h(t)=-16t^2+72t+5\) gives the height, in feet, of a ball \(t\) seconds after it is thrown. What is the maximum height, in feet, that the ball reaches?

- A) \(2.25\)
- B) \(81\)
- C) \(86\)
- D) \(167\)

**Answer:** C

**Explanation:** The vertex occurs at \(t=-\frac{72}{2(-16)}=2.25\). \(h(2.25)=-16(5.0625)+72(2.25)+5=-81+162+5=86\) feet.

### ADV-11 · Nonlinear functions · Very hard · By hand · computed

The function \(f\) is defined by \(f(x)=a(x-2)(x-8)\), where \(a\) is a constant. The minimum value of \(f\) is \(-27\). What is the value of \(f(10)\)?

- A) \(16\)
- B) \(24\)
- C) \(48\)
- D) \(96\)

**Answer:** C

**Explanation:** The vertex of a parabola is halfway between its zeros: \(x=\frac{2+8}{2}=5\). So \(f(5)=a(3)(-3)=-9a=-27\), and \(a=3\) (positive, consistent with a minimum). Then \(f(10)=3(8)(2)=48\).

### ADV-12 · Equivalent expressions · Hard · By hand · computed

The expression \(\dfrac{6x^2+7x-10}{2x-1}\) is equivalent to \(3x+5+\dfrac{r}{2x-1}\), where \(r\) is a constant and \(x\neq\frac12\). What is the value of \(r\)?

- A) \(-15\)
- B) \(-5\)
- C) \(5\)
- D) \(15\)

**Answer:** B

**Explanation:** Multiply both sides by \(2x-1\): \(6x^2+7x-10=(3x+5)(2x-1)+r=6x^2+7x-5+r\). So \(-10=-5+r\), and \(r=-5\). (\(r\) is the remainder when dividing by \(2x-1\).)

### ADV-13 · Equivalent expressions · Very hard · By hand · computed

\[(ax+3)(bx+7)=15x^2+cx+21\]The given equation is true for all values of \(x\), where \(a\), \(b\), and \(c\) are constants. If \(a+b=8\), what is the greatest possible value of \(c\)?

**Answer:** 44

**Explanation:** Expanding the left side: \(abx^2+(7a+3b)x+21\). So \(ab=15\) and \(c=7a+3b\). With \(a+b=8\) and \(ab=15\), the numbers \(a\) and \(b\) are 3 and 5 in some order. If \(a=3,b=5\): \(c=21+15=36\). If \(a=5,b=3\): \(c=35+9=44\). The greatest value is 44.

### ADV-14 · Nonlinear equations in one variable and systems of equations in two variables · Hard · Desmos · computed

\[y=x^2-4x+1\]\[y=2x-8\]The given system of equations has exactly one solution, \((a,b)\). What is the value of \(ab\)?

**Answer:** -6

**Explanation:** Substitute: \(x^2-4x+1=2x-8\), so \(x^2-6x+9=0\), or \((x-3)^2=0\). Then \(x=3\) and \(y=2(3)-8=-2\). So \(ab=3(-2)=-6\).

### ADV-15 · Nonlinear equations in one variable and systems of equations in two variables · Hard · By hand · computed

\[x+y=10\]\[x^2-y^2=40\]If \((x,y)\) is the solution to the given system of equations, what is the value of \(x\)?

**Answer:** 7

**Explanation:** Factor: \(x^2-y^2=(x+y)(x-y)\). So \(10(x-y)=40\), and \(x-y=4\). Adding \(x+y=10\) and \(x-y=4\): \(2x=14\), so \(x=7\).

### ADV-16 · Equivalent expressions · Very hard · By hand · computed

If \(4x-6y=10\), what is the value of \(\dfrac{9^{x}}{27^{y}}\)?

**Answer:** 243

**Explanation:** Rewrite with base 3: \(\frac{9^x}{27^y}=\frac{3^{2x}}{3^{3y}}=3^{2x-3y}\). Dividing \(4x-6y=10\) by 2 gives \(2x-3y=5\). So the value is \(3^5=243\).

### ADV-17 · Nonlinear equations in one variable and systems of equations in two variables · Medium · Desmos · computed

The function \(f\) is defined by \(f(x)=3^{x}+2^{x}\). What is the positive value of \(x\) for which \(f(x)=97\)?

- A) \(2\)
- B) \(3\)
- C) \(4\)
- D) \(5\)

**Answer:** C

**Explanation:** Try small integers: \(3^4+2^4=81+16=97\). Since \(f\) is always increasing, \(x=4\) is the only solution.

### ADV-18 · Nonlinear functions · Hard · By hand · computed

The functions \(f\) and \(g\) are defined by \(f(x)=2x-3\) and \(g(x)=x^2+1\). What is the value of \(f(g(-2))-g(f(-2))\)?

- A) \(-43\)
- B) \(-37\)
- C) \(43\)
- D) \(57\)

**Answer:** A

**Explanation:** \(g(-2)=5\), so \(f(g(-2))=f(5)=7\). \(f(-2)=-7\), so \(g(f(-2))=g(-7)=50\). The difference is \(7-50=-43\).

### ADV-19 · Nonlinear functions · Very hard · Desmos · computed

Town A has a population of 12,000 that increases by 3% each year. Town B has a population of 18,000 that decreases by 2% each year. What is the least number of whole years from now after which the population of Town A is greater than the population of Town B?

**Answer:** 9

**Explanation:** Solve \(12000(1.03)^n \gt 18000(0.98)^n\), which is \(\left(\frac{1.03}{0.98}\right)^n \gt 1.5\). At \(n=8\): A \(\approx15{,}201\), B \(\approx15{,}314\) (A is still smaller). At \(n=9\): A \(\approx15{,}657\), B \(\approx15{,}008\). The least whole number of years is 9.

### ADV-20 · Nonlinear equations in one variable and systems of equations in two variables · Very hard · Desmos · computed

The equation \(2x^2-12x+k=0\), where \(k\) is a constant, has two real solutions. The difference between the two solutions is 4. What is the value of \(k\)?

**Answer:** 10

**Explanation:** Dividing by 2, the solutions add to \(\frac{12}{2}=6\). Two numbers that add to 6 and differ by 4 are 5 and 1. Their product is \(\frac k2\), so \(\frac k2=5\) and \(k=10\). Check: \(2x^2-12x+10=2(x-1)(x-5)\). ✓

### ADV-21 · Nonlinear equations in one variable and systems of equations in two variables · Hard · Desmos · computed

How many distinct real solutions does the equation \(x^4-5x^2-36=0\) have?

- A) Zero
- B) Two
- C) Three
- D) Four

**Answer:** B

**Explanation:** Treat it as a quadratic in \(x^2\): \((x^2-9)(x^2+4)=0\). \(x^2=9\) gives \(x=\pm3\); \(x^2=-4\) has no real solutions. So there are two.

### ADV-22 · Nonlinear functions · Hard · By hand · computed

The function \(f(t)=450(1.08)^{t/6}\) models the number of members of a club \(t\) years after the club was founded. Which of the following is the best interpretation of the number 1.08 in this context?

- A) The number of members increases by 8% each year.
- B) The number of members increases by 8% every 6 years.
- C) The number of members increases by 1.08% every 6 years.
- D) The number of members increases by 48% every 6 years.

**Answer:** B

**Explanation:** The exponent \(\frac t6\) increases by 1 each time \(t\) increases by 6. So every 6 years the number of members is multiplied by 1.08, an 8% increase every 6 years.

### ADV-23 · Nonlinear functions · Medium · By hand · computed

The function \(f\) is defined by \(f(x)=x^2+bx-15\), where \(b\) is a constant. If \(f(-3)=0\), what is the positive zero of \(f\)?

- A) \(2\)
- B) \(3\)
- C) \(5\)
- D) \(15\)

**Answer:** C

**Explanation:** \(f(-3)=9-3b-15=0\), so \(b=-2\). Then \(f(x)=x^2-2x-15=(x-5)(x+3)\), and the positive zero is 5. (Shortcut: the product of the zeros is \(-15\), and one zero is \(-3\), so the other is 5.)

### ADV-24 · Equivalent expressions · Hard · Desmos · computed

Which of the following is equivalent to \(\sqrt[3]{x^{2}}\cdot\sqrt{x^{3}}\), for \(x \gt 0\)?

- A) \(x^{\frac{13}{6}}\)
- B) \(x\)
- C) \(x^{\frac{5}{6}}\)
- D) \(x^{\frac{6}{13}}\)

**Answer:** A

**Explanation:** \(\sqrt[3]{x^2}=x^{2/3}\) and \(\sqrt{x^3}=x^{3/2}\). Multiplying adds exponents: \(\frac23+\frac32=\frac{4}{6}+\frac{9}{6}=\frac{13}{6}\).

### ADV-25 · Equivalent expressions · Medium · Desmos · computed

Which of the following is equivalent to \(\dfrac{1}{x+2}+\dfrac{1}{x-2}\), for \(x \gt 2\)?

- A) \(\dfrac{2x}{x^2-4}\)
- B) \(\dfrac{2}{x^2-4}\)
- C) \(\dfrac{2}{2x}\)
- D) \(\dfrac{2x}{x^2+4}\)

**Answer:** A

**Explanation:** Use the common denominator \((x+2)(x-2)=x^2-4\): \(\frac{(x-2)+(x+2)}{x^2-4}=\frac{2x}{x^2-4}\).

### ADV-26 · Nonlinear functions · Very hard · Desmos · computed

The function \(f\) is defined by \(f(x)=x^3-6x^2+9x+2\). For how many values of \(x\) does \(f(x)=4\)?

- A) One
- B) Two
- C) Three
- D) Four

**Answer:** C

**Explanation:** Solve \(x^3-6x^2+9x-2=0\). \(x=2\) works (\(8-24+18-2=0\)), so factor: \((x-2)(x^2-4x+1)=0\). The quadratic gives \(x=2\pm\sqrt3\), two more distinct real values. Total: three.

### ADV-27 · Nonlinear functions · Medium · By hand · computed

The function \(f\) is defined by \(f(x)=\dfrac{x+k}{x-3}\), where \(k\) is a constant. If \(f(5)=4\), what is the value of \(f(-1)\)?

- A) \(-2\)
- B) \(-\frac{1}{2}\)
- C) \(\frac{1}{2}\)
- D) \(2\)

**Answer:** B

**Explanation:** \(\frac{5+k}{2}=4\), so \(k=3\). Then \(f(-1)=\frac{-1+3}{-1-3}=\frac{2}{-4}=-\frac12\).

### ADV-28 · Nonlinear equations in one variable and systems of equations in two variables · Very hard · Desmos · computed

If \(4^{x+2}-4^{x}=960\), what is the value of \(x\)?

**Answer:** 3

**Explanation:** Factor out \(4^x\): \(4^x(4^2-1)=960\), so \(15\cdot4^x=960\) and \(4^x=64=4^3\). So \(x=3\).

### ADV-29 · Nonlinear functions · Hard · By hand · computed

The quadratic function \(q\) has zeros at \(x=-1\) and \(x=7\), and \(q(0)=14\). What is the value of \(q(5)\)?

- A) \(-24\)
- B) \(12\)
- C) \(24\)
- D) \(48\)

**Answer:** C

**Explanation:** Write \(q(x)=a(x+1)(x-7)\). Then \(q(0)=-7a=14\), so \(a=-2\). \(q(5)=-2(6)(-2)=24\).

### ADV-30 · Nonlinear functions · Very hard · By hand · computed

In the \(xy\)-plane, the graph of \(y=ax^2+bx+c\), where \(a\), \(b\), and \(c\) are constants, has its vertex at \((4,-3)\) and passes through the point \((6,5)\). What is the value of \(a+b+c\)?

**Answer:** 15

**Explanation:** Vertex form: \(y=a(x-4)^2-3\). Through \((6,5)\): \(4a-3=5\), so \(a=2\). Key insight: \(a+b+c\) is just the value of \(y\) when \(x=1\). \(y(1)=2(1-4)^2-3=18-3=15\).

### ADV-31 · Nonlinear equations in one variable and systems of equations in two variables · Very hard · Desmos · computed

\[y=x^2-8x+15\]\[y=-x^2+4x-1\]The graphs of the given equations in the \(xy\)-plane intersect at two points. What is the sum of the \(y\)-coordinates of the two points?

- A) \(-2\)
- B) \(2\)
- C) \(6\)
- D) \(8\)

**Answer:** B

**Explanation:** Set the expressions equal: \(x^2-8x+15=-x^2+4x-1\), so \(2x^2-12x+16=0\), or \(x^2-6x+8=0\), giving \(x=2\) or \(x=4\). \(y\)-values: \(4-16+15=3\) and \(16-32+15=-1\). Sum: \(2\). (6 is the trap: the sum of the \(x\)-coordinates.)

### ADV-32 · Nonlinear functions · Very hard · Desmos · computed

The function \(f\) is defined by \(f(x)=2x^3-3x^2-12x+7\). What is the minimum value of \(f(x)\) for \(0\le x\le5\)?

**Answer:** -13

**Explanation:** This question is designed for Desmos. Graph \(f\) on the interval: it decreases from \(f(0)=7\) to a low point at \(x=2\), then increases to \(f(5)=122\). The minimum value is \(f(2)=16-12-24+7=-13\).

### ADV-33 · Nonlinear equations in one variable and systems of equations in two variables · Very hard · Desmos · computed

\[y=x^2+6x+c\]\[y=2x+1\]In the given system of equations, \(c\) is a constant. What is the greatest integer value of \(c\) for which the system has two distinct real solutions?

**Answer:** 4

**Explanation:** Substitute: \(x^2+6x+c=2x+1\), so \(x^2+4x+(c-1)=0\). Two distinct real solutions require a positive discriminant: \(16-4(c-1) \gt 0\), so \(c \lt 5\). The greatest integer is 4. (At \(c=5\), the line is tangent to the parabola: only one solution.)

### ADV-34 · Equivalent expressions · Very hard · By hand · computed

Which of the following is equivalent to \(x^2-4xy+4y^2-9\)?

- A) \((x-2y-3)(x-2y+3)\)
- B) \((x-2y-9)(x-2y+1)\)
- C) \((x+2y-3)(x+2y+3)\)
- D) \((x-4y-3)(x+y+3)\)

**Answer:** A

**Explanation:** The first three terms form a perfect square: \(x^2-4xy+4y^2=(x-2y)^2\). So the expression is \((x-2y)^2-3^2\), a difference of squares: \((x-2y-3)(x-2y+3)\).

### ADV-35 · Equivalent expressions · Very hard · By hand · computed

If \(x \gt 0\) and \(x-\dfrac{1}{x}=3\), what is the value of \(x^2+\dfrac{1}{x^2}\)?

**Answer:** 11

**Explanation:** Square both sides: \(\left(x-\frac1x\right)^2=x^2-2+\frac{1}{x^2}=9\). So \(x^2+\frac1{x^2}=11\).

### ADV-36 · Nonlinear functions · Hard · By hand · computed

The exponential function \(f\) is defined by \(f(x)=ab^{x}\), where \(a\) and \(b\) are positive constants. The graph of \(y=f(x)\) passes through the points \((1,6)\) and \((3,54)\). What is the value of \(f(4)\)?

- A) \(108\)
- B) \(162\)
- C) \(216\)
- D) \(486\)

**Answer:** B

**Explanation:** Divide: \(\frac{ab^3}{ab}=b^2=\frac{54}{6}=9\), so \(b=3\) and \(a=2\). Then \(f(4)=2\cdot3^4=162\). (108 is the trap from multiplying 54 by \(a=2\) instead of by the growth factor \(b=3\).)

### ADV-37 · Nonlinear equations in one variable and systems of equations in two variables · Hard · Desmos · computed

What is the real solution to the equation \(x^3-2x-21=0\)?

- A) \(-3\)
- B) \(3\)
- C) \(7\)
- D) \(21\)

**Answer:** B

**Explanation:** Test the choices: \(3^3-2(3)-21=27-6-21=0\). ✓ Factoring gives \((x-3)(x^2+3x+7)\), and the quadratic has no real roots (discriminant \(9-28 \lt 0\)), so 3 is the only real solution.

### ADV-38 · Nonlinear functions · Very hard · By hand · computed

In the \(xy\)-plane, the graph of \(y=ax^2+bx+c\), where \(a\), \(b\), and \(c\) are constants, is a parabola that opens downward and has its vertex in Quadrant II. Which of the following must be true?

- A) \(a \gt 0\)
- B) \(b \lt 0\)
- C) \(c \gt 0\)
- D) \(b \gt 0\)

**Answer:** B

**Explanation:** Opens downward, so \(a \lt 0\), not \(a \gt 0\). The vertex is in Quadrant II, so its \(x\)-coordinate \(-\frac{b}{2a}\) is negative. Since \(2a \lt 0\), \(-\frac{b}{2a} \lt 0\) means \(\frac{b}{2a} \gt 0\), so \(b\) has the same sign as \(a\): \(b \lt 0\). The \(y\)-intercept \(c\) can be positive or negative, depending on how high the vertex is and how steep the parabola is, so \(c \gt 0\) is not guaranteed.

### ADV-39 · Nonlinear functions · Very hard · Desmos · computed

The function \(p(t)=1{,}500(1.04)^{t}\) gives the value, in dollars, of an investment \(t\) years after it was made. What is the least whole number of years after which the value of the investment is greater than $2,500?

**Answer:** 14

**Explanation:** Solve \(1500(1.04)^t \gt 2500\), which is \((1.04)^t \gt \frac53\). Test values: \(1.04^{13}\approx1.665\), and \(1500(1.04)^{13}\approx2{,}497.61\), which is just  below  2,500. \(1.04^{14}\approx1.732\), and \(1500(1.04)^{14}\approx2{,}597.51\). So the answer is 14. (13 is the trap.)

### ADV-40 · Nonlinear equations in one variable and systems of equations in two variables · Very hard · Desmos · computed

In the \(xy\)-plane, the graphs of \(y=3|x-2|\) and \(y=x+4\) intersect at two points. What is the sum of the \(x\)-coordinates of the two points?

**Answer:** 11/2

**Explanation:** Case \(x\ge2\): \(3(x-2)=x+4\), so \(2x=10\) and \(x=5\). Case \(x \lt 2\): \(-3(x-2)=x+4\), so \(-3x+6=x+4\) and \(x=\frac12\). Both satisfy their case conditions. Sum: \(5+\frac12=\frac{11}{2}=5.5\).

### TOP-01 · Nonlinear functions · Very hard · Desmos · computed

In the \(xy\)-plane, the graph of \(y=2x^2+bx+18\), where \(b\) is a negative constant, has exactly one \(x\)-intercept. What is the \(x\)-coordinate of that \(x\)-intercept?

**Answer:** 3

**Explanation:** Exactly one \(x\)-intercept means the vertex sits on the \(x\)-axis: discriminant \(b^2-4(2)(18)=0\), so \(b^2=144\) and \(b=-12\) (negative). The intercept is the vertex: \(x=-\frac{b}{2a}=\frac{12}{4}=3\). Check: \(2x^2-12x+18=2(x-3)^2\).

### TOP-02 · Nonlinear functions · Very hard · Desmos · computed

\[f(x)=x^3-3x^2-9x+c\]In the given function, \(c\) is a constant. The equation \(f(x)=0\) has exactly three distinct real solutions. What is the greatest possible integer value of \(c\)?

**Answer:** 26

**Explanation:** A cubic crosses the \(x\)-axis three times only if its local maximum is above the axis and its local minimum is below it. The turning points of \(x^3-3x^2-9x\) are at \(x=-1\) (local max, value 5) and \(x=3\) (local min, value \(-27\)). Adding \(c\) shifts the graph up by \(c\): we need \(5+c \gt 0\) and \(-27+c \lt 0\), so \(-5 \lt c \lt 27\). The greatest integer is 26. (At \(c=27\), the minimum touches the axis, giving only two distinct solutions.)

### TOP-03 · Nonlinear equations in one variable and systems of equations in two variables · Very hard · Desmos · computed

How many real solutions does the equation \(2^{x}=x^{2}\) have?

- A) One
- B) Two
- C) Three
- D) Four

**Answer:** C

**Explanation:** Two solutions are easy to spot: \(x=2\) (\(4=4\)) and \(x=4\) (\(16=16\)). The trap is missing the third: for negative \(x\), \(2^x\) is between 0 and 1 while \(x^2\) grows, so the graphs cross once more, near \(x\approx-0.77\). For \(x \gt 4\), \(2^x\) stays above \(x^2\). Total: three.

### TOP-05 · Nonlinear equations in one variable and systems of equations in two variables · Very hard · Desmos · computed

In the \(xy\)-plane, the graph of \(y=|x-3|\) and the graph of \(y=\frac12x+k\), where \(k\) is a constant, intersect at exactly one point. What is the value of \(k\)?

**Answer:** -3/2

**Explanation:** The V-shaped graph has its vertex at \((3,0)\) and arms with slopes \(\pm1\). The line has slope \(\frac12\), which is less steep than either arm. If the line is above the vertex, it crosses both arms (two points); if it's below, it misses the V entirely. Exactly one intersection happens only when the line passes through the vertex: \(0=\frac12(3)+k\), so \(k=-\frac32=-1.5\).

### TOP-07 · Nonlinear functions · Hard · Desmos · computed

The functions \(f\) and \(g\) are defined by \(f(x)=-0.5x^2+6x-10\) and \(g(x)=2x-4\). What is the maximum value of \(f(x)-g(x)\)?

**Answer:** 2

**Explanation:** \(f(x)-g(x)=-0.5x^2+4x-6\). The vertex is at \(x=-\frac{4}{2(-0.5)}=4\), and the value there is \(-8+16-6=2\).

### TOP-09 · Nonlinear functions · Very hard · Desmos · computed

The function \(f\) is defined by \(f(x)=a(1.5)^{x}+b\), where \(a\) and \(b\) are constants. The graph of \(y=f(x)\) passes through the points \((0,7)\) and \((2,12)\). What is the value of \(f(4)\)?

**Answer:** 93/4

**Explanation:** \(f(0)=a+b=7\) and \(f(2)=2.25a+b=12\). Subtracting gives \(1.25a=5\), so \(a=4\) and \(b=3\). Then \(f(4)=4(1.5)^4+3=4(5.0625)+3=23.25\).

### TOP-10 · Nonlinear equations in one variable and systems of equations in two variables · Very hard · Desmos · computed

Which of the following equations has exactly two distinct real solutions?

- A) \(x^3-3x+3=0\)
- B) \(x^3-3x+1=0\)
- C) \(x^3-3x+2=0\)
- D) \(x^3-3x+5=0\)

**Answer:** C

**Explanation:** The graph of \(y=x^3-3x\) has a local maximum of 2 (at \(x=-1\)) and a local minimum of \(-2\) (at \(x=1\)). Adding a constant \(d\) shifts it up. With \(d=2\), the local minimum is exactly 0, so the graph touches the axis at \(x=1\) and crosses it once more: \(x^3-3x+2=(x-1)^2(x+2)\), with two distinct solutions. \(d=1\) gives three solutions; \(d=3\) and \(d=5\) give one.

### TOP-14 · Nonlinear functions · Very hard · By hand · computed

The polynomial \(p(x)=x^3+ax^2+bx-6\), where \(a\) and \(b\) are constants, has \(x-3\) and \(x+1\) as factors. What is the value of \(a+b\)?

**Answer:** -7

**Explanation:** \(p(3)=27+9a+3b-6=0\) gives \(3a+b=-7\). \(p(-1)=-1+a-b-6=0\) gives \(a-b=7\). Adding: \(4a=0\), so \(a=0\) and \(b=-7\). So \(a+b=-7\). (Shortcut: for this cubic the product of the roots is 6, so \(3\cdot(-1)\cdot r=6\) gives a third root \(r=-2\) and \(p(x)=(x-3)(x+1)(x+2)\). Then \(p(1)=(-2)(2)(3)=-12\), and also \(p(1)=1+a+b-6\), so \(a+b=-7\).)

### TOP-15 · Nonlinear functions · Hard · Desmos · computed

The function \(f\) is defined by \(f(x)=3x^2-12x+k\), where \(k\) is a constant. The minimum value of \(f(x)\) is 5. What is the value of \(k\)?

- A) \(5\)
- B) \(12\)
- C) \(17\)
- D) \(29\)

**Answer:** C

**Explanation:** The minimum occurs at the vertex, \(x=\frac{12}{6}=2\): \(f(2)=12-24+k=k-12\). Setting \(k-12=5\) gives \(k=17\).

### TOP-16 · Nonlinear equations in one variable and systems of equations in two variables · Very hard · Desmos · computed

In the \(xy\)-plane, the line \(y=c\), where \(c\) is a constant, intersects the parabola \(y=4x^2-20x+23\) at two points that are 3 units apart. What is the value of \(c\)?

**Answer:** 7

**Explanation:** The parabola is symmetric about \(x=\frac{20}{8}=2.5\), so two points 3 units apart are at \(x=2.5\pm1.5\), which is \(x=1\) and \(x=4\). Then \(c=4(1)^2-20(1)+23=7\). Check: \(4(16)-80+23=7\). ✓

### TOP-17 · Nonlinear functions · Hard · Desmos · computed

An investment earns 4.5% interest, compounded annually. What is the least whole number of years after which the value of the investment will be at least double its initial value?

- A) \(14\)
- B) \(15\)
- C) \(16\)
- D) \(23\)

**Answer:** C

**Explanation:** Solve \(1.045^n\ge2\). \(1.045^{15}\approx1.935\), which is not yet double, and \(1.045^{16}\approx2.022\). So 16 years. (23 is the simple-interest answer: \(4.5\%\times23=103.5\%\). It ignores compounding.)

### TOP-21 · Nonlinear functions · Hard · By hand · computed

The function \(f\) is defined by \(f(x)=x^2-6x+5\). The function \(g\) is defined by \(g(x)=f(x-k)\), where \(k\) is a constant. The \(x\)-intercepts of the graph of \(y=g(x)\) are at \(x=4\) and \(x=8\). What is the value of \(k\)?

- A) \(-3\)
- B) \(2\)
- C) \(3\)
- D) \(7\)

**Answer:** C

**Explanation:** \(f(x)=(x-1)(x-5)\) has zeros 1 and 5. \(f(x-k)\) shifts the graph \(k\) units to the right, so the zeros become \(1+k\) and \(5+k\). These equal 4 and 8 when \(k=3\). (\(-3\) is the trap from shifting in the wrong direction.)

### FIG-02 · Nonlinear functions · Hard · Desmos · computed

                                x  y  -2  2  4  6  -6  -4  -2  2  4  6  O     (2, −4)    The graph of \(y=f(x)\) is shown, where \(f\) is a quadratic function. Its vertex is \((2,-4)\). Which equation defines \(f\)?

- A) \(f(x)=x(x-4)\)
- B) \(f(x)=(x+2)^2-4\)
- C) \(f(x)=-x(x-4)\)
- D) \(f(x)=(x-2)^2+4\)

**Answer:** A

**Explanation:** The graph crosses the \(x\)-axis at 0 and 4, so \(f(x)=a\,x(x-4)\). At the vertex, \(f(2)=a(2)(-2)=-4a=-4\), so \(a=1\). Vertex form gives the same function: \((x-2)^2-4=x^2-4x\). The traps \((x+2)^2-4\) and \((x-2)^2+4\) flip a sign, and \(-x(x-4)\) has the right zeros but opens downward.

### FIG-03 · Nonlinear functions · Medium · Desmos · computed

                          x  y  -2  -1  1  2  3  4  8  16  24  O     (0, 3)   (2, 12)    The graph of the exponential function \(f\), where \(f(x)=ab^{x}\) and \(a\) and \(b\) are positive constants, passes through the points \((0,3)\) and \((2,12)\), as shown. What is the value of \(f(3)\)?

**Answer:** 24

**Explanation:** \(f(0)=a=3\). Then \(f(2)=3b^2=12\), so \(b^2=4\) and \(b=2\). So \(f(3)=3(2)^3=24\). (Reading the graph alone at \(x=3\) is hard to do precisely; use the two labeled points.)

### HM-09 · Nonlinear functions · Very hard · Desmos · computed

\[g(t)=800(0.9)^{t/2}\]For the given function \(g\), the value of \(g(t)\) decreases by \(p\%\) for every increase of \(t\) by \(6\). What is the value of \(p\)?

**Answer:** 271/10

**Explanation:** An increase of 6 in \(t\) raises the exponent \(\frac t2\) by 3, so \(g\) is multiplied by \(0.9^3=0.729\). Multiplying by 0.729 is a decrease of \(1-0.729=0.271\), or 27.1%. The trap is \(3\times10\%=30\%\): percent decreases compound.

### HM-12 · Equivalent expressions · Very hard · By hand · computed

The expression \(\dfrac{11x-40}{(x-5)(x+3)}\) is equivalent to \(\dfrac{p}{x-5}+\dfrac{w}{x+3}\), where \(p\) and \(w\) are constants. What is the value of \(p+w\)?

**Answer:** 11

**Explanation:** Combine the right side: \(\frac{p(x+3)+w(x-5)}{(x-5)(x+3)}\). The numerators must match: \(p(x+3)+w(x-5)=11x-40\). Comparing the \(x\)-coefficients gives \(p+w=11\) immediately, with no need to find \(p\) and \(w\) separately. (They are \(\frac{15}{8}\) and \(\frac{73}{8}\).)

### MM-10 · Equivalent expressions · Medium · By hand · computed

Which expression is equivalent to \((2x+3)(x-4)\)?

- A) \(2x^2-5x-12\)
- B) \(2x^2-11x-12\)
- C) \(2x^2+5x-12\)
- D) \(2x^2-8x-12\)

**Answer:** A

**Explanation:** \((2x+3)(x-4)=2x^2-8x+3x-12=2x^2-5x-12\). \(2x^2-8x-12\) forgets the \(3\cdot x\) term.

### MM-11 · Nonlinear functions · Medium · Desmos · computed

The function \(f\) is defined by \(f(x)=x^2-6x+11\). What is the minimum value of \(f(x)\)?

**Answer:** 2

**Explanation:** Complete the square: \(f(x)=(x-3)^2+2\). The square is never negative, so the minimum is 2, at \(x=3\). (Or: the vertex is at \(x=-\frac{b}{2a}=3\), and \(f(3)=9-18+11=2\).) The answer is the \(y\)-value of the vertex, not the \(x\)-value.

### MM-12 · Nonlinear equations in one variable and systems of equations in two variables · Medium · By hand · computed

What are the solutions to \(x^2-2x-24=0\)?

- A) \(-6\) and \(4\)
- B) \(-4\) and \(6\)
- C) \(-3\) and \(8\)
- D) \(-8\) and \(3\)

**Answer:** B

**Explanation:** Factor: \(x^2-2x-24=(x-6)(x+4)\), which is zero when \(x=6\) or \(x=-4\). The signs flip from the factors: \((x-6)\) gives \(+6\). \(-6\) and \(4\) is the sign mistake.

### MM-13 · Nonlinear functions · Medium · By hand · computed

A colony of \(2{,}400\) bacteria doubles in size every \(3\) hours. Which function \(P\) models the number of bacteria \(t\) hours from now?

- A) \(P(t)=2{,}400(2)^{t/3}\)
- B) \(P(t)=2{,}400(2)^{3t}\)
- C) \(P(t)=2{,}400(3)^{t/2}\)
- D) \(P(t)=2{,}400+2^{t/3}\)

**Answer:** A

**Explanation:** The colony doubles once every 3 hours, so after \(t\) hours it has doubled \(\frac{t}{3}\) times: \(P(t)=2{,}400(2)^{t/3}\). Check: \(P(3)=4{,}800\) ✓. \(2^{3t}\) would double three times every hour.

### MM-14 · Equivalent expressions · Medium · By hand · computed

If \(\dfrac{x^5\cdot x^a}{x^2}=x^9\) for all positive values of \(x\), what is the value of \(a\)?

- A) \(2\)
- B) \(6\)
- C) \(12\)
- D) \(16\)

**Answer:** B

**Explanation:** Multiplying adds exponents and dividing subtracts them: \(5+a-2=9\), so \(a=6\). Adding the 2 instead of subtracting it (\(5+a+2=9\)) gives 2, the most common mistake.

### MM-15 · Nonlinear equations in one variable and systems of equations in two variables · Hard · Desmos · computed

\[y=x^2-4x+1\]\[y=2x-7\]The graphs of the given equations intersect at two points. What is the sum of the \(x\)-coordinates of the two points?

**Answer:** 6

**Explanation:** Set the expressions equal: \(x^2-4x+1=2x-7\), so \(x^2-6x+8=0\), which factors as \((x-2)(x-4)=0\). The \(x\)-coordinates are 2 and 4, and their sum is 6. (Shortcut: for \(x^2+bx+c=0\), the solutions add up to \(-b\).)

### MM-16 · Nonlinear functions · Hard · Desmos · computed

The function \(h\) is defined by \(h(x)=-2(x-3)(x+7)\). What is the maximum value of \(h(x)\)?

**Answer:** 50

**Explanation:** The zeros are \(3\) and \(-7\), and the vertex of a parabola is halfway between its zeros: \(x=\frac{3+(-7)}{2}=-2\). Then \(h(-2)=-2(-5)(5)=50\). The leading coefficient is negative, so the parabola opens down and 50 is the maximum.

### MM-17 · Equivalent expressions · Hard · By hand · computed

Which expression is equivalent to \(\dfrac{x^2-9}{x^2+x-6}\) for \(x\ne-3\) and \(x\ne2\)?

- A) \(\dfrac{x-3}{x-2}\)
- B) \(\dfrac{x+3}{x-2}\)
- C) \(\dfrac{x-3}{x+2}\)
- D) \(\dfrac{3}{2}\)

**Answer:** A

**Explanation:** Factor both: \(\frac{(x-3)(x+3)}{(x+3)(x-2)}\). Cancel \((x+3)\) to get \(\frac{x-3}{x-2}\). &ldquo;Canceling&rdquo; the \(x^2\) terms to get \(\frac{-9}{x-6}\) or \(\frac32\) is never allowed: only common  factors  cancel.

### MM-18 · Nonlinear functions · Hard · Desmos · computed

The function \(f\) is defined by \(f(x)=ab^x\), where \(a\) and \(b\) are positive constants. If \(f(1)=12\) and \(f(3)=108\), what is the value of \(f(4)\)?

**Answer:** 324

**Explanation:** Divide: \(\frac{f(3)}{f(1)}=\frac{ab^3}{ab}=b^2=9\), so \(b=3\). Then \(a\cdot3=12\) gives \(a=4\), and \(f(4)=4(3)^4=324\). Each step of 1 in \(x\) multiplies \(f\) by 3, so you can also go \(108\times3=324\).

### MM-19 · Nonlinear equations in one variable and systems of equations in two variables · Very hard · Desmos · computed

In the \(xy\)-plane, the graph of \(y=x^2+bx+4\), where \(b\) is a positive constant, intersects the graph of \(y=2x\) at exactly one point. What is the value of \(b\)?

**Answer:** 6

**Explanation:** Setting \(x^2+bx+4=2x\) gives \(x^2+(b-2)x+4=0\). Exactly one intersection means exactly one solution, so the discriminant is 0: \((b-2)^2-4(1)(4)=0\). Then \(b-2=\pm4\), so \(b=6\) or \(b=-2\). Since \(b\) is positive, \(b=6\). (The parabola touches the line at \((-2,-4)\).)

### MM-20 · Nonlinear functions · Very hard · Desmos · computed

The function \(f\) is defined by \(f(x)=x^3-6x^2+9x+c\), where \(c\) is a negative constant. The graph of \(y=f(x)\) in the \(xy\)-plane has exactly two \(x\)-intercepts. What is the value of \(c\)?

**Answer:** -4

**Explanation:** A cubic has exactly two \(x\)-intercepts only when one of its turning points sits on the \(x\)-axis. Here \(x^3-6x^2+9x=x(x-3)^2\), whose turning points are at \(x=1\) (value 4) and \(x=3\) (value 0). Adding \(c\) shifts the graph up or down. To put a turning point on the axis, either \(4+c=0\) or \(0+c=0\). Since \(c\) is negative, \(c=-4\). Then \(f(x)=(x-1)^2(x-4)\), with intercepts at 1 and 4. ✓

### FD-011 · Nonlinear functions · Hard · Desmos · computed

The function \(f\) is defined by \(f(x)=2x^2-12x+23\). What is the minimum value of \(f(x)\)?

- A) \(-5\)
- B) \(3\)
- C) \(5\)
- D) \(23\)

**Answer:** C

**Explanation:** The vertex of \(y=ax^2+bx+c\) is at \(x=-\frac{b}{2a}=-\frac{-12}{2(2)}=3\). Then \(f(3)=5\). Because \(a=2\) is positive, the parabola opens up, so this is the minimum. The minimum  value  is the \(y\)-coordinate of the vertex, not the \(x\)-coordinate.

### FD-012 · Nonlinear functions · Hard · Desmos · computed

The function \(f\) is defined by \(f(x)=-3x^2+18x-7\). What is the maximum value of \(f(x)\)?

- A) \(-20\)
- B) \(-7\)
- C) \(3\)
- D) \(20\)

**Answer:** D

**Explanation:** The vertex of \(y=ax^2+bx+c\) is at \(x=-\frac{b}{2a}=-\frac{18}{2(-3)}=3\). Then \(f(3)=20\). Because \(a=-3\) is negative, the parabola opens down, so this is the maximum. The maximum  value  is the \(y\)-coordinate of the vertex, not the \(x\)-coordinate.

### FD-013 · Nonlinear functions · Hard · Desmos · computed

The function \(f\) is defined by \(f(x)=x^2+7x+4\). What is the minimum value of \(f(x)\)?

- A) \(-\frac{33}{4}\)
- B) \(-\frac{7}{2}\)
- C) \(4\)
- D) \(\frac{33}{4}\)

**Answer:** A

**Explanation:** The vertex of \(y=ax^2+bx+c\) is at \(x=-\frac{b}{2a}=-\frac{7}{2(1)}=-\frac{7}{2}\). Then \(f(-\frac{7}{2})=-\frac{33}{4}\). Because \(a=1\) is positive, the parabola opens up, so this is the minimum. The minimum  value  is the \(y\)-coordinate of the vertex, not the \(x\)-coordinate.

### FD-014 · Nonlinear functions · Hard · Desmos · computed

The function \(f\) is defined by \(f(x)=4x^2-10x+1\). What is the minimum value of \(f(x)\)?

- A) \(-\frac{21}{4}\)
- B) \(1\)
- C) \(\frac{5}{4}\)
- D) \(\frac{21}{4}\)

**Answer:** A

**Explanation:** The vertex of \(y=ax^2+bx+c\) is at \(x=-\frac{b}{2a}=-\frac{-10}{2(4)}=\frac{5}{4}\). Then \(f(\frac{5}{4})=-\frac{21}{4}\). Because \(a=4\) is positive, the parabola opens up, so this is the minimum. The minimum  value  is the \(y\)-coordinate of the vertex, not the \(x\)-coordinate.

### FD-021 · Nonlinear equations in one variable and systems of equations in two variables · Hard · Desmos · computed

In the equation \(x^2-6x+k=0\), \(k\) is a constant. For what value of \(k\) does the equation have exactly one real solution?

**Answer:** 9

**Explanation:** A quadratic has exactly one real solution when its discriminant \(b^2-4ac\) is 0: \((-6)^2-4(1)(k)=0\), so \(36=4k\) and \(k=9\). (Then \(x^2-6x+9=(x-3)^2\), with the single solution \(x=3\).)

### FD-022 · Nonlinear equations in one variable and systems of equations in two variables · Very hard · Desmos · computed

In the \(xy\)-plane, the graphs of \(y=x^2+3x+7\) and \(y=-x+k\), where \(k\) is a constant, intersect at exactly one point. What is the value of \(k\)?

**Answer:** 3

**Explanation:** Set the expressions equal: \(x^2+3x+7=-x+k\), so \(x^2+4x+(7-k)=0\). One intersection means one solution, so the discriminant is 0: \(4^2-4(1)(7-k)=0\). Then \(16=28-4k\) and \(k=3\). (The line touches the parabola at \((-2,5)\).)

### FD-023 · Nonlinear equations in one variable and systems of equations in two variables · Very hard · Desmos · computed

In the equation \(2x^2+bx+18=0\), \(b\) is a positive constant. If the equation has exactly one real solution, what is the value of \(b\)?

**Answer:** 12

**Explanation:** Exactly one real solution means \(b^2-4(2)(18)=0\), so \(b^2=144\) and \(b=\pm12\). Since \(b\) is positive, \(b=12\). (Check: \(2x^2+12x+18=2(x+3)^2\).)

### FD-024 · Nonlinear equations in one variable and systems of equations in two variables · Very hard · Desmos · computed

In the \(xy\)-plane, the graph of \(y=3x^2-4x+c\), where \(c\) is a constant, intersects the line \(y=2x-1\) at exactly one point. What is the value of \(c\)?

**Answer:** 2

**Explanation:** Set the expressions equal: \(3x^2-4x+c=2x-1\), so \(3x^2-6x+(c+1)=0\). Exactly one solution: \((-6)^2-4(3)(c+1)=0\), so \(36=12(c+1)\), \(c+1=3\), and \(c=2\).

### FD-031 · Nonlinear equations in one variable and systems of equations in two variables · Hard · By hand · computed

The equation \(3x^2-12x+c=0\), where \(c\) is a constant, has two real solutions. What is the sum of the two solutions?

**Answer:** 4

**Explanation:** For \(ax^2+bx+c=0\), the solutions add up to \(-\frac{b}{a}\): \(-\frac{-12}{3}=4\). The value of \(c\) changes the solutions but not their sum, which is why it isn't given.

### FD-032 · Nonlinear equations in one variable and systems of equations in two variables · Hard · By hand · computed

What is the product of the solutions to \(2x^2+7x-15=0\)?

**Answer:** -15/2

**Explanation:** Factor: \((2x-3)(x+5)=0\), so the solutions are \(\frac32\) and \(-5\), and their product is \(-\frac{15}{2}\). (Shortcut: the product of the solutions of \(ax^2+bx+c=0\) is \(\frac{c}{a}\).) Enter \(-15/2\) or \(-7.5\).

### FD-033 · Nonlinear equations in one variable and systems of equations in two variables · Very hard · By hand · computed

If \(r\) and \(s\) are the two solutions to \(x^2-10x+7=0\), what is the value of \(r^2+s^2\)?

**Answer:** 86

**Explanation:** The solutions are messy (\(5\pm3\sqrt2\)), so use their sum and product: \(r+s=10\) and \(rs=7\). Since \((r+s)^2=r^2+2rs+s^2\), \(r^2+s^2=(r+s)^2-2rs=100-14=86\).

### FD-041 · Nonlinear functions · Very hard · By hand · computed

The function \(P(t)=3{,}200(1.21)^{t/2}\) gives the population of a town \(t\) years after 2020. By what percent does the population increase each year?

- A) \(10\%\)
- B) \(21\%\)
- C) \(10.5\%\)
- D) \(42\%\)

**Answer:** A

**Explanation:** Rewrite the base so the exponent is \(t\): \((1.21)^{t/2}=\left((1.21)^{1/2}\right)^t=1.1^t\), because \(1.1^2=1.21\). A growth factor of \(1.1\) per unit of time means the quantity grows by \(10\%\) each unit. The trap is reading the percent straight from \(1.21\), which is the change over 2 units of time, not one.

### FD-042 · Nonlinear functions · Very hard · By hand · computed

The value, in dollars, of a machine \(t\) years after it is bought is \(V(t)=48{,}000(0.64)^{t/2}\). By what percent does the value of the machine decrease each year?

- A) \(20\%\)
- B) \(36\%\)
- C) \(18\%\)
- D) \(32\%\)

**Answer:** A

**Explanation:** Rewrite the base so the exponent is \(t\): \((0.64)^{t/2}=\left((0.64)^{1/2}\right)^t=0.8^t\), because \(0.8^2=0.64\). A growth factor of \(0.8\) per unit of time means the quantity shrinks by \(20\%\) each unit. The trap is reading the percent straight from \(0.64\), which is the change over 2 units of time, not one.

### FD-043 · Nonlinear functions · Very hard · By hand · computed

The number of users of an app \(t\) months after launch is modeled by \(N(t)=1{,}500(1.728)^{t/3}\). By what percent does the number of users increase each month?

- A) \(20\%\)
- B) \(24\%\)
- C) \(72.8\%\)
- D) \(10\%\)

**Answer:** A

**Explanation:** Rewrite the base so the exponent is \(t\): \((1.728)^{t/3}=\left((1.728)^{1/3}\right)^t=1.2^t\), because \(1.2^3=1.728\). A growth factor of \(1.2\) per unit of time means the quantity grows by \(20\%\) each unit. The trap is reading the percent straight from \(1.728\), which is the change over 3 units of time, not one.

### FD-044 · Nonlinear functions · Very hard · By hand · computed

The amount of a medication in a patient's bloodstream \(t\) hours after a dose is \(M(t)=400(0.81)^{t/2}\) milligrams. By what percent does the amount decrease each hour?

- A) \(19\%\)
- B) \(10\%\)
- C) \(9.5\%\)
- D) \(9\%\)

**Answer:** B

**Explanation:** Rewrite the base so the exponent is \(t\): \((0.81)^{t/2}=\left((0.81)^{1/2}\right)^t=0.9^t\), because \(0.9^2=0.81\). A growth factor of \(0.9\) per unit of time means the quantity shrinks by \(10\%\) each unit. The trap is reading the percent straight from \(0.81\), which is the change over 2 units of time, not one.

### FD-051 · Equivalent expressions · Hard · By hand · computed

The polynomial \(p(x)=2x^3-5x^2+kx-6\), where \(k\) is a constant, has \(x-2\) as a factor. What is the value of \(k\)?

**Answer:** 5

**Explanation:** If \(x-2\) is a factor, then \(p(2)=0\): \(2(8)-5(4)+2k-6=0\), so \(16-20+2k-6=0\), \(2k=10\), and \(k=5\).

### FD-052 · Equivalent expressions · Very hard · By hand · computed

The polynomial \(p(x)=x^3+kx^2-4x+12\), where \(k\) is a constant, is divisible by \(x+3\). What is the value of \(k\)?

**Answer:** 1/3

**Explanation:** Divisible by \(x+3\) means \(p(-3)=0\) (the root is \(-3\), not 3): \(-27+9k+12+12=0\), so \(9k=3\) and \(k=\frac13\). Enter 1/3, .3333, or 0.333.

### FD-053 · Equivalent expressions · Hard · By hand · computed

What is the remainder when \(p(x)=x^4-3x^2+5x-2\) is divided by \(x-2\)?

**Answer:** 12

**Explanation:** By the remainder theorem, the remainder when \(p(x)\) is divided by \(x-2\) is \(p(2)=16-12+10-2=12\). No long division needed.

### FD-061 · Nonlinear functions · Hard · Desmos · computed

The function \(f\) is defined by \(f(x)=(x-3)^2+1\). The function \(g\) is defined by \(g(x)=f(x+4)-6\). What is the minimum value of \(g(x)\)?

- A) \(-9\)
- B) \(-6\)
- C) \(-5\)
- D) \(1\)

**Answer:** C

**Explanation:** The minimum of \(f\) is 1. Replacing \(x\) with \(x+4\) only slides the graph left, which doesn't change the minimum; subtracting 6 lowers it by 6. So the minimum of \(g\) is \(1-6=-5\).

### FD-062 · Nonlinear functions · Medium · Desmos · computed

The function \(f\) is defined by \(f(x)=x^2-8x+10\). The graph of \(y=g(x)\) is the graph of \(y=f(x)\) shifted 5 units to the right and 2 units up. What is the \(x\)-coordinate of the vertex of the graph of \(y=g(x)\)?

- A) \(-1\)
- B) \(4\)
- C) \(5\)
- D) \(9\)

**Answer:** D

**Explanation:** The vertex of \(f\) is at \(x=-\frac{-8}{2}=4\). Shifting right 5 moves it to \(x=9\); shifting up doesn't change the \(x\)-coordinate. (In function notation, \(g(x)=f(x-5)+2\): the minus sign means right.)

### FD-063 · Nonlinear functions · Very hard · Desmos · computed

The function \(f\) is defined by \(f(x)=-(x+2)^2+9\), and \(g(x)=3f(x)-4\). What is the maximum value of \(g(x)\)?

- A) \(5\)
- B) \(15\)
- C) \(23\)
- D) \(27\)

**Answer:** C

**Explanation:** The maximum of \(f\) is 9, at \(x=-2\). Multiplying by 3 stretches it to 27, and subtracting 4 gives \(27-4=23\). (Doing the operations in the other order, \(3(9-4)=15\), is the trap.)

### FD-064 · Nonlinear functions · Very hard · Desmos · computed

The function \(f\) is defined by \(f(x)=2x^2+4x-1\). For what value of the constant \(k\) does the graph of \(y=f(x)+k\) have exactly one \(x\)-intercept?

- A) \(-3\)
- B) \(-1\)
- C) \(1\)
- D) \(3\)

**Answer:** D

**Explanation:** Exactly one \(x\)-intercept means the vertex sits on the \(x\)-axis. The vertex of \(f\) is at \(x=-\frac{4}{2(2)}=-1\), where \(f(-1)=2-4-1=-3\). Adding \(k\) raises the graph by \(k\), so \(-3+k=0\) and \(k=3\).

### FD-071 · Equivalent expressions · Hard · By hand · computed

Which expression is equivalent to \(\sqrt{x^3}\cdot\sqrt[3]{x}\), where \(x\gt 0\)?

- A) \(x^{\frac{11}{6}}\)
- B) \(x^{\frac{1}{2}}\)
- C) \(x^{\frac{3}{2}}\)
- D) \(x^{\frac{4}{5}}\)

**Answer:** A

**Explanation:** \(\sqrt{x^3}=x^{3/2}\) and \(\sqrt[3]{x}=x^{1/3}\). Multiplying adds exponents: \(\frac32+\frac13=\frac{9}{6}+\frac{2}{6}=\frac{11}{6}\). Keep the rules straight: multiplying powers adds exponents, a power of a power multiplies them, and dividing subtracts them.

### FD-072 · Equivalent expressions · Hard · By hand · computed

Which expression is equivalent to \((8x^6)^{\frac{2}{3}}\), where \(x\gt 0\)?

- A) \(4x^4\)
- B) \(16x^4\)
- C) \(\frac{16}{3}x^4\)
- D) \(4x^9\)

**Answer:** A

**Explanation:** Raise each factor to the \(\frac23\) power: \(8^{2/3}=(\sqrt[3]{8})^2=4\) and \((x^6)^{2/3}=x^{4}\). So the result is \(4x^4\). Keep the rules straight: multiplying powers adds exponents, a power of a power multiplies them, and dividing subtracts them.

### FD-073 · Equivalent expressions · Hard · By hand · computed

Which expression is equivalent to \(\dfrac{x^{-2}\left(x^5\right)^{\frac{1}{3}}}{x^{\frac{1}{3}}}\), where \(x\gt 0\)?

- A) \(\dfrac{1}{x^{\frac{2}{3}}}\)
- B) \(x^{\frac{2}{3}}\)
- C) \(\dfrac{1}{x}\)
- D) \(x^{\frac{4}{3}}\)

**Answer:** A

**Explanation:** \((x^5)^{1/3}=x^{5/3}\). Combine: \(-2+\frac53-\frac13=-2+\frac43=-\frac23\), so the expression is \(x^{-2/3}=\frac{1}{x^{2/3}}\). Keep the rules straight: multiplying powers adds exponents, a power of a power multiplies them, and dividing subtracts them.

### FD-081 · Nonlinear equations in one variable and systems of equations in two variables · Hard · Desmos · computed

Which of the following describes all solutions to the equation \(\sqrt{x+7}=x-5\)?

- A) \(9\) only
- B) \(2\) only
- C) \(2\) and \(9\)
- D) There is no solution.

**Answer:** A

**Explanation:** Isolate the square root (\(\sqrt{x + 7}=x - 5\)) and square both sides: \(x + 7=x^{2} - 10 x + 25\). This gives \(x=9\) or \(x=2\). Check both in the original equation: \(x=2\) makes the square root equal \(3\) but the other side \(-3\), so it's extraneous. The only solution is \(9\). Squaring can create false solutions, so always check.

### FD-082 · Nonlinear equations in one variable and systems of equations in two variables · Hard · Desmos · computed

Which of the following describes all solutions to the equation \(\sqrt{2x+15}=x\)?

- A) \(5\) only
- B) \(-3\) only
- C) \(-3\) and \(5\)
- D) There is no solution.

**Answer:** A

**Explanation:** Isolate the square root (\(\sqrt{2 x + 15}=x\)) and square both sides: \(2 x + 15=x^{2}\). This gives \(x=5\) or \(x=-3\). Check both in the original equation: \(x=-3\) makes the square root equal \(3\) but the other side \(-3\), so it's extraneous. The only solution is \(5\). Squaring can create false solutions, so always check.

### FD-083 · Nonlinear equations in one variable and systems of equations in two variables · Hard · Desmos · computed

Which of the following describes all solutions to the equation \(x-\sqrt{x+1}=5\)?

- A) \(8\) only
- B) \(3\) only
- C) \(3\) and \(8\)
- D) There is no solution.

**Answer:** A

**Explanation:** Isolate the square root (\(\sqrt{x + 1}=x - 5\)) and square both sides: \(x + 1=x^{2} - 10 x + 25\). This gives \(x=8\) or \(x=3\). Check both in the original equation: \(x=3\) makes the square root equal \(2\) but the other side \(-2\), so it's extraneous. The only solution is \(8\). Squaring can create false solutions, so always check.

### FD-084 · Nonlinear equations in one variable and systems of equations in two variables · Very hard · Desmos · computed

Which of the following describes all solutions to the equation \(\sqrt{3x+4}+2=x\)?

- A) \(7\) only
- B) \(0\) only
- C) \(0\) and \(7\)
- D) There is no solution.

**Answer:** A

**Explanation:** Isolate the square root (\(\sqrt{3 x + 4}=x - 2\)) and square both sides: \(3 x + 4=x^{2} - 4 x + 4\). This gives \(x=7\) or \(x=0\). Check both in the original equation: \(x=0\) makes the square root equal \(2\) but the other side \(-2\), so it's extraneous. The only solution is \(7\). Squaring can create false solutions, so always check.

### FD-091 · Nonlinear equations in one variable and systems of equations in two variables · Hard · By hand · computed

What value of \(x\) satisfies \(4^{x+1}=8^{x-2}\)?

**Answer:** 8

**Explanation:** Write both sides as powers of \(2\) (\(4=2^2\), \(8=2^3\)): the exponents must then be equal, so \(2 x + 2=3 x - 6\) and \(x=8\).

### FD-092 · Nonlinear equations in one variable and systems of equations in two variables · Hard · By hand · computed

What value of \(x\) satisfies \(9^{2x}=27^{x+3}\)?

**Answer:** 9

**Explanation:** Write both sides as powers of \(3\) (\(9=3^2\), \(27=3^3\)): the exponents must then be equal, so \(4 x=3 x + 9\) and \(x=9\).

### FD-093 · Nonlinear equations in one variable and systems of equations in two variables · Very hard · By hand · computed

What value of \(x\) satisfies \(\left(\frac{1}{2}\right)^{x-4}=16^{x}\)?

**Answer:** 4/5

**Explanation:** Write both sides as powers of \(2\) (\(\frac12=2^{-1}\), \(16=2^4\)): the exponents must then be equal, so \(4 - x=4 x\) and \(x=\frac{4}{5}\).

### FD-094 · Nonlinear equations in one variable and systems of equations in two variables · Hard · By hand · computed

What value of \(x\) satisfies \(25^{x}\cdot5^{x+1}=125^{4}\)?

**Answer:** 11/3

**Explanation:** Write both sides as powers of \(5\) (\(25=5^2\), \(125=5^3\)): the exponents must then be equal, so \(3 x + 1=12\) and \(x=\frac{11}{3}\).

### FD-101 · Equivalent expressions · Medium · By hand · computed

\[(7x^3-2)-(-5x^3+9)\]The given expression is equivalent to \(bx^3-11\), where \(b\) is a constant. What is the value of \(b\)?

**Answer:** 12

**Explanation:** Distribute the minus sign to both terms in the second group: \(7x^3-2+5x^3-9=12x^3-11\). So \(b=12\). Forgetting to distribute the minus sign to \(-5x^3\) gives \(2\), the trap.

### FD-102 · Equivalent expressions · Hard · By hand · computed

\[(-2x^3+9)-(7x^3-14)\]The given expression is equivalent to \(bx^3+23\), where \(b\) is a constant. What is the value of \(b\)?

**Answer:** -9

**Explanation:** Distribute the minus sign to both terms in the second group: \(-2x^3+9-7x^3+14=-9x^3+23\). So \(b=-9\). Forgetting to distribute the minus sign to \(7x^3\) gives \(5\), the trap.

### FD-103 · Equivalent expressions · Very hard · Desmos · computed

One of the factors of \(2x^3+30x^2+112x\) is \(x+b\), where \(b\) is a positive constant. What is the smallest possible value of \(b\)?

**Answer:** 7

**Explanation:** Factor out the GCF: \(2x(x^2+15x+56)\), and the quadratic factors as \((x+7)(x+8)\). The factors of the form \(x+b\) with \(b \gt 0\) are \(x+7\) and \(x+8\), so the smallest \(b\) is \(7\). (The factor \(x\) has \(b=0\), which isn't positive.)

### FD-104 · Equivalent expressions · Very hard · Desmos · computed

One of the factors of \(3x^3+39x^2+108x\) is \(x+b\), where \(b\) is a positive constant. What is the smallest possible value of \(b\)?

**Answer:** 4

**Explanation:** Factor out the GCF: \(3x(x^2+13x+36)\), and the quadratic factors as \((x+4)(x+9)\). The factors of the form \(x+b\) with \(b \gt 0\) are \(x+4\) and \(x+9\), so the smallest \(b\) is \(4\). (The factor \(x\) has \(b=0\), which isn't positive.)

### FD-105 · Equivalent expressions · Very hard · By hand · computed

The expression \(\dfrac{23 x + 148}{x(x+37)}\) is equivalent to \(\dfrac{p}{x}+\dfrac{w}{x+37}\), where \(p\) and \(w\) are constants and \(x\gt 0\). What is the value of \(p\)?

**Answer:** 4

**Explanation:** Combine the right side over the common denominator: \(\frac{p(x+37)+wx}{x(x+37)}=\frac{(p+w)x+37p}{x(x+37)}\). Matching constant terms, \(37p=148\), so \(p=4\). (Matching \(x\)-terms then gives \(w=19\).)

### FD-106 · Equivalent expressions · Very hard · By hand · computed

The expression \(\dfrac{2 x + 36}{x(x+12)}\) is equivalent to \(\dfrac{p}{x}+\dfrac{w}{x+12}\), where \(p\) and \(w\) are constants and \(x\gt 0\). What is the value of \(p\)?

**Answer:** 3

**Explanation:** Combine the right side over the common denominator: \(\frac{p(x+12)+wx}{x(x+12)}=\frac{(p+w)x+12p}{x(x+12)}\). Matching constant terms, \(12p=36\), so \(p=3\). (Matching \(x\)-terms then gives \(w=-1\).)

### ED-011 · Equivalent expressions · Easy · By hand · computed

Which expression is equivalent to \(9x^4-2x^4\)?

- A) \(7x^4\)
- B) \(7x^{8}\)
- C) \(11x^4\)
- D) \(-18x^4\)

**Answer:** A

**Explanation:** Like terms combine by adding coefficients and keeping the exponent: \((9-2)x^4=7x^4\). Adding the exponents is the trap; that happens only when multiplying.

### ED-012 · Equivalent expressions · Easy · By hand · computed

Which expression is equivalent to \(6x^2+7x^2\)?

- A) \(13x^2\)
- B) \(13x^{4}\)
- C) \(-1x^2\)
- D) \(42x^2\)

**Answer:** A

**Explanation:** Like terms combine by adding coefficients and keeping the exponent: \((6+7)x^2=13x^2\). Adding the exponents is the trap; that happens only when multiplying.

### ED-013 · Equivalent expressions · Easy · By hand · computed

Which expression is equivalent to \(6x+15\)?

- A) \(3(2x+5)\)
- B) \(3(2x+15)\)
- C) \(6(x+5)\)
- D) \(3(6x+5)\)

**Answer:** A

**Explanation:** Both terms are multiples of \(3\): \(6x=3\cdot2x\) and \(15=3\cdot5\). So \(6x+15=3(2x+5)\). Check by distributing.

### ED-014 · Equivalent expressions · Easy · By hand · computed

Which expression is equivalent to \(8x+20\)?

- A) \(4(2x+5)\)
- B) \(4(2x+20)\)
- C) \(8(x+5)\)
- D) \(4(8x+5)\)

**Answer:** A

**Explanation:** Both terms are multiples of \(4\): \(8x=4\cdot2x\) and \(20=4\cdot5\). So \(8x+20=4(2x+5)\). Check by distributing.

### ED-021 · Nonlinear functions · Easy · Desmos · computed

The function \(g\) is defined by \(g(x)=x^2+6\). What is the value of \(g(5)\)?

**Answer:** 31

**Explanation:** Substitute \(x=5\): \(g(5)=5^2+6=31\). Square first, then add.

### ED-022 · Nonlinear functions · Easy · Desmos · computed

The function \(g\) is defined by \(g(x)=2x^2-3\). What is the value of \(g(4)\)?

**Answer:** 29

**Explanation:** Substitute \(x=4\): \(g(4)=2(4^2)-3=29\). Square first, then multiply, then subtract.

### ED-023 · Nonlinear functions · Easy · Desmos · computed

The function \(g\) is defined by \(g(x)=5(2)^x\). What is the value of \(g(3)\)?

**Answer:** 40

**Explanation:** Substitute \(x=3\): \(g(3)=5(2)^3=5\cdot8=40\). Multiplying \(5\cdot2\) first and then raising to the power is the trap.

### ED-024 · Nonlinear functions · Easy · Desmos · computed

The function \(g\) is defined by \(g(x)=3(4)^x\). What is the value of \(g(2)\)?

**Answer:** 48

**Explanation:** Substitute \(x=2\): \(g(2)=3(4)^2=3\cdot16=48\). Multiplying \(3\cdot4\) first and then raising to the power is the trap.

### ED-031 · Nonlinear functions · Easy · By hand · computed

The function \(f(t)=300(1.1)^t\) gives the number of bacteria in a sample \(t\) hours after an experiment begins. What is the number at the start of the experiment?

- A) \(0.1\)
- B) \(1.1\)
- C) \(300\)
- D) \(330\)

**Answer:** C

**Explanation:** At the start, \(t=0\), and any nonzero number to the power 0 is 1: \(f(0)=300(1.1)^0=300\).

### ED-032 · Nonlinear functions · Easy · By hand · computed

The function \(f(t)=50(2)^t\) gives the number of bacteria in a sample \(t\) hours after an experiment begins. What is the number at the start of the experiment?

- A) \(1\)
- B) \(2\)
- C) \(50\)
- D) \(100\)

**Answer:** C

**Explanation:** At the start, \(t=0\), and any nonzero number to the power 0 is 1: \(f(0)=50(2)^0=50\).

### ED-033 · Nonlinear functions · Easy · By hand · computed

The function \(f(t)=1200(0.9)^t\) gives the number of grams of a substance remaining \(t\) hours after an experiment begins. By what factor does the number change each hour?

- A) \(0.1\)
- B) \(0.9\)
- C) \(1{,}080\)
- D) \(1{,}200\)

**Answer:** B

**Explanation:** In \(f(t)=a(b)^t\), the base \(b\) is the factor applied each hour: \(0.9\). The \(1200\) is the starting amount.

### ED-034 · Nonlinear functions · Easy · By hand · computed

The function \(f(t)=80(3)^t\) gives the number of bacteria in a sample \(t\) hours after an experiment begins. By what factor does the number change each hour?

- A) \(2\)
- B) \(3\)
- C) \(80\)
- D) \(240\)

**Answer:** B

**Explanation:** In \(f(t)=a(b)^t\), the base \(b\) is the factor applied each hour: \(3\). The \(80\) is the starting amount.

### ED-041 · Nonlinear equations in one variable and systems of equations in two variables · Easy · By hand · computed

\[x^2=49\]What is the positive solution to the given equation?

- A) \(-7\)
- B) \(7\)
- C) \(24.5\)
- D) \(49\)

**Answer:** B

**Explanation:** Take the square root of both sides: \(x=\pm\sqrt{49}=\pm7\). The positive solution is \(7\). Dividing \(49\) by 2 instead of taking the square root, or giving the negative solution, are the traps.

### ED-042 · Nonlinear equations in one variable and systems of equations in two variables · Easy · By hand · computed

\[x^2=121\]What is the positive solution to the given equation?

- A) \(-11\)
- B) \(11\)
- C) \(60.5\)
- D) \(121\)

**Answer:** B

**Explanation:** Take the square root of both sides: \(x=\pm\sqrt{121}=\pm11\). The positive solution is \(11\). Dividing \(121\) by 2 instead of taking the square root, or giving the negative solution, are the traps.

### ED-043 · Nonlinear equations in one variable and systems of equations in two variables · Easy · Desmos · computed

\[y=x^2+3\]\[y=3x+3\]Which ordered pair \((x,y)\) is a solution to the given system of equations?

- A) \((3,12)\)
- B) \((3,6)\)
- C) \((9,6)\)
- D) \((1,4)\)

**Answer:** A

**Explanation:** Check each pair in both equations. \((3,12)\): \(3^2+3=12\) ✓ and \(3(3)+3=12\) ✓. \((1,4)\) fits the first equation but not the second, and the other pairs fit neither. (\((0,3)\) is the other solution.)

### ED-044 · Nonlinear equations in one variable and systems of equations in two variables · Easy · Desmos · computed

\[y=x^2-5\]\[y=3x-5\]Which ordered pair \((x,y)\) is a solution to the given system of equations?

- A) \((3,4)\)
- B) \((3,-2)\)
- C) \((9,-2)\)
- D) \((1,-4)\)

**Answer:** A

**Explanation:** Check each pair in both equations. \((3,4)\): \(3^2-5=4\) ✓ and \(3(3)-5=4\) ✓. \((1,-4)\) fits the first equation but not the second, and the other pairs fit neither. (\((0,-5)\) is the other solution.)

## Problem-Solving and Data Analysis

### PSD-01 · Percentages · Medium · By hand · computed

The price of a jacket was increased by 20%. Later, the new price was decreased by 25%. The final price of the jacket was $81. What was the original price?

- A) $76.95
- B) $85.26
- C) $90.00
- D) $97.20

**Answer:** C

**Explanation:** The two changes multiply: \(1.20\times0.75=0.90\). So \(0.9P=81\), and \(P=90\). (Note that it is  not  a 5% decrease: the percents apply to different bases.)

### PSD-02 · Percentages · Hard · By hand · computed

The number \(x\) is 150% of \(y\), and \(y\) is 40% of \(z\). If \(z\neq0\), \(x\) is what percent of \(z\)?

- A) 16%
- B) 60%
- C) 110%
- D) 375%

**Answer:** B

**Explanation:** \(x=1.5y\) and \(y=0.4z\), so \(x=1.5(0.4z)=0.6z\). \(x\) is 60% of \(z\).

### PSD-03 · Percentages · Very hard · By hand · computed

At a high school, 60% of the students are in the band, and the rest are not. Of the students in the band, 25% wear glasses. Of the students not in the band, 40% wear glasses. Of the students who wear glasses, approximately what percent are in the band?

- A) 15%
- B) 31%
- C) 48%
- D) 52%

**Answer:** C

**Explanation:** Imagine 100 students. Band: 60 students, 25% of whom wear glasses: 15. Not band: 40 students, 40% of whom wear glasses: 16. Total wearing glasses: 31. Fraction in band: \(\frac{15}{31}\approx0.484\), or about 48%. (15% and 31% are the traps: they are percents of  all  students.)

### PSD-04 · Ratios, rates, proportional relationships, and units · Medium · By hand · computed

A printer prints 18 pages every 45 seconds. At this rate, how many minutes will it take the printer to print 600 pages?

- A) 10
- B) 25
- C) 40
- D) 1,500

**Answer:** B

**Explanation:** Rate: \(\frac{18}{45}=0.4\) pages per second. Time: \(\frac{600}{0.4}=1500\) seconds, and \(\frac{1500}{60}=25\) minutes.

### PSD-05 · Ratios, rates, proportional relationships, and units · Hard · By hand · computed

A car's fuel tank holds 14 gallons. In the city, the car travels 24 miles per gallon of fuel; on the highway, it travels 32 miles per gallon. Starting with a full tank, a driver travels 180 miles in the city and then continues on the highway. How many miles can the driver travel on the highway before the tank is empty?

- A) \(168\)
- B) \(208\)
- C) \(240\)
- D) \(268\)

**Answer:** B

**Explanation:** City fuel: \(\frac{180}{24}=7.5\) gallons. Remaining fuel: \(14-7.5=6.5\) gallons. Highway distance: \(6.5\times32=208\) miles.

### PSD-06 · Ratios, rates, proportional relationships, and units · Hard · By hand · computed

A metal block is shaped like a cube with an edge length of 4 centimeters. The metal has a density of 7.8 grams per cubic centimeter. What is the least number of these blocks needed to have a total mass of at least 10 kilograms? (1 kilogram = 1,000 grams)

- A) \(19\)
- B) \(20\)
- C) \(21\)
- D) \(22\)

**Answer:** C

**Explanation:** Volume of one block: \(4^3=64\) cm³. Mass: \(64\times7.8=499.2\) g. Number needed: \(\frac{10{,}000}{499.2}\approx20.03\). 20 blocks weigh only 9,984 g, which is not enough, so 21 blocks are needed.

### PSD-07 · One-variable data: distributions and measures of center and spread · Medium · By hand · computed

The mean of a list of 8 numbers is 15. When one number is removed from the list, the mean of the remaining 7 numbers is 13. What number was removed?

- A) \(2\)
- B) \(13\)
- C) \(15\)
- D) \(29\)

**Answer:** D

**Explanation:** Sum of 8 numbers: \(8\times15=120\). Sum of the remaining 7: \(7\times13=91\). The removed number is \(120-91=29\).

### PSD-08 · One-variable data: distributions and measures of center and spread · Very hard · By hand · computed

A data set consists of the 7 values 4, 7, 7, 9, 12, 15, and \(x\). The mean of the data set is equal to the median of the data set. If \(x\) is positive, what is the value of \(x\)?

**Answer:** 9

**Explanation:** The mean is \(\frac{54+x}{7}\). The median is the 4th value in order, which depends on \(x\). If \(x\le7\), the median is 7: \(54+x=49\) gives \(x=-5\), which is not positive. If \(7 \lt x \lt 9\), the median is \(x\): \(54+x=7x\) gives \(x=9\), which is not in that range. If \(x\ge9\), the median is 9: \(54+x=63\) gives \(x=9\). ✓ So \(x=9\).

### PSD-09 · One-variable data: distributions and measures of center and spread · Hard · By hand · computed

A data set has mean \(m\) and standard deviation \(s\), where \(s \gt 0\). A new data set is created by multiplying each value in the original data set by 3 and then adding 5. Which of the following gives the mean and standard deviation of the new data set?

- A) Mean: \(3m+5\); standard deviation: \(3s\)
- B) Mean: \(3m+5\); standard deviation: \(3s+5\)
- C) Mean: \(3m\); standard deviation: \(3s\)
- D) Mean: \(3m+5\); standard deviation: \(9s\)

**Answer:** A

**Explanation:** Every value is transformed the same way, so the mean is transformed the same way: \(3m+5\). Standard deviation measures spread. Adding 5 shifts every value without changing the distances between values, but multiplying by 3 triples every distance. New SD: \(3s\).

### PSD-10 · One-variable data: distributions and measures of center and spread · Very hard · By hand · computed

A list of 11 test scores has a median of 80 and a range of 30. Two new scores, 50 and 105, are added to the list. Which of the following must be true about the new list of 13 scores?

- A) The median is 80.
- B) The range is 55.
- C) The mean is greater than the mean of the original list.
- D) The range is 30.

**Answer:** A

**Explanation:** Since the range is 30 and the median is 80, the smallest original score is between 50 and 80 (the largest is the smallest plus 30, and it must be at least 80). So 50 is at or below every original score, and 105 is above the median. Adding one score at or below the median and one score above it keeps the middle (7th of 13) value at 80. The range depends on the original maximum, which could be anywhere from 80 to 110, so a range of 55 is not guaranteed. A range of 30 is impossible because 105 &minus; 50 &gt; 30. The mean could go up or down, so a greater mean is not guaranteed.

### PSD-11 · Probability and conditional probability · Hard · By hand · computed

A survey asked 200 students at a school whether they prefer online or in-person classes. The results are shown in the table.     Online  In-person  Total    Grade 10  34  56  90    Grade 11  48  62  110    Total  82  118  200   If one of the surveyed students who prefer online classes is selected at random, what is the probability that the student is in grade 11?

- A) \(\dfrac{48}{200}\)
- B) \(\dfrac{48}{110}\)
- C) \(\dfrac{48}{82}\)
- D) \(\dfrac{82}{200}\)

**Answer:** C

**Explanation:** The condition &ldquo;prefers online&rdquo; restricts the group to the Online column: 82 students. Of those, 48 are in grade 11. Probability: \(\frac{48}{82}\). \(\frac{48}{110}\) answers a different question: of the grade 11 students, the fraction who prefer online.

### PSD-12 · Probability and conditional probability · Hard · By hand · computed

A bag contains only red and blue marbles. The ratio of red marbles to blue marbles is 3 to 5. After 6 red marbles are added to the bag, the probability of randomly selecting a red marble is \(\frac12\). How many blue marbles are in the bag?

- A) \(9\)
- B) \(10\)
- C) \(15\)
- D) \(18\)

**Answer:** C

**Explanation:** Let there be \(3k\) red and \(5k\) blue marbles. After adding 6 red, a probability of \(\frac12\) means red equals blue: \(3k+6=5k\), so \(k=3\). Blue marbles: \(5(3)=15\).

### PSD-13 · Inference from sample statistics and margin of error · Medium · By hand · reasoning

A polling company selected 400 registered voters in a city at random and found that 54% of them support a proposed new park. The margin of error for this estimate is 3 percentage points at a 95% confidence level. Which of the following is the most appropriate conclusion?

- A) It is plausible that between 51% and 57% of all registered voters in the city support the new park.
- B) Exactly 54% of all registered voters in the city support the new park.
- C) Between 51% and 57% of the 400 sampled voters support the new park.
- D) The survey proves that a majority of all residents of the city support the new park.

**Answer:** A

**Explanation:** A margin of error describes uncertainty about the  population  value: \(54\%\pm3\%\) gives a plausible range of 51% to 57% for all registered voters. &ldquo;Exactly 54%&rdquo; ignores the uncertainty. The statement about the 400 sampled voters is wrong because the sample percentage is exactly 54%. The &ldquo;proves&rdquo; statement overstates the result (&ldquo;proves&rdquo;) and switches the population from registered voters to all residents.

### PSD-14 · Inference from sample statistics and margin of error · Hard · By hand · reasoning

A researcher wanted to estimate the average number of hours of sleep per night of high school students in a state. The researcher surveyed 250 randomly selected members of varsity sports teams at high schools in one county. The mean was 7.1 hours. Which of the following is the most appropriate conclusion?

- A) The mean sleep of all high school students in the state is about 7.1 hours.
- B) The mean sleep of all high school students in the state is less than 7.1 hours.
- C) The results can't be generalized to all high school students in the state, because the sample was not selected at random from that population.
- D) The sample size of 250 is too small to draw any conclusion about any group.

**Answer:** C

**Explanation:** A sample supports conclusions only about the population it was randomly selected from: here, varsity athletes in one county. That group is not representative of all high school students in the state. 250 is a reasonable sample size for the population that was actually sampled, so the claim that the sample is too small is wrong.

### PSD-15 · Evaluating statistical claims: observational studies and experiments · Hard · By hand · reasoning

A researcher recruited 300 adult volunteers. Half of them were randomly assigned to take a new vitamin supplement daily, and the other half were assigned to take a placebo. After 6 months, the group that took the supplement had significantly fewer colds. Which of the following conclusions is most appropriate?

- A) The supplement causes fewer colds for all adults.
- B) The supplement is likely to cause fewer colds for adults similar to the volunteers in the study.
- C) There is a relationship between the supplement and fewer colds, but no conclusion about cause can be made.
- D) No conclusion can be made because the participants were volunteers.

**Answer:** B

**Explanation:** Random  assignment  to treatments allows a cause-and-effect conclusion. But the participants were volunteers, not a random sample of all adults, so the conclusion should be limited to people similar to the volunteers. &ldquo;All adults&rdquo; over-generalizes; &ldquo;no conclusion about cause&rdquo; ignores the random assignment; and &ldquo;no conclusion can be made&rdquo; is too strict.

### PSD-16 · Two-variable data: models and scatterplots · Medium · By hand · computed

A scatterplot shows the relationship between two variables, \(x\) and \(y\). The line of best fit for the data is \(y=2.4x+15\). One of the data points is \((10,42)\). By how much does the actual \(y\)-value of this data point exceed the \(y\)-value predicted by the line of best fit?

- A) \(-3\)
- B) \(3\)
- C) \(39\)
- D) \(42\)

**Answer:** B

**Explanation:** Predicted value: \(2.4(10)+15=39\). The actual value 42 exceeds it by \(42-39=3\).

### PSD-17 · One-variable data: distributions and measures of center and spread · Medium · By hand · computed

Data set A contains 20 numbers with a mean of 42. Data set B contains 30 numbers with a mean of 52. What is the mean of the 50 numbers in the two data sets combined?

- A) \(46\)
- B) \(47\)
- C) \(48\)
- D) \(50\)

**Answer:** C

**Explanation:** Total: \(20(42)+30(52)=840+1560=2400\). Mean: \(\frac{2400}{50}=48\). (It is not 47, the average of the two means, because B has more values.)

### PSD-18 · Percentages · Hard · By hand · computed

Store A sells a lamp at a 30% discount from its original price of $92. Store B sells the same lamp at a price that is 15% greater than the wholesale cost. If the two stores sell the lamp for the same price, what is the wholesale cost of the lamp?

- A) $54.74
- B) $56.00
- C) $64.40
- D) $74.06

**Answer:** B

**Explanation:** Store A's price: \(0.70\times92=64.40\). Store B: \(1.15w=64.40\), so \(w=56\).

### PSD-19 · Percentages · Very hard · Desmos · computed

A stock's price decreased by \(p\%\) during one month and then increased by \(p\%\) during the next month, where \(p \gt 0\). The overall effect was a 4% decrease from the original price. What is the value of \(p\)?

**Answer:** 20

**Explanation:** \(\left(1-\frac p{100}\right)\left(1+\frac p{100}\right)=0.96\). The left side is \(1-\left(\frac p{100}\right)^2\), so \(\left(\frac p{100}\right)^2=0.04\), \(\frac p{100}=0.2\), and \(p=20\).

### PSD-20 · Ratios, rates, proportional relationships, and units · Hard · By hand · computed

Pipe A alone can fill a tank in 6 hours, and pipe B alone can fill the tank in 4 hours. A drain alone can empty the full tank in 8 hours. If the tank starts empty and both pipes and the drain are all open, how many hours will it take to fill the tank?

**Answer:** 24/7

**Explanation:** Combined rate: \(\frac16+\frac14-\frac18=\frac{4+6-3}{24}=\frac{7}{24}\) tank per hour. Time: \(\frac{24}{7}\approx3.43\) hours. Acceptable entries include 24/7, 3.428, and 3.429.

### PSD-21 · Ratios, rates, proportional relationships, and units · Hard · By hand · computed

Fertilizer is applied to a field at a rate of 2.5 kilograms per 100 square meters. The field is a rectangle that is 0.3 kilometer long and 120 meters wide. How many kilograms of fertilizer are needed for the whole field? (1 kilometer = 1,000 meters)

- A) 90
- B) 360
- C) 900
- D) 9,000

**Answer:** C

**Explanation:** Length: 0.3 km = 300 m. Area: \(300\times120=36{,}000\) m². Number of 100-m² units: 360. Fertilizer: \(360\times2.5=900\) kg.

### PSD-22 · Percentages · Hard · By hand · computed

A company had 1,250 employees in 2019 and 1,450 employees in 2021. If the number of employees increases by the same percent from 2021 to 2023 as it did from 2019 to 2021, how many employees will the company have in 2023?

- A) 1,650
- B) 1,682
- C) 1,700
- D) 1,740

**Answer:** B

**Explanation:** Percent increase from 2019 to 2021: \(\frac{1450-1250}{1250}=0.16\), or 16%. In 2023: \(1450\times1.16=1682\).

### PSD-23 · Two-variable data: models and scatterplots · Hard · Desmos · computed

The table shows five data points.   \(x\)  1  2  3  4  5    \(y\)  3.1  5.0  6.8  9.1  10.9   Which of the following equations best represents the linear model that fits the data?

- A) \(y=1.97x+1.07\)
- B) \(y=1.07x+1.97\)
- C) \(y=2.5x-0.5\)
- D) \(y=-1.97x+12.89\)

**Answer:** A

**Explanation:** The \(y\)-values increase by about 2 each time \(x\) increases by 1, so the slope is about 2. This rules out the equations with slope 1.07 and slope \(-1.97\). At \(x=3\), the model should give about the middle value: \(1.97(3)+1.07=6.98\), which is close to 6.8. The equation \(y=2.5x-0.5\) gives 7.0 at \(x=3\) but 12 at \(x=5\), far from 10.9. The least-squares line is \(y=1.97x+1.07\).

### PSD-24 · One-variable data: distributions and measures of center and spread · Very hard · By hand · computed

The frequency table summarizes a data set of 20 values.   Value  1  2  3  4  5    Frequency  3  5  4  6  2   Which of the following is true about the mean and the median of the data set?

- A) The mean is less than the median.
- B) The mean is equal to the median.
- C) The mean is greater than the median.
- D) There is not enough information to compare them.

**Answer:** A

**Explanation:** Mean: \(\frac{1(3)+2(5)+3(4)+4(6)+5(2)}{20}=\frac{59}{20}=2.95\). Median: the average of the 10th and 11th values. The cumulative counts are 3, 8, 12, &hellip;, so the 9th through 12th values are all 3, and the median is 3. Since \(2.95 \lt 3\), the mean is less than the median.

### PSD-25 · Inference from sample statistics and margin of error · Medium · By hand · computed

A town has 18,000 households. In a random sample of 250 of these households, 35 had solar panels. Based on the sample, which of the following is the best estimate of the number of households in the town that have solar panels?

- A) 2,520
- B) 3,500
- C) 4,500
- D) 6,300

**Answer:** A

**Explanation:** Sample proportion: \(\frac{35}{250}=0.14\). Estimate: \(0.14\times18{,}000=2{,}520\).

### PSD-26 · One-variable data: distributions and measures of center and spread · Medium · By hand · computed

Data set X consists of the values 10, 12, 14, 16, and 18. Data set Y consists of the values 6, 12, 14, 16, and 22. Which of the following is true?

- A) The data sets have different means, and the standard deviation of X is greater.
- B) The data sets have the same mean, and the standard deviation of X is greater.
- C) The data sets have the same mean, and the standard deviation of Y is greater.
- D) The data sets have the same mean and the same standard deviation.

**Answer:** C

**Explanation:** Both sums are 70, so both means are 14. The two sets differ only in their end values: Y's extreme values (6 and 22) are farther from 14 than X's (10 and 18), so Y is more spread out and has the greater standard deviation.

### PSD-27 · Percentages · Very hard · By hand · computed

In 2020, 30% of a company's employees worked remotely. In 2022, the number of employees was 25% greater than in 2020, and the number of employees who worked remotely was 60% greater than in 2020. What percent of the company's employees worked remotely in 2022?

- A) 36%
- B) 38.4%
- C) 48%
- D) 54%

**Answer:** B

**Explanation:** Imagine 100 employees in 2020, 30 of them remote. In 2022: \(125\) employees and \(30\times1.6=48\) remote. Percent: \(\frac{48}{125}=0.384=38.4\%\). 48% is the trap: 48 is the number of remote workers, but there are 125 employees, not 100.

### PSD-28 · Two-variable data: models and scatterplots · Medium · Desmos · computed

A line of best fit for a scatterplot passes through the points \((2,14)\) and \((10,46)\). Based on the line of best fit, what is the predicted value of \(y\) when \(x=7\)?

**Answer:** 34

**Explanation:** Slope: \(\frac{46-14}{10-2}=4\). Line: \(y=14+4(x-2)=4x+6\). At \(x=7\): \(y=34\).

### PSD-29 · Two-variable data: models and scatterplots · Very hard · Desmos · computed

An exponential model of the form \(y=ab^{x}\), where \(a\) and \(b\) are positive constants, is fit to a scatterplot. The model predicts \(y=1{,}200\) when \(x=0\) and \(y=867\) when \(x=2\). Which of the following is closest to the value of \(y\) that the model predicts when \(x=4\)?

- A) \(534\)
- B) \(600\)
- C) \(626\)
- D) \(650\)

**Answer:** C

**Explanation:** \(a=1200\). Then \(b^2=\frac{867}{1200}=0.7225\), so \(b=0.85\). At \(x=4\): \(y=1200(b^2)^2=1200(0.7225)^2\approx626.4\). 534 is the trap from treating the model as linear (subtracting 333 twice).

### PSD-30 · Probability and conditional probability · Hard · By hand · computed

A club has 120 members: 45 juniors and 75 seniors. Of the juniors, 18 play a musical instrument; of the seniors, 42 play a musical instrument. If a member who does  not  play a musical instrument is selected at random, what is the probability that the member is a junior?

**Answer:** 9/20

**Explanation:** Members who don't play: juniors \(45-18=27\), seniors \(75-42=33\), total 60. Probability of a junior: \(\frac{27}{60}=\frac{9}{20}=0.45\). (\(\frac{27}{120}\) and \(\frac{27}{45}\) are the traps; the condition limits the group to the 60 non-players.)

### PSD-31 · Probability and conditional probability · Very hard · By hand · computed

An integer from 1 to 60, inclusive, is selected at random. What is the probability that the integer is a multiple of 4 or a multiple of 6 (or both)?

**Answer:** 1/3

**Explanation:** Multiples of 4: 15. Multiples of 6: 10. Multiples of both, which are the multiples of 12: 5, and these were counted twice. Total: \(15+10-5=20\). Probability: \(\frac{20}{60}=\frac13\). Acceptable entries include 1/3, .3333, and 0.333.

### PSD-32 · Evaluating statistical claims: observational studies and experiments · Hard · By hand · reasoning

Researchers surveyed 1,000 randomly selected adults in a country. Adults who reported walking at least 30 minutes per day had lower average blood pressure than adults who did not. Which of the following is the most appropriate conclusion?

- A) Walking at least 30 minutes per day causes lower blood pressure for adults in the country.
- B) There is an association between daily walking and lower blood pressure for adults in the country, but a cause-and-effect conclusion can't be made.
- C) There is an association between daily walking and lower blood pressure for all adults in the world.
- D) No conclusion about adults in the country can be made, because the adults were not assigned to walk.

**Answer:** B

**Explanation:** The adults were randomly  selected , so the results generalize to adults in that country. But they were not randomly  assigned  to walk; this is an observational study. So it shows an association, not cause and effect. (Other differences, such as diet or age, could explain the pattern.) The claim about all adults in the world over-generalizes, and an association can still be concluded without assignment.

### PSD-33 · Evaluating statistical claims: observational studies and experiments · Hard · By hand · reasoning

A principal wants to know whether a new online study tool improves test scores for the students at her school. Which of the following study designs would best allow her to conclude that using the tool  causes  higher scores for students at the school?

- A) Let students choose whether to use the tool, then compare the scores of users and nonusers.
- B) Select a random sample of students at the school, randomly assign half of them to use the tool and half not to, and compare the scores of the two groups.
- C) Have every student in one class use the tool, and compare that class's scores with another class's scores.
- D) Ask students who already use the tool whether they think it improved their scores.

**Answer:** B

**Explanation:** A cause-and-effect conclusion requires random  assignment  to the treatment, and generalizing to the school requires a random  sample  from the school. Letting students choose introduces self-selection: motivated students may both use the tool and score higher. Comparing two existing classes confounds the tool with the teacher and class. Self-reports measure opinions, not scores.

### TOP-06 · One-variable data: distributions and measures of center and spread · Hard · Desmos · computed

A data set consists of the values 12, 15, 15, 18, 21, 24, 26, 29, 33, and 37. The value 37 is replaced with 47. Which of the following statements about the new data set, compared with the original, are true? I. The mean increases by 1. II. The median does not change. III. The standard deviation increases. 

- A) I and II only
- B) I and III only
- C) II and III only
- D) I, II, and III

**Answer:** D

**Explanation:** I: the sum increases by 10 across 10 values, so the mean increases by \(\frac{10}{10}=1\). ✓ II: the median is the average of the 5th and 6th values (21 and 24), and neither changes. ✓ III: the largest value moves farther from the mean, so the spread increases. ✓

### TOP-12 · Two-variable data: models and scatterplots · Hard · Desmos · computed

The table shows five data points that lie exactly on the graph of a quadratic function.   \(x\)  0  1  2  3  4    \(y\)  3  2  3  6  11   What is the value of \(y\) when \(x=7\)?

**Answer:** 38

**Explanation:** The \(y\)-values change by \(-1,1,3,5\); the second differences are constant at 2, so \(a=\frac22=1\). With \(c=3\) (the value at \(x=0\)) and \(1+b+3=2\), \(b=-2\). So \(y=x^2-2x+3\), and at \(x=7\): \(49-14+3=38\).

### TOP-20 · One-variable data: distributions and measures of center and spread · Very hard · By hand · computed

A list of 5 positive integers has a mean of 12 and a median of 13. The list has a unique mode of 15. What is the greatest possible value of the smallest integer in the list?

**Answer:** 8

**Explanation:** The sum is \(5\times12=60\). In order, the list is \(a\le b\le13\le d\le e\). A unique mode of 15 needs at least two 15s, and both must be above the median, so \(d=e=15\). Then \(a+b=60-13-30=17\). For 15 to be the  unique  mode, \(a\neq b\) and \(b\neq13\). Making \(a\) as large as possible with \(a \lt b\): \(a=8\), \(b=9\).

### TOP-23 · One-variable data: distributions and measures of center and spread · Hard · Desmos · computed

Each of the following data sets has a mean of 6. Which data set has the greatest standard deviation?

- A) 2, 4, 6, 8, 10
- B) 1, 5, 6, 7, 11
- C) 4, 5, 6, 7, 8
- D) 1, 1, 6, 11, 11

**Answer:** D

**Explanation:** Standard deviation measures typical distance from the mean. In 1, 1, 6, 11, 11, four of the five values are 5 away from the mean, more than in any other set. (1, 5, 6, 7, 11 has the same range, but most of its values are clustered near 6.)

### FIG-05 · One-variable data: distributions and measures of center and spread · Hard · By hand · computed

     2   3    4      5       6     7    8   9   10   11   12    13   The dot plot shows the 12 values in a data set. If the value 12 is removed from the data set, which of the following is true about the mean and median of the remaining 11 values compared with those of the original 12 values?

- A) The mean decreases, and the median stays the same.
- B) The mean decreases, and the median decreases.
- C) The mean stays the same, and the median stays the same.
- D) The mean stays the same, and the median decreases.

**Answer:** A

**Explanation:** Mean: the original sum is 66, so the mean is \(\frac{66}{12}=5.5\); without 12 it is \(\frac{54}{11}\approx4.9\), a decrease. Median: the original median is the average of the 6th and 7th values (both 5), so it's 5. The new median is the 6th of 11 values, which is also 5. An extreme value pulls the mean but barely affects the median.

### FIG-06 · One-variable data: distributions and measures of center and spread · Hard · By hand · computed

    0   2   4   6   8   10   12       0  10  20  30  40    Frequency  50   The histogram summarizes the distribution of 30 values in a data set. Each bar includes its left endpoint but not its right endpoint (for example, the first bar represents values from 0 up to but not including 10). Which of the following could be the median of the data set?

- A) \(12\)
- B) \(18\)
- C) \(24\)
- D) \(35\)

**Answer:** C

**Explanation:** With 30 values, the median is the average of the 15th and 16th values. Counting from the left: 3 values below 10, then 8 more (11 total) below 20, then 10 more (21 total) below 30. So the 15th and 16th values are both between 20 and 30, and the median must be in that interval. Only 24 is.

### FIG-07 · Two-variable data: models and scatterplots · Medium · By hand · computed

                                        x  y  2  4  6  8  10  12  14  16  2  4  6  8  10  12  O                The scatterplot shows the relationship between two variables, \(x\) and \(y\), along with a line of best fit that passes through \((0,2)\) and \((10,7)\). Based on the line of best fit, what is the predicted value of \(y\) when \(x=14\)?

**Answer:** 9

**Explanation:** The slope of the line is \(\frac{7-2}{10-0}=0.5\), so the line is \(y=0.5x+2\). At \(x=14\): \(y=0.5(14)+2=9\).

### FIG-08 · Two-variable data: models and scatterplots · Hard · By hand · computed

                                 x  y  2  4  6  8  10  12  2  4  6  8  O                The scatterplot shows 10 data points and a line of best fit, \(y=0.5x+2\). For how many of the data points is the actual \(y\)-value greater than the \(y\)-value predicted by the line of best fit?

**Answer:** 5

**Explanation:** Points above the line have actual values greater than predicted. The points at \(x=1,3,5,7,9\) lie above the line (for example, at \(x=3\) the actual value is 3.9 and the predicted value is 3.5). The points at \(x=2,4,6,8,10\) lie below it. That makes 5.

### FIG-09 · Percentages · Hard · By hand · computed

    0   10   20   30   40   50   60   70      Q1  Q2  Q3  Q4    Sales (thousands of $)   The bar graph shows a company's sales, in thousands of dollars, for each quarter of a year. By what percent did sales increase from the first quarter (Q1) to the third quarter (Q3)?

**Answer:** 125/2

**Explanation:** From the graph, Q1 sales were 40 and Q3 sales were 65 (thousand dollars). Percent increase: \(\frac{65-40}{40}\times100=62.5\). Enter 62.5 (no percent sign).

### FIG-12 · Ratios, rates, proportional relationships, and units · Very hard · By hand · computed

A car accelerates at a constant rate of 3.2 meters per second squared. What is this rate in kilometers per minute squared? (1 kilometer = 1,000 meters)

**Answer:** 11.52

**Explanation:** Convert meters to kilometers (divide by 1,000) and seconds squared to minutes squared. Since 1 minute = 60 seconds, 1 minute squared = \(60^2=3{,}600\) seconds squared, so multiply by 3,600: \(3.2\times\frac{3600}{1000}=11.52\) kilometers per minute squared. The trap is multiplying by 60 instead of \(60^2\), which gives 0.192.

### HM-01 · Percentages · Very hard · By hand · computed

The result of increasing the positive quantity \(x\) by \(250\%\) is \(91\). What is the value of \(x\)?

**Answer:** 26

**Explanation:** Increasing by 250% means adding 250% of \(x\) to \(x\) itself, so the result is \(x+2.5x=3.5x\). Then \(3.5x=91\) and \(x=26\). The trap is \(2.5x=91\) (giving 36.4), which treats &ldquo;increasing by 250%&rdquo; as &ldquo;250% of.&rdquo;

### HM-02 · Percentages · Very hard · By hand · computed

The number \(a\) is \(35\%\) less than the positive number \(b\). The number \(c\) is \(80\%\) greater than \(a\). The number \(c\) is how many times \(b\)?

**Answer:** 117/100

**Explanation:** \(a=0.65b\) (35% less means 65% remains), and \(c=1.8a=1.8(0.65b)=1.17b\). So \(c\) is 1.17 times \(b\). Adding the percents (\(-35+80=45\), giving 1.45) is the trap: each percent applies to a different base.

### HM-07 · Ratios, rates, proportional relationships, and units · Very hard · By hand · computed

A farm has an area of \(7{,}744{,}000\) square yards. What is the area of the farm, in square miles? \((1\text{ mile}=1{,}760\text{ yards})\)

- A) \(0.25\)
- B) \(2.5\)
- C) \(25\)
- D) \(4{,}400\)

**Answer:** B

**Explanation:** One square mile is \(1{,}760\times1{,}760=3{,}097{,}600\) square yards. So the area is \(\frac{7{,}744{,}000}{3{,}097{,}600}=2.5\) square miles. Dividing by 1,760 only once gives 4,400, the most common mistake.

### HM-08 · Ratios, rates, proportional relationships, and units · Very hard · Desmos · computed

Copper has a density of \(8{,}960\) kilograms per cubic meter. A solid copper cube has a mass of \(3.5\) kilograms. To the nearest hundredth of a centimeter, what is the length of one edge of the cube? \((1\text{ meter}=100\text{ centimeters})\)

- A) \(0.07\)
- B) \(3.91\)
- C) \(7.31\)
- D) \(19.76\)

**Answer:** C

**Explanation:** Volume \(=\frac{\text{mass}}{\text{density}}=\frac{3.5}{8960}\approx0.000390625\) cubic meters. One cubic meter is \(100^3=1{,}000{,}000\) cubic centimeters, so the volume is about \(390.625\) cm³. Edge \(=\sqrt[3]{390.625}\approx7.31\) cm. The square root (19.76) and the edge in meters (0.07) are the traps.

### MM-21 · Ratios, rates, proportional relationships, and units · Medium · By hand · computed

A recipe uses \(3\) cups of flour for every \(2\) cups of sugar. How many cups of flour are needed for \(7\) cups of sugar?

**Answer:** 21/2

**Explanation:** Flour is \(\frac32\) times sugar: \(\frac32\times7=\frac{21}{2}=10.5\) cups. Enter 21/2 or 10.5. Using the ratio upside down gives \(\frac23\times7\approx4.67\), less flour than sugar, which contradicts the recipe.

### MM-22 · Percentages · Medium · By hand · computed

After a \(15\%\) discount, a jacket costs \(\$68\). What was the price of the jacket, in dollars, before the discount?

- A) \(76.00\)
- B) \(78.20\)
- C) \(80.00\)
- D) \(83.00\)

**Answer:** C

**Explanation:** After a 15% discount, 85% of the price remains: \(0.85p=68\), so \(p=80\). Adding 15% of 68 (to get 78.20) is the trap: the discount was 15% of the  original  price, not of 68.

### MM-23 · One-variable data: distributions and measures of center and spread · Medium · By hand · computed

The mean of five numbers is \(18\). When a sixth number is added, the mean of the six numbers is \(20\). What is the sixth number?

- A) \(20\)
- B) \(22\)
- C) \(30\)
- D) \(38\)

**Answer:** C

**Explanation:** Work with totals. Five numbers with mean 18 add up to 90. Six numbers with mean 20 add up to 120. The sixth number is \(120-90=30\).

### MM-24 · Probability and conditional probability · Hard · By hand · computed

     Online  In person  Total    10th grade  36  64  100    11th grade  54  46  100    Total  90  110  200   The table shows how 200 students answered a survey about whether they prefer online or in-person tutoring. If one of the students who prefer online tutoring is chosen at random, what is the probability that the student is in 11th grade?

- A) \(\dfrac{27}{100}\)
- B) \(\dfrac{9}{20}\)
- C) \(\dfrac{27}{50}\)
- D) \(\dfrac{3}{5}\)

**Answer:** D

**Explanation:** &ldquo;One of the students who prefer online&rdquo; means the group is the 90 online students. Of those, 54 are in 11th grade: \(\frac{54}{90}=\frac35\). \(\frac{54}{200}=\frac{27}{100}\) uses all 200 students, and \(\frac{54}{100}\) uses all 11th graders: both use the wrong group.

### MM-25 · Inference from sample statistics and margin of error · Hard · By hand · computed

In a random sample of \(400\) registered voters in a city, \(56\%\) said they support a proposed park. The margin of error for this estimate is \(4.9\) percentage points. Which of the following is the most plausible range for the percent of all registered voters in the city who support the park?

- A) \(53.55\%\) to \(58.45\%\)
- B) \(51.1\%\) to \(60.9\%\)
- C) \(56\%\) to \(60.9\%\)
- D) \(46.2\%\) to \(65.8\%\)

**Answer:** B

**Explanation:** A margin of error extends the same distance on both sides of the sample result: \(56\pm4.9\), from 51.1% to 60.9%. Splitting the margin in half (53.55 to 58.45) or adding it on only one side are the common mistakes.

### MM-26 · Percentages · Hard · By hand · computed

The price of a share of stock increased by \(20\%\) on Monday and then decreased by \(20\%\) on Tuesday. The price at the end of Tuesday was \(p\%\) less than the price at the start of Monday. What is the value of \(p\)?

**Answer:** 4

**Explanation:** Start with 100. After a 20% increase: 120. A 20% decrease takes away 20% of 120, which is 24, leaving 96. That's 4% less than 100, so \(p=4\). The two changes don't cancel because the second 20% is taken of a bigger number.

### MM-27 · Ratios, rates, proportional relationships, and units · Very hard · By hand · computed

A tank holds \(420\) cubic feet of water. A pump fills the empty tank at a constant rate of \(4.5\) gallons per minute. If \(1\) cubic foot is \(7.5\) gallons, how many hours does it take the pump to fill the tank?

**Answer:** 35/3

**Explanation:** Volume in gallons: \(420\times7.5=3{,}150\). Time in minutes: \(\frac{3{,}150}{4.5}=700\). In hours: \(\frac{700}{60}=\frac{35}{3}\approx11.67\). Enter 35/3, 11.66, or 11.67. Stopping at 700 (minutes) is the trap: the question asks for hours.

### MM-28 · One-variable data: distributions and measures of center and spread · Very hard · By hand · computed

The mean of a list of \(10\) numbers is \(24\). When the largest number is removed, the mean of the remaining numbers is \(21\). When the smallest number is then also removed, the mean of the remaining \(8\) numbers is \(22.5\). What is the range of the original list of \(10\) numbers?

**Answer:** 42

**Explanation:** Use totals. The 10 numbers add up to 240 and the 9 without the largest add up to 189, so the largest is \(240-189=51\). The 8 that remain add up to \(8\times22.5=180\), so the smallest is \(189-180=9\). The range is \(51-9=42\).

### FP-011 · Percentages · Hard · By hand · computed

The price of a jacket was increased by \(25\%\). Later, the new price was decreased by \(20\%\). The final price is \(p\%\) of the original price. What is the value of \(p\)?

**Answer:** 100

**Explanation:** Start with 100. A \(25\%\) increase gives \(125\). A \(20\%\) decrease takes away \(20\%\) of \(125\), leaving \(125\times0.8=100\). So the final price is \(100\%\) of the original. Simply adding the percents (\(25-20\)) is the trap: the second change is a percent of the new price.

### FP-012 · Percentages · Hard · By hand · computed

The price of a concert ticket was increased by \(30\%\). Later, the new price was decreased by \(10\%\). The final price is \(p\%\) of the original price. What is the value of \(p\)?

**Answer:** 117

**Explanation:** Start with 100. A \(30\%\) increase gives \(130\). A \(10\%\) decrease takes away \(10\%\) of \(130\), leaving \(130\times0.9=117\). So the final price is \(117\%\) of the original. Simply adding the percents (\(30-10\)) is the trap: the second change is a percent of the new price.

### FP-013 · Percentages · Hard · By hand · computed

The price of a share of stock was increased by \(50\%\). Later, the new price was decreased by \(40\%\). The final price is \(p\%\) of the original price. What is the value of \(p\)?

**Answer:** 90

**Explanation:** Start with 100. A \(50\%\) increase gives \(150\). A \(40\%\) decrease takes away \(40\%\) of \(150\), leaving \(150\times0.6=90\). So the final price is \(90\%\) of the original. Simply adding the percents (\(50-40\)) is the trap: the second change is a percent of the new price.

### FP-014 · Percentages · Hard · By hand · computed

The price of a bicycle was increased by \(15\%\). Later, the new price was decreased by \(20\%\). The final price is \(p\%\) of the original price. What is the value of \(p\)?

**Answer:** 92

**Explanation:** Start with 100. A \(15\%\) increase gives \(115\). A \(20\%\) decrease takes away \(20\%\) of \(115\), leaving \(115\times0.8=92\). So the final price is \(92\%\) of the original. Simply adding the percents (\(15-20\)) is the trap: the second change is a percent of the new price.

### FP-021 · Percentages · Very hard · By hand · computed

The positive number \(m\) is \(20\%\) greater than the positive number \(n\), and \(n\) is \(25\%\) less than the positive number \(q\). The number \(m\) is \(p\%\) of \(q\). What is the value of \(p\)?

**Answer:** 90

**Explanation:** Write each relationship as a multiplier: \(n=0.75q\) and \(m=1.2n\). So \(m=1.2(0.75q)=0.9q\), which is \(90\%\) of \(q\). Enter 90.

### FP-022 · Percentages · Very hard · By hand · computed

The positive number \(m\) is \(60\%\) greater than the positive number \(n\), and \(n\) is \(25\%\) less than the positive number \(q\). The number \(m\) is \(p\%\) of \(q\). What is the value of \(p\)?

**Answer:** 120

**Explanation:** Write each relationship as a multiplier: \(n=0.75q\) and \(m=1.6n\). So \(m=1.6(0.75q)=1.2q\), which is \(120\%\) of \(q\). Enter 120.

### FP-023 · Percentages · Very hard · By hand · computed

The positive number \(m\) is \(25\%\) greater than the positive number \(n\), and \(n\) is \(30\%\) less than the positive number \(q\). The number \(m\) is \(p\%\) of \(q\). What is the value of \(p\)?

**Answer:** 175/2

**Explanation:** Write each relationship as a multiplier: \(n=0.7q\) and \(m=1.25n\). So \(m=1.25(0.7q)=0.875q\), which is \(87.5\%\) of \(q\). Enter 175/2 or 87.5.

### FP-024 · Percentages · Very hard · By hand · computed

The positive number \(m\) is \(10\%\) greater than the positive number \(n\), and \(n\) is \(10\%\) less than the positive number \(q\). The number \(m\) is \(p\%\) of \(q\). What is the value of \(p\)?

**Answer:** 99

**Explanation:** Write each relationship as a multiplier: \(n=0.9q\) and \(m=1.1n\). So \(m=1.1(0.9q)=0.99q\), which is \(99\%\) of \(q\). Enter 99.

### FP-031 · Ratios, rates, proportional relationships, and units · Medium · By hand · computed

A rectangular room measures \(15\) feet by \(12\) feet. Carpet costs \(\$27\) per square yard. What is the cost, in dollars, of carpet to cover the entire floor of the room? \((1\text{ yard}=3\text{ feet})\)

- A) \(60\)
- B) \(180\)
- C) \(540\)
- D) \(1{,}620\)

**Answer:** C

**Explanation:** The area is \(15\times12=180\) square feet. One square yard is \(3\times3=9\) square feet, so the area is \(\frac{180}{9}=20\) square yards, and the cost is \(20\times\$27=\$540\). Dividing by 3 instead of 9 (giving \(\$1{,}620\)) is the trap: square units convert with the square of the factor.

### FP-032 · Ratios, rates, proportional relationships, and units · Hard · By hand · computed

A train travels at a constant speed of \(90\) kilometers per hour. What is this speed in meters per second?

- A) \(25\)
- B) \(150\)
- C) \(324\)
- D) \(1{,}500\)

**Answer:** A

**Explanation:** \(90\) kilometers is \(90{,}000\) meters, and 1 hour is \(3{,}600\) seconds: \(\frac{90{,}000}{3{,}600}=25\) meters per second.

### FP-033 · Ratios, rates, proportional relationships, and units · Medium · By hand · computed

A leaky faucet drips at a constant rate of \(15\) milliliters per minute. How many liters of water drip from the faucet in one week? \((1\text{ liter}=1{,}000\text{ milliliters})\)

- A) \(15.12\)
- B) \(21.6\)
- C) \(151.2\)
- D) \(1{,}512\)

**Answer:** C

**Explanation:** One week is \(7\times24\times60=10{,}080\) minutes. \(15\times10{,}080=151{,}200\) milliliters, which is \(151.2\) liters.

### FP-034 · Ratios, rates, proportional relationships, and units · Hard · By hand · computed

A storage box is \(2\) feet long, \(3\) feet wide, and \(4\) feet high. What is the volume of the box in cubic inches? \((1\text{ foot}=12\text{ inches})\)

- A) \(24\)
- B) \(288\)
- C) \(3{,}456\)
- D) \(41{,}472\)

**Answer:** D

**Explanation:** Convert each dimension first: \(24\), \(36\), and \(48\) inches. The volume is \(24\times36\times48=41{,}472\) cubic inches. (Equivalently, \(24\) cubic feet \(\times12^3=24\times1{,}728\).) Multiplying \(24\) by 12 only once is the trap.

### FP-041 · One-variable data: distributions and measures of center and spread · Hard · By hand · computed

The mean of a data set of \(8\) numbers is \(15\). Two more numbers, whose mean is \(20\), are added to the data set. What is the mean of the new data set of \(10\) numbers?

- A) \(15\)
- B) \(16\)
- C) \(17.5\)
- D) \(20\)

**Answer:** B

**Explanation:** Use totals: the 8 numbers add up to \(120\) and the 2 new ones to \(40\), so the 10 numbers add up to \(160\), and the mean is \(16\). Averaging the two means (\(17.5\)) ignores that the groups have different sizes.

### FP-042 · One-variable data: distributions and measures of center and spread · Hard · By hand · computed

A student's mean score on \(12\) quizzes was \(70\). After three more quizzes, with a mean score of \(85\), what was the student's mean score on all \(15\) quizzes?

- A) \(70\)
- B) \(73\)
- C) \(77.5\)
- D) \(85\)

**Answer:** B

**Explanation:** Total for the first 12: \(840\). Total for the next 3: \(255\). Mean of all 15: \(\frac{840+255}{15}=\frac{1{,}095}{15}=73\).

### FP-043 · One-variable data: distributions and measures of center and spread · Hard · By hand · computed

The mean of \(6\) numbers is \(24\). When one of the numbers, \(9\), is removed, what is the mean of the remaining \(5\) numbers?

- A) \(15\)
- B) \(24\)
- C) \(27\)
- D) \(28.8\)

**Answer:** C

**Explanation:** The 6 numbers add up to \(144\). Without the 9, the total is \(135\), and \(\frac{135}{5}=27\). Removing a number below the mean raises the mean.

### FP-044 · One-variable data: distributions and measures of center and spread · Very hard · By hand · computed

The mean of a data set of \(10\) values was calculated as \(31\). Later it was found that one value had been recorded as \(85\) instead of the correct value, \(58\). What is the mean of the corrected data set?

- A) \(28.3\)
- B) \(29\)
- C) \(31\)
- D) \(33.7\)

**Answer:** A

**Explanation:** The recorded total is \(10\times31=310\). Fixing the error lowers the total by \(85-58=27\), to \(283\). The corrected mean is \(\frac{283}{10}=28.3\).

### FP-051 · One-variable data: distributions and measures of center and spread · Hard · By hand · computed

On the same test, the \(18\) students in Class A had a mean score of \(82\), and the \(24\) students in Class B had a mean score of \(75\). What was the mean score of all \(42\) people who took the test?

- A) \(78\)
- B) \(78.5\)
- C) \(79\)
- D) \(82\)

**Answer:** A

**Explanation:** Total points: \(18\times82+24\times75=1{,}476+1{,}800=3{,}276\). Divide by \(42\): \(78\). The simple average of the two means, \(78.5\), is wrong because the groups have different sizes; the result is pulled toward the larger group's mean.

### FP-052 · One-variable data: distributions and measures of center and spread · Hard · By hand · computed

On the same test, the \(12\) students in the morning section had a mean score of \(90\), and the \(28\) students in the afternoon section had a mean score of \(80\). What was the mean score of all \(40\) people who took the test?

- A) \(83\)
- B) \(85\)
- C) \(87\)
- D) \(90\)

**Answer:** A

**Explanation:** Total points: \(12\times90+28\times80=1{,}080+2{,}240=3{,}320\). Divide by \(40\): \(83\). The simple average of the two means, \(85\), is wrong because the groups have different sizes; the result is pulled toward the larger group's mean.

### FP-053 · One-variable data: distributions and measures of center and spread · Hard · By hand · computed

On the same test, the \(30\) adults in an evening class had a mean score of \(64\), and the \(20\) teenagers in a summer class had a mean score of \(74\). What was the mean score of all \(50\) people who took the test?

- A) \(68\)
- B) \(69\)
- C) \(70\)
- D) \(74\)

**Answer:** A

**Explanation:** Total points: \(30\times64+20\times74=1{,}920+1{,}480=3{,}400\). Divide by \(50\): \(68\). The simple average of the two means, \(69\), is wrong because the groups have different sizes; the result is pulled toward the larger group's mean.

### FP-054 · One-variable data: distributions and measures of center and spread · Hard · By hand · computed

On the same test, the \(15\) players on the varsity team had a mean score of \(92\), and the \(25\) players on the junior varsity team had a mean score of \(80\). What was the mean score of all \(40\) people who took the test?

- A) \(84.5\)
- B) \(86\)
- C) \(87.5\)
- D) \(92\)

**Answer:** A

**Explanation:** Total points: \(15\times92+25\times80=1{,}380+2{,}000=3{,}380\). Divide by \(40\): \(84.5\). The simple average of the two means, \(86\), is wrong because the groups have different sizes; the result is pulled toward the larger group's mean.

### FP-061 · Probability and conditional probability · Medium · By hand · computed

A survey asked 160 juniors and seniors which sport they prefer to watch.     Basketball  Soccer  Neither  Total    Juniors  28  22  30  80    Seniors  36  14  30  80    Total  64  36  60  160   If a student who prefers basketball is chosen at random, what is the probability that the student is a senior?

- A) \(\frac{9}{16}\)
- B) \(\frac{9}{40}\)
- C) \(\frac{9}{20}\)
- D) \(\frac{7}{16}\)

**Answer:** A

**Explanation:** &ldquo;Is chosen at random&rdquo; from a  specific group  means that group is the whole sample space. There are \(64\) students in that group, and \(36\) of them fit the question, so the probability is \(\frac{36}{64}=\frac{9}{16}\). Dividing by the grand total (\(160\)) or by the wrong row or column total are the two traps.

### FP-062 · Probability and conditional probability · Medium · By hand · computed

A clinic recorded whether 250 patients received a new treatment and whether their symptoms improved.     Improved  Did not improve  Total    Treatment  96  54  150    No treatment  52  48  100    Total  148  102  250   If one of the patients who received the treatment is chosen at random, what is the probability that the patient's symptoms improved?

- A) \(\frac{16}{25}\)
- B) \(\frac{48}{125}\)
- C) \(\frac{24}{37}\)
- D) \(\frac{9}{25}\)

**Answer:** A

**Explanation:** &ldquo;Is chosen at random&rdquo; from a  specific group  means that group is the whole sample space. There are \(150\) patients in that group, and \(96\) of them fit the question, so the probability is \(\frac{96}{150}=\frac{16}{25}\). Dividing by the grand total (\(250\)) or by the wrong row or column total are the two traps.

### FP-063 · Probability and conditional probability · Medium · By hand · computed

A bakery tracked 300 orders by size and by whether they were picked up or delivered.     Pickup  Delivery  Total    Small  84  36  120    Medium  60  45  105    Large  21  54  75    Total  165  135  300   If one of the delivered orders is chosen at random, what is the probability that it is a large order?

- A) \(\frac{2}{5}\)
- B) \(\frac{9}{50}\)
- C) \(\frac{18}{25}\)
- D) \(\frac{3}{5}\)

**Answer:** A

**Explanation:** &ldquo;Is chosen at random&rdquo; from a  specific group  means that group is the whole sample space. There are \(135\) orders in that group, and \(54\) of them fit the question, so the probability is \(\frac{54}{135}=\frac{2}{5}\). Dividing by the grand total (\(300\)) or by the wrong row or column total are the two traps.

### FP-064 · Probability and conditional probability · Medium · By hand · computed

A city surveyed 400 residents about whether they own a car and whether they use public transit at least once a week.     Uses transit weekly  Does not  Total    Owns a car  72  188  260    Does not own a car  98  42  140    Total  170  230  400   If a resident who uses transit weekly is chosen at random, what is the probability that the resident does not own a car?

- A) \(\frac{49}{85}\)
- B) \(\frac{49}{200}\)
- C) \(\frac{7}{10}\)
- D) \(\frac{36}{85}\)

**Answer:** A

**Explanation:** &ldquo;Is chosen at random&rdquo; from a  specific group  means that group is the whole sample space. There are \(170\) residents in that group, and \(98\) of them fit the question, so the probability is \(\frac{98}{170}=\frac{49}{85}\). Dividing by the grand total (\(400\)) or by the wrong row or column total are the two traps.

### FP-071 · Two-variable data: models and scatterplots · Hard · By hand · computed

A scatterplot shows the relationship between the hours studied and test score for a set of data. The line of best fit is \(y=2.4x+15\). One data point is \((10,41)\). What is the residual for this data point (actual \(y\)-value minus the \(y\)-value predicted by the line)?

- A) \(-2\)
- B) \(2\)
- C) \(17\)
- D) \(39\)

**Answer:** B

**Explanation:** Predicted: \(y=2.4(10)+15=39\). Residual: \(41-39=2\). A positive residual means the point lies above the line.

### FP-072 · Two-variable data: models and scatterplots · Hard · By hand · computed

A scatterplot shows the relationship between the age of a car, in years, and its resale value, in hundreds of dollars for a set of data. The line of best fit is \(y=-1.5x+80\). One data point is \((12,59)\). What is the residual for this data point (actual \(y\)-value minus the \(y\)-value predicted by the line)?

- A) \(-3\)
- B) \(3\)
- C) \(62\)
- D) \(77\)

**Answer:** A

**Explanation:** Predicted: \(y=-1.5(12)+80=62\). Residual: \(59-62=-3\). A negative residual means the point lies below the line.

### FP-073 · Two-variable data: models and scatterplots · Hard · By hand · computed

A scatterplot shows the relationship between the outdoor temperature and number of iced drinks sold per hour for a set of data. The line of best fit is \(y=0.8x+3.2\). One data point is \((25,21)\). What is the residual for this data point (actual \(y\)-value minus the \(y\)-value predicted by the line)?

- A) \(-2.2\)
- B) \(1\)
- C) \(2.2\)
- D) \(23.2\)

**Answer:** A

**Explanation:** Predicted: \(y=0.8(25)+3.2=23.2\). Residual: \(21-23.2=-2.2\). A negative residual means the point lies below the line.

### FP-074 · Two-variable data: models and scatterplots · Hard · By hand · computed

A scatterplot shows the relationship between the number of employees and weekly output for a set of data. The line of best fit is \(y=3.5x-4\). One data point is \((8,30)\). What is the residual for this data point (actual \(y\)-value minus the \(y\)-value predicted by the line)?

- A) \(-6\)
- B) \(2\)
- C) \(6\)
- D) \(24\)

**Answer:** C

**Explanation:** Predicted: \(y=3.5(8)-4=24\). Residual: \(30-24=6\). A positive residual means the point lies above the line.

### FP-081 · Ratios, rates, proportional relationships, and units · Hard · By hand · computed

A cleaning solution is mixed in the ratio of \(3\) parts concentrate to \(5\) parts water. How many liters of concentrate are needed to make \(24\) liters of the solution?

- A) \(3\)
- B) \(9\)
- C) \(14.4\)
- D) \(15\)

**Answer:** B

**Explanation:** The ratio has \(3+5=8\) parts, and \(24\) liters divided into 8 parts is \(3\) liters per part. Concentrate is 3 parts: \(9\) liters. Using \(\frac35\) of 24 is the trap.

### FP-082 · Ratios, rates, proportional relationships, and units · Very hard · By hand · computed

A jar contains red and blue marbles in the ratio \(3:5\). After \(12\) red marbles are added, the ratio of red to blue marbles is \(1:1\). How many blue marbles are in the jar?

- A) \(12\)
- B) \(18\)
- C) \(20\)
- D) \(30\)

**Answer:** D

**Explanation:** Let the jar start with \(3k\) red and \(5k\) blue. After adding 12 red: \(3k+12=5k\), so \(k=6\). There are \(5(6)=30\) blue marbles (and the number of blue marbles didn't change).

### FP-083 · Ratios, rates, proportional relationships, and units · Hard · By hand · computed

The ratio of boys to girls in a club is \(4:7\). There are \(18\) more girls than boys in the club. How many members does the club have?

- A) \(24\)
- B) \(42\)
- C) \(44\)
- D) \(66\)

**Answer:** D

**Explanation:** With \(4k\) boys and \(7k\) girls, the difference is \(3k=18\), so \(k=6\). The club has \(4k+7k=11k=66\) members.

### FP-084 · Ratios, rates, proportional relationships, and units · Hard · By hand · computed

On a map, \(1\) centimeter represents \(2.5\) kilometers. Two towns are \(7.2\) centimeters apart on the map. What is the actual distance between the towns, in kilometers?

- A) \(2.88\)
- B) \(9.7\)
- C) \(18\)
- D) \(25\)

**Answer:** C

**Explanation:** Each centimeter is \(2.5\) kilometers, so \(7.2\) centimeters is \(7.2\times2.5=18\) kilometers.

### FP-091 · Inference from sample statistics and margin of error · Hard · By hand · computed

A random sample of voters in a district found that \(38\%\) support a new library tax. The margin of error for this estimate is \(4\) percentage points. Which of the following is a plausible value for the percent of all voters in the district who support the tax?

- A) \(31\%\)
- B) \(35\%\)
- C) \(43\%\)
- D) \(45\%\)

**Answer:** B

**Explanation:** The plausible values run from \(38-4=34\) to \(38+4=42\). Only \(35\) falls in that interval. Values outside it aren't impossible, but they aren't supported by this sample.

### FP-092 · Inference from sample statistics and margin of error · Hard · By hand · computed

A random sample of adult women in a city was used to estimate their mean height as \(162\) centimeters, with a margin of error of \(3.5\) centimeters. Which of the following is a plausible value for the mean height, in centimeters, of all adult women in the city?

- A) \(157\)
- B) \(160\)
- C) \(166\)
- D) \(168\)

**Answer:** B

**Explanation:** The plausible values run from \(162-3.5=158.5\) to \(162+3.5=165.5\). Only \(160\) falls in that interval. Values outside it aren't impossible, but they aren't supported by this sample.

### FP-093 · Inference from sample statistics and margin of error · Hard · By hand · computed

Based on a random sample of students at a high school, the mean time spent on homework each night is estimated to be \(2.4\) hours, with a margin of error of \(0.3\) hours. Which of the following is a plausible value for the mean nightly homework time, in hours, of all students at the school?

- A) \(2\)
- B) \(2.2\)
- C) \(2.8\)
- D) \(3\)

**Answer:** B

**Explanation:** The plausible values run from \(2.4-0.3=2.1\) to \(2.4+0.3=2.7\). Only \(2.2\) falls in that interval. Values outside it aren't impossible, but they aren't supported by this sample.

### FP-101 · One-variable data: distributions and measures of center and spread · Medium · Desmos · computed

List A: \(10, 20, 30, 40, 50\) List B: \(28, 29, 30, 31, 32\) Which statement correctly compares the standard deviations of the two lists?

- A) The standard deviation of List A is greater.
- B) The standard deviation of List B is greater.
- C) The two lists have the same standard deviation.
- D) The standard deviations can't be compared without more information.

**Answer:** A

**Explanation:** Standard deviation measures how far values typically are from the mean. List A's values are spread far from their mean, while List B's are bunched close to theirs. (The population standard deviations are about \(14.14\) for List A and \(1.41\) for List B.) No calculation is needed on the test, just a look at the spread.

### FP-102 · One-variable data: distributions and measures of center and spread · Hard · Desmos · computed

List A: \(5, 5, 5, 5, 9\) List B: \(1, 3, 5, 7, 9\) Which statement correctly compares the standard deviations of the two lists?

- A) The standard deviation of List A is greater.
- B) The standard deviation of List B is greater.
- C) The two lists have the same standard deviation.
- D) The standard deviations can't be compared without more information.

**Answer:** B

**Explanation:** Standard deviation measures how far values typically are from the mean. List B's values are spread out across its whole range, while most of List A's values are identical. (The population standard deviations are about \(1.60\) for List A and \(2.83\) for List B.) No calculation is needed on the test, just a look at the spread.

### FP-103 · One-variable data: distributions and measures of center and spread · Hard · Desmos · computed

List A: \(3, 7, 11, 15\) List B: \(103, 107, 111, 115\) Which statement correctly compares the standard deviations of the two lists?

- A) The standard deviation of List A is greater.
- B) The standard deviation of List B is greater.
- C) The two lists have the same standard deviation.
- D) The standard deviations can't be compared without more information.

**Answer:** C

**Explanation:** Standard deviation measures how far values typically are from the mean. List B is List A with 100 added to every value. Adding a constant shifts the data but doesn't change how spread out it is. (The population standard deviations are about \(4.47\) for List A and \(4.47\) for List B.) No calculation is needed on the test, just a look at the spread.

### FP-111 · Ratios, rates, proportional relationships, and units · Medium · By hand · computed

A solid metal cube has edges of length \(4\) centimeters and a mass of \(691.2\) grams. What is the density of the metal, in grams per cubic centimeter?

- A) \(10.8\)
- B) \(43.2\)
- C) \(57.6\)
- D) \(64\)

**Answer:** A

**Explanation:** The volume is \(4^3=64\) cubic centimeters. Density is mass divided by volume: \(\frac{691.2}{64}=10.8\) grams per cubic centimeter. Using \(4^2\) (the area of one face) is the trap.

### FP-112 · Ratios, rates, proportional relationships, and units · Hard · By hand · computed

A rectangular block of wood measures \(10\) centimeters by \(5\) centimeters by \(4\) centimeters. The wood has a density of \(0.6\) gram per cubic centimeter. What is the mass of the block, in grams?

- A) \(12\)
- B) \(80\)
- C) \(120\)
- D) \(200\)

**Answer:** C

**Explanation:** The volume is \(10\times5\times4=200\) cubic centimeters, and mass is density times volume: \(0.6\times200=120\) grams.

### FP-113 · Ratios, rates, proportional relationships, and units · Hard · By hand · computed

A town has a population density of \(3{,}250\) people per square mile and an area of \(12\) square miles. What is the population of the town?

- A) \(3{,}262\)
- B) \(6{,}500\)
- C) \(36{,}000\)
- D) \(39{,}000\)

**Answer:** D

**Explanation:** Population is density times area: \(3{,}250\times12=39{,}000\) people.

### FP-121 · One-variable data: distributions and measures of center and spread · Hard · By hand · computed

What is the median of the data set \(12, 7, 19, 4, 15, 7, 22, 10\)?

- A) \(9.5\)
- B) \(10\)
- C) \(11\)
- D) \(12\)

**Answer:** C

**Explanation:** Put the values in order: \(4, 7, 7, 10, 12, 15, 19, 22\). With 8 values, the median is the mean of the 4th and 5th: \(\frac{10+12}{2}=11\). Taking the middle of the unsorted list is the trap.

### FP-122 · One-variable data: distributions and measures of center and spread · Very hard · By hand · computed

A data set consists of the values \(3, 8, 8, 9, 14, 15, 21\). If the value \(30\) is added to the data set, by how much does the median increase?

- A) \(1\)
- B) \(2.5\)
- C) \(5\)
- D) \(11.5\)

**Answer:** B

**Explanation:** Before: 7 values, so the median is the 4th, \(9\). After: 8 values, so the median is the mean of the 4th and 5th, \(\frac{9+14}{2}=11.5\). The increase is \(2.5\). The size of the new value (30) doesn't matter, only that it's above the middle.

### FP-123 · One-variable data: distributions and measures of center and spread · Hard · By hand · computed

What is the range of the data set \(31, 18, 45, 27, 9, 52, 40\)?

- A) \(34\)
- B) \(40\)
- C) \(43\)
- D) \(52\)

**Answer:** C

**Explanation:** The range is the greatest value minus the least: \(52-9=43\).

### FP-124 · One-variable data: distributions and measures of center and spread · Hard · By hand · computed

For the data set \(2, 3, 3, 4, 13\), what is the mean minus the median?

- A) \(0\)
- B) \(2\)
- C) \(3\)
- D) \(5\)

**Answer:** B

**Explanation:** The mean is \(\frac{25}{5}=5\) and the median (the middle value) is \(3\), so the difference is \(2\). The outlier 13 pulls the mean up but barely affects the median.

### FP-131 · Two-variable data: models and scatterplots · Hard · By hand · computed

The table shows four data points that lie on the graph of a function in the \(xy\)-plane.   \(x\)  \(y\)    \(2\)  \(31\)    \(5\)  \(40\)    \(9\)  \(58\)    \(14\)  \(71\)   What is the average rate of change of \(y\) with respect to \(x\) from \(x=5\) to \(x=14\)?

**Answer:** 31/9

**Explanation:** Average rate of change is the change in \(y\) divided by the change in \(x\): \(\frac{71-40}{14-5}=\frac{31}{9}\), about \(3.444\). Only the two endpoints matter.

### FP-132 · Two-variable data: models and scatterplots · Hard · By hand · computed

The table shows four data points that lie on the graph of a function in the \(xy\)-plane.   \(x\)  \(y\)    \(1\)  \(120\)    \(4\)  \(99\)    \(8\)  \(62\)    \(13\)  \(30\)   What is the average rate of change of \(y\) with respect to \(x\) from \(x=4\) to \(x=13\)?

**Answer:** -23/3

**Explanation:** Average rate of change is the change in \(y\) divided by the change in \(x\): \(\frac{30-99}{13-4}=-\frac{23}{3}\), about \(-7.667\). Only the two endpoints matter.

### FP-133 · Two-variable data: models and scatterplots · Very hard · By hand · computed

For \(x\gt 0\), the function \(f\) is defined as follows: \(f(x)\) equals \(85\%\) of \(x\). Which of the following could describe this function?

- A) Increasing linear
- B) Decreasing linear
- C) Increasing exponential
- D) Decreasing exponential

**Answer:** A

**Explanation:** \(f(x)=0.85x\) is a constant multiple of \(x\), so it's linear, and since \(0.85\) is positive, \(f(x)\) gets larger as \(x\) does: increasing. &ldquo;85% of&rdquo; tempts you toward &ldquo;decreasing&rdquo; (each output is less than its input) or exponential, but nothing is raised to a power of \(x\).

### FP-134 · Two-variable data: models and scatterplots · Hard · By hand · computed

A scatterplot shows the relationship between the number of hours \(x\) that a group of students studied and their scores \(y\) on a test. The line of best fit is \(y=4.2x+61\). Based on the line of best fit, what is the predicted score for a student who studied \(7.5\) hours?

- A) \(65.2\)
- B) \(72.2\)
- C) \(92.5\)
- D) \(98\)

**Answer:** C

**Explanation:** Substitute \(x=7.5\): \(y=4.2(7.5)+61=31.5+61=92.5\).

### FP-135 · Two-variable data: models and scatterplots · Very hard · Desmos · computed

The table shows the value \(y\), in dollars, of a collectible card \(x\) years after it was first sold.   \(x\)  \(y\)    \(0\)  \(40\)    \(2\)  \(52\)    \(4\)  \(68\)    \(6\)  \(88\)   Which type of model best fits these data?

- A) Increasing exponential
- B) Increasing linear
- C) Decreasing exponential
- D) Decreasing linear

**Answer:** A

**Explanation:** The value grows by \(12\), then \(16\), then \(20\) every two years, so the change isn't constant (not linear). But the ratio is nearly constant: \(\frac{52}{40}=1.3\), \(\frac{68}{52}\approx1.31\), \(\frac{88}{68}\approx1.29\). Growth by about the same  percent  each period means an increasing exponential model.

### EP-011 · Ratios, rates, proportional relationships, and units · Easy · By hand · computed

A recipe calls for \(11.5\) kilograms of flour for a large catering order. How many grams of flour is that? There are 1,000 grams in 1 kilogram.

- A) \(0.0115\)
- B) \(1{,}011.5\)
- C) \(1{,}150\)
- D) \(11{,}500\)

**Answer:** D

**Explanation:** Each kilogram is 1,000 grams, so multiply: \(11.5\times1{,}000=11{,}500\). Dividing by 1,000 or multiplying by 100 are the traps. Check that the answer has a sensible size for the units.

### EP-012 · Ratios, rates, proportional relationships, and units · Easy · By hand · computed

A movie runs \(150\) minutes. How long is the movie, in hours?

- A) \(1.5\)
- B) \(2.5\)
- C) \(15\)
- D) \(9{,}000\)

**Answer:** B

**Explanation:** There are 60 minutes in an hour, so divide: \(\frac{150}{60}=2.5\) hours. Dividing by 100 instead of 60 gives 1.5, the trap. Check that the answer has a sensible size for the units.

### EP-013 · Ratios, rates, proportional relationships, and units · Easy · By hand · computed

A printer prints \(18\) pages per minute. At this rate, how many pages does it print in \(12\) minutes?

- A) \(1.5\)
- B) \(30\)
- C) \(180\)
- D) \(216\)

**Answer:** D

**Explanation:** Rate times time: \(18\times12=216\) pages. Check that the answer has a sensible size for the units.

### EP-014 · Ratios, rates, proportional relationships, and units · Easy · By hand · computed

A car travels \(30\) miles on each gallon of gas. How many gallons of gas does it use to travel \(210\) miles?

- A) \(7\)
- B) \(180\)
- C) \(240\)
- D) \(6{,}300\)

**Answer:** A

**Explanation:** Divide the distance by the miles per gallon: \(\frac{210}{30}=7\) gallons. Multiplying gives a far too large number of gallons. Check that the answer has a sensible size for the units.

### EP-021 · Percentages · Easy · By hand · computed

What is \(15\%\) of \(240\)?

- A) \(16\)
- B) \(36\)
- C) \(204\)
- D) \(3{,}600\)

**Answer:** B

**Explanation:** \(15\%\) means \(\frac{15}{100}\): \(\frac{15}{100}\times240=36\).

### EP-022 · Percentages · Easy · By hand · computed

What is \(40\%\) of \(85\)?

- A) \(2.125\)
- B) \(34\)
- C) \(51\)
- D) \(3{,}400\)

**Answer:** B

**Explanation:** \(40\%\) means \(\frac{40}{100}\): \(\frac{40}{100}\times85=34\).

### EP-023 · Percentages · Easy · By hand · computed

The price of a jacket was \(\$350\). The price was increased by \(20\%\). What is the new price, in dollars?

- A) \(70\)
- B) \(280\)
- C) \(370\)
- D) \(420\)

**Answer:** D

**Explanation:** The new price is \(120\%\) of the old one: \(350\times1.2=420\). Finding only the increase, \(70\), is the trap.

### EP-024 · Percentages · Easy · By hand · computed

The price of a jacket was \(\$64\). The price was decreased by \(25\%\). What is the new price, in dollars?

- A) \(16\)
- B) \(39\)
- C) \(48\)
- D) \(80\)

**Answer:** C

**Explanation:** The new price is \(75\%\) of the old one: \(64\times0.75=48\). Finding only the decrease, \(16\), is the trap.

### EP-031 · One-variable data: distributions and measures of center and spread · Easy · Desmos · computed

The list shows the number of points a player scored in each of 5 games: \(4, 9, 7, 12, 8\). What is the mean of the list?

- A) \(7\)
- B) \(8\)
- C) \(9\)
- D) \(40\)

**Answer:** B

**Explanation:** Add the values and divide by how many there are: \(\frac{40}{5}=8\).

### EP-032 · One-variable data: distributions and measures of center and spread · Easy · Desmos · computed

The list shows the number of points a player scored in each of 7 games: \(15, 3, 11, 8, 6, 20, 9\). What is the median of the list?

- A) \(8\)
- B) \(9\)
- C) \(\frac{72}{7}\)
- D) \(17\)

**Answer:** B

**Explanation:** Put the values in order: \(3, 6, 8, 9, 11, 15, 20\). The middle (4th of 7) value is \(9\). Taking the middle of the unsorted list is the trap.

### EP-033 · One-variable data: distributions and measures of center and spread · Easy · Desmos · computed

The list shows the number of points a player scored in each of 5 games: \(31, 22, 18, 27, 40\). What is the range of the list?

- A) \(22\)
- B) \(27\)
- C) \(27.6\)
- D) \(40\)

**Answer:** A

**Explanation:** Range is greatest minus least: \(40-18=22\).

### EP-034 · One-variable data: distributions and measures of center and spread · Easy · Desmos · computed

The list shows the number of points a player scored in each of 4 games: \(6, 10, 10, 14\). What is the mean of the list?

- A) \(8\)
- B) \(10\)
- C) \(11\)
- D) \(40\)

**Answer:** B

**Explanation:** Add the values and divide by how many there are: \(\frac{40}{4}=10\).

### EP-041 · Probability and conditional probability · Easy · By hand · computed

A bag contains 6 red marbles, 9 blue marbles, and 5 green marbles. If one marble is chosen at random, what is the probability that it is blue?

- A) \(\frac{3}{10}\)
- B) \(\frac{1}{3}\)
- C) \(\frac{9}{20}\)
- D) \(\frac{9}{11}\)

**Answer:** C

**Explanation:** Probability is the number of favorable outcomes divided by the total: \(\frac{9}{6+9+5}=\frac{9}{20}\). Dividing by only the other items, \(11\), is the trap.

### EP-042 · Probability and conditional probability · Easy · By hand · computed

A class has 7 students who walk to school, 12 who ride the bus, and 11 who are driven. If one student is chosen at random, what is the probability that the student rides the bus?

- A) \(\frac{7}{30}\)
- B) \(\frac{1}{3}\)
- C) \(\frac{2}{5}\)
- D) \(\frac{2}{3}\)

**Answer:** C

**Explanation:** Probability is the number of favorable outcomes divided by the total: \(\frac{12}{7+12+11}=\frac{12}{30}=\frac{2}{5}\). Dividing by only the other items, \(18\), is the trap.

### EP-043 · Probability and conditional probability · Easy · By hand · computed

A box holds 10 chocolate cookies, 4 oatmeal cookies, and 6 sugar cookies. If one cookie is chosen at random, what is the probability that it is an oatmeal cookie?

- A) \(\frac{1}{5}\)
- B) \(\frac{1}{4}\)
- C) \(\frac{1}{3}\)
- D) \(\frac{1}{2}\)

**Answer:** A

**Explanation:** Probability is the number of favorable outcomes divided by the total: \(\frac{4}{10+4+6}=\frac{4}{20}=\frac{1}{5}\). Dividing by only the other items, \(16\), is the trap.

### EP-044 · Probability and conditional probability · Easy · By hand · computed

A playlist has 18 pop songs, 15 rock songs, and 7 jazz songs. If one song is played at random, what is the probability that it is a rock song?

- A) \(\frac{1}{3}\)
- B) \(\frac{3}{8}\)
- C) \(\frac{9}{20}\)
- D) \(\frac{3}{5}\)

**Answer:** B

**Explanation:** Probability is the number of favorable outcomes divided by the total: \(\frac{15}{18+15+7}=\frac{15}{40}=\frac{3}{8}\). Dividing by only the other items, \(25\), is the trap.

### EP-051 · Two-variable data: models and scatterplots · Easy · By hand · computed

A scatterplot shows data for several stores, and the line of best fit is \(y=\frac{5}{2}x+10\), where \(y\) is weekly sales, in hundreds of dollars, and \(x\) is the number of advertisements. Based on the line of best fit, what are the predicted weekly sales, in hundreds of dollars, for \(x=4\)?

- A) \(10\)
- B) \(12.5\)
- C) \(20\)
- D) \(21\)

**Answer:** C

**Explanation:** Substitute \(x=4\) into the equation of the line: \(y=\frac{5}{2}(4)+10=20\). Leaving off the \(10\) is the trap.

### EP-052 · Two-variable data: models and scatterplots · Easy · By hand · computed

A scatterplot shows data for several stores, and the line of best fit is \(y=3x+25\), where \(y\) is weekly sales, in hundreds of dollars, and \(x\) is the number of advertisements. Based on the line of best fit, what are the predicted weekly sales, in hundreds of dollars, for \(x=7\)?

- A) \(21\)
- B) \(25\)
- C) \(28\)
- D) \(46\)

**Answer:** D

**Explanation:** Substitute \(x=7\) into the equation of the line: \(y=3(7)+25=46\). Leaving off the \(25\) is the trap.

### EP-053 · Two-variable data: models and scatterplots · Easy · By hand · computed

A scatterplot shows data for several stores, and the line of best fit is \(y=\frac{3}{2}x+60\), where \(y\) is weekly sales, in hundreds of dollars, and \(x\) is the number of advertisements. Based on the line of best fit, what are the predicted weekly sales, in hundreds of dollars, for \(x=8\)?

- A) \(12\)
- B) \(60\)
- C) \(61.5\)
- D) \(72\)

**Answer:** D

**Explanation:** Substitute \(x=8\) into the equation of the line: \(y=\frac{3}{2}(8)+60=72\). Leaving off the \(60\) is the trap.

### EP-054 · Two-variable data: models and scatterplots · Easy · By hand · computed

A scatterplot shows data for several stores, and the line of best fit is \(y=12x+150\), where \(y\) is weekly sales, in hundreds of dollars, and \(x\) is the number of advertisements. Based on the line of best fit, what are the predicted weekly sales, in hundreds of dollars, for \(x=5\)?

- A) \(60\)
- B) \(150\)
- C) \(162\)
- D) \(210\)

**Answer:** D

**Explanation:** Substitute \(x=5\) into the equation of the line: \(y=12(5)+150=210\). Leaving off the \(150\) is the trap.

### EP-061 · Inference from sample statistics and margin of error · Easy · By hand · computed

In a random sample of \(200\) students at a school, \(30\) said they walk to school. There are \(5{,}000\) students at the school. Based on the sample, about how many students at the school walk to school?

- A) \(25\)
- B) \(300\)
- C) \(750\)
- D) \(4{,}250\)

**Answer:** C

**Explanation:** The sample proportion is \(\frac{30}{200}=0.15\). Apply it to the whole school: \(0.15\times5000=750\). Because the sample was random, it fairly represents the school.

### EP-062 · Inference from sample statistics and margin of error · Easy · By hand · computed

In a random sample of \(150\) students at a school, \(45\) said they walk to school. There are \(1{,}200\) students at the school. Based on the sample, about how many students at the school walk to school?

- A) \(8\)
- B) \(360\)
- C) \(450\)
- D) \(840\)

**Answer:** B

**Explanation:** The sample proportion is \(\frac{45}{150}=0.3\). Apply it to the whole school: \(0.3\times1200=360\). Because the sample was random, it fairly represents the school.

### EP-063 · Inference from sample statistics and margin of error · Easy · By hand · computed

In a random sample of \(80\) students at a school, \(12\) said they walk to school. There are \(2{,}000\) students at the school. Based on the sample, about how many students at the school walk to school?

- A) \(25\)
- B) \(120\)
- C) \(300\)
- D) \(1{,}700\)

**Answer:** C

**Explanation:** The sample proportion is \(\frac{12}{80}=0.15\). Apply it to the whole school: \(0.15\times2000=300\). Because the sample was random, it fairly represents the school.

### EP-064 · Inference from sample statistics and margin of error · Easy · By hand · computed

In a random sample of \(250\) students at a school, \(100\) said they walk to school. There are \(3{,}000\) students at the school. Based on the sample, about how many students at the school walk to school?

- A) \(12\)
- B) \(1{,}000\)
- C) \(1{,}200\)
- D) \(1{,}800\)

**Answer:** C

**Explanation:** The sample proportion is \(\frac{100}{250}=0.4\). Apply it to the whole school: \(0.4\times3000=1{,}200\). Because the sample was random, it fairly represents the school.

## Geometry and Trigonometry

### GEO-01 · Circles · Hard · By hand · computed

\[x^2+10x+y^2-6y=k\]In the \(xy\)-plane, the graph of the given equation is a circle with a diameter of 14. What is the value of \(k\)?

**Answer:** 15

**Explanation:** Complete the square: \((x+5)^2-25+(y-3)^2-9=k\), so \((x+5)^2+(y-3)^2=k+34\). The radius is 7, so \(k+34=49\) and \(k=15\).

### GEO-02 · Circles · Very hard · By hand · computed

\[2x^2+2y^2+12x-20y=-34\]In the \(xy\)-plane, the graph of the given equation is a circle. What is the radius of the circle?

- A) \(\sqrt{17}\)
- B) \(17\)
- C) \(\sqrt{34}\)
- D) \(2\sqrt{17}\)

**Answer:** A

**Explanation:** First divide every term by 2: \(x^2+y^2+6x-10y=-17\). Complete the square: \((x+3)^2+(y-5)^2=-17+9+25=17\). So \(r^2=17\) and \(r=\sqrt{17}\). (Forgetting to divide by 2 first is the most common mistake.)

### GEO-03 · Circles · Hard · By hand · computed

In a circle with center \(O\), central angle \(AOB\) has a measure of \(\frac{2\pi}{5}\) radians. The length of arc \(AB\) (the arc intercepted by the angle) is \(6\pi\). What is the circumference of the circle?

- A) \(12\pi\)
- B) \(15\pi\)
- C) \(30\pi\)
- D) \(60\pi\)

**Answer:** C

**Explanation:** Arc length \(=r\theta\): \(r\cdot\frac{2\pi}{5}=6\pi\), so \(r=15\). Circumference \(=2\pi r=30\pi\). (Or: \(\frac{2\pi}{5}\) is \(\frac15\) of a full turn, so the circumference is \(5\times6\pi=30\pi\).)

### GEO-04 · Circles · Hard · By hand · computed

Points \(A\) and \(B\) lie on a circle with center \(O\) and radius 10. The length of chord \(AB\) is 12. What is the distance from \(O\) to chord \(AB\)?

- A) \(4\)
- B) \(6\)
- C) \(8\)
- D) \(2\sqrt{34}\)

**Answer:** C

**Explanation:** The perpendicular from the center to a chord bisects the chord, forming a right triangle with hypotenuse 10 (a radius) and leg 6 (half of the chord). The distance is \(\sqrt{100-36}=8\).

### GEO-05 · Circles · Very hard · Desmos · computed

In the \(xy\)-plane, the point \((5,3)\) lies on the circle \((x-2)^2+(y+1)^2=25\). What is the slope of the line tangent to the circle at \((5,3)\)?

**Answer:** -3/4

**Explanation:** The center is \((2,-1)\). The radius to \((5,3)\) has slope \(\frac{3-(-1)}{5-2}=\frac43\). A tangent line is perpendicular to the radius at the point of tangency, so its slope is \(-\frac34\).

### GEO-06 · Right triangles and trigonometry · Hard · By hand · computed

In right triangle \(ABC\), angle \(C\) is a right angle and \(\sin A=\frac{12}{13}\). What is the value of \(\tan B\)?

**Answer:** 5/12

**Explanation:** \(\sin A=\frac{BC}{AB}=\frac{12}{13}\), so take \(BC=12\) and \(AB=13\). Then \(AC=\sqrt{169-144}=5\). For angle \(B\), the opposite side is \(AC\) and the adjacent side is \(BC\): \(\tan B=\frac{5}{12}\). Acceptable entries include 5/12, .4166, and .4167.

### GEO-07 · Right triangles and trigonometry · Hard · By hand · computed

\[\sin(x^\circ)=\cos\big((3x-10)^\circ\big)\]In the given equation, the angles that measure \(x^\circ\) and \((3x-10)^\circ\) are both acute. What is the value of \(x\)?

**Answer:** 25

**Explanation:** For acute angles, \(\sin a^\circ=\cos b^\circ\) exactly when the angles are complementary: \(a+b=90\). So \(x+(3x-10)=90\). So \(4x=100\) and \(x=25\).

### GEO-08 · Area and volume · Hard · By hand · computed

An equilateral triangle has an area of \(36\sqrt3\) square units. What is the perimeter, in units, of the triangle?

- A) \(12\)
- B) \(18\)
- C) \(36\)
- D) \(36\sqrt3\)

**Answer:** C

**Explanation:** Area of an equilateral triangle: \(\frac{\sqrt3}{4}s^2=36\sqrt3\), so \(s^2=144\) and \(s=12\). Perimeter: \(3(12)=36\).

### GEO-09 · Lines, angles, and triangles · Very hard · By hand · computed

In triangle \(ABC\), point \(D\) lies on \(\overline{AB}\) and point \(E\) lies on \(\overline{AC}\) such that \(\overline{DE}\) is parallel to \(\overline{BC}\). The length of \(AD\) is 6, the length of \(DB\) is 4, and the area of triangle \(ADE\) is 54. What is the area of quadrilateral \(DBCE\)?

**Answer:** 96

**Explanation:** Triangles \(ADE\) and \(ABC\) are similar (parallel lines give equal corresponding angles), with scale factor \(\frac{AB}{AD}=\frac{10}{6}=\frac53\). Areas scale by the square: \(\left(\frac53\right)^2=\frac{25}{9}\). Area of \(ABC=54\cdot\frac{25}{9}=150\). Area of \(DBCE=150-54=96\).

### GEO-10 · Area and volume · Hard · By hand · computed

A right circular cylinder has a volume of \(72\pi\) cubic inches. A right circular cone has the same radius as the cylinder and twice the height of the cylinder. What is the volume, in cubic inches, of the cone?

- A) \(24\pi\)
- B) \(36\pi\)
- C) \(48\pi\)
- D) \(144\pi\)

**Answer:** C

**Explanation:** Cylinder: \(\pi r^2h=72\pi\). Cone: \(\frac13\pi r^2(2h)=\frac23(\pi r^2h)=\frac23(72\pi)=48\pi\).

### GEO-11 · Area and volume · Hard · By hand · computed

The length of a rectangular prism is increased by 20%, its width is decreased by 20%, and its height is increased by 50%. By what percent does the volume of the prism increase?

**Answer:** 44

**Explanation:** Volume scales by \(1.2\times0.8\times1.5=1.44\), a 44% increase.

### GEO-12 · Area and volume · Hard · By hand · computed

A sphere has a surface area of \(144\pi\) square centimeters. The volume of the sphere is \(k\pi\) cubic centimeters. What is the value of \(k\)?

**Answer:** 288

**Explanation:** \(4\pi r^2=144\pi\), so \(r=6\). Volume: \(\frac43\pi(6)^3=\frac43(216)\pi=288\pi\). So \(k=288\).

### GEO-13 · Lines, angles, and triangles · Medium · By hand · computed

In triangle \(PQR\), the measure of angle \(P\) is \(40^\circ\) greater than the measure of angle \(Q\), and the measure of angle \(R\) is twice the measure of angle \(Q\). What is the measure, in degrees, of angle \(P\)?

- A) \(35\)
- B) \(70\)
- C) \(75\)
- D) \(85\)

**Answer:** C

**Explanation:** Let angle \(Q=x\). Then \(x+(x+40)+2x=180\), so \(4x=140\) and \(x=35\). Angle \(P=35+40=75^\circ\).

### GEO-14 · Area and volume · Very hard · By hand · computed

A rectangular box has a square base and a height of 9 inches. The length of a diagonal of the box that runs from one corner through the interior to the opposite corner is 17 inches. What is the area, in square inches, of the base of the box?

**Answer:** 104

**Explanation:** For a box with dimensions \(a,b,c\), the space diagonal is \(\sqrt{a^2+b^2+c^2}\). With base side \(s\): \(s^2+s^2+9^2=17^2\), so \(2s^2=208\) and \(s^2=104\). The base area is \(s^2=104\). (No need to find \(s\) itself.)

### GEO-15 · Right triangles and trigonometry · Very hard · By hand · computed

In triangle \(ABC\), \(AB=AC=10\) and \(BC=12\). What is the value of \(\sin A\)?

**Answer:** 24/25

**Explanation:** Draw the altitude from \(A\) to \(\overline{BC}\). It bisects \(BC\), so it splits the triangle into two right triangles with legs 6 and \(\sqrt{100-36}=8\). The area of \(ABC\) is \(\frac12(12)(8)=48\). The area also equals \(\frac12(AB)(AC)\sin A=50\sin A\). So \(\sin A=\frac{48}{50}=\frac{24}{25}=0.96\).

### GEO-16 · Circles · Medium · By hand · computed

A sector of a circle with radius 8 has a central angle of \(135^\circ\). The area of the sector is \(k\pi\). What is the value of \(k\)?

- A) \(6\)
- B) \(12\)
- C) \(24\)
- D) \(48\)

**Answer:** C

**Explanation:** The sector is \(\frac{135}{360}=\frac38\) of the circle. Area: \(\frac38\cdot64\pi=24\pi\). So \(k=24\).

### GEO-17 · Circles · Hard · By hand · computed

Points \(A\), \(B\), and \(C\) lie on a circle with center \(O\) and radius 18. Inscribed angle \(ABC\) intercepts minor arc \(AC\) and has a measure of \(35^\circ\). What is the length of minor arc \(AC\)?

- A) \(\dfrac{7\pi}{2}\)
- B) \(7\pi\)
- C) \(14\pi\)
- D) \(35\pi\)

**Answer:** B

**Explanation:** An inscribed angle is half its intercepted arc, so arc \(AC\) measures \(70^\circ\). Arc length: \(\frac{70}{360}\cdot2\pi(18)=\frac{7}{36}\cdot36\pi=7\pi\). \(\frac{7\pi}{2}\) is the trap from using \(35^\circ\) as the arc measure.

### GEO-18 · Lines, angles, and triangles · Hard · Desmos · computed

In the \(xy\)-plane, the graphs of \(y=2x\), \(y=-x+9\), and the \(x\)-axis form a triangle. What is the area of the triangle?

**Answer:** 27

**Explanation:** The lines meet where \(2x=-x+9\): \(x=3\), \(y=6\). \(y=2x\) meets the \(x\)-axis at \((0,0)\), and \(y=-x+9\) meets it at \((9,0)\). Base 9, height 6: area \(=\frac12(9)(6)=27\).

### GEO-19 · Right triangles and trigonometry · Medium · By hand · computed

The lengths of the legs of a right triangle are in the ratio 5 to 12. The length of the hypotenuse is 39. What is the perimeter of the triangle?

- A) \(60\)
- B) \(78\)
- C) \(90\)
- D) \(117\)

**Answer:** C

**Explanation:** Sides are \(5k\), \(12k\), \(13k\) (a 5-12-13 triangle). \(13k=39\), so \(k=3\): sides 15, 36, 39. Perimeter \(=90\).

### GEO-20 · Area and volume · Hard · By hand · computed

What is the area of a regular hexagon with a side length of 6?

- A) \(27\sqrt3\)
- B) \(36\sqrt3\)
- C) \(54\sqrt3\)
- D) \(108\sqrt3\)

**Answer:** C

**Explanation:** A regular hexagon splits into 6 equilateral triangles with side 6. Each has area \(\frac{\sqrt3}{4}(36)=9\sqrt3\). Total: \(54\sqrt3\).

### GEO-21 · Area and volume · Medium · By hand · computed

A circle is inscribed in a square, so the circle touches all four sides of the square. The area of the square is 196 square units. What is the area, in square units, of the region inside the square but outside the circle?

- A) \(196-196\pi\)
- B) \(196-49\pi\)
- C) \(196-14\pi\)
- D) \(196-7\pi\)

**Answer:** B

**Explanation:** Side of the square: \(\sqrt{196}=14\), which is the circle's diameter, so \(r=7\). Circle area: \(49\pi\). Region: \(196-49\pi\).

### GEO-22 · Right triangles and trigonometry · Very hard · By hand · computed

In right triangle \(ABC\), the right angle is at \(C\). The altitude from \(C\) meets hypotenuse \(\overline{AB}\) at point \(D\). If \(AD=4\) and \(DB=9\), what is the length of \(\overline{CD}\)?

**Answer:** 6

**Explanation:** The altitude to the hypotenuse creates two triangles similar to each other: \(\triangle ACD\sim\triangle CBD\). So \(\frac{AD}{CD}=\frac{CD}{DB}\), which gives \(CD^2=AD\cdot DB=36\) and \(CD=6\).

### GEO-23 · Circles · Very hard · Desmos · computed

In the \(xy\)-plane, the line \(y=x+1\) intersects the circle \(x^2+y^2=25\) at two points. What is the distance between these two points?

- A) \(7\)
- B) \(5\sqrt2\)
- C) \(7\sqrt2\)
- D) \(14\)

**Answer:** C

**Explanation:** Substitute: \(x^2+(x+1)^2=25\), so \(2x^2+2x-24=0\), or \(x^2+x-12=0\). Then \(x=3\) or \(x=-4\), giving points \((3,4)\) and \((-4,-3)\). Distance: \(\sqrt{7^2+7^2}=7\sqrt2\).

### GEO-24 · Circles · Very hard · Desmos · computed

In the \(xy\)-plane, the line \(y=2x-3\) intersects the circle \((x-3)^2+(y+2)^2=20\) at two points. What is the product of the \(x\)-coordinates of the two points?

- A) \(-2\)
- B) \(-1\)
- C) \(2\)
- D) \(4\)

**Answer:** A

**Explanation:** Substitute \(y=2x-3\): \((x-3)^2+(2x-1)^2=20\). Expand: \(x^2-6x+9+4x^2-4x+1=20\), so \(5x^2-10x-10=0\), or \(x^2-2x-2=0\). The product of the roots of \(x^2+bx+c\) is \(c\), so the product is \(-2\). (The roots are \(1\pm\sqrt3\), and \((1+\sqrt3)(1-\sqrt3)=1-3=-2\).)

### GEO-25 · Right triangles and trigonometry · Very hard · By hand · computed

Angle \(\theta\) is measured in radians, with \(\pi \lt \theta \lt \frac{3\pi}{2}\), and \(\tan\theta=\frac34\). What is the value of \(\sin\theta\)?

- A) \(-\dfrac45\)
- B) \(-\dfrac35\)
- C) \(\dfrac35\)
- D) \(\dfrac45\)

**Answer:** B

**Explanation:** An angle between \(\pi\) and \(\frac{3\pi}{2}\) is in Quadrant III, where sine and cosine are both negative (and tangent is positive). \(\tan\theta=\frac34\) means a 3-4-5 reference triangle with opposite 3 and adjacent 4, so \(|\sin\theta|=\frac35\). In Quadrant III, \(\sin\theta=-\frac35\).

### GEO-26 · Lines, angles, and triangles · Hard · Desmos · computed

In the \(xy\)-plane, a triangle has vertices at \((-2,1)\), \((4,1)\), and \((1,7)\). What is the perimeter of the triangle?

- A) \(6+6\sqrt5\)
- B) \(12+3\sqrt5\)
- C) \(18\)
- D) \(6+3\sqrt5\)

**Answer:** A

**Explanation:** The base from \((-2,1)\) to \((4,1)\) has length 6. Each slanted side runs 3 horizontally and 6 vertically: \(\sqrt{3^2+6^2}=\sqrt{45}=3\sqrt5\). Perimeter: \(6+2(3\sqrt5)=6+6\sqrt5\).

### GEO-27 · Circles · Hard · By hand · computed

In the \(xy\)-plane, a circle passes through the points \((0,0)\), \((8,0)\), and \((0,6)\). What is the radius of the circle?

**Answer:** 5

**Explanation:** The points \((8,0)\), \((0,0)\), and \((0,6)\) form a right angle at the origin. An inscribed right angle intercepts a semicircle, so the segment from \((8,0)\) to \((0,6)\) is a diameter. Its length is \(\sqrt{64+36}=10\), so the radius is 5.

### GEO-28 · Lines, angles, and triangles · Hard · By hand · computed

Two parallel lines are intersected by a transversal. Two same-side interior angles formed by the transversal have measures \((5x+10)^\circ\) and \((3x+30)^\circ\). What is the value of \(x\)?

**Answer:** 35/2

**Explanation:** Same-side interior angles between parallel lines are supplementary: \((5x+10)+(3x+30)=180\). So \(8x=140\) and \(x=17.5\). (Setting the angles  equal  is the trap; that applies to alternate interior angles.)

### GEO-29 · Area and volume · Very hard · By hand · computed

A right circular cone has a height of 12 centimeters and a slant height of 13 centimeters. A cylinder has the same base radius as the cone and the same volume as the cone. What is the height, in centimeters, of the cylinder?

- A) \(4\)
- B) \(5\)
- C) \(12\)
- D) \(36\)

**Answer:** A

**Explanation:** The cone's radius is \(\sqrt{13^2-12^2}=5\), but you don't actually need it: equal volumes with equal radii give \(\pi r^2h=\frac13\pi r^2(12)\), so \(h=4\). (The slant height is extra information. 5 is the trap: that's the radius.)

### TOP-08 · Circles · Very hard · Desmos · computed

In the \(xy\)-plane, a circle with center \((4,3)\) and radius \(r\) is tangent to the line \(y=-\frac34x+2\). What is the value of \(r\)?

**Answer:** 16/5

**Explanation:** The radius to a point of tangency is perpendicular to the tangent line, so \(r\) is the distance from \((4,3)\) to the line \(3x+4y-8=0\): \(\frac{|3(4)+4(3)-8|}{\sqrt{3^2+4^2}}=\frac{16}{5}=3.2\).

### TOP-13 · Right triangles and trigonometry · Hard · Desmos · computed

In right triangle \(ABC\), angle \(B\) is a right angle, the measure of angle \(A\) is \(32^\circ\), and \(AC=25\). Which of the following is closest to the length of \(\overline{BC}\)?

- A) \(12.5\)
- B) \(13.2\)
- C) \(15.6\)
- D) \(21.2\)

**Answer:** B

**Explanation:** \(\overline{AC}\) is the hypotenuse, and \(\overline{BC}\) is opposite angle \(A\): \(BC=25\sin32^\circ\approx13.2\). 21.2 comes from using cosine (that gives \(AB\)), and 15.6 comes from tangent.

### TOP-18 · Circles · Very hard · Desmos · computed

In the \(xy\)-plane, the circles \(x^2+y^2=25\) and \((x-6)^2+y^2=13\) intersect at two points. What is the distance between these two points?

**Answer:** 6

**Explanation:** Subtract the equations: \(x^2-(x-6)^2=12\), so \(12x-36=12\) and \(x=4\). Then \(y^2=25-16=9\), so the points are \((4,3)\) and \((4,-3)\), which are 6 apart.

### TOP-22 · Lines, angles, and triangles · Hard · By hand · computed

In the \(xy\)-plane, a triangle has vertices at \((0,0)\), \((10,0)\), and \((6,8)\). What is the length of the altitude from \((0,0)\) to the opposite side?

- A) \(2\sqrt5\)
- B) \(8\)
- C) \(4\sqrt5\)
- D) \(10\)

**Answer:** C

**Explanation:** Area using the base on the \(x\)-axis: \(\frac12(10)(8)=40\). The side opposite \((0,0)\) runs from \((10,0)\) to \((6,8)\) and has length \(\sqrt{16+64}=\sqrt{80}=4\sqrt5\). The same area with that side as the base: \(\frac12(4\sqrt5)h=40\), so \(h=\frac{80}{4\sqrt5}=\frac{20}{\sqrt5}=4\sqrt5\approx8.94\). \(8\) is the trap: it's the altitude from \((6,8)\) down to the \(x\)-axis, not the one the question asks for.

### FIG-04 · Circles · Hard · Desmos · computed

                                    x  y  -8  -6  -4  -2  2  4  -4  -2  2  4  6  O     (−2, 1)   (1, 5)    The circle shown in the \(xy\)-plane has its center at \((-2,1)\) and passes through the point \((1,5)\). Which of the following is an equation of the circle?

- A) \((x+2)^2+(y-1)^2=25\)
- B) \((x-2)^2+(y+1)^2=25\)
- C) \((x+2)^2+(y-1)^2=5\)
- D) \((x-2)^2+(y+1)^2=5\)

**Answer:** A

**Explanation:** The radius is the distance from \((-2,1)\) to \((1,5)\): \(\sqrt{3^2+4^2}=5\), so \(r^2=25\). With center \((h,k)=(-2,1)\), the equation is \((x+2)^2+(y-1)^2=25\). The other choices flip the signs of the center or forget to square the radius.

### FIG-10 · Lines, angles, and triangles · Hard · By hand · computed

      ℓ  m  (3x + 15)°  (5x − 25)°  y°   Note: Figure not drawn to scale.  In the figure, line \(\ell\) is parallel to line \(m\), and both are intersected by a transversal. The angle marked \((3x+15)^\circ\) and the angle marked \((5x-25)^\circ\) are corresponding angles, each lying above its line and to the right of the transversal. The angle marked \(y^\circ\) lies below line \(m\) and to the right of the transversal. What is the value of \(y\)?

**Answer:** 105

**Explanation:** Corresponding angles formed by parallel lines are equal: \(3x+15=5x-25\), so \(x=20\) and each angle is \(75^\circ\). The angle \(y^\circ\) and the \(75^\circ\) angle at line \(m\) are adjacent and share the part of \(m\) to the right of the transversal; their other sides point in opposite directions along the transversal. So they form a linear pair and are supplementary: \(y=180-75=105\).

### FIG-11 · Right triangles and trigonometry · Very hard · By hand · computed

      A  B  C  D  15  20   In right triangle \(ABC\), angle \(C\) is a right angle, \(AC=15\), and \(BC=20\). Point \(D\) lies on \(\overline{AB}\) such that \(\overline{CD}\) is perpendicular to \(\overline{AB}\). What is the length of \(\overline{AD}\)?

**Answer:** 9

**Explanation:** \(AB=\sqrt{15^2+20^2}=25\). Triangles \(ADC\) and \(ACB\) are similar (each has a right angle and shares angle \(A\)), so \(\frac{AD}{AC}=\frac{AC}{AB}\). That gives \(AD=\frac{15^2}{25}=9\).

### HM-05 · Area and volume · Hard · By hand · computed

Pentagon \(P\) and pentagon \(Q\) are similar. The length of each side of pentagon \(P\) is \(23\) times the length of the corresponding side of pentagon \(Q\). The area of pentagon \(P\) is how many times the area of pentagon \(Q\)?

**Answer:** 529

**Explanation:** For similar figures, areas scale by the square of the length scale factor: \(23^2=529\). The trap is answering 23.

### HM-06 · Area and volume · Very hard · By hand · computed

A right circular cylinder has a volume of \(17{,}640\pi\) cubic centimeters, and the area of its base is \(441\pi\) square centimeters. A plane through the cylinder's central axis cuts the cylinder in a rectangle. What is the length, in centimeters, of a diagonal of this rectangle?

**Answer:** 58

**Explanation:** Base area \(\pi r^2=441\pi\) gives \(r=21\), so the diameter is 42. Height: \(\frac{17{,}640\pi}{441\pi}=40\). The cross-section through the axis is a 42-by-40 rectangle, whose diagonal is \(\sqrt{42^2+40^2}=\sqrt{3364}=58\). Using the radius (21) instead of the diameter is the trap.

### HM-11 · Circles · Very hard · Desmos · computed

A circle in the \(xy\)-plane has its center at \((2,-3)\). Line \(t\) is tangent to this circle at the point \((7,9)\). Which of the following points also lies on line \(t\)?

- A) \((19,4)\)
- B) \((19,14)\)
- C) \((12,21)\)
- D) \((-5,4)\)

**Answer:** A

**Explanation:** The radius to \((7,9)\) has slope \(\frac{9-(-3)}{7-2}=\frac{12}{5}\), and a tangent is perpendicular to the radius, so line \(t\) has slope \(-\frac{5}{12}\). From \((7,9)\), moving 12 right means moving 5 down: \((19,4)\). \((12,21)\) lies on the radius line, the trap.

### HM-13 · Right triangles and trigonometry · Very hard · By hand · computed

An equilateral triangle is inscribed in a circle, so all three of its vertices lie on the circle. The radius of the circle is \(14\sqrt3\) centimeters. What is the perimeter, in centimeters, of the triangle?

**Answer:** 126

**Explanation:** The center of the circle is also the triangle's center, and the segments from the center to two vertices form a 30-30-120 triangle. Splitting it in half gives a 30-60-90 triangle with hypotenuse \(r\) and long leg \(\frac{s}{2}\), so \(\frac s2=\frac{\sqrt3}{2}r\) and \(s=r\sqrt3\). Then \(s=14\sqrt3\cdot\sqrt3=42\), and the perimeter is \(3(42)=126\).

### MM-29 · Lines, angles, and triangles · Medium · By hand · computed

The measures of the angles of a triangle are \((3x)^\circ\), \((4x+5)^\circ\), and \((2x+13)^\circ\). What is the value of \(x\)?

- A) \(16\)
- B) \(18\)
- C) \(20\)
- D) \(23\)

**Answer:** B

**Explanation:** The angles add up to \(180^\circ\): \(9x+18=180\), so \(9x=162\) and \(x=18\). (The angles are \(54^\circ\), \(77^\circ\), and \(49^\circ\).)

### MM-30 · Right triangles and trigonometry · Medium · By hand · computed

A right triangle has legs of length \(9\) and \(12\). What is the length of its hypotenuse?

- A) \(3\sqrt{7}\)
- B) \(15\)
- C) \(21\)
- D) \(108\)

**Answer:** B

**Explanation:** \(c=\sqrt{9^2+12^2}=\sqrt{81+144}=\sqrt{225}=15\). (It's the 3-4-5 triangle scaled by 3.) \(3\sqrt7\) comes from subtracting the squares instead of adding them.

### MM-31 · Circles · Medium · By hand · computed

A circle has a circumference of \(18\pi\) centimeters. The area of the circle is \(k\pi\) square centimeters. What is the value of \(k\)?

- A) \(9\)
- B) \(18\)
- C) \(81\)
- D) \(324\)

**Answer:** C

**Explanation:** Circumference \(2\pi r=18\pi\), so \(r=9\). Area \(\pi r^2=81\pi\), so \(k=81\). Using the diameter (18) in the area formula gives 324.

### MM-32 · Area and volume · Medium · By hand · computed

A cube has a total surface area of \(150\) square centimeters. What is the volume of the cube, in cubic centimeters?

- A) \(25\)
- B) \(125\)
- C) \(150\)
- D) \(625\)

**Answer:** B

**Explanation:** A cube has 6 square faces, so each face has area \(\frac{150}{6}=25\), and each edge is 5. The volume is \(5^3=125\). 25 is the area of one face, not the volume.

### MM-33 · Right triangles and trigonometry · Hard · By hand · computed

In right triangle \(ABC\), angle \(C\) is a right angle and \(\sin A=\dfrac{8}{17}\). What is the value of \(\cos B\)?

- A) \(\dfrac{8}{17}\)
- B) \(\dfrac{15}{17}\)
- C) \(\dfrac{8}{15}\)
- D) \(\dfrac{17}{8}\)

**Answer:** A

**Explanation:** Angles \(A\) and \(B\) add up to \(90^\circ\). The side opposite \(A\) is the side adjacent to \(B\), so \(\cos B=\sin A=\frac{8}{17}\). \(\frac{15}{17}\) is \(\cos A\), what you get if you find the third side and then use the wrong angle.

### MM-34 · Circles · Hard · Desmos · computed

The equation of a circle in the \(xy\)-plane is \(x^2+y^2-10x+4y=7\). What is the radius of the circle?

**Answer:** 6

**Explanation:** Complete the square for each variable: \((x^2-10x+25)+(y^2+4y+4)=7+25+4\), so \((x-5)^2+(y+2)^2=36\). The radius is \(\sqrt{36}=6\). Answering 36 (\(r^2\)) or forgetting to add 25 and 4 to the right side are the common mistakes.

### MM-35 · Lines, angles, and triangles · Hard · By hand · computed

In triangle \(ABC\), point \(D\) is on side \(\overline{AB}\) and point \(E\) is on side \(\overline{AC}\), so that \(\overline{DE}\) is parallel to \(\overline{BC}\). If \(AD=6\), \(DB=9\), and \(DE=8\), what is the length of \(\overline{BC}\)?

- A) \(12\)
- B) \(16\)
- C) \(20\)
- D) \(24\)

**Answer:** C

**Explanation:** Because \(\overline{DE}\parallel\overline{BC}\), triangle \(ADE\) is similar to triangle \(ABC\). Compare  whole  sides: \(AB=6+9=15\), so the scale factor is \(\frac{15}{6}=2.5\), and \(BC=2.5\times8=20\). Using \(DB\) instead of \(AB\) (\(\frac96\times8=12\)) is the trap.

### MM-36 · Circles · Very hard · By hand · computed

A sector of a circle has an area of \(24\pi\) square inches and an arc length of \(4\pi\) inches. What is the radius of the circle, in inches?

**Answer:** 12

**Explanation:** A sector is the same fraction of the circle for both its area and its arc: \(\frac{24\pi}{\pi r^2}=\frac{4\pi}{2\pi r}\). Simplify: \(\frac{24}{r^2}=\frac{2}{r}\), so \(24=2r\) and \(r=12\). (Equivalently, sector area \(=\frac12\times r\times\text{arc length}\).) Check: the full circle has area \(144\pi\) and circumference \(24\pi\), and \(\frac{24\pi}{144\pi}=\frac{4\pi}{24\pi}=\frac16\). ✓

### MM-37 · Area and volume · Very hard · By hand · computed

A right circular cylinder has a volume of \(600\pi\) cubic centimeters. If the cylinder's radius is increased by \(50\%\) and its height is decreased by \(20\%\), the volume of the new cylinder is \(k\pi\) cubic centimeters. What is the value of \(k\)?

**Answer:** 1080

**Explanation:** Volume is \(\pi r^2h\). The radius is multiplied by 1.5, which multiplies \(r^2\) by \(1.5^2=2.25\); the height is multiplied by 0.8. So the volume is multiplied by \(2.25\times0.8=1.8\): \(600\pi\times1.8=1{,}080\pi\), and \(k=1{,}080\). Forgetting to square the 1.5 gives \(600\times1.5\times0.8=720\).

### MM-38 · Right triangles and trigonometry · Very hard · By hand · computed

In the equation \(\sin(x^\circ)=\cos\big((2x-30)^\circ\big)\), \(x\) is a constant and \(0\lt x\lt 90\). What is the value of \(x\)?

- A) \(20\)
- B) \(30\)
- C) \(40\)
- D) \(60\)

**Answer:** C

**Explanation:** \(\sin a=\cos b\) for acute angles exactly when \(a+b=90\) (complementary angles). So \(x+(2x-30)=90\), \(3x=120\), and \(x=40\). Check: \(\sin40^\circ=\cos50^\circ\) ✓. Setting the angles equal (\(x=2x-30\), so \(x=30\)) is the trap.

### FG-011 · Circles · Hard · Desmos · computed

A circle in the \(xy\)-plane has the equation \(x^2+y^2+6x-8y=11\). What is the radius of the circle?

- A) \(3\)
- B) \(6\)
- C) \(12\)
- D) \(36\)

**Answer:** B

**Explanation:** Complete the square in \(x\) and in \(y\): \((x+3)^2+(y-4)^2=36\). So the center is \((-3,4)\) and the radius is \(\sqrt{36}=6\). Answering \(36\), the value of \(r^2\), instead of its square root is the trap. Remember to add the completed-square constants to both sides.

### FG-012 · Circles · Hard · Desmos · computed

A circle in the \(xy\)-plane has the equation \(x^2+y^2-14x+2y+34=0\). What is the radius of the circle?

- A) \(2\)
- B) \(4\)
- C) \(8\)
- D) \(16\)

**Answer:** B

**Explanation:** Complete the square in \(x\) and in \(y\): \((x-7)^2+(y+1)^2=16\). So the center is \((7,-1)\) and the radius is \(\sqrt{16}=4\). Answering \(16\), the value of \(r^2\), instead of its square root is the trap. Remember to add the completed-square constants to both sides after moving the constant term to the right.

### FG-013 · Circles · Very hard · Desmos · computed

A circle in the \(xy\)-plane has the equation \(2x^2+2y^2-8x+12y=6\). The center of the circle is \((h,k)\). What is the value of \(h+k\)?

- A) \(-5\)
- B) \(-1\)
- C) \(1\)
- D) \(5\)

**Answer:** B

**Explanation:** Divide every term by 2 first so the squared terms have coefficient 1. Complete the square in \(x\) and in \(y\): \((x-2)^2+(y+3)^2=16\). So the center is \((2,-3)\) and the radius is \(\sqrt{16}=4\). So \(h+k=2+(-3)=-1\). Watch the signs: \((x-2)^2\) means \(h=2\).

### FG-014 · Circles · Very hard · Desmos · computed

A circle in the \(xy\)-plane has the equation \(x^2+10x+y^2-4y=-20\). The area of the circle is \(m\pi\). What is the value of \(m\)?

- A) \(3\)
- B) \(6\)
- C) \(9\)
- D) \(81\)

**Answer:** C

**Explanation:** Complete the square in \(x\) and in \(y\): \((x+5)^2+(y-2)^2=9\). So the center is \((-5,2)\) and the radius is \(\sqrt{9}=3\). The area is \(\pi r^2=9\pi\), so \(m=9\).

### FG-021 · Circles · Hard · By hand · computed

A circle has a radius of \(9\) inches. An arc of the circle has a central angle of \(80^\circ\). The length of the arc is \(k\pi\) inches. What is the value of \(k\)?

- A) \(2\)
- B) \(4\)
- C) \(8\)
- D) \(18\)

**Answer:** B

**Explanation:** An \(80^\circ\) arc is \(\frac{80}{360}=\frac29\) of the circle. The circumference is \(2\pi(9)=18\pi\), so the arc length is \(\frac29(18\pi)=4\pi\), and \(k=4\).

### FG-022 · Circles · Hard · By hand · computed

A sector of a circle with radius \(12\) centimeters has a central angle of \(150^\circ\). The area of the sector is \(k\pi\) square centimeters. What is the value of \(k\)?

- A) \(30\)
- B) \(60\)
- C) \(120\)
- D) \(144\)

**Answer:** B

**Explanation:** The sector is \(\frac{150}{360}=\frac{5}{12}\) of the circle, whose area is \(144\pi\). So the sector's area is \(\frac{5}{12}(144\pi)=60\pi\).

### FG-023 · Circles · Very hard · By hand · computed

In a circle with radius \(10\), an arc has length \(5\pi\). What is the measure, in degrees, of the arc's central angle?

- A) \(25\)
- B) \(45\)
- C) \(90\)
- D) \(180\)

**Answer:** C

**Explanation:** The circumference is \(20\pi\), and \(\frac{5\pi}{20\pi}=\frac14\) of it. A quarter of the circle has a central angle of \(\frac14(360^\circ)=90^\circ\).

### FG-024 · Circles · Very hard · By hand · computed

A sector of a circle with radius \(6\) has an area of \(15\pi\). What is the measure, in degrees, of the sector's central angle?

- A) \(15\)
- B) \(75\)
- C) \(150\)
- D) \(300\)

**Answer:** C

**Explanation:** The whole circle has area \(36\pi\), and the sector is \(\frac{15\pi}{36\pi}=\frac{5}{12}\) of it. So the central angle is \(\frac{5}{12}(360^\circ)=150^\circ\).

### FG-031 · Lines, angles, and triangles · Hard · By hand · computed

At the same time of day, a \(6\)-foot-tall person casts a shadow \(4\) feet long and a flagpole casts a shadow \(18\) feet long. Assuming the person and the flagpole stand vertically on level ground, what is the height of the flagpole, in feet?

- A) \(12\)
- B) \(24\)
- C) \(27\)
- D) \(28\)

**Answer:** C

**Explanation:** The sun's rays make similar right triangles, so height is proportional to shadow length: \(\frac{6}{4}=\frac{h}{18}\), and \(h=27\) feet.

### FG-032 · Lines, angles, and triangles · Hard · By hand · computed

Triangle \(ABC\) is similar to triangle \(DEF\), where \(A\), \(B\), and \(C\) correspond to \(D\), \(E\), and \(F\), respectively. The perimeter of triangle \(ABC\) is \(36\), \(AB=9\), and \(DE=12\). What is the perimeter of triangle \(DEF\)?

- A) \(27\)
- B) \(39\)
- C) \(45\)
- D) \(48\)

**Answer:** D

**Explanation:** The scale factor from \(ABC\) to \(DEF\) is \(\frac{12}{9}=\frac43\). Perimeters scale by the same factor as sides: \(36\times\frac43=48\).

### FG-033 · Lines, angles, and triangles · Very hard · By hand · computed

In triangle \(ABC\), point \(D\) lies on \(\overline{AB}\) and point \(E\) lies on \(\overline{AC}\) so that \(\overline{DE}\) is parallel to \(\overline{BC}\). If \(AD=4\), \(AB=10\), and \(AE=6\), what is the length of \(\overline{EC}\)?

- A) \(4\)
- B) \(6\)
- C) \(9\)
- D) \(15\)

**Answer:** C

**Explanation:** Triangle \(ADE\) is similar to triangle \(ABC\), so \(\frac{AD}{AB}=\frac{AE}{AC}\): \(\frac{4}{10}=\frac{6}{AC}\), so \(AC=15\). The question asks for \(EC=AC-AE=15-6=9\). Stopping at \(AC=15\) is the trap.

### FG-034 · Lines, angles, and triangles · Very hard · By hand · computed

Two similar triangles have areas of \(50\) square centimeters and \(72\) square centimeters. The shortest side of the smaller triangle is \(10\) centimeters long. How long, in centimeters, is the shortest side of the larger triangle?

- A) \(\frac{36}{5}\)
- B) \(10\)
- C) \(12\)
- D) \(\frac{72}{5}\)

**Answer:** C

**Explanation:** Areas scale by the square of the length scale factor. The area ratio is \(\frac{72}{50}=\frac{36}{25}\), so the length ratio is \(\sqrt{\frac{36}{25}}=\frac65\). The side is \(10\times\frac65=12\). Using \(\frac{72}{50}\) directly gives \(14.4\), the trap.

### FG-041 · Right triangles and trigonometry · Hard · By hand · computed

In a right triangle, one angle measures \(30^\circ\) and the hypotenuse has length \(14\). The length of the longer leg is \(k\sqrt{3}\). What is the value of \(k\)?

- A) \(\frac{7}{2}\)
- B) \(7\)
- C) \(14\)
- D) \(21\)

**Answer:** B

**Explanation:** In a \(30^\circ\)-\(60^\circ\)-\(90^\circ\) triangle, the sides are in the ratio \(1:\sqrt3:2\). The hypotenuse is \(14\), so the short leg is \(7\) and the longer leg is \(7\sqrt3\): \(k=7\).

### FG-042 · Right triangles and trigonometry · Hard · By hand · computed

The diagonal of a square has length \(10\sqrt{2}\). What is the area of the square?

- A) \(10\)
- B) \(50\)
- C) \(100\)
- D) \(200\)

**Answer:** C

**Explanation:** A diagonal splits the square into two \(45^\circ\)-\(45^\circ\)-\(90^\circ\) triangles, where the hypotenuse is \(\sqrt2\) times a leg. So the side is \(10\) and the area is \(100\).

### FG-043 · Right triangles and trigonometry · Hard · By hand · computed

An equilateral triangle has sides of length \(12\). Its height is \(k\sqrt{3}\). What is the value of \(k\)?

- A) \(2\)
- B) \(3\)
- C) \(6\)
- D) \(12\)

**Answer:** C

**Explanation:** The height splits the triangle into two \(30^\circ\)-\(60^\circ\)-\(90^\circ\) triangles with hypotenuse \(12\) and short leg \(6\). The height is the longer leg: \(6\sqrt3\), so \(k=6\).

### FG-044 · Right triangles and trigonometry · Medium · By hand · computed

In a right triangle, the side opposite a \(30^\circ\) angle has length \(8\). What is the length of the hypotenuse?

- A) \(4\)
- B) \(8\)
- C) \(12\)
- D) \(16\)

**Answer:** D

**Explanation:** In a \(30^\circ\)-\(60^\circ\)-\(90^\circ\) triangle, the hypotenuse is twice the side opposite the \(30^\circ\) angle: \(16\). (Equivalently, \(\sin30^\circ=\frac{8}{c}=\frac12\).)

### FG-051 · Right triangles and trigonometry · Hard · By hand · computed

A right triangle has legs of lengths \(20\) and \(21\) and a hypotenuse of length \(29\). What is the sine of the angle opposite the side of length \(20\)?

- A) \(\dfrac{20}{29}\)
- B) \(\dfrac{21}{29}\)
- C) \(\dfrac{20}{21}\)
- D) \(\dfrac{29}{20}\)

**Answer:** A

**Explanation:** Sine is opposite over hypotenuse: \(\frac{20}{29}\). \(\frac{21}{29}\) is the cosine of that angle, and \(\frac{20}{21}\) is its tangent.

### FG-052 · Right triangles and trigonometry · Hard · By hand · computed

In right triangle \(ABC\), angle \(C\) is the right angle and \(\tan A=\dfrac{5}{12}\). What is the value of \(\sin A\)?

- A) \(\dfrac{5}{13}\)
- B) \(\dfrac{12}{13}\)
- C) \(\dfrac{5}{12}\)
- D) \(\dfrac{13}{5}\)

**Answer:** A

**Explanation:** \(\tan A=\frac{5}{12}\) means the opposite side is 5 and the adjacent side is 12 (or a multiple). The hypotenuse is \(\sqrt{5^2+12^2}=13\), so \(\sin A=\frac{5}{13}\).

### FG-053 · Right triangles and trigonometry · Hard · By hand · computed

In a right triangle, \(\cos B=0.6\) for one of the acute angles \(B\). What is the value of \(\sin B\)?

- A) \(0.8\)
- B) \(0.6\)
- C) \(0.4\)
- D) \(0.75\)

**Answer:** A

**Explanation:** \(0.6=\frac35\), so think of a 3-4-5 triangle with the side adjacent to \(B\) equal to 3 and the hypotenuse 5. The opposite side is 4, so \(\sin B=\frac45=0.8\). (Also, \(\sin^2B+\cos^2B=1\).) \(0.4=1-0.6\) is the trap.

### FG-054 · Right triangles and trigonometry · Hard · By hand · computed

In a right triangle with a hypotenuse of length \(25\), the sine of acute angle \(x\) is \(\dfrac{7}{25}\). What is the length of the leg adjacent to angle \(x\)?

- A) \(7\)
- B) \(18\)
- C) \(24\)
- D) \(32\)

**Answer:** C

**Explanation:** \(\sin x=\frac{7}{25}\) with hypotenuse 25 means the opposite leg is 7. The adjacent leg is \(\sqrt{25^2-7^2}=\sqrt{576}=24\).

### FG-061 · Area and volume · Medium · By hand · computed

A solid is made of a right circular cylinder with a right circular cone on top. The cylinder and the cone each have radius \(3\). The cylinder's height is \(10\) and the cone's height is \(4\). The volume of the solid is \(k\pi\). What is the value of \(k\)?

- A) \(90\)
- B) \(102\)
- C) \(126\)
- D) \(138\)

**Answer:** B

**Explanation:** Cylinder: \(\pi(3^2)(10)=90\pi\). Cone: \(\frac13\pi(3^2)(4)=12\pi\). Total: \(102\pi\). Forgetting the \(\frac13\) for the cone gives \(126\pi\).

### FG-062 · Area and volume · Medium · By hand · computed

A sphere has a diameter of \(12\) centimeters. Its volume is \(k\pi\) cubic centimeters. What is the value of \(k\)?

- A) \(144\)
- B) \(216\)
- C) \(288\)
- D) \(2{,}304\)

**Answer:** C

**Explanation:** The radius is \(6\). The volume is \(\frac43\pi(6^3)=\frac43\pi(216)=288\pi\). Using the diameter in the formula is the trap.

### FG-063 · Area and volume · Hard · By hand · computed

A right circular cylinder has a volume of \(72\pi\) cubic inches and a radius of \(3\) inches. What is the height of the cylinder, in inches?

- A) \(\frac{8}{3}\)
- B) \(4\)
- C) \(8\)
- D) \(24\)

**Answer:** C

**Explanation:** \(V=\pi r^2h\): \(72\pi=\pi(9)h\), so \(h=8\).

### FG-064 · Area and volume · Medium · By hand · computed

A right circular cone has a volume of \(96\pi\) cubic centimeters and a height of \(8\) centimeters. What is the radius of the base of the cone, in centimeters?

- A) \(3\)
- B) \(6\)
- C) \(12\)
- D) \(36\)

**Answer:** B

**Explanation:** \(V=\frac13\pi r^2h\): \(96\pi=\frac13\pi r^2(8)\), so \(r^2=\frac{96\times3}{8}=36\) and \(r=6\). \(36\) is \(r^2\) (forgetting the square root), and \(12\) comes from leaving out the \(\frac13\) and also forgetting the square root.

### FG-071 · Lines, angles, and triangles · Medium · By hand · computed

Two parallel lines are cut by a transversal. Two alternate interior angles formed by the lines measure \((5x+10)^\circ\) and \((3x+30)^\circ\). What is the value of \(x\)?

- A) \(10\)
- B) \(20\)
- C) \(30\)
- D) \(60\)

**Answer:** A

**Explanation:** Alternate interior angles formed by parallel lines are equal: \(5x+10=3x+30\), so \(2x=20\) and \(x=10\). (Each angle measures \(60^\circ\).)

### FG-072 · Lines, angles, and triangles · Hard · By hand · computed

Two parallel lines are cut by a transversal. Two same-side interior angles formed by the lines measure \((2x+15)^\circ\) and \((4x-3)^\circ\). What is the value of \(x\)?

- A) \(9\)
- B) \(18\)
- C) \(28\)
- D) \(32\)

**Answer:** C

**Explanation:** Same-side interior angles are supplementary: \((2x+15)+(4x-3)=180\), so \(6x+12=180\) and \(x=28\). Setting them equal (as for alternate angles) is the trap.

### FG-073 · Lines, angles, and triangles · Hard · By hand · computed

An exterior angle of a triangle measures \(120^\circ\). The two interior angles of the triangle that are not adjacent to it measure \((x+20)^\circ\) and \((2x+10)^\circ\). What is the value of \(x\)?

- A) \(10\)
- B) \(30\)
- C) \(40\)
- D) \(60\)

**Answer:** B

**Explanation:** An exterior angle equals the sum of the two remote interior angles: \((x+20)+(2x+10)=120\), so \(3x=90\) and \(x=30\).

### FG-074 · Lines, angles, and triangles · Medium · By hand · computed

In an isosceles triangle, the angle between the two equal sides measures \(40^\circ\). What is the measure, in degrees, of each of the other two angles?

- A) \(40\)
- B) \(50\)
- C) \(70\)
- D) \(140\)

**Answer:** C

**Explanation:** The two base angles are equal and the three angles add up to \(180^\circ\): \(40+2x=180\), so \(x=70\).

### FG-081 · Area and volume · Very hard · By hand · computed

A triangle has an area of \(14\) square units. Each side length of the triangle is multiplied by \(3\) to form a new triangle. What is the area of the new triangle, in square units?

- A) \(42\)
- B) \(126\)
- C) \(252\)
- D) \(378\)

**Answer:** B

**Explanation:** When lengths are multiplied by 3, area is multiplied by \(3^2=9\): \(14\times9=126\). Multiplying the area by 3 is the trap.

### FG-082 · Area and volume · Very hard · By hand · computed

The radius of a circle is increased by \(50\%\). By what percent does the area of the circle increase?

- A) \(50\)
- B) \(125\)
- C) \(150\)
- D) \(225\)

**Answer:** B

**Explanation:** The new radius is \(1.5r\), so the new area is \(\pi(1.5r)^2=2.25\pi r^2\), which is \(225\%\) of the original area: an increase of \(125\%\). Answering 50 or 225 are the traps.

### FG-083 · Area and volume · Very hard · By hand · computed

Each side of a square is decreased by \(20\%\). The area of the new square is \(p\%\) of the area of the original square. What is the value of \(p\)?

- A) \(36\)
- B) \(60\)
- C) \(64\)
- D) \(80\)

**Answer:** C

**Explanation:** The new side is \(0.8s\), so the new area is \((0.8s)^2=0.64s^2\), which is \(64\%\) of the original. Subtracting 20% from the area (80) is the trap.

### FG-091 · Right triangles and trigonometry · Hard · By hand · computed

What is the distance between the points \((-3,5)\) and \((9,0)\) in the \(xy\)-plane?

- A) \(12\)
- B) \(13\)
- C) \(17\)
- D) \(169\)

**Answer:** B

**Explanation:** The horizontal change is \(12\) and the vertical change is \(5\). By the Pythagorean theorem, the distance is \(\sqrt{12^2+5^2}=\sqrt{169}=13\).

### FG-092 · Right triangles and trigonometry · Hard · By hand · computed

What is the distance between the points \((2,-1)\) and \((10,14)\) in the \(xy\)-plane?

- A) \(15\)
- B) \(17\)
- C) \(23\)
- D) \(289\)

**Answer:** B

**Explanation:** The changes are \(8\) and \(15\), so the distance is \(\sqrt{8^2+15^2}=\sqrt{289}=17\).

### FG-093 · Lines, angles, and triangles · Hard · By hand · computed

The midpoint of the segment with endpoints \((-4,7)\) and \((10,-3)\) is \((a,b)\). What is the value of \(a+b\)?

- A) \(3\)
- B) \(5\)
- C) \(7\)
- D) \(10\)

**Answer:** B

**Explanation:** The midpoint averages the coordinates: \(a=\frac{-4+10}{2}=3\) and \(b=\frac{7+(-3)}{2}=2\), so \(a+b=5\).

### FG-101 · Circles · Hard · By hand · computed

In a circle, an inscribed angle measures \(34^\circ\). What is the measure, in degrees, of the central angle that intercepts the same arc?

- A) \(17\)
- B) \(34\)
- C) \(68\)
- D) \(112\)

**Answer:** C

**Explanation:** A central angle is twice any inscribed angle that intercepts the same arc: \(2\times34^\circ=68^\circ\).

### FG-102 · Circles · Hard · By hand · computed

In a circle, a central angle measures \(110^\circ\). What is the measure, in degrees, of an inscribed angle that intercepts the same arc?

- A) \(55\)
- B) \(70\)
- C) \(110\)
- D) \(220\)

**Answer:** A

**Explanation:** An inscribed angle is half the central angle that intercepts the same arc: \(\frac{110^\circ}{2}=55^\circ\).

### FG-103 · Circles · Hard · By hand · computed

Triangle \(ABC\) is inscribed in a circle, and side \(\overline{AB}\) is a diameter of the circle. If angle \(A\) measures \(35^\circ\), what is the measure, in degrees, of angle \(B\)?

- A) \(35\)
- B) \(55\)
- C) \(90\)
- D) \(145\)

**Answer:** B

**Explanation:** An angle inscribed in a semicircle is a right angle, so angle \(C=90^\circ\). Then \(B=180-90-35=55^\circ\).

### FG-104 · Circles · Very hard · By hand · computed

In a circle with radius \(9\), an arc has a measure of \(100^\circ\). The length of the arc is \(k\pi\). What is the value of \(k\)?

- A) \(\frac{5}{2}\)
- B) \(5\)
- C) \(10\)
- D) \(25\)

**Answer:** B

**Explanation:** The arc is \(\frac{100}{360}=\frac{5}{18}\) of the circumference \(18\pi\): \(\frac{5}{18}(18\pi)=5\pi\), so \(k=5\).

### FG-111 · Right triangles and trigonometry · Medium · By hand · computed

An angle measures \(\dfrac{5\pi}{6}\) radians. What is the measure of the angle in degrees?

**Answer:** 150

**Explanation:** \(\pi\) radians is \(180^\circ\), so multiply by \(\frac{180}{\pi}\): \(\frac{5\pi}{6}\times\frac{180}{\pi}=150^\circ\).

### FG-112 · Right triangles and trigonometry · Medium · By hand · computed

An angle measures \(135^\circ\). Its measure in radians is \(k\pi\). What is the value of \(k\)?

**Answer:** 3/4

**Explanation:** Multiply by \(\frac{\pi}{180}\): \(135\times\frac{\pi}{180}=\frac34\pi\), so \(k=\frac34\) (enter 3/4 or .75).

### FG-113 · Right triangles and trigonometry · Hard · By hand · computed

What is the value of \(\sin\left(\dfrac{\pi}{6}\right)+\cos\left(\dfrac{\pi}{3}\right)\)?

**Answer:** 1

**Explanation:** \(\frac{\pi}{6}\) is \(30^\circ\) and \(\frac{\pi}{3}\) is \(60^\circ\). \(\sin30^\circ=\frac12\) and \(\cos60^\circ=\frac12\), so the sum is 1. (A calculator in degree mode gives the wrong answer here; check the mode.)

### FG-121 · Lines, angles, and triangles · Hard · By hand · computed

Each interior angle of a regular polygon measures \(156^\circ\). How many sides does the polygon have?

- A) \(10\)
- B) \(12\)
- C) \(15\)
- D) \(24\)

**Answer:** C

**Explanation:** Each exterior angle is \(180^\circ-156^\circ=24^\circ\), and the exterior angles of any polygon add up to \(360^\circ\), so there are \(\frac{360}{24}=15\) sides.

### FG-122 · Lines, angles, and triangles · Hard · By hand · computed

What is the sum of the measures, in degrees, of the interior angles of an octagon?

- A) \(900\)
- B) \(1{,}080\)
- C) \(1{,}260\)
- D) \(1{,}440\)

**Answer:** B

**Explanation:** A polygon with \(n\) sides can be cut into \(n-2\) triangles, so the angle sum is \(180(n-2)\). For an octagon: \(180\times6=1{,}080^\circ\).

### FG-123 · Area and volume · Very hard · By hand · computed

A regular hexagon has sides of length \(4\). Its area is \(k\sqrt{3}\). What is the value of \(k\)?

- A) \(12\)
- B) \(16\)
- C) \(24\)
- D) \(48\)

**Answer:** C

**Explanation:** A regular hexagon is six equilateral triangles with side 4. Each has area \(\frac{\sqrt3}{4}(4^2)=4\sqrt3\), so the hexagon's area is \(24\sqrt3\).

### FG-131 · Circles · Very hard · By hand · computed

Point \(P\) lies outside a circle with radius \(9\). A segment from \(P\) is tangent to the circle at point \(T\), and \(PT=12\). What is the distance from \(P\) to the center of the circle?

- A) \(3\)
- B) \(15\)
- C) \(21\)
- D) \(225\)

**Answer:** B

**Explanation:** A radius drawn to a point of tangency is perpendicular to the tangent, so the radius (9), the tangent segment (12), and the segment from \(P\) to the center form a right triangle with the last one as hypotenuse: \(\sqrt{81+144}=15\).

### FG-132 · Circles · Very hard · By hand · computed

Point \(P\) is \(26\) units from the center of a circle with radius \(10\). A line through \(P\) is tangent to the circle at point \(T\). What is the length of \(\overline{PT}\)?

- A) \(16\)
- B) \(24\)
- C) \(28\)
- D) \(36\)

**Answer:** B

**Explanation:** The radius to \(T\) is perpendicular to the tangent, so \(PT^2+10^2=26^2\): \(PT=\sqrt{676-100}=\sqrt{576}=24\).

### FG-133 · Circles · Very hard · Desmos · computed

The circle \(x^2+y^2=25\) and a line that is tangent to it at the point \((3,4)\) are graphed in the \(xy\)-plane. What is the \(y\)-coordinate of the \(y\)-intercept of the tangent line?

- A) \(-\frac{25}{4}\)
- B) \(\frac{7}{4}\)
- C) \(4\)
- D) \(\frac{25}{4}\)

**Answer:** D

**Explanation:** The radius to \((3,4)\) has slope \(\frac43\). The tangent is perpendicular to it, so its slope is \(-\frac34\): \(y-4=-\frac34(x-3)\). At \(x=0\), \(y=4+\frac94=\frac{25}{4}\).

### FG-151 · Circles · Hard · Desmos · computed

In the \(xy\)-plane, the points \((1,2)\) and \((7,10)\) are the endpoints of a diameter of a circle. The area of the circle is \(k\pi\). What is the value of \(k\)?

- A) \(5\)
- B) \(25\)
- C) \(50\)
- D) \(100\)

**Answer:** B

**Explanation:** The diameter is \(\sqrt{6^2+8^2}=10\), so the radius is 5 and the area is \(25\pi\). Using the diameter as the radius (giving 100) is the trap.

### FG-152 · Circles · Hard · Desmos · computed

In the \(xy\)-plane, the points \((-3,4)\) and \((5,-2)\) are the endpoints of a diameter of a circle. The circumference of the circle is \(k\pi\). What is the value of \(k\)?

- A) \(5\)
- B) \(10\)
- C) \(20\)
- D) \(100\)

**Answer:** B

**Explanation:** The diameter is \(\sqrt{8^2+6^2}=10\), and the circumference is \(\pi d=10\pi\).

### FG-153 · Circles · Very hard · Desmos · computed

In the \(xy\)-plane, the points \((2,-1)\) and \((8,7)\) are the endpoints of a diameter of a circle. An equation of the circle is \((x-h)^2+(y-k)^2=r^2\). What is the value of \(h+k+r^2\)?

- A) \(13\)
- B) \(17\)
- C) \(33\)
- D) \(108\)

**Answer:** C

**Explanation:** The center is the midpoint: \((5,3)\). The radius is half the diameter \(\sqrt{6^2+8^2}=10\), so \(r=5\) and \(r^2=25\). Then \(h+k+r^2=5+3+25=33\).

### EG-011 · Lines, angles, and triangles · Easy · By hand · computed

Two angles form a straight line. One angle measures \(115^\circ\). What is the measure, in degrees, of the other angle?

- A) \(25\)
- B) \(65\)
- C) \(115\)
- D) \(245\)

**Answer:** B

**Explanation:** Angles that form a straight line add to \(180^\circ\): \(180-115=65\). Subtracting \(90\) instead (as if the angles formed a right angle) is the trap.

### EG-012 · Lines, angles, and triangles · Easy · By hand · computed

In a triangle, two of the angles measure \(48^\circ\) and \(67^\circ\). What is the measure, in degrees, of the third angle?

- A) \(65\)
- B) \(66\)
- C) \(115\)
- D) \(245\)

**Answer:** A

**Explanation:** The angles of a triangle add to \(180^\circ\): \(180-48-67=65\).

### EG-013 · Lines, angles, and triangles · Easy · By hand · computed

Two lines intersect, forming vertical angles that measure \(3x^\circ\) and \(63^\circ\). What is the value of \(x\)?

- A) \(21\)
- B) \(39\)
- C) \(60\)
- D) \(63\)

**Answer:** A

**Explanation:** Vertical angles are equal: \(3x=63\), so \(x=21\).

### EG-014 · Lines, angles, and triangles · Easy · By hand · computed

Two angles form a straight line. One angle measures \(72^\circ\). What is the measure, in degrees, of the other angle?

- A) \(18\)
- B) \(72\)
- C) \(108\)
- D) \(288\)

**Answer:** C

**Explanation:** Angles that form a straight line add to \(180^\circ\): \(180-72=108\). Subtracting \(90\) instead (as if the angles formed a right angle) is the trap.

### EG-021 · Area and volume · Easy · By hand · computed

A rectangular garden is \(14\) meters long and \(9\) meters wide. What is the area of the garden, in square meters?

- A) \(23\)
- B) \(46\)
- C) \(126\)
- D) \(252\)

**Answer:** C

**Explanation:** Area of a rectangle is length times width: \(14\times9=126\). The perimeter, \(46\), is the trap. The formulas are on the reference sheet.

### EG-022 · Area and volume · Easy · By hand · computed

A triangle has a base of \(12\) inches and a height of \(7\) inches. What is the area of the triangle, in square inches?

- A) \(19\)
- B) \(38\)
- C) \(42\)
- D) \(84\)

**Answer:** C

**Explanation:** Area of a triangle is \(\frac12bh=\frac12(12)(7)=42\). Forgetting the \(\frac12\) gives \(84\). The formulas are on the reference sheet.

### EG-023 · Area and volume · Easy · By hand · computed

A rectangular box is \(5\) centimeters long, \(4\) centimeters wide, and \(6\) centimeters tall. What is the volume of the box, in cubic centimeters?

- A) \(15\)
- B) \(20\)
- C) \(120\)
- D) \(148\)

**Answer:** C

**Explanation:** Volume of a rectangular box is length \(\times\) width \(\times\) height: \(5\times4\times6=120\). The formulas are on the reference sheet.

### EG-024 · Area and volume · Easy · By hand · computed

A rectangular box is \(10\) centimeters long, \(3\) centimeters wide, and \(2\) centimeters tall. What is the volume of the box, in cubic centimeters?

- A) \(15\)
- B) \(30\)
- C) \(60\)
- D) \(112\)

**Answer:** C

**Explanation:** Volume of a rectangular box is length \(\times\) width \(\times\) height: \(10\times3\times2=60\). The formulas are on the reference sheet.

### EG-031 · Right triangles and trigonometry · Easy · By hand · computed

A right triangle has legs of length \(6\) and \(8\). What is the length of the hypotenuse?

- A) \(2\)
- B) \(10\)
- C) \(14\)
- D) \(100\)

**Answer:** B

**Explanation:** By the Pythagorean theorem, \(c^2=6^2+8^2=100\), so \(c=10\). Adding the legs, \(14\), is the trap.

### EG-032 · Right triangles and trigonometry · Easy · By hand · computed

A right triangle has a hypotenuse of length \(13\) and one leg of length \(5\). What is the length of the other leg?

- A) \(8\)
- B) \(12\)
- C) \(18\)
- D) \(144\)

**Answer:** B

**Explanation:** \(5^2+x^2=13^2\), so \(x^2=169-25=144\) and \(x=12\). Stopping at \(x^2=144\), or just subtracting \(13-5=8\), are the traps.

### EG-033 · Right triangles and trigonometry · Easy · By hand · computed

In right triangle \(ABC\), angle \(C\) is a right angle, \(AB=41\), \(BC=9\), and \(AC=40\). What is the value of \(\sin A\)?

- A) \(\frac{9}{41}\)
- B) \(\frac{9}{40}\)
- C) \(\frac{40}{41}\)
- D) \(\frac{40}{9}\)

**Answer:** A

**Explanation:** \(\sin A\) is the side opposite \(A\) over the hypotenuse. The side opposite \(A\) is \(BC=9\), and the hypotenuse is \(AB=41\): \(\sin A=\frac{9}{41}\).

### EG-034 · Right triangles and trigonometry · Easy · By hand · computed

In right triangle \(ABC\), angle \(C\) is a right angle, \(AB=29\), \(AC=20\), and \(BC=21\). What is the value of \(\cos A\)?

- A) \(\frac{20}{29}\)
- B) \(\frac{21}{29}\)
- C) \(\frac{20}{21}\)
- D) \(\frac{21}{20}\)

**Answer:** A

**Explanation:** \(\cos A\) is the side adjacent to \(A\) over the hypotenuse. The side adjacent to \(A\) (other than the hypotenuse) is \(AC=20\), and the hypotenuse is \(AB=29\): \(\cos A=\frac{20}{29}\).

