# P.A.R.A.M.Y — EXP-MATH-007
# Proof Companion และรายงานสถานะโครงการ (2026-12-02)

เอกสารนี้รวบรวมฐานพิสูจน์ P25-EQ, การนำไปใช้ใน V0.17–V0.20, สถานะของโครงการทั้งหมด และงานที่ยังต้องทำ โดยไม่เขียนทับ ZIP ประวัติศาสตร์ของรุ่นเดิม

---

## Part A — ตอนนี้เรากำลังทำอะไรอยู่ และสำคัญอย่างไร

### A1. แบบจำลองปัญหา

กำหนด
\[
Q=[0,4]^2,\qquad c=(2,2),\qquad
\Omega_t=Q\setminus B^\circ(c,t),
\]
โดย \(B^\circ(c,t)\) เป็นจานวงกลมเปิดศูนย์กลาง \(c\) รัศมี \(t>0\). จุดบนขอบวงกลมยังอนุญาต เพราะส่วนที่ถูกตัดออกเป็นจานเปิด

สำหรับเซตจุดจำกัด \(S\subseteq\Omega_t\) กำหนด
\[
\delta(S)=\min_{p\ne q\in S}\|p-q\|_2.
\]
เป้าหมายคือ
\[
N^*(t)=\max\{|S|:S\subseteq\Omega_t,\ \delta(S)\ge1\}.
\]

นี่เป็นปัญหาในโดเมนต่อเนื่อง พิกัดของจุดไม่ได้ถูกจำกัดให้เป็นจำนวนเต็มหรือเป็นกริดที่กำหนดล่วงหน้า การมีกริดตัวอย่างที่วางได้ 24 จุดจึงให้เพียง lower bound จนกว่าจะพิสูจน์ว่าไม่มีการจัดวางนอกกริดที่ให้จำนวนมากกว่า

### A2. เหตุใด P25-EQ จึงเป็นจุดสำคัญ

กำหนดปัญหา point spreading ในสี่เหลี่ยมหน่วยด้วย
\[
d_n=\max_{P_1,\ldots,P_n\in[0,1]^2}
\min_{i<j}\|P_i-P_j\|_2.
\]

เราต้องแยกสองข้อความออกจากกัน:

- **P25-UB:** \(d_{25}\le1/4\). เมื่อกริด \(5\times5\) ทำค่า \(1/4\) ได้ จึง \(d_{25}=1/4\).
- **P25-EQ:** ทุกการจัดวาง 25 จุดที่มีระยะห่างทุกคู่ไม่น้อยกว่า \(1/4\) ต้องเป็นกริด \(5\times5\) ภายใต้สมมาตรของสี่เหลี่ยมและการสลับป้ายกำกับจุด

P25-UB เพียงอย่างเดียวไม่พอจะตัดกรณี 25 จุดในโดเมนมีหลุม เพราะการรู้ค่า optimum ไม่ได้พิสูจน์ว่ามีรูปแบบที่ทำค่านั้นเพียงแบบเดียว

P25-EQ สำคัญเพราะเมื่อปรับสเกลกลับมายัง \([0,4]^2\), กริดที่ถูกบังคับจะมีจุดศูนย์กลาง \((2,2)\) ซึ่งอยู่ในหลุมเปิดทุกครั้งที่ \(t>0\). จึงเป็นไปไม่ได้ที่จะมีจุด feasible 25 จุด

ดังนั้น P25-EQ เป็น dependency ร่วมของผลฐาน V0.17, การขยายพารามิเตอร์ใน V0.18 และขอบเขต augmentation ที่เข้มขึ้นใน V0.19–V0.20

---

## Part B — หลักฐาน P25-EQ จาก Nurmela–Östergård (1999)

### B1. แหล่งหลัก

K. J. Nurmela and P. R. J. Östergård (1999), “More Optimal Packings of Equal Circles in a Square,” *Discrete & Computational Geometry*, 22, 439–457.

DOI: https://doi.org/10.1007/PL00009472  
PDF ผู้จัดพิมพ์: https://link.springer.com/content/pdf/10.1007/PL00009472.pdf

บทความนิยามทั้งปัญหาการบรรจุวงกลมเท่ากันในสี่เหลี่ยมและปัญหา point spreading ในสี่เหลี่ยมหน่วย และระบุความสัมพันธ์
\[
r_n=\frac{d_n}{2d_n+2},
\]
โดย \(r_n\) คือรัศมีวงกลมเท่ากันที่บรรจุได้มากที่สุด และ \(d_n\) คือระยะห่างต่ำสุดที่มากที่สุดของจุด \(n\) จุดในสี่เหลี่ยมหน่วย (บทนำ หน้า 439)

Table 2 หน้า 448 ระบุว่า
\[
d_{25}=\frac14.
\]
ส่วน \(d_{26}\approx0.2387347572\) เป็นข้อมูลของกรณี 26 จุด ไม่ใช่หลักฐานหลักของ equality rigidity สำหรับ 25 จุด

### B2. ความเทียบเท่าระหว่าง point spreading กับ circle packing

ให้ \(d=1/4\). จากความสัมพันธ์ในบทความ
\[
r=\frac{d}{2d+2}
=\frac{1/4}{2(1/4)+2}
=\frac{1/4}{5/2}
=\frac1{10}.
\]

แปลงตำแหน่งจุด \(p=(x,y)\in[0,1]^2\) เป็นศูนย์กลางวงกลมด้วย
\[
F(p)=\left(\frac1{10}+\frac45x,\ \frac1{10}+\frac45y\right).
\]
ตัวคูณ \(4/5\) มาจาก \(1-2r=4/5\).

ถ้าระยะระหว่างจุดเดิมทุกคู่ไม่น้อยกว่า \(1/4\), ระยะระหว่างศูนย์กลางหลังแปลงไม่น้อยกว่า
\[
\frac45\cdot\frac14=\frac15=2r.
\]
ดังนั้นวงกลมรัศมี \(1/10\) ไม่ทับซ้อนกัน และศูนย์กลางอยู่ภายใน \([1/10,9/10]^2\).

ในทางกลับกัน ถ้าวงกลมรัศมี \(1/10\) บรรจุอยู่ในสี่เหลี่ยมหน่วยโดยไม่ทับซ้อนกัน ศูนย์กลาง \(z=(u,v)\) อยู่ใน \([1/10,9/10]^2\). แปลงกลับด้วย
\[
F^{-1}(z)=\left(\frac{u-1/10}{4/5},\ \frac{v-1/10}{4/5}\right).
\]
ระหว่างจุดที่แปลงกลับจะมีระยะไม่น้อยกว่า
\[
\frac{1/5}{4/5}=\frac14.
\]

การแปลง affine นี้เป็น bijection และรักษารูปแบบการจัดวาง modulo square symmetries. กริดจุด
\[
\left\{\left(\frac i4,\frac j4\right):i,j=0,1,2,3,4\right\}
\]
แปลงเป็นกริดศูนย์กลางวงกลม
\[
\left\{\left(\frac1{10}+\frac i5,\frac1{10}+\frac j5\right):i,j=0,1,2,3,4\right\}.
\]
ดังนั้น uniqueness ของ optimal 25-circle packing ให้ P25-EQ สำหรับ point spreading ด้วย

### B3. โครงสร้าง computer-assisted proof

**1. Complete tile-combination enumeration — Section 2.2**

ผู้เขียนแบ่งสี่เหลี่ยมเป็น tiles ที่มีเส้นผ่านศูนย์กลางเล็กกว่าขอบเขตล่างของระยะห่างที่ใช้ค้นหา จึงไม่อาจมีจุดสองจุดของ packing ที่ดีพออยู่ใน tile เดียวกันได้ จากนั้นพิจารณาวิธีเลือก tiles จำนวน \(n\) โดยลดกรณีสมมาตรของสี่เหลี่ยมด้วยกลุ่ม \(D_4\). จุดบนขอบ tile ถูกนับเป็นสมาชิกของ tile ที่ติดกัน จึงไม่ถูกละทิ้งจากการ enumerate

**2. Initial elimination — Section 2.3**

ผู้เขียนลด active area ของแต่ละ tile โดยใช้เงื่อนไขระยะห่างระหว่างจุด หาก active area ของ tile ใดว่างเปล่า combination นั้นถูกตัดทิ้ง เพราะไม่อาจรองรับ optimal packing ได้

**3. Advanced elimination — Section 2.4**

ชุด combinations ที่เหลือถูกแยกเป็น subcases และทดสอบเพิ่มเติม ผู้เขียนระบุว่าหลัง advanced elimination จะเหลือเฉพาะ optimal combinations

**4. Local optimality and uniqueness — Section 2.5**

ผู้เขียนใช้ interval Newton/bisection ผ่านโปรแกรม INTBIS เพื่อตรวจว่ามี solution จริงอยู่ใกล้ candidate ที่ได้จากการคำนวณเชิงตัวเลข และสร้าง error squares รอบจุด candidate

Theorem 3 ระบุว่า หาก active areas ถูกลดให้อยู่ใน squares ที่มีด้านสั้นลงด้วยอัตราส่วน \(q<1\) และ numerical errors เป็นไปตามสมมติฐาน candidate จะเป็น best packing ภายใน original error squares และไม่มี equally good packing อื่นภายในบริเวณเหล่านั้น

**ขอบเขตสำคัญ:** Theorem 3 เป็น local uniqueness result ภายใน error squares ไม่ใช่ global uniqueness โดยลำพัง ผู้เขียนระบุเองว่าต้องเปรียบเทียบคำตอบจาก remaining combinations ทั้งหมดเพื่อสรุป global optimum

**5. Global comparison for n=25**

Table 3 หน้า 449 ให้ข้อมูลสำหรับ \(n=25\):
- \(d_{\mathrm{low}}=0.2499999\), ซึ่งต่ำกว่า \(1/4\)
- tiling \(6\times6\)
- \(T=75,112,674\) combinations
- \(T'=136\) combinations หลัง initial elimination

Appendix หน้า 452–453 ระบุ rank ของ combinations ที่เหลือหลัง initial elimination และกล่าวว่าในกรณี \(n=25\) มีหลาย remaining combinations ซึ่งทั้งหมดนำไปสู่ optimal packing. Figure 6 แสดงรูปแบบ tile combinations ที่เกี่ยวข้อง ส่วน Figure 5 หน้า 451 แสดง optimal packing สำหรับ \(n=25\) เป็นกริดสี่เหลี่ยม 5 แถว 5 หลัก

เมื่อรวม global enumeration, elimination, local uniqueness และการเปรียบเทียบกรณีที่เหลือ จึงมีฐานจากบทความสำหรับข้อสรุปว่า global optimal packing ของ 25 วงเป็น square lattice \(5\times5\) modulo symmetries. ผ่าน affine equivalence ในหัวข้อ B2 จึงได้ P25-EQ

### B4. พบข้อมูลคำนวณจากเว็บไซต์ของผู้เขียน

หน้า publication list ของ Patric R. J. Östergård ระบุบทความ NO99 และมีลิงก์ “search data”:
https://users.aalto.fi/~pat/patric_pub.html

ลิงก์ดังกล่าวนำไปยัง directory บนเว็บไซต์ผู้เขียน:
https://users.aalto.fi/~pat/old/square/

Directory แสดงไฟล์สำหรับกรณี 25 จุด:
- ไฟล์ `25` ขนาดประมาณ 6.3 KB
- ไฟล์ `25.dat` ขนาด 928 bytes
- วันที่แก้ไขใน directory คือ 2014-10-24

ไฟล์ listing `25` เปิดอ่านได้ที่:
https://users.aalto.fi/~pat/old/square/25

ไฟล์ `25` แสดงรายการ combination rank และ binary string 136 รายการ (บรรทัด L0–L135 ในหน้าที่เปิดได้) โดย rank แรกคือ `397525108` และ rank สุดท้ายคือ `401151969`; จากนั้นมีบรรทัด footer `75112674` ซึ่งตรงกับค่า (T=75,112,674) ใน Table 3. รายการ Appendix ของบทความแยกหัวข้อ n=25 เป็น “Optimal combinations” และให้ rank ชุดเดียวกัน โดยส่วนต้นและท้ายตรงกับ author-hosted listing

**ต้องแยกจำนวนให้ชัด:** Table 3 ให้ (T'=136) เป็นจำนวน combinations หลัง initial elimination; บทความอธิบายว่าหลัง advanced elimination เหลือเฉพาะ optimal combinations และ Appendix แสดงรายการ optimal ranks สำหรับ n=25. เว็บไซต์ของผู้เขียนเปิดเผย listing 136 records ที่ตรงกับรายการนี้ จึงมีข้อมูลต้นทางที่ช่วยตรวจสอบรายการ optimal combinations ได้ ไม่ใช่เพียงข้อความสรุปใน Table 3

ไฟล์ `25.dat` ปรากฏใน directory ขนาด 928 bytes แต่การเปิดเนื้อหาผ่านเครื่องมือที่ใช้ในรอบตรวจนี้ยังไม่สำเร็จ จึงยังไม่อ้างว่าตรวจข้อมูลภายในไฟล์นั้นแล้ว

**ความหมาย:** เรามีรายการ rank/bitstring จากผู้เขียนและ Appendix ของบทความที่ตรวจเทียบได้ในระดับรายการต้นและท้ายและจำนวน 136 records แล้ว อย่างไรก็ดี P.A.R.A.M.Y ยังไม่ได้ parse/ตรวจทุก binary string ด้วย verifier ของตนเอง ยังไม่ได้ rerun การคำนวณ 75,112,674 combinations และยังไม่ได้อ่าน `25.dat`

### B5. หลักฐานทบทวนภายนอก

Markót (2021), “Improved interval methods for solving circle packing problems in the unit square,” *Journal of Global Optimization* 81, 773–803, DOI https://doi.org/10.1007/s10898-021-01086-z ระบุในบทนำว่ามี computer-assisted optimality proofs สำหรับ \(21\le n\le27\), ซึ่งครอบคลุม \(n=25\), และแยกหลักฐาน computer-assisted เหล่านี้จากกรณีที่มี proof แบบ theoretical

บทความนี้สนับสนุนสถานะของวิธี computer-assisted ในช่วงที่มี \(n=25\) แต่ไม่ใช่การทำซ้ำผลของ NO99 โดย P.A.R.A.M.Y

### B6. สถานะทางวิชาการของ P25-EQ

ข้อสรุปที่เหมาะสมในปัจจุบัน:

> P25-EQ มีฐานจาก published computer-assisted global optimality/uniqueness proof ของ Nurmela–Östergård (1999) ซึ่งตรวจสอบจากบทความต้นฉบับและข้อมูล search listing ที่ผู้เขียนเผยแพร่ไว้แล้ว

ข้อจำกัดที่ต้องระบุ:
- P.A.R.A.M.Y ยังไม่ได้ rerun การค้นหา 75,112,674 combinations
- 25.dat ยังไม่ได้เปิดอ่านและตรวจสอบ
- Proceedings paper ที่ NO99 อ้างเป็นแหล่งพิสูจน์ correctness ของ Theorem 3 ยังไม่ได้รับฉบับเต็ม
- ไม่ควรอ้างว่า P.A.R.A.M.Y independently reproduced computational proof

Proceedings [17] ที่ NO99 อ้างสำหรับ proof of correctness ของ Theorem 3 มีข้อมูลบรรณานุกรมยืนยันจาก Aalto Research Portal:
K. Nurmela & P. Östergård (1999), “Optimal packings of equal circles in a square,” in *Eighth Quadrennial International Conference on Graph Theory, Combinatorics, Algorithms and Applications*, New Issues Press, pp. 671–680.
https://research.aalto.fi/en/publications/optimal-packings-of-equal-circles-in-a-square-3/

ส่วน Wengerodt (1987) ยังคงเป็น historical theoretical proof route ที่มีรายงานจากแหล่งทุติยภูมิว่ามี gaps ในกรณี 25 และ 36 วง แต่เราไม่ได้รับข้อความ Mathematical Reviews MR1453444 ฉบับจริง จึงยังไม่ระบุตำแหน่งหรือผลกระทบของ gap โดยเฉพาะ อย่างไรก็ตาม P25-EQ ไม่จำเป็นต้องพึ่ง Wengerodt เป็นแหล่งเดียวอีกต่อไป

---

## Part C — นำ P25-EQ มาใช้กับโดเมนของ P.A.R.A.M.Y

### C1. Scaling lemma

ให้ \(P=(x,y)\in[0,4]^2\) และกำหนด
\[
T(P)=\left(\frac x4,\frac y4\right).
\]
สำหรับทุกคู่ \(P,Q\),
\[
\|T(P)-T(Q)\|_2=\frac14\|P-Q\|_2.
\]

ดังนั้นถ้าจุดเดิมใน \([0,4]^2\) ห่างกันทุกคู่ไม่น้อยกว่า 1 จุดหลังปรับสเกลจะห่างกันทุกคู่ไม่น้อยกว่า \(1/4\) ใน unit square

### C2. ทฤษฎีบทฐาน — exact result เมื่อ \(0<t\le1\)

**ทฤษฎีบท.** สำหรับ
\[
\Omega_t=[0,4]^2\setminus B^\circ((2,2),t),
\qquad 0<t\le1,
\]
เมื่อจุดทุกคู่ต้องห่างกันอย่างน้อย 1 จะได้
\[
\boxed{N^*(t)=24.}
\]

**พิสูจน์ขอบเขตบน**

สมมติว่ามีจุด feasible อย่างน้อย 25 จุด เลือกมา 25 จุดและปรับสเกลด้วย \(1/4\). จะได้ 25 จุดใน unit square ที่มีระยะห่างทุกคู่ไม่น้อยกว่า \(1/4\).

จาก P25-EQ ชุดจุดหลังปรับสเกลต้องเป็นกริด
\[
G_1=\left\{\left(\frac i4,\frac j4\right):i,j=0,1,2,3,4\right\}.
\]

ปรับสเกลกลับ จะได้
\[
4G_1=\{(i,j):i,j=0,1,2,3,4\}.
\]
ชุดนี้มีจุด \((2,2)\) อยู่ด้วย แต่
\[
\|(2,2)-(2,2)\|_2=0<t
\]
สำหรับทุก \(t>0\). ดังนั้นจุดศูนย์กลางอยู่ภายในหลุมเปิดและไม่สามารถเป็นจุด feasible ได้ เกิดข้อขัดแย้ง จึงได้ \(N^*(t)\le24\).

**พิสูจน์ขอบเขตล่าง**

กำหนด
\[
C_{24}=\{(i,j):i,j\in\{0,1,2,3,4\},\ (i,j)\ne(2,2)\}.
\]
มี 24 จุด พิกัดเป็นจำนวนเต็ม ดังนั้นจุดต่างกันทุกคู่มีระยะกำลังสองเป็นจำนวนเต็มบวก จึงไม่น้อยกว่า 1 และมีคู่ที่ติดกันห่างกัน 1 พอดี

สำหรับทุกจุดใน \(C_{24}\),
\[
(x-2)^2+(y-2)^2\ge1\ge t^2
\]
เมื่อ \(0<t\le1\). ดังนั้นทุกจุดอยู่นอกหรือบนขอบหลุมเปิด และ C24 เป็นพยาน feasible

จึงได้ \(N^*(t)\ge24\). รวมขอบเขตบนและล่าง:
\[
24\le N^*(t)\le24
\quad\Longrightarrow\quad
\boxed{N^*(t)=24.}\quad\square
\]

### C3. ครอบครัวพารามิเตอร์

ให้ minimum separation เป็น \(s>0\), สี่เหลี่ยมเป็น \([0,4s]^2\), ศูนย์กลาง \(c_s=(2s,2s)\), และรัศมีหลุม \(r\). เมื่อ
\[
0<r\le s,
\]
การหารพิกัดด้วย \(s\) ลดปัญหาเป็นกรณีฐาน \(t=r/s\in(0,1]\). ดังนั้น
\[
\boxed{N^*(s,r)=24\qquad(s>0,\ 0<r\le s).}
\]

ผลนี้เป็น corollary ของ P25-EQ + scaling + C24 witness ไม่ใช่ทฤษฎีบท packing สากลใหม่ที่โครงการพิสูจน์ขึ้นจากศูนย์

---

## Part D — Augmentation และ V0.19–V0.20

### D1. Augmentation Lemma ทั่วไป

ทำงานใน \(Q=[0,4]^2\), \(c=(2,2)\), หลุมเปิดรัศมี \(t\). ให้ \(S\subseteq Q\setminus B^\circ(c,t)\) เป็นชุดจุดที่มี minimum separation อย่างน้อย 1. ให้ \(T\subset\mathbb R^2\) เป็น finite set ที่มี
\[
\|u-v\|_2\ge1\quad(u\ne v),\qquad
\|u\|_2\le R<2.
\]
และกำหนดให้ \(t\ge1+R\).

พิจารณาชุดเติมจุด \(c+T=\{c+u:u\in T\}\).

- เพราะ \(R<2\), จุดทุกจุดใน \(c+T\) อยู่ภายใน Q.
- จุดภายใน \(c+T\) ห่างกันทุกคู่ไม่น้อยกว่า 1 ตามสมมติฐานของ T.
- สำหรับ \(p\in S\) และ \(q=c+u\in c+T\), มี \(\|p-c\|\ge t\) และ \(\|q-c\|\le R\). จาก reverse triangle inequality:
\[
\|p-q\|\ge\big|\|p-c\|-\|q-c\|\big|
\ge t-R\ge1.
\]

ดังนั้น \(S\cup(c+T)\) เป็น packing ที่มี minimum separation อย่างน้อย 1 ในสี่เหลี่ยมเต็ม Q.

จาก P25-UB ไม่มี 26 จุดใดใน unit square ที่มี minimum separation อย่างน้อย \(1/4\); เมื่อปรับสเกลจึงไม่มี 26 จุดใน Q ที่มี minimum separation อย่างน้อย 1. ดังนั้น
\[
|S|+|T|\le25.
\]

ถ้า \(|S|+|T|=25\), จาก P25-EQ ชุด union ต้องเป็นกริดเต็ม
\[
G=\{(i,j):i,j=0,1,2,3,4\}.
\]
ถ้า \(c+T\) ไม่เป็นสับเซตของ G จะเกิดข้อขัดแย้ง จึงได้
\[
|S|+|T|\le24,
\qquad
\boxed{|S|\le24-|T|.}
\]

**จุดสำคัญ:** การลด upper bound ลงหนึ่งหน่วยจาก 25 เป็น 24 ต้องใช้ P25-EQ ไม่ใช่เพียง P25-UB

### D2. กรณี T1 ใน V0.19

ให้ \(T_1=\{(0,0)\}\) หรือจุดศูนย์กลาง c หลังเลื่อน. เมื่อ \(t>1\), จุดศูนย์กลางสามารถเติมเข้าไปในหลุมได้โดยยังห่างจาก S อย่างน้อย 1

หาก \(|S|=24\), union 25 จุดต้องเป็น G และ S ต้องเป็น G ลบจุดกลาง แต่จุดรอบศูนย์กลางที่ห่าง 1 จะอยู่ภายในหลุมเมื่อ \(t>1\), ขัดกับความ feasible ของ S. ดังนั้น
\[
N^*(t)\le23\qquad(t>1).
\]

### D3. V0.19 — ชุดเสริม T7, T9, T13

| ชุด | จำนวนจุด | รัศมีครอบ | ใช้เมื่อ | Upper bound |
|---|---:|---:|---:|---:|
| T7 | 7 | 1 | \(t\ge2\) | \(N^*(t)\le17\) |
| T9 | 9 | \(\sqrt2\) | \(t\ge1+\sqrt2\) | \(N^*(t)\le15\) |
| T13 | 13 | \(\sqrt3\) | \(t\ge1+\sqrt3\) | \(N^*(t)\le11\) |

ชุดเหล่านี้ไม่ใช่สับเซตของ G จึงใช้ P25-EQ ตัด equality case 25 จุดได้

### D4. V0.20 — ชุดเสริม T8–T16

V0.20 เพิ่ม finite rational point sets T8–T16. verifier ใช้ Fraction ตรวจระยะระหว่างทุกคู่และรัศมีครอบที่ประกาศ โดยไม่ต้องพึ่ง floating-point optimizer ในขั้นตรวจ

| ชุด | จำนวนจุด | รัศมีครอบ R ที่รับรอง | Threshold \(t\ge1+R\) | Upper bound |
|---|---:|---:|---:|---:|
| T8 | 8 | 1.154 | 2.154 | 16 |
| T9 | 9 | 1.308 | 2.308 | 15 |
| T10 | 10 | 1.407 | 2.407 | 14 |
| T11 | 11 | 1.463 | 2.463 | 13 |
| T12 | 12 | 1.516 | 2.516 | 12 |
| T13 | 13 | 1.620 | 2.620 | 11 |
| T14 | 14 | 1.666 | 2.666 | 10 |
| T15 | 15 | 1.765 | 2.765 | 9 |
| T16 | 16 | 1.809 | 2.809 | 8 |

ตัวเลขรัศมีเป็น rational upper radii ที่รับรอง ไม่จำเป็นต้องเป็นรัศมีต่ำสุดจริงของ point sets

---

## Part E — สิ่งที่ดำเนินการมาแล้ว

### E1. พัฒนาการตามรุ่น

| รุ่น | สิ่งที่ทำ | ผลและขอบเขต |
|---|---|---|
| V0.1–V0.3 | สร้างพยาน C24 และขอบเขตเริ่มต้น | พิสูจน์ได้ว่าอย่างน้อย 24 จุดทำได้ |
| V0.4–V0.6 | candidate search, symmetry/clique B&B และ exact weighted-clique-cover certificate สำหรับ q=16 | finite grid q=16 มี optimum 24; ยังไม่ใช่ continuous proof |
| V0.7–V0.10 | ศึกษาขอบเขตต่อเนื่องและอสมการ packing; ตรวจที่มาของ Oler 1961/1966 | แยกผล Oler 1961 ออกจาก Oler 1966 ได้ แต่ Oler 1966 full text ยังไม่เข้าถึง |
| V0.11–V0.15 | annular complexes, boundary decomposition, triangulation และการศึกษาขอบเขตขอบหลุม | ได้ผลย่อยเฉพาะชุด/เงื่อนไข แต่เส้นทาง universal cut-perimeter ไม่ได้ปิดขอบเขตบนที่ต้องการ |
| V0.16 | convex-hull containment theorem | ถ้ามีอย่างน้อย 24 จุด convex hull ต้องครอบคลุมจานปิดรัศมี 1; ยังไม่ลด upper bound เป็น 24 ด้วยตัวเอง |
| V0.17 | นำผล 25-point square equality มาใช้ และมีเส้นทางเสริม \(d_{26}<1/4\) | final proof ใช้ P25-EQ; เส้นทาง \(d_{26}\) เพียงอย่างเดียวให้ \(24\le N^*\le25\) |
| V0.18 | ขยายไปสู่พารามิเตอร์ด้านสี่เหลี่ยม \(4s\), separation \(s\), หลุม \(0<r\le s\) | \(N^*(s,r)=24\) โดยใช้ P25-EQ และ scaled C24 |
| V0.19 | สร้าง Augmentation Lemma และชุด T1/T7/T9/T13 | ขอบเขตบน 23, 17, 15, 11 ตาม threshold; ช่วงส่วนใหญ่ยังไม่ exact |
| V0.20 | เพิ่ม T8–T16 ด้วย rational coordinates และ exact verifier | ขอบเขต augmentation ดีขึ้นหลาย threshold; ที่ \(t=2\) ยังมี \(16\le N^*\le17\) ในรุ่นนั้น |
| V0.21–V0.22 | พัฒนาการแบ่ง lobe และปฏิสัมพันธ์ seam พร้อมแก้ข้อบกพร่องเส้นทาง seam | เป็นฐานพัฒนา proof เฉพาะ \(t=2\) |
| V0.23 | บทพิสูจน์เรขาคณิตเฉพาะโดเมน \(t=2\) | \(N^*(2)=16\); proof ระบุว่าไม่ใช้ Oler หรือ Wengerodt |

### E2. งานตรวจ P25-EQ ที่ทำในรอบนี้

1. แยก P25-UB ออกจาก P25-EQ เพื่อไม่ให้ใช้ค่า \(d_{25}\) แทน uniqueness โดยไม่มีเหตุผล
2. อ่าน NO99 ต้นฉบับในส่วน Introduction, Sections 2.1–2.5, Table 2–3, Conclusion และ Appendix
3. ใช้ screenshot ของหน้าที่มี Theorem 3, Table 3, Figure 5 และ Appendix ประกอบการตรวจ
4. ยืนยันว่า Table 3 ให้ \(T=75,112,674\), \(T'=136\) สำหรับ \(n=25\)
5. เปิดรายการ search data จากหน้า publication ของผู้เขียนเอง และอ่านไฟล์ 25 ซึ่งให้ optimal-combination rank/bitstring 136 รายการ; rank แรก/สุดท้ายสอดคล้องกับ Appendix และ footer 75112674 ตรงกับ T ใน Table 3
6. ยืนยันจาก Markót (2021) ว่ามีการจัดประเภท computer-assisted optimality proofs สำหรับ \(21\le n\le27\), ซึ่งครอบคลุม \(n=25\)
7. ปรับสถานะใน theorem dependency audit, README และ Literature Audit ให้ P25-EQ เป็น published computer-assisted proof basis แทนการพึ่ง Wengerodt เพียงแหล่งเดียว

**สิ่งที่ยังไม่ได้ทำ:** ยังไม่ได้ parse/ตรวจทุก bitstring ด้วยสคริปต์ของ P.A.R.A.M.Y, ยังไม่ได้เปิดเนื้อหา 25.dat, ยังไม่ได้ rerun 75,112,674 combinations และยังไม่ได้รับ Proceedings [17] ฉบับเต็ม

---

## Part F — ผลลัพธ์สุดท้ายที่รองรับได้ในปัจจุบัน

### F1. ผล exact ที่มีฐานหลักฐาน

| กรณี | ผลที่รองรับได้ | หลักฐาน |
|---|---|---|
| \(0<t\le1\) | \(N^*(t)=24\) | P25-EQ จาก NO99 + scaling + C24 |
| \(s>0,\ 0<r\le s\) | \(N^*(s,r)=24\) | parameter scaling + P25-EQ + scaled C24 |
| \(t=2\) | \(N^*(2)=16\) | V0.23 independent geometric proof |
| \(t=\sqrt8\) | \(N^*(t)=4\) | มีเพียงสี่มุมของ square ที่ยังอยู่ใน allowed domain |
| \(t>\sqrt8\) | \(N^*(t)=0\) | หลุมเปิดครอบคลุมสี่เหลี่ยมทั้งหมด |

### F2. ช่วงที่ยังมีเพียง lower/upper bounds

สถานะตาม V0.20 (โดย \(t\) คือ normalized hole radius):

| ช่วง t | Lower bound | Upper bound | สถานะ |
|---|---:|---:|---|
| \(1<t\le\sqrt2\) | 20 | 23 | ยังไม่ exact |
| \(\sqrt2<t<2\) | 16 | 23 | ยังไม่ exact |
| \(2<t<2.154\) | 12 | 17 | ยังไม่ exact |
| \(2.154\le t\le\sqrt5\) | 12 | 16 | ยังไม่ exact |
| \(\sqrt5<t<2.308\) | 4 | 16 | ยังไม่ exact |
| \(2.308\le t<2.407\) | 4 | 15 | ยังไม่ exact |
| \(2.407\le t<2.463\) | 4 | 14 | ยังไม่ exact |
| \(2.463\le t<2.516\) | 4 | 13 | ยังไม่ exact |
| \(2.516\le t<2.620\) | 4 | 12 | ยังไม่ exact |
| \(2.620\le t<2.666\) | 4 | 11 | ยังไม่ exact |
| \(2.666\le t<2.765\) | 4 | 10 | ยังไม่ exact |
| \(2.765\le t<2.809\) | 4 | 9 | ยังไม่ exact |
| \(2.809\le t<\sqrt8\) | 4 | 8 | ยังไม่ exact |

จุด \(t=2\) ใน V0.20 แสดง \(16\le N^*(2)\le17\), แต่ผลนี้ได้รับการปิดภายหลังโดย V0.23 เป็น exact 16. ไม่ควรนำผล V0.23 ย้อนกลับไปแก้ประวัติศาสตร์ของ V0.20; ให้รายงานว่า V0.23 supersedes the earlier open interval at \(t=2\).

ตัวเลข lower bounds ในช่วงที่ยังไม่ exact มาจากกริด subset หรือพยานที่สร้างไว้ ส่วน upper bounds มาจาก P25-EQ + augmentation certificates. ยังไม่ควรเรียกตัวเลขเหล่านี้ว่า optimum

### F3. ความหมายของผลวิจัย

ปัจจุบันโครงการมีผล exact สำหรับกรณีฐาน \(0<t\le1\), ครอบครัวพารามิเตอร์ \(0<r\le s\), กรณี \(t=2\), และ endpoints \(t=\sqrt8\) กับ \(t>\sqrt8\). สำหรับช่วงกลาง \(1<t<\sqrt8\) มีขอบเขตที่ดีขึ้นหลายช่วง แต่ยังไม่ปิดคำตอบทั้งหมด

คุณค่าของ P.A.R.A.M.Y ในปัจจุบันอยู่ที่:
- การกำหนดปัญหา continuous point packing with a central circular exclusion อย่างชัดเจน
- การสร้างและตรวจพยาน feasible แบบ exact
- การใช้ P25-EQ เป็น global rigidity theorem ที่เชื่อม square packing กับ central-hole exclusion
- การสร้าง augmentation lemma และ finite rational certificates เพื่อให้ขอบเขตบนที่ดีขึ้นตามรัศมีหลุม
- การพัฒนาข้อพิสูจน์เฉพาะโดเมน \(t=2\) ใน V0.23

อย่างไรก็ตามยังไม่ควรอ้างว่าเป็น first result หรือ novelty ที่ยืนยันแล้ว เพราะ literature audit เรื่อง packing with lacunae โดยเฉพาะ Oler (1966) และการค้นฐานข้อมูลอย่างเป็นระบบยังไม่เสร็จ

---

## Part G — ความคืบหน้าถัดไปและสิ่งที่ยังต้องทำ

### G1. Reproducibility ของ NO99

1. เก็บข้อมูล URL ต้นทางและสำเนา listing 25 ที่เข้าถึงได้ พร้อมระบุว่าเป็นข้อมูลจากหน้า search data ของผู้เขียน
2. พยายามดึง 25.dat จาก official Aalto directory และตรวจรูปแบบไฟล์ก่อนใช้งาน
3. ตรวจ 136 records จาก listing 25 ด้วยสคริปต์ของ P.A.R.A.M.Y: จำนวนรายการ, rank uniqueness/order, ความยาว bitstrings, จำนวน full tiles, และความสอดคล้องกับ \(T'=136\)
4. หา source/proceedings [17] ฉบับเต็มเพื่ออ่าน proof of correctness ของ Theorem 3
5. หากได้ซอฟต์แวร์/ข้อมูลครบ ให้ทำ reproduction plan แยกจาก published result และบันทึกเวลาประมวลผล สภาพแวดล้อม และ hashes

### G2. เอกสารรุ่นต่อไป

- สร้าง proof companion สำหรับช่วงพารามิเตอร์ทั้งหมด
- จัดทำ dependency register แยก P25-UB, P25-EQ, \(d_{26}<1/4\), V0.23 theorem, และ augmentation certificates
- เก็บทุก correction เป็นเอกสารหรือ version ใหม่ ห้ามเขียนทับ ZIP ประวัติศาสตร์
- ตรวจ Oler (1966) ฉบับเต็มก่อนสรุป novelty

### G3. สถานะปัจจุบันแบบสั้น

**ตอนนี้เรากำลังทำอะไร:** กำลังสร้างและตรวจฐานทฤษฎีบท P25-EQ เพื่อให้ข้อพิสูจน์ผล packing ในโดเมนที่มีหลุมวงกลมและ augmentation bounds ของ V0.17–V0.20 มีรากฐานอ้างอิงที่ตรวจสอบตามรอยได้

**สำคัญหรือไม่:** สำคัญมาก เพราะเป็น dependency ร่วมที่ทำให้ตัดการจัดวาง 25 จุดออกได้ และเป็นเหตุผลที่ขอบเขต augmentation ลดลงหนึ่งจุด

**ทำอะไรผ่านมาบ้าง:** ตรวจเอกสาร V0.17–V0.20, แยก P25-UB/P25-EQ, ตรวจ NO99 ต้นฉบับและ Theorem 3, Table 3, Appendix, Figure 5, พบหน้า official search-data ของผู้เขียน, เปิดรายการ 136 combinations และเชื่อมหลักฐานกับ V0.17–V0.20

**ผลสุดท้ายในปัจจุบัน:** P25-EQ มีฐานจาก published computer-assisted global proof ของ NO99 และเมื่อนำมาใช้กับ C24/scaling ได้ \(N^*(t)=24\) สำหรับ \(0<t\le1\) และ \(N^*(s,r)=24\) สำหรับ \(s>0,0<r\le s\). Augmentation bounds ของ V0.19–V0.20 มี theorem basis เดียวกันพร้อม exact finite certificates. โครงการยังไม่ได้ independently rerun การคำนวณ 75,112,674 combinations; และช่วง \(1<t<\sqrt8\) ส่วนใหญ่ยังเป็นเพียง lower/upper bounds ไม่ใช่คำตอบ exact

---

## บรรณานุกรมและแหล่งตรวจสอบ

1. Nurmela, K. J. & Östergård, P. R. J. (1999). “More Optimal Packings of Equal Circles in a Square.” *Discrete & Computational Geometry*, 22, 439–457. DOI: https://doi.org/10.1007/PL00009472. โดยเฉพาะ pp. 439–441 (นิยามและการ enumerate), pp. 448–449 (Theorem 3 และ Table 3), p. 451 (Figure 5), pp. 452–453 (Appendix/Figure 6).
2. Östergård, P. R. J., publication list: https://users.aalto.fi/~pat/patric_pub.html (ลิงก์ search data ของ NO99).
3. Author search-data directory: https://users.aalto.fi/~pat/old/square/
4. n=25 combination listing: https://users.aalto.fi/~pat/old/square/25
5. n=25 supplementary data file (listed in directory; contents not yet inspected): https://users.aalto.fi/~pat/old/square/25.dat
6. Nurmela, K. & Östergård, P. (1999). “Optimal packings of equal circles in a square.” In *Eighth Quadrennial International Conference on Graph Theory, Combinatorics, Algorithms and Applications*, New Issues Press, pp. 671–680. Aalto record: https://research.aalto.fi/en/publications/optimal-packings-of-equal-circles-in-a-square-3/
7. Markót, M. C. (2021). “Improved interval methods for solving circle packing problems in the unit square.” *Journal of Global Optimization*, 81, 773–803. DOI: https://doi.org/10.1007/s10898-021-01086-z.
8. Wengerodt, G. (1987). “Die dichteste Packung von 25 Kreisen in einem Quadrat.” *Annales Universitatis Scientiarum Budapestinensis de Rolando Eötvös Nominatae, Sectio Mathematica*, 30, 3–15. https://annalesm.elte.hu/annales30-1987/Annales_1987_T-XXX.pdf.


---

## บันทึกเพิ่มเติม 2026-12-03: verifier และการติดตามแหล่ง proof of correctness

สร้าง verifier สำหรับรายการ n=25 ที่ผู้เขียนเผยแพร่ในไฟล์ข้อความ `25` แล้ว โดยตีความ rank เป็น colex combinadic rank
\[
\operatorname{rank}(b)=\sum_{j=1}^{25}\binom{i_j}{j},
\]
เมื่อ \(i_j\) เป็นตำแหน่งแบบเริ่มนับจาก 0 ของบิต 1 ในสตริงยาว 36 บิต

ผลตรวจผ่านครบ 136/136 รายการ: ไม่มี rank ซ้ำ ไม่มี binary string ซ้ำ ทุกสตริงมี 36 บิตและน้ำหนัก 25 ทุก rank ตรงกับสูตร และรายการเรียงเพิ่มขึ้น ค่า footer 75,112,674 ตรงตามที่แสดงในหน้าต้นทาง การทดสอบเชิงลบด้วยการทำรายการซ้ำและการแก้ rank ให้ผิดจากบิตสตริงถูก verifier ปฏิเสธ

**ข้อจำกัด:** นี่เป็นเพียงการตรวจความสอดคล้องของระเบียน ไม่ใช่การตรวจว่ารายการ exhaustive และไม่ใช่การทำซ้ำการค้นหา 75,112,674 combinations

ไฟล์ `25.dat` มีอยู่ใน directory listing ขนาด 928 bytes แต่ยังเปิดอ่านเนื้อหาไม่ได้ ส่วน Proceedings [17] ยืนยันข้อมูลบรรณานุกรมได้แล้วว่าเป็นบทความ “Optimal packings of equal circles in a square” ใน *Combinatorics, Graph Theory, and Algorithms*, Vol. II, New Issues Press (1999), pp. 671–680. ต้นฉบับ proceedings ยังไม่ได้รับ จึงยังไม่ได้ตรวจ proof of correctness ที่ NO99 §2.5 (p. 447) อ้างถึง

รายละเอียด verifier, provenance, ความพยายามเข้าถึงแหล่งข้อมูล และเกณฑ์ก่อนเริ่ม reproduction แยกไว้ใน [NO99_N25_RECORD_AND_SOURCE_AUDIT_2026-12-03_TH.md](NO99_N25_RECORD_AND_SOURCE_AUDIT_2026-12-03_TH.md)


## บันทึกเพิ่มเติม: cross-check encoding ของ rank/string (2026-12-03)

ใน NO99 §3 หน้า 450 ผู้เขียนกำหนดลำดับบิตจากช่องล่างซ้ายไปตามแถว และกำหนด rank แบบ inverse lexicographic พร้อมตัวอย่างชัดเจนว่าในตาราง 3 × 3 สตริง `111101111` มี rank 4. สูตร combinadic ที่ verifier ใช้ให้ผลตรงกับตัวอย่างนี้ จึงมี source-grounded unit test เพิ่มใน `test_no99_rank.py`.

อย่างไรก็ตาม machine-extracted text ของ Appendix หน้า 456 แสดงคู่ n=25 เป็น rank `397525108` กับสตริงยาว 38 บิตและมีเลข 1 จำนวน 26 ตัว ขณะที่รายการต้นทาง `25` ให้ rank เดียวกันกับสตริง 36 บิตและมีเลข 1 จำนวน 25 ตัว. ยังไม่มีภาพสแกนที่ชัดพอเพื่อสรุปว่าเป็น OCR/text extraction artifact หรือ typo ในฉบับพิมพ์ จึงระบุเป็น unresolved discrepancy และห้ามถือว่าฝ่ายใดผิดก่อนตรวจภาพต้นฉบับหรือได้รับคำยืนยันจากผู้เขียน

การตรวจ verifier 136 รายการยังเป็นเพียง consistency check ของ snapshot ที่ถอดจากหน้า author-hosted text ไม่ใช่ byte-for-byte copy จากไฟล์ต้นทาง และไม่ใช่ reproduction ของ search 75,112,674 combinations.


อ่าน [NO99_NEXT_ACTION_PLAN_2026-12-03_TH.md](NO99_NEXT_ACTION_PLAN_2026-12-03_TH.md) สำหรับลำดับงานถัดไปและเงื่อนไขก่อนเริ่ม computational reproduction

## บันทึกเพิ่มเติม: inverse combinadic (unranking)

Verifier เพิ่มการถอด rank กลับเป็น binary string แล้ว เพื่อให้ตรวจสอบไป–กลับได้ ไม่ใช่ตรวจเฉพาะ string → rank. ทดสอบผ่านกับตัวอย่าง 3 × 3 ใน NO99 §3, ระเบียนแรกของ n=25 และกรณี rank นอกช่วงที่ต้องถูกปฏิเสธ. การทดสอบเฉพาะเหล่านี้ผ่านใน Python; การรัน end-to-end 136 รายการด้วยเวอร์ชันใหม่ยังต้องดำเนินการอีกครั้งกับไฟล์ต้นฉบับที่ดาวน์โหลดมาโดยตรง.


## Uploaded evidence update — 2026-12-04

หน้า 456 ที่ผู้ใช้ส่งมาแสดง binary string ของ n=25 เป็น `111011111011111011000000111011111011` ตรงกับรายการ `25` ยาว 36 บิต มีเลข 1 จำนวน 25 ตัว และ rank 397525108. ความคลาดเคลื่อน 38 บิตก่อนหน้าเกิดจาก PDF text extraction ไม่ใช่ข้อผิดพลาดที่เห็นในฉบับพิมพ์

ไฟล์ `25.dat.pac` ที่ผู้ใช้อัปโหลดมีเนื้อหา ASCII ขนาด 928 bytes: header 25 และพิกัด 25 จุด. ตรวจด้วย Fraction แบบ exact ครบ 300 คู่ ได้ชุดจุด 5×5 quarter-grid, ระยะห่างต่ำสุด 1/4 และมี 40 คู่ที่ระยะต่ำสุด. เมื่อใช้ความสัมพันธ์ของ NO99 จะได้วงกลมรัศมี 1/10 และระยะศูนย์กลางต่ำสุด 1/5. นี่เป็น constructive witness ที่ตรวจได้ แต่ยังไม่ใช่ global upper-bound proof หรือ computational reproduction.

ไฟล์ที่ผู้ใช้อัปโหลดมีขนาดเท่ากับ entry `25.dat` ใน directory ของผู้เขียน แต่ยังไม่ยืนยัน byte-for-byte identity. นอกจากนี้ยังไม่ยืนยัน formal crosswalk จากพิกัดไปยัง 36-bit tile combination เพราะต้องพิจารณาการนับจุดบน tile boundary และอ่าน Proceedings [17].

ดูรายงาน [NO99_N25_UPLOADED_SOURCE_AUDIT_2026-12-04_TH.md](NO99_N25_UPLOADED_SOURCE_AUDIT_2026-12-04_TH.md).


## D4 orbit reconstruction from uploaded coordinates — 2026-12-04

The user supplied a 928-byte ASCII coordinate file containing the full 5×5 quarter-grid witness. Exact rational checks confirm 25 distinct points in the unit square, minimum separation 1/4 over all 300 pairs, and the corresponding circle packing radius 1/10.

A full representative tile-assignment family can be reconstructed for the NO99 6×6 tiling:
- 9 boundary-ambiguous points (eight with two adjacent tile choices and the centre with four);
- 1024 total one-tile-per-point assignments;
- D4 fixed-assignment counts [1024, 0, 0, 0, 0, 0, 32, 32];
- Burnside orbit count (1024+32+32)/8 = 136.

The 136 canonical representatives, using minimum inverse-lex rank within each D4 orbit, match the 136 records in the stored author-hosted `25` listing exactly: no missing entries, no extras, and no rank mismatches. The lower-index/left-bottom representative produces the printed bit string `111011111011111011000000111011111011` and rank 397525108.

This structurally reconstructs the 136 surviving boundary-assignment family from the known packing. It does not reproduce the original elimination of 75,112,674 combinations or certify the proof-of-correctness of the Proceedings [17] method.

See [NO99_N25_BOUNDARY_ORBIT_RECONSTRUCTION_2026-12-04_TH.md](NO99_N25_BOUNDARY_ORBIT_RECONSTRUCTION_2026-12-04_TH.md) and [the exact verifier](verification/NO99_N25_RECORD_VERIFIER/verify_no99_n25_boundary_assignments.py).
