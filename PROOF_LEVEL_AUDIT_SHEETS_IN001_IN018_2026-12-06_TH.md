# P.A.R.A.M.Y / PAJAMY EXP-MATH-007
# Proof-Level Audit Sheets — IN-001 ถึง IN-018
วันที่จัดทำ: 6 ธันวาคม 2026
สถานะเอกสาร: First proof-level audit pass; ไม่ใช่ final proof edition

---

## 0. ขอบเขตและกติกาการตรวจ

เอกสารนี้ตรวจรายการ IN-001 ถึง IN-018 ตาม Theorem–Lemma Inventory รุ่น 2026-12-06 โดยใช้แม่แบบเดียวกันทุกข้อ:
1. ข้อความผลลัพธ์ฉบับเต็ม
2. นิยาม สัญลักษณ์ และสมมติฐาน
3. บทพิสูจน์ทีละขั้นและที่มาของอสมการ
4. เงื่อนไขที่อนุญาตให้ใช้ผล
5. ข้อจำกัดและกรณีที่ใช้ไม่ได้
6. โปรแกรม/ใบรับรอง exact ที่ใช้ตรวจ
7. แหล่งอ้างอิง รุ่นแรก และสถานะ retained / superseded / open

### 0.1 แบบจำลองมาตรฐาน

ให้
\[
Q=[0,4]^2,\qquad c=(2,2),\qquad
\Omega_t=Q\setminus B^\circ(c,t).
\]
โดย \(B^\circ(c,t)=\{x\in\mathbb R^2:\|x-c\|_2<t\}\) เป็นจานเปิดรัศมี \(t\) รอบจุดศูนย์กลาง \(c\). จุดบนเส้นรอบวงระยะ \(t\) ยังอยู่ในโดเมนที่อนุญาต

ชุดจุด \(S\subseteq\Omega_t\) เป็น feasible เมื่อจุดต่างกันทุกคู่มีระยะยุคลิดอย่างน้อย 1:
\[
\|p-q\|_2\ge1\qquad(p,q\in S,\ p\ne q).
\]
ให้ \(N^*(t)\) เป็นจำนวนจุดสูงสุดของชุด feasible ดังกล่าว

คำว่า “ใบรับรอง exact” หมายถึงข้อมูลจำกัดที่ตรวจซ้ำได้ด้วยจำนวนเต็ม/เศษส่วน/การนับแบบแน่นอน ไม่ได้หมายความว่าใบรับรองนั้นพิสูจน์ข้อความที่อยู่นอกขอบเขตของข้อมูลจำกัดนั้นได้ เช่น ใบรับรองบน finite grid ไม่ได้พิสูจน์ผลในโดเมนต่อเนื่อง

### 0.2 ความหมายของสถานะ

- **retained** — ผลลัพธ์ยังถูกต้องและควรเก็บไว้ โดยคงข้อจำกัดของมัน
- **superseded** — ผลเดิมยังมีคุณค่าทางประวัติศาสตร์/ยังอาจถูกต้อง แต่มีผลที่คมกว่าหรือวิธีพิสูจน์ที่เหมาะสมกว่าเข้ามาแทน
- **open** — ยังไม่ควรปิดการตรวจระดับบทพิสูจน์ เพราะมีรายละเอียดต้นฉบับ ใบรับรอง หรือสมมติฐานที่ยังต้องตรวจเพิ่ม; ไม่ได้แปลว่าผลลัพธ์ผิด

---

# IN-001 — C24 feasible witness

**รุ่นแรก:** V0.1  
**สถานะ:** **retained** — พยานขอบเขตล่างที่ใช้ต่อในผลหลักทั้งหมด  
**ประเภทหลักฐาน:** (A) การพิสูจน์จากโครงสร้างจำนวนเต็ม + (D) exact finite check

## 1. ข้อความผลลัพธ์ฉบับเต็ม

กำหนด
\[
G_{24}=\{(i,j):i,j\in\{0,1,2,3,4\}\}\setminus\{(2,2)\}.
\]
แล้ว \(G_{24}\) มี 24 จุด อยู่ใน Q, จุดทุกคู่มีระยะอย่างน้อย 1 และทุกจุดอยู่ห่างจาก \(c=(2,2)\) อย่างน้อย 1. ดังนั้น \(G_{24}\subseteq\Omega_t\) สำหรับ \(0<t\le1\), และ
\[
N^*(t)\ge24\qquad(0<t\le1).
\]

## 2. นิยามและสมมติฐาน

- \(i,j\) เป็นจำนวนเต็มในเซต \(\{0,1,2,3,4\}\)
- \(G_{24}\) คือกริดจำนวนเต็ม \(5\times5\) ที่ตัดจุดตรงกลางออกหนึ่งจุด
- \(c=(2,2)\) คือศูนย์กลางของสี่เหลี่ยมและหลุม
- ระยะระหว่างจุดใช้ Euclidean distance
- หลุมเป็นจานเปิด ดังนั้นจุดที่อยู่บนขอบหลุมไม่ถูกตัดออก

## 3. บทพิสูจน์ทีละขั้น

**ขั้นที่ 1 — นับจำนวนจุด**

กริด \(5\times5\) มี \(5\cdot5=25\) จุด เมื่อตัด \((2,2)\) ออกหนึ่งจุด เหลือ
\[
|G_{24}|=25-1=24.
\]

**ขั้นที่ 2 — ตรวจว่าอยู่ในสี่เหลี่ยม**

ทุกพิกัดมี \(0\le i,j\le4\) จึงได้ \(G_{24}\subseteq[0,4]^2=Q\).

**ขั้นที่ 3 — ตรวจระยะระหว่างจุดทุกคู่**

ให้ \(p=(i,j)\) และ \(q=(k,\ell)\) เป็นจุดต่างกันใน \(G_{24}\). เนื่องจากพิกัดเป็นจำนวนเต็มและ \(p\ne q\), อย่างน้อยหนึ่งใน \(i-k\) หรือ \(j-\ell\) เป็นจำนวนเต็มที่ไม่เป็นศูนย์ จึงมี
\[
(i-k)^2+(j-\ell)^2\ge1.
\]
เมื่อถอดรากที่สอง ได้
\[
\|p-q\|_2=\sqrt{(i-k)^2+(j-\ell)^2}\ge1.
\]

**ขั้นที่ 4 — ตรวจระยะจากศูนย์กลาง**

สำหรับ \(p=(i,j)\ne(2,2)\), อย่างน้อยหนึ่งใน \(i-2\), \(j-2\) เป็นจำนวนเต็มที่ไม่เป็นศูนย์ ดังนั้น
\[
\|p-c\|_2^2=(i-2)^2+(j-2)^2\ge1,
\]
จึง \(\|p-c\|_2\ge1\).

**ขั้นที่ 5 — ใช้เงื่อนไขหลุมเปิด**

เมื่อ \(0<t\le1\), ทุกจุดใน \(G_{24}\) มีระยะจาก \(c\) อย่างน้อย \(1\ge t\). จึงไม่มีจุดใดอยู่ใน \(B^\circ(c,t)\). จุดที่ระยะเท่ากับ \(t\) อยู่บนขอบและยังอนุญาต

ดังนั้น \(G_{24}\) เป็น feasible set จำนวน 24 จุด และ \(N^*(t)\ge24\).

## 4. เงื่อนไขที่อนุญาตให้ใช้

ใช้เป็น lower-bound witness เมื่อ \(0<t\le1\), ระยะห่างขั้นต่ำเท่ากับ 1, สี่เหลี่ยมคือ \([0,4]^2\), และหลุมเปิดอยู่ที่ศูนย์กลางเท่านั้น

## 5. ข้อจำกัด

- ไม่ได้พิสูจน์ว่าไม่มีชุด 25 จุดหรือมากกว่า; พิสูจน์เฉพาะว่าจัดวางได้อย่างน้อย 24 จุด
- ไม่เป็น witness ของ \(t>1\) เพราะจุดกริดที่อยู่ห่างจากศูนย์กลาง 1 จะเข้าไปอยู่ในหลุมเปิด
- การตรวจพยานนี้ไม่ต้องใช้ P25-EQ หรือ Oler

## 6. โปรแกรมหรือ exact certificate

**ใบรับรองทางคณิตศาสตร์:** รายการพิกัดจำนวนเต็ม 24 จุดตามนิยามข้างต้น

**การตรวจ exact ที่ต้องผ่าน:**
1. จำนวนจุดเท่ากับ 24 และไม่มีพิกัดซ้ำ
2. ทุกพิกัดอยู่ในช่วง [0,4]×[0,4]
3. ตรวจคู่ทั้งหมด \(\binom{24}{2}=276\) คู่ ด้วยระยะกำลังสองเป็นจำนวนเต็ม และต้องได้อย่างน้อย 1
4. ตรวจระยะกำลังสองจากศูนย์กลางของทั้ง 24 จุด ได้อย่างน้อย 1

เอกสาร V0.1 เก็บ certificate/CSV ที่ใช้เป็นแหล่งพิกัด; Proof Companion ระบุว่า **verify_v017.py** ตรวจ C24 ซ้ำในเส้นทาง V0.17 ด้วย ชื่อและ hash ของ verifier เฉพาะ V0.1 ยังต้องผูกกับไฟล์ใน ZIP ต้นฉบับก่อนปิด provenance audit

## 7. แหล่งอ้างอิงและรุ่นแรก

- รุ่นแรก: POND V0.1
- แหล่ง: README, certificate.json, และ candidate/certificate data ในแพ็กเกจ POND V0.1; รายการไฟล์ถูกบันทึกใน Theorem–Lemma Inventory
- ใช้ต่อใน V0.17 และผลฐาน \(N^*(t)=24\) เมื่อ \(0<t\le1\)

---

# IN-002 — Diameter-cover pigeonhole bound

**รุ่นแรก:** V0.1; ปรับปรุงใน V0.2  
**สถานะ:** **superseded** — valid historical upper bounds แต่ถูกขอบเขตที่คมกว่าทดแทน  
**ประเภทหลักฐาน:** (A) geometric pigeonhole proof + (D) finite cell certificate

## 1. ข้อความผลลัพธ์ฉบับเต็ม

สำหรับโดเมน \(Q=[0,4]^2\) และหลุมเปิดศูนย์กลางรัศมี \(t\ge1\):

- V0.1 แบ่ง Q เป็น \(8\times8=64\) ช่องสี่เหลี่ยมด้านเท่าด้านละ \(1/2\). ช่องตรงกลาง 4 ช่องอยู่ภายในหลุมรัศมี 1 ทั้งหมด จึงเหลือช่องที่ต้องพิจารณา 60 ช่อง; เส้นผ่านศูนย์กลางของแต่ละช่องมีค่าน้อยกว่า 1. ดังนั้น \(N^*(t)\le60\).
- V0.2 แบ่ง Q เป็น \(6\times6=36\) ช่องด้านละ \(2/3\). ตัดช่องตรงกลาง 4 ช่องที่อยู่ภายในหลุมรัศมี 1 ออก เหลือ 32 ช่อง; เส้นผ่านศูนย์กลางของแต่ละช่องมีค่าน้อยกว่า 1. ดังนั้น \(N^*(t)\le32\).

## 2. นิยามและสมมติฐาน

- partition คือการแบ่ง Q เป็นช่องที่ครอบคลุมทุกจุดโดยไม่ให้จุดใดตกหล่น; ขอบร่วมของช่องต้องกำหนดกติกาจัดเข้าช่องหนึ่งช่องเพื่อไม่ให้นับจุดซ้ำ
- diameter ของช่อง C คือ \(\sup\{\|x-y\|_2:x,y\in C\}\)
- \(t\ge1\) รับประกันว่าช่องกลางทั้งสี่ที่กล่าวถึงถูกตัดออกโดยหลุมเปิด
- ถ้า diameter ของช่องน้อยกว่า 1 จะมีจุด feasible ได้ไม่เกินหนึ่งจุดในช่องนั้น

## 3. บทพิสูจน์ทีละขั้น

### V0.1: 60 ช่อง

**ขั้นที่ 1 — สร้างกริดช่อง**

แบ่งแต่ละด้านยาว 4 เป็น 8 ช่วง ยาว \(1/2\). จึงได้ \(8^2=64\) ช่อง

**ขั้นที่ 2 — ช่องที่อยู่ในหลุม**

ศูนย์กลาง \(c=(2,2)\) เป็นมุมร่วมของช่องกลางสี่ช่อง แต่ละช่องมีจุดไกลที่สุดจาก c เป็นมุมที่มีความต่างพิกัด \(1/2\) ในทั้งสองแกน ดังนั้นระยะกำลังสองมากที่สุดคือ
\[
(1/2)^2+(1/2)^2=1/2<1.
\]
ทั้งสี่ช่องจึงอยู่ภายในจานเปิดรัศมี 1 และไม่มีจุด feasible อยู่ในช่องเหล่านั้น เมื่อ \(t\ge1\)

**ขั้นที่ 3 — เส้นผ่านศูนย์กลางช่องอื่น**

ช่องทุกช่องเป็นสี่เหลี่ยมด้านละ \(1/2\), จึงมี
\[
\operatorname{diam}(C)^2=(1/2)^2+(1/2)^2=1/2<1.
\]
ถ้ามีจุด feasible สองจุดในช่องเดียวกัน ระยะของทั้งคู่จะน้อยกว่า 1 ซึ่งขัดกับเงื่อนไขการจัดวาง ดังนั้นแต่ละช่องมีได้ไม่เกินหนึ่งจุด

**ขั้นที่ 4 — ใช้หลักรังนก**

เหลือ 64−4=60 ช่อง และมีได้ไม่เกินหนึ่งจุดต่อช่อง จึง \(N^*(t)\le60\).

### V0.2: 32 ช่อง

**ขั้นที่ 1 — สร้างกริดช่อง**

แบ่งแต่ละด้านเป็น 6 ช่วง ยาว \(4/6=2/3\), จึงมี 36 ช่อง

**ขั้นที่ 2 — ช่องกลางสี่ช่อง**

จุดมุมที่ไกลที่สุดจาก c ในแต่ละช่องกลางมีความต่างพิกัด \(2/3\) ทั้งสองแกน จึงมีระยะกำลังสอง
\[
(2/3)^2+(2/3)^2=8/9<1.
\]
ช่องกลางทั้งสี่อยู่ภายในหลุมรัศมี 1 และถูกตัดออกเมื่อ \(t\ge1\)

**ขั้นที่ 3 — เส้นผ่านศูนย์กลางของทุกช่อง**

ช่องด้านละ \(2/3\) จึงมี \(\operatorname{diam}(C)^2=8/9<1\). แต่ละช่องจึงมีจุด feasible ได้ไม่เกินหนึ่งจุด

**ขั้นที่ 4 — นับช่องที่เหลือ**
\[
36-4=32,
\]
ดังนั้น \(N^*(t)\le32\).

## 4. เงื่อนไขที่อนุญาตให้ใช้

- ใช้ข้อสรุป 60 และ 32 ได้เมื่อหลุมมีรัศมี \(t\ge1\)
- ใช้กับสี่เหลี่ยมด้าน 4 และ minimum separation 1
- หลัก pigeonhole ใช้ได้เมื่อช่องที่เหลือครอบคลุมจุด feasible ทั้งหมดและแต่ละช่องมี diameter <1 จริง

## 5. ข้อจำกัด

- ถ้า \(0<t<1\), ช่องกลางทั้งสี่อาจไม่ถูกหลุมตัดออกทั้งหมด จึงห้ามใช้จำนวน 60 หรือ 32 โดยไม่ปรับการนับ
- ขอบเขต 60 และ 32 ไม่ใช่ optimum; เป็นเพียง upper bound จาก partition
- ต่อมามี area/Oler bounds ที่คมกว่า และในบางช่วงมี exact results

## 6. โปรแกรมหรือ exact certificate

- V0.1: 8×8 cell partition, candidate/cover CSV และ certificate.json
- V0.2: 6×6 cell partition, 32-cell cover CSV และ certificate ที่บันทึกในแพ็กเกจ V0.2
- ตรวจ exact ได้จาก rational coordinates ของเส้นแบ่งช่อง; ค่าเส้นผ่านศูนย์กลางกำลังสองเป็น \(1/2\) หรือ \(8/9\) ตามลำดับ
- ยังไม่ยืนยันชื่อสคริปต์และ hash ของ verifier จากภายใน ZIP ทุกไฟล์ในรอบนี้; ไม่ระบุชื่อโปรแกรมที่ยังไม่ตรวจ

## 7. แหล่งอ้างอิงและรุ่นแรก

- รุ่นแรก: POND V0.1 (60 ช่อง)
- ปรับปรุง: POND V0.2 (32 ช่อง)
- แหล่งไฟล์: README, certificate, cover/candidate CSV ของทั้งสองแพ็กเกจ
- ถูกขอบเขต Oler \(N^*\le27\) ใน IN-005 ทำให้ด้อยกว่าในระดับ global upper bound

---

# IN-003 — Theorem AB-01: Area-packing upper bound

**รุ่นแรก:** V0.3  
**สถานะ:** **superseded** — ข้อสรุปยังถูกต้อง แต่ขอบเขต 30 ด้อยกว่า IN-005  
**ประเภทหลักฐาน:** (A) geometric area proof

## 1. ข้อความผลลัพธ์ฉบับเต็ม

ในโดเมน \(Q=[0,4]^2\setminus B^\circ(c,1)\) ถ้าชุด S มีระยะระหว่างจุดทุกคู่ไม่น้อยกว่า 1 แล้ว
\[
|S|\le30.
\]

## 2. นิยามและสมมติฐาน

- วางจานรัศมี \(1/2\) รอบจุดแต่ละจุด
- \(Q\oplus B(0,1/2)\) คือ parallel body ของสี่เหลี่ยม Q ที่ขยายออกระยะ \(1/2\) ทุกทิศ
- จุดศูนย์กลางของทุกจานอยู่ห่างจาก c อย่างน้อย 1
- จานใช้พื้นที่ \(\pi/4\) ต่อวง และ interiors ของจานไม่ทับกัน

## 3. บทพิสูจน์ทีละขั้น

**ขั้นที่ 1 — จานรอบจุดไม่ทับกันภายใน**

ถ้าจานรัศมี \(1/2\) สองวงมี interior ทับกัน จะมีจุดหนึ่งที่อยู่ห่างจากศูนย์กลางของแต่ละวงน้อยกว่า \(1/2\). จาก triangle inequality ระยะระหว่างศูนย์กลางทั้งสองจะน้อยกว่า 1 ซึ่งขัดกับ packing condition. ดังนั้น interiors ของจานทั้ง \(N=|S|\) วงไม่ทับกัน และพื้นที่รวมเท่ากับ
\[
N\cdot\pi(1/2)^2=N\pi/4.
\]

**ขั้นที่ 2 — จานทุกวงอยู่ใน parallel body**

จุดศูนย์กลางของจานอยู่ใน Q และรัศมีจานเท่ากับ \(1/2\). ดังนั้นจานทั้งหมดอยู่ใน \(Q\oplus B(0,1/2)\).

**ขั้นที่ 3 — คำนวณพื้นที่ parallel body**

ใช้สูตร Steiner สำหรับ convex body ในระนาบ:
\[
A(K\oplus B(0,r))=A(K)+rP(K)+\pi r^2.
\]
สำหรับสี่เหลี่ยม Q, มีพื้นที่ \(A(Q)=16\), เส้นรอบรูป \(P(Q)=16\), และ \(r=1/2\). จึงได้
\[
A(Q\oplus B(0,1/2))
=16+8+\pi/4.
\]

**ขั้นที่ 4 — จานรอบจุดหลบจานกลางรัศมี \(1/2\)**

ให้ x อยู่ในจานรอบจุด p, กล่าวคือ \(\|x-p\|_2\le1/2\). เพราะ p feasible,
\[
\|p-c\|_2\ge1.
\]
Reverse triangle inequality ให้
\[
\|x-c\|_2
\ge \|p-c\|_2-\|x-p\|_2
\ge1-\frac12=\frac12.
\]
ดังนั้นจานรอบจุดทุกวงไม่ตัดเข้าไปในจานเปิด \(B^\circ(c,1/2)\).

**ขั้นที่ 5 — หาพื้นที่ที่มีจานวางได้**

พื้นที่ของบริเวณที่จานทั้งหมดอยู่ภายในไม่เกิน
\[
(16+8+\pi/4)-\pi/4=24.
\]

**ขั้นที่ 6 — ใช้ความไม่ทับกันของจาน**
\[
N\pi/4\le24
\quad\Longrightarrow\quad
N\le\frac{96}{\pi}.
\]
จากทฤษฎีบทพื้นที่จานขยายได้ \(N\le96/\pi\). ต้นฉบับ V0.3 ใช้ขอบเขต \(\pi>31/10\), ซึ่งได้จากเส้นรอบรูปของ regular 12-gon ที่จารึกในวงกลมหน่วย:
\[
\pi>12\sin(15^\circ)=3(\sqrt6-\sqrt2)>\frac{31}{10}.
\]
สำหรับอสมการสุดท้าย: \(3(\sqrt6-\sqrt2)>31/10\) เทียบเท่ากับ \(\sqrt6-\sqrt2>31/30\); เมื่อยกกำลังสองและจัดรูป จะเทียบเท่ากับ \(6239/900>4\sqrt3\), และยกกำลังสองอีกครั้งได้ \(38,925,121>38,880,000\). ดังนั้น \(\pi>31/10>96/31\), เพราะ \(31^2=961>960=96\cdot10\). จึง \(96/\pi<31\). เพราะ N เป็นจำนวนเต็ม ได้ \(N\le30\).

## 4. เงื่อนไขที่อนุญาตให้ใช้

- square side 4, hole center c, hole radius อย่างน้อย 1
- minimum separation 1
- disk radius \(1/2\) รอบแต่ละจุด
- ใช้สูตร Steiner กับ square ซึ่งเป็น convex body

## 5. ข้อจำกัด

- ข้อสรุปนี้เป็น \(N\le30\), ไม่ใช่ exact optimum
- วิธีพื้นที่ใช้เฉพาะข้อมูลรวม จึงไม่ใช้โครงสร้างของจุดได้เต็มที่
- Oler bound ใน IN-005 ให้ \(N\le27\) จึงคมกว่า
- ห้ามนำข้อพิสูจน์นี้ไปขยายไปยังรูปทรงอื่นโดยไม่ตรวจพื้นที่ parallel body และบริเวณที่ถูกตัดออกใหม่

## 6. โปรแกรมหรือ exact certificate

ไม่จำเป็นต้องใช้โปรแกรมสำหรับแกนพิสูจน์นี้; เป็น analytic area argument. การตรวจซ้ำควรตรวจสูตร Steiner, การไม่ทับกันของ interiors, reverse triangle inequality และอสมการ \(96/\pi<31\). ยังไม่พบ exact computational certificate ที่จำเป็นต่อ theorem นี้

## 7. แหล่งอ้างอิงและรุ่นแรก

- รุ่นแรก: V0.3
- แหล่ง: PROOF_TH.md, Theorem AB-01 ในแพ็กเกจ V0.3
- ถูกแทนที่ในฐานะ upper bound หลักโดย IN-005 จาก Oler (1961)

---

# IN-004 — Finite-grid optimization records and q=16 exact certificate

**รุ่นแรก:** V0.4; พัฒนาใน V0.5–V0.7  
**สถานะ:** **retained** — ผลคำนวณที่ถูกต้องในขอบเขต finite grid เท่านั้น  
**ประเภทหลักฐาน:** (D) finite optimization / exact weighted clique-cover certificate

## 1. ข้อความผลลัพธ์ฉบับเต็ม

ให้ \(G_q\) เป็นชุด candidate points บนกริดตัวส่วน q ตามนิยามในแพ็กเกจ V0.4–V0.6 และสร้าง conflict graph โดยให้ candidate points สองจุดเชื่อมกันเมื่อไม่สามารถอยู่ร่วมกันใน packing ที่มี minimum separation 1 ได้ ผลที่บันทึกไว้คือ:

- q=8: มี candidate 896 จุดและ conflict pairs 58,032; HiGHS บันทึกสถานะ OPTIMAL, objective 24; จึงเป็นผล solver ของกริด q=8
- q=12: มี candidate 1,964 จุดและ conflict pairs 286,364; HiGHS บันทึก OPTIMAL, MIP gap 0 และ dual bound 24; จึงเป็นผล solver ของกริด q=12
- q=16: การค้นหา MILP แบบเต็มใน V0.4 ยัง INCONCLUSIVE; ต่อมา V0.6 ใช้ exact weighted midpoint-clique cover 644 cliques ให้ upper bound 24 และ witness 24 จุด จึงพิสูจน์ optimum เฉพาะกริด q=16


**ลำดับเหตุการณ์ที่ต้องแยก:** q=8 และ q=12 ได้สถานะ OPTIMAL จาก HiGHS บนกริดของตน; q=16 ใน V0.4 ยังเป็น INCONCLUSIVE เพราะการแก้ MILP ถูกหยุดก่อนมีสถานะสุดท้าย. ผล q=16 = 24 เกิดขึ้นภายหลังใน V0.6 จาก exact weighted clique-cover certificate ไม่ใช่จาก run q=16 ที่ถูกตัดกลางทางใน V0.4.

## 2. นิยามและสมมติฐาน

- finite grid \(G_q\): candidate points จำกัดที่ระบุในแพ็กเกจ q นั้น
- conflict graph: กราฟที่ vertex แทน candidate point; edge เชื่อมคู่ที่อยู่ร่วมกันไม่ได้
- clique: กลุ่ม vertex ที่ทุกคู่ขัดแย้งกัน จึงเลือกพร้อมกันได้ไม่เกินหนึ่ง vertex
- independent set: กลุ่ม vertex ที่ไม่มีคู่ใดขัดแย้งกัน จึงเป็น candidate packing
- weighted clique cover: การกำหนดน้ำหนักไม่ลบให้ clique constraints เพื่อรวมเป็น upper-bound certificate

## 3. บทพิสูจน์/ตรรกะของใบรับรองทีละขั้น

**ขั้นที่ 1 — lower bound บนกริด**

ใช้ C24 witness ซึ่งเป็น candidate ในกริดและมี 24 จุดที่ feasible. จึง finite-grid optimum \(\ge24\).

**ขั้นที่ 2 — clique inequality**

สำหรับแต่ละ clique C, ตัวแปรเลือกจุด \(x_v\in\{0,1\}\) ต้องเป็นไปตาม
\[
\sum_{v\in C}x_v\le1,
\]
เพราะ clique ทุก vertex ขัดแย้งกันเป็นคู่

**ขั้นที่ 3 — รวมข้อจำกัดแบบถ่วงน้ำหนักใน q=16**

ให้ \(\lambda_C\ge0\) เป็นน้ำหนักของ clique C. คูณ clique inequality ด้วย \(\lambda_C\) แล้วรวมทุก clique ได้
\[
\sum_v\left(\sum_{C\ni v}\lambda_C\right)x_v
\le\sum_C\lambda_C.
\]
certificate q=16 มี 644 cliques, น้ำหนักรวม 24 และ coverage coefficient ของ candidate vertex ทุกตัวไม่น้อยกว่า 1:
\[
\sum_{C\ni v}\lambda_C\ge1.
\]
เนื่องจาก \(x_v\ge0\), จึง
\[
\sum_vx_v
\le\sum_v\left(\sum_{C\ni v}\lambda_C\right)x_v
\le24.
\]
จึงได้ upper bound 24 บนกริด q=16.

**ขั้นที่ 4 — ประกบ lower และ upper bounds**

มี witness 24 จุด และ upper bound 24 จึง optimum บนกริด q=16 เท่ากับ 24. q=8 และ q=12 มีผล finite optimization ตาม solver records ที่เก็บในแพ็กเกจของรุ่นนั้น

## 4. เงื่อนไขที่อนุญาตให้ใช้

- ใช้ได้เฉพาะ candidate set \(G_q\) ที่ตรงกับไฟล์และนิยามในแพ็กเกจ
- q=16 ต้องตรวจครบทุก vertex, clique, weight และ coverage coefficient
- q=8/q=12 ต้องตรวจ model encoding, candidate set, solver status, optimality gap และ log ให้ตรงกับ run ที่อ้าง

## 5. ข้อจำกัด

- ไม่ได้พิสูจน์ว่า packing ในโดเมนต่อเนื่องมีได้ไม่เกิน 24
- จุดที่ไม่อยู่บน \(G_q\) ไม่อยู่ใน certificate โดยอัตโนมัติ
- V0.7 พบ rational point \((7/10,7/10)\) ที่ weighted coverage ต่ำกว่า 1 เมื่อทดลองขยาย certificate q=16 ไปใช้กับ continuous point; จึงยืนยันว่าไม่สามารถยก certificate เดิมเป็น continuous cover
- ห้ามเขียนว่า “พิสูจน์ \(N^*=24\) บนโดเมนจริง” จากผล q-grid เพียงอย่างเดียว

## 6. โปรแกรมหรือ exact certificate

- q=8/q=12: finite-grid MILP/solver records (`SEARCH_RUN_LOG.txt`, `GRID_SEARCH_AUDIT.json`, `GRID_SEARCH_LOG.txt`); ยังไม่มี stand-alone rational dual certificate ในแพ็กเกจที่ใช้แทน solver status ได้ จึงต้องอธิบายว่าเป็น solver-reported OPTIMAL records, not a separately replayed exact proof
- q=16: `exact_clique_cover_certificate_q16.json`, `verify_exact_certificate.py`, `exact_verification_result.json`, 644-clique weighted certificate และ witness; source checker ใช้ `Fraction` ไม่มี solver ใน verification stage
- V0.6 `verify_exact_certificate.py` ใช้ Python standard library และ `Fraction` ตรวจ 3,432 candidates, 644 weighted midpoint cliques, 101,936 memberships, minimum exact coverage 1, zero undercovered candidates, total exact weight 24 และ 24-point witness ที่ผ่าน 276 คู่; archived result JSON บันทึก PASS.
- V0.4 `EXECUTION_LOG.txt` และ refinement `GRID_SEARCH_LOG.txt` ระบุชัดว่า q=16 full MILP ยัง INCONCLUSIVE; ห้ามนำ log นั้นไปกล่าวว่า q16 ได้ optimum 24.
- V0.5: D4 symmetry, clique constraints และ spatial branching methods
- V0.7: FINITE_GRID_PROOF_Q16.md บันทึกการจำกัด scope และ rational counterexample ต่อการใช้แบบ continuous
- ชื่อและรุ่น solver ที่ใช้ใน q=8/q=12 ต้องยืนยันจาก package run logs ก่อน final reproducibility claim

## 7. แหล่งอ้างอิงและรุ่นแรก

- รุ่นแรก: V0.4
- พัฒนา: V0.5 (symmetry/clique/branch-and-bound), V0.6 (644-clique exact certificate), V0.7 (scope correction)
- สถานะของผล: exact บน finite grid เท่านั้น

---

# IN-005 — Continuous Oler upper bound \(N^*\le27\)

**รุ่นแรก:** V0.7; ตรวจสมมติฐานซ้ำใน V0.8–V0.10  
**สถานะ:** **retained** — global continuous upper bound ที่ยังถูกต้อง  
**ประเภทหลักฐาน:** (B) imported theorem + (C) project deduction

## 1. ข้อความผลลัพธ์ฉบับเต็ม

สำหรับ finite 1-separated set \(S\subseteq Q=[0,4]^2\), รวมถึงชุด feasible ใน \(\Omega_t\), มี
\[
|S|\le27.
\]
เมื่อนำ C24 มาใช้กับ \(0<t\le1\), ได้ \(24\le N^*(t)\le27\) ก่อนจะมี exact base theorem ใน IN-017.

## 2. นิยามและสมมติฐาน

- \(H=\operatorname{conv}(S)\) คือ convex hull ของ S
- \(A(H)\) คือพื้นที่ของ convex hull
- \(P(H)\) คือเส้นรอบรูปของ convex hull
- Oler inequality ที่นำเข้ามาใช้มีรูป
\[
|S|\le\frac{2}{\sqrt3}A(H)+\frac12P(H)+1
\]
ภายใต้ hypotheses ของ planar unit-distance packing theorem
- ถ้า S collinear ต้องแยกใช้ one-dimensional spacing bound แทนกรณี convex polygon

## 3. บทพิสูจน์ทีละขั้น

**ขั้นที่ 1 — ลดไปยัง convex hull**

เพราะ \(S\subseteq Q\) และ Q เป็น convex set จึง
\[
H=\operatorname{conv}(S)\subseteq Q.
\]

**ขั้นที่ 2 — จำกัดพื้นที่**

จาก \(H\subseteq Q\) และ area monotonicity,
\[
A(H)\le A(Q)=4\cdot4=16.
\]

**ขั้นที่ 3 — จำกัดเส้นรอบรูป**

สำหรับ convex set ที่อยู่ภายใน square Q, perimeter ไม่เกิน perimeter ของ Q:
\[
P(H)\le P(Q)=4+4+4+4=16.
\]
กรณี S มี hull เป็นเส้นตรงให้แยกต่างหาก; เนื่องจากความยาวแนวเส้นภายใน Q ไม่เกินเส้นทแยงมุม \(4\sqrt2\), จำนวนจุดที่ห่างกันอย่างน้อย 1 บนเส้นนั้นไม่เกิน \(\lfloor4\sqrt2\rfloor+1=6\), ซึ่งย่อมไม่เกิน 27.

**ขั้นที่ 4 — ใช้ Oler inequality ในกรณีไม่ collinear**

แทน \(A(H)\le16\), \(P(H)\le16\):
\[
|S|\le\frac{2}{\sqrt3}(16)+\frac12(16)+1
=\frac{32}{\sqrt3}+8+1
=\frac{32}{\sqrt3}+9.
\]

**ขั้นที่ 5 — แสดงว่าขอบเขตจริงน้อยกว่า 28**

ต้องการแสดง \(32/\sqrt3<19\). ทั้งสองข้างเป็นบวก จึงยกกำลังสองได้:
\[
\frac{1024}{3}<361
\quad\Longleftrightarrow\quad
1024<1083.
\]
อสมการหลังเป็นจริง ดังนั้น
\[
|S|<19+9=28.
\]
เพราะ \(|S|\) เป็นจำนวนเต็ม ได้ \(|S|\le27\).

## 4. เงื่อนไขที่อนุญาตให้ใช้

- จุดอยู่ใน square side 4
- minimum pairwise distance อย่างน้อย 1
- ใช้ Oler theorem เฉพาะเมื่อ hypotheses ของ theorem ตรงกับชุดจุดและ convex hull
- ต้องจัดการกรณี collinear แยกตามข้างต้น

## 5. ข้อจำกัด

- Oler bound นี้ไม่ใช้ตำแหน่ง/รัศมีของหลุมโดยตรง; ใช้เพียงว่า S อยู่ใน square
- ขอบเขต 27 ไม่ได้พิสูจน์ว่า optimum เท่ากับ 27
- หลัง IN-017 ปิดกรณี \(0<t\le1\) ด้วยคำตอบ 24, bound 27 ยังคงเป็น global bound ที่ถูกต้องแต่ไม่คมในช่วงฐานนั้น
- ห้ามนำ Oler (1966) “Packings with lacunae” มาอ้างเป็นฐานของอสมการนี้โดยไม่ได้อ่าน theorem ต้นฉบับ; dependency ที่ตรวจไว้คือ Oler (1961)

## 6. โปรแกรมหรือ exact certificate

- แกนหลักเป็น analytic deduction จาก Oler (1961); ไม่ต้องใช้โปรแกรม
- V0.10 THEOREM_AUDIT_OLER_1961_TH.md ตรวจ hypotheses และอสมการเลข
- โปรแกรมไม่สามารถแทนการตรวจว่า theorem ต้นฉบับมี hypotheses ตรงกับกรณีนี้ได้

## 7. แหล่งอ้างอิงและรุ่นแรก

- รุ่นแรกในโครงการ: V0.7 CONTINUOUS_BOUND_PROOF_TH.md
- ตรวจซ้ำ: V0.10 THEOREM_AUDIT_OLER_1961_TH.md
- แหล่งภายนอก: A. J. Oler (1961), ผลอสมการ packing ในระนาบ (รายละเอียดบรรณานุกรมเต็มให้ยึด EXT-01 ใน Inventory)

---

# IN-006 — Alternate continuous bounds 30 และ 32

**รุ่นแรก:** V0.8–V0.10  
**สถานะ:** **superseded** — เก็บเป็นเส้นทางประวัติศาสตร์และเปรียบเทียบวิธี  
**ประเภทหลักฐาน:** (A) geometric bound + (D) finite partition check

## 1. ข้อความผลลัพธ์ฉบับเต็ม

มีขอบเขตทางเลือกสองเส้นทาง:
- expanded-disk / integral-cover argument ให้ \(N^*\le30\)
- continuous 6×6 diameter cover ตัดช่องกลาง 4 ช่องออกและให้ \(N^*\le32\)

## 2. นิยามและสมมติฐาน

- ใช้โดเมน square side 4 และ minimum separation 1
- diameter cover ต้องครอบคลุมทุก feasible point และช่องหนึ่งมี diameter <1
- expanded-disk bound ต้องตรวจพื้นที่ของบริเวณขยายและส่วนที่หักออกอย่างถูกต้อง

## 3. บทพิสูจน์ทีละขั้น

**6×6 cover:** แบ่ง Q เป็น 36 ช่องด้านละ \(2/3\). ช่องทุกช่องมี diameter กำลังสอง \(8/9<1\), จึงมีได้ไม่เกินหนึ่งจุด. เมื่อ \(t\ge1\), ช่องกลางสี่ช่องอยู่ภายในหลุมรัศมี 1 จึงเหลือ 32 ช่อง และ \(N^*\le32\).

**expanded-disk / integral-cover:** ข้อสรุปที่บันทึกใน V0.8–V0.10 คือ \(N^*\le30\). อย่างไรก็ดี การปิด proof-level audit สำหรับสูตรพื้นที่และการรวม integral cover ต้องเทียบกับข้อความเต็มใน DOMAIN_DECOMPOSITION_AND_CERTIFICATES_TH.md และเอกสาร V0.10 อีกครั้ง; ในรอบนี้ไม่เติมรายละเอียดสูตรที่ยังไม่ได้อ่านจากต้นฉบับ

## 4. เงื่อนไขที่อนุญาตให้ใช้

- 6×6 bound: \(t\ge1\), square side 4 และ separation 1
- 30-bound: ใช้ได้เมื่อสมมติฐานและการนับพื้นที่ใน proof file ตรงกับ packing model

## 5. ข้อจำกัด

- ทั้งสองขอบเขตอ่อนกว่า Oler bound 27
- ไม่ใช่ exact optimum
- การคงเอกสารไว้มีประโยชน์ต่อการอธิบายว่าทำไมวิธี decomposition/covers รุ่นก่อนจึงไม่ใช่เส้นทางหลัก

## 6. โปรแกรมหรือ exact certificate

- 6×6: exact rational partition; 36 cells, 4 removed, 32 retained; diameter squared \(8/9\)
- 30-bound: ต้องตรวจ integral-cover tables/CSV และ proof derivation จาก ZIP V0.8/V0.10; ยังไม่ผูกชื่อ script หรือ hash ในเอกสารนี้

## 7. แหล่งอ้างอิงและรุ่นแรก

- V0.8 DOMAIN_DECOMPOSITION_AND_CERTIFICATES_TH.md
- V0.10 RESULTS_REPORT_TH.md
- ถูกแทนที่ในเชิงความคมโดย IN-005

---

# IN-007 — Annular C24 simplicial complex certificate

**รุ่นแรก:** V0.11  
**สถานะ:** **retained** — ตัวอย่าง exact สำหรับ C24 เท่านั้น  
**ประเภทหลักฐาน:** (A) combinatorial/geometric construction + (D) incidence ledger

## 1. ข้อความผลลัพธ์ฉบับเต็ม

จาก witness C24 สามารถสร้าง square-annulus simplicial complex \(K_{24}\) ที่มี
\[
V=24,\quad E=48,\quad F=24,\quad
\chi(K_{24})=V-E+F=0,
\]
พื้นที่รวมของ 2-simplexes \(A(K_{24})=12\), และ Folkman–Graham perimeter
\[
P(K_{24})=\sum_{e\in K_{24}^{(1)}}(2-\epsilon(e,K_{24}))|e|=24.
\]
โดย \(\epsilon(e,K)\) คือจำนวน 2-simplexes ที่มี edge e เป็นด้าน และ \(|e|\) คือความยาว edge

## 2. นิยามและสมมติฐาน

- simplicial complex ประกอบด้วย vertices, edges, triangles และ faces ของแต่ละ simplex
- V,E,F คือจำนวน vertex, edge, 2-simplex ตามลำดับ
- \(\chi=V-E+F\) คือ Euler characteristic ของ complex
- \(A(K)\) คือผลรวมพื้นที่ของ triangles ใน K
- \(P(K)\) คือ perimeter functional ตามนิยาม Folkman–Graham ไม่ใช่เส้นรอบรูปของ convex hull โดยทั่วไป

## 3. บทพิสูจน์ทีละขั้น

**ขั้นที่ 1 — สร้าง annular region**

ใช้ outer square \([0,4]^2\) และ inner square \([1,3]^2\). บริเวณระหว่างสอง square เป็น square annulus มีพื้นที่
\[
16-4=12.
\]

**ขั้นที่ 2 — นับ vertices**

ใช้ grid vertices ของ C24 ซึ่งมี 24 จุดหลังตัด \((2,2)\) ออก ดังนั้น \(V=24\).

**ขั้นที่ 3 — นับ edges และ triangles**

ใน triangulation ที่ใช้ใน V0.11 edge ledger ให้ \(E=48\) และ \(F=24\). ต้องอ้าง edge/triangle incidence ของ triangulation เฉพาะชุดนี้ ไม่อนุมานจำนวนดังกล่าวจาก Euler formula เพียงอย่างเดียว

**ขั้นที่ 4 — Euler characteristic**
\[
\chi=V-E+F=24-48+24=0.
\]

**ขั้นที่ 5 — คำนวณ Folkman–Graham perimeter**

ขอบของ annulus มี outer boundary length 16, inner boundary length 8. สำหรับ boundary edges แต่ละเส้นมี \(\epsilon=1\), จึง coefficient \(2-\epsilon=1\). สำหรับ internal edges ที่มี incident triangles สองชิ้น coefficient เป็น 0. ดังนั้น
\[
P=16+8=24.
\]

## 4. เงื่อนไขที่อนุญาตให้ใช้

- ใช้กับ complex และ edge incidence ของ C24 ชุดนี้
- ต้องยืนยันว่า triangles tile square annulus โดยไม่ overlap ภายใน และไม่มี support อยู่นอก annulus
- P ต้องคำนวณจาก incidence ไม่ใช่แทนด้วย perimeter ของวงกลมหรือ convex hull

## 5. ข้อจำกัด

- เป็น certificate ของ witness C24 ไม่ใช่ construction สำหรับ packing ทุกชุด
- ไม่พิสูจน์ว่า arbitrary feasible set มี annular complex, connected support หรือ \(\chi=0\)
- Folkman–Graham inequality ที่ประเมินกับ complex นี้ไม่กลายเป็น global upper bound ของทุก packing

## 6. โปรแกรมหรือ exact certificate

- ANNULAR_COMPLEX_C24_TH.md
- edge/triangle incidence table ของ V0.11; ต้องตรวจ edge IDs และ incidence ซ้ำเมื่อเปิด ZIP ต้นฉบับ
- exact count: V=24, E=48, F=24; boundary edge lengths 24 edges ยาวหนึ่งหน่วยรวม 24
- การตรวจ numerical area ไม่เพียงพอ; ใช้พิกัดจำนวนเต็มและพื้นที่สามเหลี่ยม exact

## 7. แหล่งอ้างอิงและรุ่นแรก

- รุ่นแรก: V0.11
- แหล่ง: ANNULAR_COMPLEX_C24_TH.md และ FOLKMAN_GRAHAM_AUDIT_TH.md
- ผลทฤษฎีบทภายนอกที่ใช้ในงานต่อ: Folkman–Graham (1969), ตาม EXT-02

---

# IN-008 — Proposition V12-UHC: Universal Hole-Aware Subcomplex

**รุ่นแรก:** V0.12  
**สถานะ:** **retained** — construction theorem; ไม่ให้ uniform bound ด้วยตัวเอง  
**ประเภทหลักฐาน:** (A) project construction theorem

## 1. ข้อความผลลัพธ์ฉบับเต็ม

ให้ \(S=\{p_1,\ldots,p_n\}\) เป็น finite packing ใน allowed domain และให้ T เป็น straight-line triangulation ของ \(H=\operatorname{conv}(S)\) ที่ใช้ vertices เท่ากับ S และไม่มี Steiner vertices. กำหนดให้เก็บ simplex \(\sigma\in T\) เมื่อ closed geometric realization \(|\sigma|\) ไม่ตัดกับ forbidden open disk \(B^\circ(c,r)\). เซตของ simplexes ที่เก็บไว้นี้เป็น finite simplicial subcomplex K ของ T, มี vertex set เท่ากับ S และ support อยู่ใน allowed domain

## 2. นิยามและสมมติฐาน

- S: finite set ของ packing vertices
- H=conv(S): convex hull
- T: straight-line triangulation ของ H ด้วย vertex set S
- \(|\sigma|\): closed geometric realization ของ simplex
- forbidden set: open disk \(B^\circ(c,r)\)
- support \(|K|\): union ของ realizations ของ simplexes ใน K
- subcomplex: ถ้า simplex อยู่ใน K แล้วทุก face ของ simplex นั้นต้องอยู่ใน K

## 3. บทพิสูจน์ทีละขั้น

**ขั้นที่ 1 — finite parent triangulation**

เพราะ S มีจำนวนจำกัด และ T เป็น triangulation ของ convex hull โดยไม่มี Steiner vertices, T มีจำนวน simplexes จำกัด

**ขั้นที่ 2 — นิยาม safe simplex**

เลือก simplex \(\sigma\) เมื่อ
\[
|\sigma|\cap B^\circ(c,r)=\varnothing.
\]
ใช้ closed realization เพื่อให้การตัดสินใจรวมกรณีขอบ/vertex อย่างชัดเจน

**ขั้นที่ 3 — closure under faces**

ถ้า \(\tau\) เป็น face ของ \(\sigma\), จะมี \(|\tau|\subseteq|\sigma|\). เมื่อ \(|\sigma|\) ไม่ตัด forbidden disk, \(|\tau|\) ก็ไม่ตัด forbidden disk เช่นกัน. ดังนั้นทุก face ของ simplex ที่เก็บไว้จะถูกเก็บด้วย

**ขั้นที่ 4 — ได้ subcomplex**

จากขั้นที่ 3, ชุด safe simplexes ปิดภายใต้การ taking faces จึงเป็น simplicial subcomplex ของ T

**ขั้นที่ 5 — vertex set เท่ากับ S**

ทุก \(p\in S\) เป็น feasible point อยู่ใน allowed domain และจึงไม่อยู่ใน forbidden open disk. 0-simplex \(\{p\}\) จึง safe และถูกเก็บไว้ทุกตัว. ไม่มี vertices อื่นเพราะ T ไม่มี Steiner vertices. ดังนั้น vertex set ของ K เท่ากับ S

**ขั้นที่ 6 — support อยู่ใน allowed domain**

ทุก simplex ที่เก็บมี closed realization ไม่ตัด forbidden disk และอยู่ใน H ซึ่งอยู่ใน Q เพราะ Q convex และ \(S\subseteq Q\). ดังนั้น support ของ K อยู่ใน \(Q\setminus B^\circ(c,r)=\Omega\).

## 4. เงื่อนไขที่อนุญาตให้ใช้

- S finite และอยู่ใน allowed domain
- parent triangulation เป็น straight-line triangulation ของ convex hull ใช้ vertices S ครบ
- ใช้ closed realization ใน safe-test
- ไม่มี Steiner vertices

## 5. ข้อจำกัด

- K อาจมีหลาย connected components
- K อาจมี isolated vertices หรือไม่มี 2-simplexes
- K ไม่จำเป็นต้องเป็น annulus และไม่รับประกัน \(\chi=0\)
- จึงยังไม่ให้ uniform bounds ของ A, P, หรือ \(\chi\) ที่คมพอสำหรับ global packing bound

## 6. โปรแกรมหรือ exact certificate

- V0.12 UNIVERSAL_HOLE_AWARE_CONSTRUCTION_TH.md
- FG_THEOREM_AUDIT_TH.md สำหรับตรวจว่า object ที่สร้างตรงกับ hypotheses ของ Folkman–Graham หรือไม่
- exact verifier ที่เหมาะสมต้องตรวจ simplex-face closure, safe/unsafe classification ด้วย rational geometry, vertex set equality และ support containment
- ชื่อ verifier และ input file hash ต้องยืนยันจาก ZIP V0.12 ก่อน final reproduction claim

## 7. แหล่งอ้างอิงและรุ่นแรก

- รุ่นแรก: V0.12
- แหล่ง: UNIVERSAL_HOLE_AWARE_CONSTRUCTION_TH.md, FG_THEOREM_AUDIT_TH.md

---

# IN-009 — Theorem V13-1: Pure Hole-Aware Complex

**รุ่นแรก:** V0.13  
**สถานะ:** **retained** — structural construction พร้อมข้อควรระวังด้านนิยามคำว่า pure  
**ประเภทหลักฐาน:** (A) project structural theorem

## 1. ข้อความผลลัพธ์ฉบับเต็ม

จาก parent straight-line triangulation T ของ \(H=\operatorname{conv}(S)\), สร้าง \(K_{\rm pure}(S,T)\) โดยเก็บ
1. singleton vertex ของทุกจุดใน S
2. safe triangles ซึ่ง closed realization ไม่ตัด forbidden open disk
3. faces ทุกมิติของ safe triangles เหล่านั้น

ไม่เก็บ parent edges ที่ไม่ได้เป็น face ของ safe triangle. ผลที่ได้เป็น finite simplicial subcomplex มี vertex set S, support อยู่ใน allowed domain และไม่มี dangling 1-simplex หรือ edge ที่ไม่มี incident 2-simplex

## 2. นิยามและสมมติฐาน

- safe triangle: triangle \(\Delta\) ที่ \(|\Delta|\cap B^\circ(c,r)=\varnothing\)
- dangling edge: edge e ที่ไม่มี 2-simplex ใดมี e เป็น face
- parent triangulation ใช้ vertices S และไม่มี Steiner vertices
- จุดทุกจุดใน S เป็น feasible จึง singleton ทุกตัว safe

## 3. บทพิสูจน์ทีละขั้น

**ขั้นที่ 1 — เลือก safe triangles**

ให้ \(\mathcal T_{\rm safe}\) เป็นเซตของ parent triangles ที่ closed realization ไม่ตัด open hole

**ขั้นที่ 2 — เก็บ faces ทั้งหมด**

ให้ K ประกอบด้วยทุก safe triangle, ทุก edge ที่เป็น face ของ safe triangle และทุก vertex ที่เป็น face ของ safe triangle รวมทั้ง singleton ของทุก \(p\in S\)

**ขั้นที่ 3 — subcomplex closure**

faces ของ safe triangle ถูกใส่ไว้ครบตามนิยาม และ faces ของ edge/vertex ก็มีอยู่แล้ว จึง K ปิดภายใต้การ taking faces และเป็น simplicial subcomplex

**ขั้นที่ 4 — vertex set**

ทุกจุดใน S ถูกใส่เป็น singleton โดยตรง และ parent T ไม่มี vertex อื่น จึง \(V(K)=S\)

**ขั้นที่ 5 — support containment**

safe triangle อยู่ใน H และหลบ forbidden disk. ทุก face อยู่ภายใน triangle เดิม. singleton ของ S ก็หลบ forbidden disk เพราะ S feasible. ดังนั้น support ของ K อยู่ใน allowed domain

**ขั้นที่ 6 — ไม่มี dangling edge**

ทุก edge ที่ K เก็บไว้ถูกเก็บเพราะเป็น face ของ safe triangle อย่างน้อยหนึ่งชิ้น จึงมี incident 2-simplex อย่างน้อยหนึ่งชิ้น. ไม่มี dangling edge

## 4. เงื่อนไขที่อนุญาตให้ใช้

ใช้ได้เมื่อ parent triangulation และ safe triangle classification ตรงตามข้อกำหนดข้างต้น และ S มี vertices อยู่ใน allowed domain

## 5. ข้อจำกัด

- การไม่มี dangling edge ไม่ได้แปลว่า K connected หรือเป็น annulus
- อาจมี isolated vertices ซึ่งไม่ได้เป็น face ของ triangle ใด
- คำว่า “pure” ในชื่อ theorem ต้องอธิบายเป็น convention ของโครงการว่า “ไม่มี dangling 1-simplex”; ตามนิยาม simplicial-complex purity แบบมิติเดียวกันทุก maximal simplex การมี isolated vertices ร่วมกับ 2-simplexes อาจทำให้ไม่ pure ในความหมายมาตรฐานเคร่งครัด
- ห้ามใช้ theorem นี้เพื่อสรุป \(\chi=0\) หรือ perimeter bound แบบ annular โดยไม่มี lemma เพิ่ม

## 6. โปรแกรมหรือ exact certificate

- V0.13 UNIFORM_APCHI_CONTROL_TH.md, verify_uniform_bounds.py และ verify_pure_complex.py (ใช้ Fraction; member SHA-1 อยู่ใน provenance report), Theorem V13-1
- COUNTEREXAMPLES_AND_TOPOLOGY_TH.md สำหรับกรณีที่ topology ไม่เป็น annulus
- exact verifier ควรตรวจว่าแต่ละ edge ที่เก็บมี safe triangle incident อย่างน้อยหนึ่งชิ้น, ตรวจ closure และตรวจ isolated vertices แยกต่างหาก
- ยังต้องยืนยันชื่อสคริปต์/ไฟล์ผลตรวจจาก ZIP V0.13 ก่อนระบุเป็น reproduced computation

## 7. แหล่งอ้างอิงและรุ่นแรก

- รุ่นแรก: V0.13
- แหล่ง: UNIFORM_APCHI_CONTROL_TH.md, Theorem V13-1; COUNTEREXAMPLES_AND_TOPOLOGY_TH.md

---

# IN-010 — Dangling-edge deletion lemma

**รุ่นแรก:** V0.13  
**สถานะ:** **retained** — exact local identity  
**ประเภทหลักฐาน:** (A) project lemma

## 1. ข้อความผลลัพธ์ฉบับเต็ม

ให้ K เป็น finite planar simplicial complex ที่ vertices เป็น packing points ระยะห่างกันอย่างน้อย 1. ถ้า edge e มีจำนวน incident 2-simplex เท่ากับศูนย์:
\[
\epsilon(e,K)=0,
\]
เมื่อลบ e ออกโดยคง vertices และ triangles ไว้ จะได้
\[
\Delta P=-2|e|,\qquad \Delta\chi=+1,
\]
และ
\[
\Delta\left(\frac12P+\chi\right)=1-|e|\le0.
\]

## 2. นิยามและสมมติฐาน

Folkman–Graham perimeter กำหนดโดย
\[
P(K)=\sum_{e\in K^{(1)}}(2-\epsilon(e,K))|e|.
\]
โดย
- \(K^{(1)}\) คือ edge set ของ K
- \(\epsilon(e,K)\) คือจำนวน triangles ที่มี e เป็น face
- \(|e|\) คือความยาว Euclidean ของ edge
- Euler characteristic คือ \(\chi(K)=V-E+F\)
- endpoints ของ e เป็น vertices ต่างกันใน packing

## 3. บทพิสูจน์ทีละขั้น

**ขั้นที่ 1 — ผลต่อ P**

เมื่อ \(\epsilon(e,K)=0\), edge e มีส่วนในผลรวมเดิมเท่ากับ
\[
(2-0)|e|=2|e|.
\]
ลบ e ออกและคง triangles ไว้ ทำให้ไม่มีการเปลี่ยนแปลง contribution ของ edges อื่น จึง
\[
P(K\setminus\{e\})=P(K)-2|e|,
\]
หรือ \(\Delta P=-2|e|\).

**ขั้นที่ 2 — ผลต่อ Euler characteristic**

V และ F ไม่เปลี่ยน แต่ E ลดลงหนึ่ง:
\[
\chi'=V-(E-1)+F=\chi+1.
\]
ดังนั้น \(\Delta\chi=+1\).

**ขั้นที่ 3 — รวมสองผล**
\[
\Delta(P/2+\chi)
=\frac12(-2|e|)+1
=1-|e|.
\]

**ขั้นที่ 4 — ใช้ packing condition**

ปลายทั้งสองของ e เป็นจุดต่างกันใน packing จึงมีระยะอย่างน้อย 1:
\[
|e|\ge1.
\]
ดังนั้น \(1-|e|\le0\). การลบ dangling edge จึงไม่เพิ่มค่า \(P/2+\chi\).

## 4. เงื่อนไขที่อนุญาตให้ใช้

- edge e ต้องมี incident 2-simplex เท่ากับศูนย์
- การลบ e ต้องคง vertices และ triangles ไว้
- endpoints เป็น distinct packing vertices ที่ห่างกันอย่างน้อย 1
- นิยาม P ต้องเป็น Folkman–Graham perimeter ตามสูตรข้างต้น

## 5. ข้อจำกัด

- lemma นี้ไม่กล่าวถึงการลบ edge ที่มี incident triangle
- ไม่ได้พิสูจน์ว่าการลบ edge ทุกชนิดคง subcomplex หรือ topology ตามต้องการ
- เป็น identity เฉพาะ local operation ไม่ใช่ global packing upper bound ด้วยตัวเอง

## 6. โปรแกรมหรือ exact certificate

ไม่ต้องใช้โปรแกรมสำหรับ proof; ตรวจด้วย symbolic algebra ได้โดยตรง. Test ที่เหมาะสมคือเลือก edge ยาวเป็น rational/square-root exact และตรวจค่า \(\Delta P,\Delta\chi\) ก่อน–หลังการลบ. หลักฐานเชิงเอกสารอยู่ใน V0.13 UNIFORM_APCHI_CONTROL_TH.md และ COUNTEREXAMPLES_AND_TOPOLOGY_TH.md

## 7. แหล่งอ้างอิงและรุ่นแรก

- รุ่นแรก: V0.13
- แหล่ง: UNIFORM_APCHI_CONTROL_TH.md; COUNTEREXAMPLES_AND_TOPOLOGY_TH.md

---

# IN-011 — Uniform triangulation counts and perimeter controls

**รุ่นแรก:** V0.13; ปรับ decomposition ใน V0.14  
**สถานะ:** **retained** — เป็น coarse structural inequalities ที่ต้องใช้ภายใต้เงื่อนไขชัดเจน  
**ประเภทหลักฐาน:** (A) planar triangulation identities + (A) geometric estimates

## 1. ข้อความผลลัพธ์ฉบับเต็ม

ให้ T เป็น straight-line triangulation ของ convex hull ของ n จุด โดยมี h vertices บน convex-hull boundary และไม่มี Steiner vertices. ถ้า T เป็น triangulation ของ convex polygonal point set ตามปกติ จะมี
\[
E_T=3n-h-3,\qquad E_{\rm int}=3n-2h-3.
\]
สำหรับ pure hole-aware complex ที่ไม่มี dangling edge มี coarse controls:
\[
A(K)\le16-\pi,\qquad
P(K)\le4\sqrt2(3n-6),\qquad
\chi(K)\le n.
\]
V0.14 ปรับ perimeter estimate เป็น
\[
P(K)\le16+4\sqrt2(3n-2h-3).
\]

## 2. นิยามและสมมติฐาน

- n: จำนวน vertices ทั้งหมด
- h: จำนวน boundary-chain vertices ของ triangulation รวมจุด collinear ที่อยู่บนด้าน convex hull; V0.14 นิยามเช่นนี้ไว้โดยตรง
- \(E_T\): จำนวน edges ใน parent triangulation
- \(E_{\rm int}=E_T-h\): จำนวน internal edges เมื่อ boundary edges มี h เส้น
- K: safe/pure subcomplex ของ T
- ทุก parent edge มีความยาวไม่เกินเส้นทแยงมุมสี่เหลี่ยม \(4\sqrt2\)
- support ของ triangles ใน K อยู่ใน Q และหลบ open disk รัศมี 1
- ทุก edge ที่ถูกเก็บใน K มี incident triangle อย่างน้อยหนึ่งชิ้น

## 3. บทพิสูจน์ทีละขั้น

### 3.1 สูตรนับ edges

ใน triangulation ของ convex polygonal point set, ให้ F เป็นจำนวน triangles. Euler formula สำหรับ triangulated disk ให้
\[
n-E_T+F=1.
\]
นับ incidences ระหว่าง triangle กับ edge: internal edge ถูกนับสองครั้ง ส่วน boundary edge ถูกนับหนึ่งครั้ง. มี boundary edges h เส้น จึง
\[
3F=2E_T-h.
\]
จาก Euler ได้ \(F=1-n+E_T\). แทนลงในสมการ incidence:
\[
3(1-n+E_T)=2E_T-h.
\]
จัดรูป:
\[
3-3n+3E_T=2E_T-h,
\]
จึง
\[
E_T=3n-h-3.
\]
ลบ boundary edges h เส้น:
\[
E_{\rm int}=E_T-h=3n-2h-3.
\]

### 3.2 Area bound

ทุก safe triangle อยู่ใน Q และไม่ตัด forbidden open disk \(B^\circ(c,1)\). พื้นที่รวมของ triangles จึงไม่เกินพื้นที่ของ Q ที่อยู่นอก open unit disk:
\[
A(K)\le A(Q)-\pi=16-\pi.
\]
การแตะเส้นวงกลมไม่เปลี่ยนพื้นที่ จึงไม่กระทบอสมการนี้

### 3.3 Euler characteristic bound

ให้ E และ F เป็นจำนวน edges และ triangles ใน K. เพราะไม่มี dangling edge ทุก edge มี incident triangle อย่างน้อยหนึ่งชิ้น และใน planar simplicial complex edge หนึ่งมี incident triangles ได้ไม่เกินสองชิ้น:
\[
3F=\sum_e\epsilon(e,K)\le2E.
\]
ดังนั้น \(F\le2E/3\). เมื่อ \(\chi=n-E+F\),
\[
\chi\le n-E+\frac{2E}{3}=n-\frac E3\le n.
\]

### 3.4 Perimeter bound แบบ V0.13

ไม่มี dangling edge จึง \(\epsilon(e,K)\ge1\). สำหรับ edge ที่อยู่ใน K, coefficient \(2-\epsilon(e,K)\) มีค่า 0 หรือ 1. ดังนั้น
\[
P(K)\le\sum_{e\in K^{(1)}}|e|
\le\sum_{e\in T^{(1)}}|e|.
\]
มี \(E_T=3n-h-3\le3n-6\), เพราะ convex polygon มี h อย่างน้อย 3. แต่ละ edge ยาวไม่เกินเส้นทแยงมุมของ Q คือ
\[
\sqrt{4^2+4^2}=4\sqrt2.
\]
จึง
\[
P(K)\le4\sqrt2 E_T\le4\sqrt2(3n-6).
\]

### 3.5 Perimeter bound แบบ V0.14

แยก P เป็น outer boundary contribution และ internal/cut contribution. outer boundary contribution ไม่เกิน perimeter ของ Q ซึ่งเท่ากับ 16. มี internal parent edges ไม่เกิน \(E_{\rm int}=3n-2h-3\), แต่ละเส้นยาวไม่เกิน \(4\sqrt2\), และ contribution ของแต่ละเส้นไม่เกินความยาวเส้นนั้น. ดังนั้น
\[
P(K)\le16+4\sqrt2(3n-2h-3).
\]

## 4. เงื่อนไขที่อนุญาตให้ใช้

- T เป็น triangulation ของ convex hull โดยไม่มี Steiner vertices
- h ต้องนับ boundary-chain vertices ทุกตัว รวมจุด collinear บนขอบ; เมื่อกำหนดเช่นนี้ สูตร edge count ใช้ได้ตาม Euler และ triangle-edge incidence
- K ต้องไม่มี dangling edges สำหรับ perimeter inequalities และ Euler bound ที่ใช้ \(3F\le2E\)
- safe triangles ต้องหลบ open disk รัศมี 1
- ใช้ maximum edge length \(4\sqrt2\) ได้เพราะ parent hull อยู่ใน Q

## 5. ข้อจำกัด

- เป็น bounds หยาบและไม่เพียงพอจะปรับ Oler upper bound 27 ให้คมขึ้นตามการวิเคราะห์ V0.13–V0.14
- \(A,P,\chi\) ที่ถูกควบคุมแยกกันอาจไม่เกิด equality พร้อมกัน
- สูตรไม่ได้รับประกันว่า K connected, annular หรือ \(\chi=0\)
- ข้อจำกัดนี้ปิดแล้วสำหรับ V0.14 เพราะต้นฉบับกำหนด h เป็นจำนวน boundary-chain vertices รวมจุด collinear; กรณี collinear ของชุด S ทั้งชุดยังต้องใช้ one-dimensional branch

## 6. โปรแกรมหรือ exact certificate

- V0.13: `UNIFORM_APCHI_CONTROL_TH.md`, `verify_uniform_bounds.py` และ `verify_pure_complex.py`; ทั้งสอง verifier ใช้ `Fraction` สำหรับ rational checks. Git blob SHA-1: `verify_uniform_bounds.py` = `618d804ea23147eafe19530bdf5831a85280fc0d`; `verify_pure_complex.py` = `044e93b4b8b28e28aae3d68c9255a73c748260ae`.
- V0.14 UNIFORM_BOUNDARY_CONTROL_TH.md ยืนยัน convention ของ h ว่านับ boundary-chain vertices รวม collinear boundary points
- V0.13 parent/pure-complex example files มีข้อมูล vertices.csv, parent_triangles.csv, pure_complex/triangles.csv และ pure_complex/edges.csv สำหรับ C24; ตรวจ exact incidence จากข้อมูลเหล่านี้ได้
- V0.14 boundary checker และ source member hashes ถูกบันทึกใน provenance report; ในรอบนี้ตรวจ source และไฟล์ แต่ไม่ได้ execute Python checker ใหม่

## 7. แหล่งอ้างอิงและรุ่นแรก

- รุ่นแรก: V0.13
- ปรับปรุง: V0.14
- แหล่ง: UNIFORM_APCHI_CONTROL_TH.md, UNIFORM_BOUNDARY_CONTROL_TH.md

---

# IN-012 — Boundary decomposition and cut-perimeter counterexample

**รุ่นแรก:** V0.14  
**สถานะ:** **retained** — negative result/counterexample ที่ตรวจจาก edge ledger แบบ exact  
**ประเภทหลักฐาน:** (A) exact geometric counterexample + (D) edge ledger

## 1. ข้อความผลลัพธ์ฉบับเต็ม

สำหรับ annular C24 complex ใน V0.14, แยก Folkman–Graham perimeter เป็น outer-boundary และ pond-cut contributions:
\[
P=P_{\rm outer}+P_{\rm cut}.
\]
สำหรับ C24:
\[
P_{\rm outer}=16,\qquad P_{\rm cut}=8,\qquad P=24.
\]
ดังนั้น conjecture ว่า pond-cut contribution ของทุก complex ต้องไม่เกิน \(2\pi\) เป็นเท็จ เพราะ \(8>44/7>2\pi\) จาก Archimedes' bound \(\pi<22/7\).

## 2. นิยามและสมมติฐาน

- \(P_{\rm outer}\): contribution ของขอบนอกของ complex
- \(P_{\rm cut}\): contribution ของขอบที่เกิดจากการตัดบริเวณหลุม
- contributions คำนวณจาก edge incidence ตาม Folkman–Graham perimeter
- ตัวอย่างนี้ผูกกับ C24 complex ของ V0.11/V0.14

## 3. บทพิสูจน์ทีละขั้น

**ขั้นที่ 1 — outer boundary**

ขอบนอกเป็นสี่เหลี่ยมด้าน 4 จึงมี perimeter \(4+4+4+4=16\). ขอบนอกแต่ละ edge มี incident triangle หนึ่งชิ้น จึงมี coefficient \(2-1=1\). ดังนั้น \(P_{\rm outer}=16\).

**ขั้นที่ 2 — pond-cut boundary**

ขอบด้านในของ annular complex เป็น inner square ด้าน 2 จึงมี perimeter \(2+2+2+2=8\). แต่ละ cut edge มี incident triangle หนึ่งชิ้น จึง coefficient 1. ดังนั้น \(P_{\rm cut}=8\).

**ขั้นที่ 3 — รวม**
\[
P=16+8=24.
\]

**ขั้นที่ 4 — หักล้าง conjecture**

จาก Archimedes' bound \(\pi<22/7\): \(2\pi<44/7<8=P_{\rm cut}\). เพียง counterexample เดียวก็หักล้างข้อความ universal \(P_{\rm cut}\le2\pi\) ได้

## 4. เงื่อนไขที่อนุญาตให้ใช้

ใช้เพื่อหักล้าง conjecture \(P_{\rm cut}\le2\pi\) และอธิบาย decomposition ของ C24 complex เท่านั้น

## 5. ข้อจำกัด

- ไม่ได้แปลว่าทุก packing มี cut perimeter เท่ากับ 8
- ไม่ได้พิสูจน์ lower bound 8 สำหรับ packing ใด ๆ โดยทั่วไป
- ไม่ได้ให้ global upper bound สำหรับ \(N^*(t)\)
- ขอบเขตนี้เป็น counterexample ต่อ conjecture เฉพาะ ไม่ใช่ข้อสรุปว่า perimeter method ทั้งหมดใช้ไม่ได้

## 6. โปรแกรมหรือ exact certificate

- BOUNDARY_EDGE_DECOMPOSITION_TH.md
- edge_ledger_C24.csv
- verify_boundary_certificate_v014.py ใช้ Fraction ตรวจ C24 witness 24 จุด/276 คู่, parent 30 triangles/53 edges/area 16, safe/unsafe split 24/6, pure complex 24 triangles/48 edges/A=12/chi=0 และ edge classification 16 outer/8 cut/24 interior
- ผลรวมเป็น integer exact: outer 16, cut 8, total 24; checker SHA-1 60b4ad7008640e4e8f05a42691869be52178c006; edge-ledger SHA-1 688cfd9925d5d3a1adccea3c3671b278bdbd192d

## 7. แหล่งอ้างอิงและรุ่นแรก

- รุ่นแรก: V0.14
- แหล่ง: BOUNDARY_EDGE_DECOMPOSITION_TH.md, UNIFORM_BOUNDARY_CONTROL_TH.md, edge_ledger_C24.csv

---

# IN-013 — One-edge-flip local minimum and shortest separating cycle

**รุ่นแรก:** V0.15  
**สถานะ:** **retained** — finite/local structural results; source and certificate provenance closed  
**ประเภทหลักฐาน:** (D) finite local-neighborhood audit + (A/D) cycle argument/certificate

## 1. ข้อความผลลัพธ์ฉบับเต็ม

มีผลสองข้อที่ต้องแยกจากกัน:

**(i) One-edge-flip local result.** เมื่อตรวจ valid one-edge-flip neighborhood ของ parent triangulation ที่ใช้กับ C24 พบ triangulations 26 แบบที่ให้ certificate value เท่าเดิม และ 3 แบบที่ให้ค่าแย่กว่า ไม่มี neighbor ที่ตรวจใน neighborhood นี้ให้ค่าดีกว่า จึงเป็น non-strict local minimum ใน neighborhood ที่กำหนด

**(ii) Shortest separating cycle.** ในกราฟ polygonal cycles ที่ใช้ vertices จาก C24 ตาม admissibility definition ของ V0.15 และล้อม central disk, ความยาว cycle ต่ำสุดเท่ากับ 8

## 2. นิยามและสมมติฐาน

- edge flip: แทน diagonal ของ quadrilateral ที่ triangulated อยู่ด้วย diagonal อีกเส้น หากเส้นใหม่นั้นทำให้ได้ valid triangulation
- one-edge-flip neighborhood: triangulations ที่เข้าถึงได้ด้วยการ flip เพียงหนึ่งครั้งจาก triangulation ตั้งต้น
- certificate value: objective quantity ที่เอกสาร V0.15 ใช้เปรียบเทียบ triangulation
- separating cycle: simple polygonal cycle จาก candidate vertices ที่ล้อม central disk ตามนิยามใน proof file

## 3. บทพิสูจน์/การตรวจทีละขั้น

**ขั้นที่ 1 — กำหนด triangulation ตั้งต้นและ objective**

ใช้ parent triangulation ของ C24 และ objective/certificate ตาม TRIANGULATION_LOCAL_OPTIMUM_TH.md. การเปรียบเทียบต้องใช้ค่าเดียวกันในทุก neighbor

**ขั้นที่ 2 — สร้าง one-flip neighborhood**

แจกแจง edge ที่ flip ได้และสร้าง triangulation ใหม่ทุกแบบที่เป็น valid. ต้องตัด flip ที่ให้เส้นทับ edge เดิมหรือไม่เป็น planar triangulation ออก

**ขั้นที่ 3 — ตรวจทุก neighbor**

ตรวจ legal flips ได้ 29 แบบ: 26 neighbors มี objective signature เท่าเดิม, 3 แบบมี A=23/2, P=24+√2, chi=0 และไม่มี improving neighbor. ความต่างของ objective เท่ากับ √2/2−1/√3>0 เพราะ 1/2>1/3 หลังยกกำลังสอง. จึงเป็น local minimum แบบไม่ strict ใน one-flip neighborhood นี้เท่านั้น

**ขั้นที่ 4 — ตรวจ separating cycles**

source core.py ลด separator เป็น convex cycle ได้เพราะ convexification ไม่เพิ่ม perimeter, จัด C24 vertices ตาม polar angle, ใช้ directed edges ที่ cross product เป็นบวกและ segment distance squared อย่างน้อย 1 แล้วคำนวณ shortest path บน cyclic DAG. มี eligible directed edges 160 เส้น; ใช้ rational lower weight floor(10^9 sqrt(|e|^2))/10^9 และ exhaustive DP ได้ lower bound 8

**ขั้นที่ 5 — เปรียบเทียบ cycle ที่สั้นที่สุด**

ใบรับรองของ V0.15 รายงาน shortest separating polygonal cycle length เท่ากับ 8. การตรวจนี้จำกัดอยู่กับ candidate vertices และเงื่อนไข cycle ที่ระบุในไฟล์ต้นฉบับ

## 4. เงื่อนไขที่อนุญาตให้ใช้

- local optimum: ใช้เฉพาะ one-edge-flip neighborhood ที่ถูกแจกแจงครบ
- cycle length: ใช้เฉพาะ vertex set C24 และ admissibility/lifting rules ที่กำหนดในไฟล์ proof
- ต้องระบุ objective value และ exact cycle certificate ให้ตรงกับต้นฉบับ

## 5. ข้อจำกัด

- ไม่ใช่ global minimum เหนือ triangulations ทุกชุด
- one-flip local minimum ไม่ตัด possibility ว่าการ flip หลายครั้งอาจทำให้ค่า objective ดีขึ้น
- shortest cycle ใน C24 ไม่ได้ให้ lower bound ของ separating cycle สำหรับ arbitrary packing
- ไม่ได้พิสูจน์ universal cut-perimeter bound หรือปรับ \(N^*\le27\)

## 6. โปรแกรมหรือ exact certificate

- TRIANGULATION_LOCAL_OPTIMUM_TH.md; SHORTEST_SEPARATING_CYCLE_TH.md; UNIFORMITY_LIMITATIONS_TH.md
- verify_parent_triangulation.py ตรวจ parent triangulation: 30 nondegenerate triangles, 53 edges, area 16 และ pairwise simplicial intersections
- one_flip_neighborhood.csv: 29 legal flips, 26 equal, 3 worse, 0 improving; SHA-1 21c79b0826dd8b54f4464ad3042bf4bacd70912f
- core.py ใช้ exact Fraction, ตรวจ legal flips และสร้าง cyclic-DAG shortest-path DP; SHA-1 0a93bacebb422b323c97c89faebe082cef6e9e0b
- verify_one_flip_local_minimum.py SHA-1 cf34def612840697e880c101adcd7466ab4b210e; verify_shortest_cycle.py SHA-1 fcb8cefbf1d33e3af07aa6aa833b982fd90ff8ba
- shortest_cycle_certificate.json SHA-1 d8468d867dcfdc6dd261e8ef4f5cb63ffd6f57b1; records 160 eligible directed edges, rational DP lower bound 8 and expanded 8-edge witness of exact length 8
- V0_15_CHECK_LOG.txt records ALL V0.15 CHECKS: PASS; scripts were source-inspected, not re-executed in this runtime

## 7. แหล่งอ้างอิงและรุ่นแรก

- รุ่นแรก: V0.15
- แหล่ง: TRIANGULATION_LOCAL_OPTIMUM_TH.md, SHORTEST_SEPARATING_CYCLE_TH.md, UNIFORMITY_LIMITATIONS_TH.md, core.py, V0_15_CHECK_LOG.txt

---

# IN-014 — Convex-hull containment theorem

**รุ่นแรก:** V0.16  
**ผลการตรวจ:** **retained — proof-level audit closed (6 ธันวาคม 2026)**  
**ประเภทหลักฐาน:** (A) project theorem + (C) Oler dependency + (D) exact arithmetic/witness verification

## 1. ข้อความทฤษฎีบทฉบับเต็ม

ให้
\[
Q=[0,4]^2,\quad c_0=(2,2),\quad
\Omega=Q\setminus B^\circ(c_0,1).
\]
ให้ \(S\subseteq\Omega\) เป็น finite set ที่จุดต่างกันทุกคู่มีระยะยุคลิดอย่างน้อย 1 และสมมติว่า \(|S|\ge24\). ให้ \(H=\operatorname{conv}(S)\). แล้ว
\[
\boxed{\overline B(c_0,1)\subseteq H.}
\]

## 2. นิยามและสมมติฐานทุกข้อ

- Q คือสี่เหลี่ยมปิดขนาด 4×4; \(c_0\) คือจุดศูนย์กลาง
- \(B^\circ(c_0,1)\) เป็นจานเปิด ดังนั้นจุดบนขอบรัศมี 1 ยังอนุญาต
- S เป็น finite 1-separated set: \(\|p-q\|_2\ge1\) สำหรับทุก p,q ต่างกันใน S
- H เป็น convex hull ของ S; เมื่อ S ไม่ collinear, H เป็น convex polygon
- A(H) คือพื้นที่ และ P(H) คือเส้นรอบรูปของ H
- ใช้สมมาตร D4 ของ square เพื่อลดทิศทางของ separating line
- ผลภายนอกที่ใช้คือ Oler inequality ใน Euclidean metric พร้อม critical determinant \(\Delta=\sqrt3/2\)

## 3. บทพิสูจน์ทีละขั้น พร้อมที่มาของอสมการ

### ขั้นที่ 1 — พิสูจน์โดยขัดแย้งและ separating hyperplane

สมมติว่ามี \(q\in B^\circ(c_0,1)\) ซึ่ง \(q\notin H\). เพราะ S finite, H เป็น compact convex set. ทฤษฎีบท separating hyperplane ให้เวกเตอร์หน่วย u และจำนวนจริง d ที่
\[
u\cdot(x-c_0)\le d<u\cdot(q-c_0)\qquad(x\in H).
\]
จาก Cauchy–Schwarz และ \(\|u\|_2=1\),
\[
u\cdot(q-c_0)\le\|q-c_0\|_2<1.
\]
ดังนั้น
\[
H\subseteq Q_u:=Q\cap\{x:u\cdot(x-c_0)\le1\}.
\tag{1}
\]

### ขั้นที่ 2 — ลดทิศทางด้วยสมมาตรของสี่เหลี่ยม

จาก D4 symmetry เลือกพิกัดได้โดยไม่เสียความทั่วไปให้ \(u=(a,b)\) โดย
\[
a\ge b\ge0,\qquad a^2+b^2=1.
\]
เลื่อนจุดกำเนิดไปยัง c0: \(X=x_1-2,\ Y=x_2-2\). Q กลายเป็น \([-2,2]^2\). ส่วนที่ถูกตัดออกจาก Q_u คือ
\[
C_u=\{(X,Y)\in[-2,2]^2:aX+bY>1\}.
\]
ให้ \(r=a+b\) และ C เป็นพื้นที่ของ cap นี้. จะได้
\[
A(Q_u)=16-C.
\tag{2}
\]

### ขั้นที่ 3 — คำนวณพื้นที่ cap สองกรณี

**กรณี I: \(a-b\ge1/2\).** เส้นตัดเขียนได้เป็น \(X=(1-bY)/a\) และอยู่ระหว่างขอบ \(X=-2\) กับ \(X=2\) ตลอด \(Y\in[-2,2]\). ดังนั้น
\[
\begin{aligned}
C&=\int_{-2}^{2}\left(2-\frac{1-bY}{a}\right)dY\\
&=8-\frac4a,
\end{aligned}
\tag{3}
\]
เพราะ \(\int_{-2}^{2}bY\,dY=0\).

กำหนด \(\delta=a-b\in[1/2,1]\). จาก \(a^2+b^2=1\),
\[
a=\frac{\sqrt{2-\delta^2}+\delta}{2}.
\]
อนุพันธ์คือ
\[
\frac12\left(1-\frac{\delta}{\sqrt{2-\delta^2}}\right)\ge0,
\]
จึง a มีค่าต่ำสุดเมื่อ \(\delta=1/2\):
\[
a\ge\frac{\sqrt7+1}{4}>\frac9{10},
\]
โดย \(\sqrt7>13/5\) ตรวจได้ด้วย \(175>169\). แทนลงใน (3):
\[
C>8-\frac{40}{9}=\frac{32}{9}>9-4\sqrt2.
\]
อสมการสุดท้ายเทียบเท่ากับ \(2592>2401\) หลังยกกำลังสองจำนวนบวก

**กรณี II: \(a-b<1/2\).** Cap เป็นสามเหลี่ยมมุมฉากที่มีขา \((2r-1)/a\) และ \((2r-1)/b\). ดังนั้น
\[
C=\frac{(2r-1)^2}{2ab}
=\frac{(2r-1)^2}{r^2-1},
\tag{4}
\]
เพราะ \(r^2=1+2ab\). จาก
\[
(a-b)^2+(a+b)^2=2
\]
ได้ \(\sqrt7/2<r\le\sqrt2\). หาอนุพันธ์ของ (4):
\[
C'(r)=\frac{2(2r-1)(r-2)}{(r^2-1)^2}<0,
\]
เพราะ \(1<r\le\sqrt2<2\). ดังนั้นค่าต่ำสุดเกิดที่ \(r=\sqrt2\):
\[
C\ge C(\sqrt2)=(2\sqrt2-1)^2=9-4\sqrt2.
\]

ทั้งสองกรณีจึงให้
\[
C\ge9-4\sqrt2,\qquad
\boxed{A(Q_u)\le7+4\sqrt2.}
\tag{5}
\]

### ขั้นที่ 4 — กรณี collinear และเส้นรอบรูป

ถ้า S อยู่บนเส้นตรงเดียวกัน ความยาวส่วนของเส้นตรงภายใน Q ไม่เกินเส้นทแยงมุม \(4\sqrt2\). เมื่อจุดเรียงตามแนวเส้นและระยะติดกันไม่น้อยกว่า 1:
\[
|S|-1\le4\sqrt2<6,
\]
จึง \(|S|\le6\), ซึ่งขัดกับ \(|S|\ge24\).

ถ้า S ไม่ collinear, H เป็น convex polygon. จาก (1), H⊂Q. สูตร Cauchy สำหรับ convex body
\[
P(K)=\int_0^\pi w_K(\theta)\,d\theta
\]
โดย \(w_K(\theta)\) คือ width ในทิศทาง \(\theta\), แสดงว่า perimeter monotone under inclusion. จึง
\[
P(H)\le P(Q)=16.
\tag{6}
\]

### ขั้นที่ 5 — ตรวจ hypotheses ของ Oler ก่อนใช้

ใช้ Oler Theorem 1 กับ polygon \(\Pi=\partial H\) และ point set \(E=S\):
1. vertices ของ H เป็นจุดสุดขั้วของ conv(S), จึงเป็นสมาชิกของ S
2. S⊂H
3. ทุกคู่ p,q ใน S มี Euclidean distance อย่างน้อย 1; ดังนั้นเงื่อนไข weak admissibility ของ Oler ที่พิจารณาคู่ซึ่ง segment pq อยู่ใน polygon domain เป็นจริง

สำหรับ Euclidean unit disk, Minkowski distance \(\mu\) คือ Euclidean distance และ critical determinant คือ \(\Delta=\sqrt3/2\). Oler inequality จึงเป็น
\[
|S|\le\frac{A(H)}{\Delta}+\frac12P(H)+1
=\frac2{\sqrt3}A(H)+\frac12P(H)+1.
\tag{7}
\]

### ขั้นที่ 6 — แทนขอบเขตและปิดข้อขัดแย้ง

จาก (5)–(7):
\[
\begin{aligned}
|S|
&\le\frac2{\sqrt3}(7+4\sqrt2)+8+1\\
&=9+\frac{14+8\sqrt2}{\sqrt3}\\
&<24.
\end{aligned}
\]
บรรทัดสุดท้ายเทียบเท่ากับ \(14+8\sqrt2<15\sqrt3\). ยกกำลังสองจำนวนบวกแล้วจัดรูปได้ \(224\sqrt2<351\); ยกกำลังสองอีกครั้งได้
\[
100352<123201.
\]
ดังนั้น \(|S|<24\), และเพราะ |S| เป็นจำนวนเต็ม จึง \(|S|\le23\), ขัดกับสมมติฐาน |S|≥24.

จึงไม่มี q ใน open unit disk ที่อยู่นอก H. ดังนั้น \(B^\circ(c_0,1)\subseteq H\). เนื่องจาก H เป็น closed set จึงครอบคลุม closure ของ open disk:
\[
\boxed{\overline B(c_0,1)\subseteq H.}\quad\square
\]

## 4. เงื่อนไขที่อนุญาตให้ใช้

- square ต้องเป็น \([0,4]^2\), hole เป็น open unit disk ที่ศูนย์กลาง (2,2)
- minimum pairwise Euclidean separation ต้องไม่น้อยกว่า 1
- ต้องมีอย่างน้อย 24 จุด
- กรณี non-collinear ใช้ Oler กับ convex hull หลังตรวจ weak-admissibility; กรณี collinear แยกจัดการแล้ว
- การลดทิศทางด้วยสมมาตรใช้ได้เพราะ square เป็น D4-symmetric

## 5. ข้อจำกัดและกรณีที่ใช้ไม่ได้

- IN-014 ไม่พิสูจน์ว่า \(N^*=24\), ไม่ได้ลด global upper bound 27 และไม่พิสูจน์ว่า \(N^*\le26\)
- ใช้เฉพาะ threshold hole radius 1 ในโดเมนสี่เหลี่ยมขนาด 4×4 ตาม statement; ห้ามขยายไป parameter อื่นโดยไม่มี scaling/เรขาคณิตใหม่
- ไม่ได้ให้ universal bound ของ cut-boundary perimeter; C24 มี cut contribution 8 ซึ่งมากกว่า \(2\pi\)
- การตรวจ 20,001 ทิศทางไม่ใช่ส่วนที่ทำให้ผลเป็นสากล; ความเป็นสากลมาจากการพิสูจน์สองกรณีเชิงวิเคราะห์

## 6. โปรแกรมและ exact certificate ที่ตรวจสอบ

**ไฟล์ในแพ็กเกจ V0.16:**
- STRUCTURAL_HULL_THEOREM_TH.md — proof text, 12,394 bytes
- verify_v016.py — verifier, 6,812 bytes
- witness24.csv — 24-point integer witness, 100 bytes
- structural_bound_certificate.json — check result record, 1,423 bytes
- CLAIM_STATUS.csv — claim scope/status, 723 bytes
- SOURCE_REGISTER.csv — literature register, 458 bytes
- V0_16_CHECK_LOG.txt — run log, 525 bytes
- README_TH.md, run_all_checks.py, RUN_ALL_CHECKS.bat

**ผลการตรวจ source, certificate และ check log ในรอบนี้ (ไม่ได้รันไฟล์ Python ใน runtime ใหม่):**
- ตรวจ source ของ `verify_v016.py` พบว่าโปรแกรมสร้าง C24 จำนวน 24 จุดและตรวจคู่ทั้งหมด 276 คู่ โดยใช้ `Fraction`; ตรวจ minimum squared pair distance = 1 และ minimum squared center distance = 1
- อ่าน exact assertions ใน source และคำนวณยืนยันซ้ำ: \\(175>169\\), \\(2592>2401\\), \\(100352<123201\\) — ทั้งสามอสมการเป็นจริง
- source ระบุการ scan 20,001 directions ด้วย floating-point เทียบสูตร cap กับ polygon clipping; ตัวเลขผล scan และค่า minimum cap area, maximum hull area และ Oler upper bound ด้านล่างเป็นข้อมูลจาก certificate/check log ที่อยู่ใน ZIP ไม่ใช่ผล rerun ใหม่ในรอบนี้
- certificate/check log บันทึก minimum cap area \\(3.343145750508\\), maximum hull area \\(12.656854249492\\), และ Oler upper bound \\(23.614876416077<24\\)
- bundled log จบด้วย `ALL V0.16 CHECKS: PASS`

**ขอบเขตการตรวจ:** รอบนี้ตรวจเนื้อหา source, exact integer assertions, witness specification และความสมบูรณ์/hash ของไฟล์ใน ZIP; ไม่ได้ execute `verify_v016.py` หรือ `run_all_checks.py` ใน runtime ใหม่. โปรแกรมเองก็ไม่ได้พิสูจน์ separating-hyperplane theorem, analytic cap-area bound สำหรับทุก real direction หรือ Oler theorem; ส่วนสากลเหล่านั้นมาจากบทพิสูจน์เชิงวิเคราะห์และทฤษฎีบทภายนอก
**Provenance ของแพ็กเกจ:** PAJAMY_EXP_MATH_007_V0_16_HULL_CONTAINMENT.zip, 20,627 bytes; GitHub blob SHA-1: 02369669d671fa58b285565b06f64c2671a29c02. ใช้ Git blob SHA-1 เป็น content identifier; ไม่เรียกว่า SHA-256.

## 7. แหล่งอ้างอิงและรุ่นแรก

- รุ่นแรก: V0.16, STRUCTURAL_HULL_THEOREM_TH.md, Theorem V0.16
- N. Oler (1961), “An inequality in the geometry of numbers,” Acta Mathematica 105, 19–48, DOI: 10.1007/BF02559533. Theorem 1, Definition 1 (weakly admissible pair)
- J. H. Folkman and R. L. Graham (1969), “A packing inequality for compact convex subsets of the plane,” Canadian Mathematical Bulletin 12(6), 745–752, DOI: 10.4153/CMB-1969-096-7. Section 1 states the compact-convex Oler bound explicitly
- Oler source PDF: https://projecteuclid.org/journals/acta-mathematica/volume-105/issue-1-2/An-inequality-in-the-geometry-of-numbers/10.1007/BF02559533.pdf
- Folkman–Graham source: https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/packing-inequality-for-compact-convex-subsets-of-the-plane/745BF5B96E3285103D53BCCE5D5B08AD


# IN-015 — P25-UB: 25-point square upper bound

**รุ่นที่ใช้ครั้งแรกในโครงการ:** V0.17  
**ฐานอ้างอิงปัจจุบัน:** Nurmela–Östergård (1999), ตรวจทานข้อมูลเพิ่มเติม 2–4 ธันวาคม 2026  
**สถานะ:** **retained** — imported published computer-assisted result  
**ประเภทหลักฐาน:** (B) imported theorem

## 1. ข้อความทฤษฎีบทฉบับเต็ม

ให้
\[
d_{25}=\sup_{P_1,\ldots,P_{25}\in[0,1]^2}
\min_{i\ne j}\|P_i-P_j\|_2.
\]
P25-UB กล่าวว่าค่า optimum ไม่เกิน \(1/4\):
\[
d_{25}\le\frac14.
\]
กริด \(5\times5\) ทำระยะต่ำสุดได้ \(1/4\), จึง \(d_{25}=1/4\).

## 2. นิยามและสมมติฐาน

- โดเมนเป็น closed unit square
- มีจุด 25 จุด
- objective คือ maximum possible minimum pairwise distance
- ต้องแยก P25-UB (ค่าขอบเขตบน) ออกจาก P25-EQ (ความ rigid ของ equality configuration)

## 3. บทพิสูจน์/ที่มาของผลลัพธ์

**ขั้นที่ 1 — lower bound ของ square problem**

กริด
\[
G=\{(i/4,j/4):i,j=0,1,2,3,4\}
\]
มี 25 จุดและระยะต่ำสุดเท่ากับ \(1/4\). จึง \(d_{25}\ge1/4\).

**ขั้นที่ 2 — upper bound จากวรรณกรรม**

Nurmela–Östergård (1999) แปลงปัญหา point spreading เป็นปัญหา packing ของวงกลมเท่ากันใน square โดยใช้ความสัมพันธ์
\[
r_n=\frac{d_n}{2d_n+2}.
\]
เมื่อ \(d_{25}=1/4\), ได้
\[
r_{25}=\frac{1/4}{2(1/4)+2}=\frac{1/4}{5/2}=\frac1{10}.
\]

**ขั้นที่ 3 — affine correspondence**

ใช้ affine map
\[
F(x,y)=\left(\frac1{10}+\frac45x,\frac1{10}+\frac45y\right).
\]
ระยะระหว่างจุดถูกคูณด้วย \(4/5\). ถ้าจุดต้นฉบับมี minimum separation \(1/4\), จุดศูนย์กลางวงกลมภาพมี separation อย่างน้อย
\[
\frac45\cdot\frac14=\frac15=2\left(\frac1{10}\right).
\]
และขอบ square มี margin \(1/10\), จึงได้วงกลมรัศมี \(1/10\) อยู่ภายใน square โดยไม่ทับกัน

**ขั้นที่ 4 — upper bound**

สมมติว่ามี point configuration ที่ minimum separation เป็น d>1/4. ฟังก์ชันแปลงรัศมี
\[
f(d)=\frac{d}{2d+2}
\]
เพิ่มขึ้นอย่างเคร่งครัดสำหรับ d>0 เพราะ
\[
f'(d)=\frac{2}{(2d+2)^2}>0.
\]
ดังนั้น d>1/4 จะให้ circle radius f(d)>f(1/4)=1/10, ขัดกับ published global optimality result ของ NO99 สำหรับ 25 equal circles ใน square. จึง \(d_{25}\le1/4\). ประกบกับ grid witness ในขั้นที่ 1 ได้ \(d_{25}=1/4\).

## 4. เงื่อนไขที่อนุญาตให้ใช้

- ต้องใช้นิยาม square circle-packing และ point-spreading ที่ affine-equivalent ตาม NO99
- ห้ามนำค่ารัศมีวงกลมไปเทียบกับระยะจุดโดยไม่ใช้ความสัมพันธ์/affine map
- P25-UB ใช้สรุปค่า optimum แต่ไม่เพียงพอสำหรับ rigidity

## 5. ข้อจำกัด

- P25-UB เพียงอย่างเดียวไม่บอกว่า arrangement ที่ทำ equality มีแบบเดียว
- โครงการไม่ได้รัน global enumeration ของ NO99 เอง
- การตรวจ coordinate files และ 136 records เป็น structural/source audit; ไม่ใช่การพิสูจน์ upper bound แทน NO99

## 6. โปรแกรมหรือ exact certificate

**หลักฐานต้นฉบับ:** NO99 ใช้ 6×6 tiling, D4 symmetry, tile-combination enumeration, elimination และ interval methods ตามที่อธิบายในบทความ

**สถานะการทำซ้ำในโครงการ:**
- ยังไม่ได้ rerun initial 75,112,674 combinations
- ผู้เขียนเผยแพร่รายการ 25 และ 25.dat; การตรวจรายการและ D4 reconstruction เป็น cross-check เฉพาะข้อมูลที่เข้าถึงได้
- ห้ามระบุว่า project verifier พิสูจน์ P25-UB ด้วยตัวเอง

## 7. แหล่งอ้างอิงและรุ่นแรก

- รุ่นแรกในโครงการ: V0.17 ผ่านเส้นทาง Wengerodt (1987)
- ฐานอ้างอิงปัจจุบัน: K. J. Nurmela and P. R. J. Östergård (1999), “More Optimal Packings of Equal Circles in a Square,” Discrete & Computational Geometry 22, 439–457, DOI 10.1007/PL00009472
- Wengerodt คงไว้ใน historical register; ไม่อ้างว่าได้ตรวจ Mathematical Reviews MR1453444 ฉบับจริง

---

# IN-016 — P25-EQ: 25-point square equality rigidity

**รุ่นที่ใช้ครั้งแรกในโครงการ:** V0.17 ผ่าน Wengerodt (1987)  
**ฐานอ้างอิงปัจจุบัน:** Nurmela–Östergård (1999)  
**สถานะ:** **retained** — imported published computer-assisted rigidity result; independent reproduction open  
**ประเภทหลักฐาน:** (B) imported theorem

## 1. ข้อความทฤษฎีบทฉบับเต็ม

ถ้า \(P_1,\ldots,P_{25}\in[0,1]^2\) และ
\[
\|P_i-P_j\|_2\ge\frac14\qquad(i\ne j),
\]
แล้วชุดจุดต้องเป็นกริด
\[
G=\{(i/4,j/4):i,j=0,1,2,3,4\}
\]
ภายใต้ square symmetries และ relabeling ของจุด

## 2. นิยามและสมมติฐาน

- ใช้ closed unit square
- มี 25 distinct points
- minimum separation อย่างน้อย 1/4
- P25-EQ เป็น equality-rigidity result ที่แรงกว่า P25-UB
- square symmetries รวมการหมุน/สะท้อนที่รักษาสี่เหลี่ยม

## 3. ที่มาของบทพิสูจน์และเหตุผลที่นำมาใช้

**ขั้นที่ 1 — P25-UB บังคับ equality**

จาก P25-UB, minimum separation ของ 25-point configuration ไม่เกิน \(1/4\). เมื่อสมมติว่าระยะทุกคู่ไม่น้อยกว่า \(1/4\), configuration จึงอยู่ใน equality case

**ขั้นที่ 2 — ต้องใช้ rigidity ไม่ใช่ upper bound อย่างเดียว**

P25-UB บอกเพียงว่าไม่มี minimum separation มากกว่า \(1/4\). ยังไม่ตัด arrangement อื่นที่ทำค่าเท่ากับ \(1/4\). P25-EQ เพิ่มข้อสรุปว่า equality configuration ทั้งหมดเป็น 5×5 grid ภายใต้สมมาตร

**ขั้นที่ 3 — ฐาน computer-assisted ของ NO99**

บทความ NO99 ใช้การแบ่งเป็น 6×6 tiles และลดกรณีด้วย square symmetry. Table 3 ระบุจำนวน initial symmetry-reduced combinations \(T=75,112,674\) และจำนวน \(T'=136\) หลัง initial elimination; advanced elimination เป็นคนละขั้นกับ initial elimination. จากนั้นใช้ interval-based local analysis รวมถึง Theorem 3 และการเปรียบเทียบ combination ที่เหลือเพื่อรองรับข้อสรุป global

**ขั้นที่ 4 — local uniqueness ไม่ใช่ global uniqueness เพียงลำพัง**

Theorem 3 ให้ local existence/uniqueness ใน error-square neighborhoods ที่กำหนด. การสรุป global equality rigidity ต้องประกอบกับการแจกแจงและกำจัด tile combinations ทั้งหมด และการเปรียบเทียบกรณีที่เหลือ ไม่ใช่อ้าง local theorem เพียงข้อเดียว

**ขั้นที่ 5 — ข้อสรุปนำเข้า**

เมื่อรับ published global proof ของ NO99, ทุก 25-point equality arrangement จึงเป็น 5×5 grid modulo symmetries/relabeling

## 4. เงื่อนไขที่อนุญาตให้ใช้

- ต้องอ้างทั้ง global enumeration/elimination และ local certification ของ NO99 ตามที่ paper ใช้
- ห้ามอ้าง Theorem 3 (local uniqueness) อย่างโดดเดี่ยวเป็น global uniqueness proof
- ต้องระบุว่าเป็น imported computer-assisted result เมื่อใช้ใน P.A.R.A.M.Y
- ต้องแยกจำนวน 75,112,674 initial combinations ออกจาก 136 รายการหลัง initial elimination และแยก advanced elimination ออกจาก initial elimination

## 5. ข้อจำกัด

- P.A.R.A.M.Y ยังไม่ได้ทำซ้ำการ elimination ทั้ง 75,112,674 combinations
- Proceedings [17] ที่ NO99 อ้างสำหรับ proof-of-correctness ของ Theorem 3 ยังไม่ได้รับฉบับเต็มและอ่านตรวจ
- D4 reconstruction 1,024 assignments → 136 orbits และการ match records จาก author listing ยืนยัน structural crosswalk ของรายการที่เข้าถึงได้ ไม่ใช่การทำซ้ำ global search
- 25.dat.pac exact coordinate audit เป็นหลักฐานข้อมูล witness/coordinates เท่าที่ไฟล์และ provenance อนุญาต ไม่ใช่หลักฐานแทน global rigidity theorem
- Wengerodt ถูกเก็บเป็น historical route; รายงานเรื่อง gap จากแหล่งทุติยภูมิยังไม่สามารถระบุรายละเอียด gap โดยตรงเพราะยังไม่ได้อ่านข้อความ MR1453444 ฉบับจริง

## 6. โปรแกรมหรือ exact certificate

**ต้นฉบับ NO99:** computer-assisted search และ interval arithmetic; ต้องอธิบายรายละเอียดตามบทความและ supplementary/proceedings proof เมื่อเข้าถึงได้

**สิ่งที่โครงการตรวจแล้ว:**
- author-hosted 25 listing: 136 rank/binary-string records
- 25.dat / coordinate data audit
- 1,024 boundary assignments; Burnside count 136 D4 orbits
- canonical orbit representatives match 136 listing records
- one 36-bit string/rank cross-check against article appendix

**สิ่งที่ยังไม่ทำ:** full 75,112,674-combination elimination reproduction

## 7. แหล่งอ้างอิงและรุ่นแรก

- รุ่นแรกในโครงการ: V0.17 อ้าง Wengerodt (1987)
- ฐานปัจจุบัน: Nurmela–Östergård (1999), Discrete & Computational Geometry 22, 439–457, DOI 10.1007/PL00009472
- รายละเอียดข้อมูลเพิ่มเติม: NO99_N25_UPLOADED_SOURCE_AUDIT_2026-12-04_TH.md, NO99_N25_BOUNDARY_ORBIT_RECONSTRUCTION_2026-12-04_TH.md, NO99_NEXT_ACTION_PLAN_2026-12-03_TH.md

---

# IN-017 — Scaling lemma and exact base-domain deduction

**รุ่นแรก:** V0.17–V0.18  
**สถานะ:** **retained** — exact deduction จาก P25-EQ + C24  
**ประเภทหลักฐาน:** (C) project deduction จาก imported theorem + (A/D) witness

## 1. ข้อความทฤษฎีบทฉบับเต็ม

สำหรับ
\[
\Omega_t=[0,4]^2\setminus B^\circ((2,2),t),
\]
ถ้า \(0<t\le1\) และจุดต่างกันทุกคู่มีระยะอย่างน้อย 1 แล้ว maximum cardinality เท่ากับ
\[
N^*(t)=24.
\]

## 2. นิยามและสมมติฐาน

- scale map \(T(x,y)=(x/4,y/4)\)
- square side 4 แปลงเป็น unit square
- minimum separation 1 แปลงเป็น \(1/4\)
- P25-EQ ใช้กับ 25 จุดใน closed unit square
- hole เปิดและมี radius \(t>0\)
- C24 witness อยู่ห่าง center อย่างน้อย 1

## 3. บทพิสูจน์ทีละขั้น

### Upper bound: \(N^*(t)\le24\)

**ขั้นที่ 1 — สมมติว่ามี 25 จุด feasible**

ถ้า \(N^*(t)\ge25\), เลือก feasible subset จำนวน 25 จุด \(S_{25}\).

**ขั้นที่ 2 — ปรับสเกล**

ใช้ \(T(x,y)=(x/4,y/4)\). จุดภาพอยู่ใน \([0,1]^2\). สำหรับจุด p,q:
\[
\|T(p)-T(q)\|_2=\frac14\|p-q\|_2\ge\frac14.
\]

**ขั้นที่ 3 — ใช้ P25-EQ**

จาก IN-016, จุดภาพ 25 จุดต้องเป็นกริด
\[
\{(i/4,j/4):i,j=0,1,2,3,4\}.
\]

**ขั้นที่ 4 — ปรับกลับ**

เมื่อคูณพิกัดกลับด้วย 4, จุดต้องเป็น integer grid
\[
\{(i,j):i,j=0,1,2,3,4\},
\]
ซึ่งมีจุดตรงกลาง \((2,2)=c\) อยู่ด้วย

**ขั้นที่ 5 — เกิดข้อขัดแย้ง**

เพราะ \(t>0\), ศูนย์กลาง c อยู่ใน open hole \(B^\circ(c,t)\). จึงไม่เป็น feasible point. แต่ P25-EQ บังคับให้มี c ใน 25-point grid ซึ่งขัดแย้ง

ดังนั้นไม่มี feasible set 25 จุด และ \(N^*(t)\le24\).

### Lower bound: \(N^*(t)\ge24\)

**ขั้นที่ 6 — ใช้ C24 witness**

จาก IN-001, C24 มี 24 จุด ทุกคู่ห่างกันอย่างน้อย 1 และทุกจุดห่างจาก c อย่างน้อย 1

**ขั้นที่ 7 — ใช้ \(0<t\le1\)**

ทุกจุดมีระยะจาก c อย่างน้อย \(1\ge t\), จึงอยู่นอกหรือบนขอบหลุมเปิด. ดังนั้น C24 feasible และ \(N^*(t)\ge24\).

**ขั้นที่ 8 — ประกบขอบเขต**
\[
24\le N^*(t)\le24
\quad\Longrightarrow\quad
\boxed{N^*(t)=24}.
\]

## 4. เงื่อนไขที่อนุญาตให้ใช้

- square side 4, center c, minimum separation 1
- \(t>0\) สำหรับ contradiction จาก center
- \(t\le1\) สำหรับ C24 lower-bound witness
- P25-EQ ต้องใช้ในรูป equality rigidity; P25-UB อย่างเดียวไม่พอจะบังคับว่ามี center point

## 5. ข้อจำกัด

- ไม่ขยายไป \(t>1\) ด้วย C24 witness เดิม
- ผลนี้ไม่ใช่ proof ที่ P.A.R.A.M.Y ค้นหา 25-point square packing เอง; P25-EQ เป็น imported result
- เส้นทางที่ใช้เพียง \(d_{26}<1/4\) ให้เพียง \(N^*\le25\), ไม่พอปิด \(N^*=24\)

## 6. โปรแกรมหรือ exact certificate

- verify_v017.py: ตรวจ C24, scaling relation, forbidden center และ witness conditions ตาม source audit; ไม่ได้พิสูจน์ P25-EQ
- C24 exact witness: IN-001
- P25-EQ: imported NO99 computer-assisted proof
- การตรวจ arithmetic ของ map T ทำได้ exact ด้วย rational coordinates

## 7. แหล่งอ้างอิงและรุ่นแรก

- รุ่นแรก: V0.17 FINAL_PROOF_TH.md ผ่าน Wengerodt route
- การอัปเดต dependency: NO99 (1999) P25-UB/P25-EQ
- Proof Companion Sections B–C; V0_17_TO_V0_20_THEOREM_DEPENDENCY_AUDIT_2026-12-02_TH.md

---

# IN-018 — Parameter-family theorem

**รุ่นแรก:** V0.18  
**สถานะ:** **retained** — parameter corollary จาก IN-016/IN-001  
**ประเภทหลักฐาน:** (C) project deduction จาก imported theorem + scaled exact witness

## 1. ข้อความทฤษฎีบทฉบับเต็ม

ให้
\[
\Omega_{s,r}=[0,4s]^2\setminus B^\circ((2s,2s),r)
\]
และให้ minimum separation เป็น \(s\). ถ้า
\[
s>0,\qquad 0<r\le s,
\]
แล้ว
\[
\boxed{N^*(s,r)=24}.
\]

## 2. นิยามและสมมติฐาน

- s เป็น scale ของ minimum separation และ side-length unit
- r เป็นรัศมีหลุมเปิด
- square มี side \(4s\), center \((2s,2s)\)
- จุดบน hole boundary อนุญาต
- P25-EQ ใช้ใน unit-square normalization

## 3. บทพิสูจน์ทีละขั้น

### Upper bound

**ขั้นที่ 1 — สมมติว่ามี 25 จุด**

สมมติว่ามี feasible set S จำนวน 25 จุดใน \([0,4s]^2\).

**ขั้นที่ 2 — normalize square**

กำหนด
\[
T_s(x,y)=\left(\frac{x}{4s},\frac{y}{4s}\right).
\]
เพราะ \(s>0\), map นี้นิยามได้และส่ง square ไปเป็น \([0,1]^2\).

**ขั้นที่ 3 — normalize separation**

สำหรับ p,q ใน S:
\[
\|T_s(p)-T_s(q)\|_2
=\frac{\|p-q\|_2}{4s}
\ge\frac{s}{4s}=\frac14.
\]

**ขั้นที่ 4 — ใช้ P25-EQ**

P25-EQ บังคับว่าชุดภาพต้องเป็น 5×5 grid ซึ่งมีจุด center \((1/2,1/2)\). เมื่อปรับกลับ จุดนั้นคือ \((2s,2s)\).

**ขั้นที่ 5 — ใช้ \(r>0\)**

จุด center อยู่ใน open hole ทุกครั้งที่ \(r>0\), จึงเป็นไปไม่ได้ที่ S จะเป็น feasible set จำนวน 25 จุด. ดังนั้น \(N^*(s,r)\le24\).

### Lower bound

**ขั้นที่ 6 — สร้าง scaled C24**

กำหนด
\[
G_{24}^{(s)}
=\{(si,sj):i,j\in\{0,1,2,3,4\}\}\setminus\{(2s,2s)\}.
\]

**ขั้นที่ 7 — ตรวจ separation**

ระยะระหว่างจุดต่างกันทุกคู่เป็น s คูณระยะระหว่าง integer grid points เดิม จึงไม่น้อยกว่า s.

**ขั้นที่ 8 — ตรวจหลุม**

จุดทุกจุดอยู่ห่างจาก \((2s,2s)\) อย่างน้อย s. เมื่อ \(r\le s\), จึงมีระยะอย่างน้อย r และไม่อยู่ใน open hole. โดยเฉพาะ \(r=s\) จุดที่ระยะเท่ากับ r อยู่บน boundary และยังอนุญาต

**ขั้นที่ 9 — นับจุด**

มี 25 จุดใน full scaled grid และตัด center ออกหนึ่งจุด จึงเหลือ 24 จุด. ดังนั้น \(N^*(s,r)\ge24\).

**ขั้นที่ 10 — ประกบ bounds**
\[
24\le N^*(s,r)\le24
\quad\Longrightarrow\quad
N^*(s,r)=24.
\]

## 4. เงื่อนไขที่อนุญาตให้ใช้

ใช้ได้ทุก real parameters \(s,r\) ที่ \(s>0\) และ \(0<r\le s\), โดย square side ต้องเป็น \(4s\), hole center ต้องตรงกับ square center และ minimum separation ต้องเป็น s.

## 5. ข้อจำกัด

- ไม่ครอบคลุม \(r>s\); scaled C24 witness ไม่รับประกันว่า feasible
- ไม่ใช่ทฤษฎีบท packing สากลใหม่ที่พิสูจน์โดยไม่พึ่ง square equality rigidity; เป็น corollary ของ P25-EQ + scaling + C24
- smoke tests ของ rational parameter examples เป็นเพียงการตรวจตัวอย่าง ไม่ใช่หลักฐานสำหรับ real parameters ทุกคู่

## 6. โปรแกรมหรือ exact certificate

- V0.18 PARAMETER_FAMILY_THEOREM_TH.md
- V0.18 verifier ตรวจตัวอย่าง rational 6 ชุดตาม dependency audit; ชื่อไฟล์ verifier และ hash ให้ยืนยันจาก archive ก่อนการทำซ้ำระดับ byte
- พิสูจน์สำหรับทุก real \(s,r\) มาจาก scaling argument ใน Sections 3 ไม่ได้มาจากจำนวน smoke tests
- exact scaled witness ใช้ integer coordinates multiplied by s; proof เป็น symbolic และรองรับ real s>0

## 7. แหล่งอ้างอิงและรุ่นแรก

- รุ่นแรก: V0.18 PARAMETER_FAMILY_THEOREM_TH.md
- dependency ปัจจุบัน: IN-016 จาก NO99 (1999), C24 witness IN-001
- Proof Companion Section C3
- V0_17_TO_V0_20_THEOREM_DEPENDENCY_AUDIT_2026-12-02_TH.md

---

## 19. สรุปสถานะชุด IN-001 ถึง IN-018

| ID | ผลลัพธ์โดยย่อ | สถานะ | ข้อจำกัด/งานต่อ |
|---|---|---|---|
| IN-001 | C24 witness | retained | ผูก exact verifier/hash ของ V0.1 |
| IN-002 | 60/32 diameter covers | superseded | historical bound; ใช้เมื่อ t≥1 |
| IN-003 | Area bound 30 | superseded | valid but weaker than Oler 27 |
| IN-004 | q8/q12/q16 finite-grid optimum | retained | finite-grid only; q8/q12 solver logs ต้องตรวจ |
| IN-005 | Oler continuous bound 27 | retained | imported theorem; collinear handled separately |
| IN-006 | alternate bounds 30/32 | superseded | verify full V0.8 integral-cover derivation |
| IN-007 | C24 annular complex | retained | witness-specific only |
| IN-008 | universal safe subcomplex | retained | no uniform topology/perimeter control |
| IN-009 | pure hole-aware complex | retained | “pure” ใช้ในความหมาย no dangling edge; isolated vertices allowed |
| IN-010 | dangling-edge deletion | retained | local identity only |
| IN-011 | triangulation/perimeter bounds | retained | coarse; verify h convention with source |
| IN-012 | cut-perimeter counterexample | retained | C24-specific negative result |
| IN-013 | one-flip/cycle results | retained | local/finite only; attach exact cycle/flip records |
| IN-014 | convex-hull containment | retained | proof audited line by line; Oler hypotheses checked; source/log and ZIP provenance inspected; Python verifier not independently rerun |
| IN-015 | P25-UB | retained | imported NO99; not independently rerun |
| IN-016 | P25-EQ | retained | imported NO99 computer-assisted proof; reproduction open |
| IN-017 | base \(N^*(t)=24\) | retained | depends on P25-EQ + C24 |
| IN-018 | parameter family | retained | depends on P25-EQ + scaled C24 |

## 20. จุดตรวจค้างก่อนปิดชุดแรก

1. เก็บ source register ของ ZIP V0.1–V0.16 โดยใช้ GitHub blob SHA-1 และ manifest ของไฟล์ภายใน; แยกการระบุ provenance ออกจากการ rerun verifier
2. IN-003: เทียบสูตร area proof กับ V0.3 ต้นฉบับ; ตรวจ Steiner formula และพื้นที่ inner disk
3. IN-004: แยก solver logs ของ q8/q12 ออกจาก q16 exact weighted certificate; ห้ามใช้คำว่า exact certificate เหมารวมทั้งสาม q
4. IN-007: ตรวจ triangulation/edge incidence ledger และพื้นที่ 12 ด้วยพิกัด exact
5. IN-009: ตัดสินใจคำศัพท์ “pure” และกำหนดนิยามโครงการให้ไม่ขัดกับ standard purity
6. IN-011: ตรวจกรณี collinear hull vertices และนิยาม h ในสูตร edge count
7. IN-013: แนบ complete one-flip neighbor list, shortest-cycle witness และ lower-bound certificate
8. IN-014: ปิดแล้วในรอบ 6 ธันวาคม 2026 — ตรวจ separating-line, cap-area cases, Oler admissibility, perimeter monotonicity, strict inequality และ collinear branch
9. IN-015/016: รักษาความต่างระหว่าง P25-UB กับ P25-EQ; ไม่อ้าง project reproduction
10. หลังแนบ provenance register และ rerun verifiers ที่ยังค้างของ IN-001–IN-013 แล้วจึงเริ่มชุด IN-019 ถึง IN-032 ด้วยแม่แบบเดียวกัน

---

## แหล่งเอกสารของโครงการ

- Theorem–Lemma Inventory V0.1–V0.23: https://github.com/number-theory-Lab/PAJAMY-EXP-MATH-007-Archives/blob/main/THEOREM_LEMMA_INVENTORY_V0_1_TO_V0_23_2026-12-06_TH.md
- Working Master TOC and Version Crosswalk: https://github.com/number-theory-Lab/PAJAMY-EXP-MATH-007-Archives/blob/main/MASTER_TOC_VERSION_CROSSWALK_WORKING_2026-12-06_TH.md
- Proof Companion and project status: https://github.com/number-theory-Lab/PAJAMY-EXP-MATH-007-Archives/blob/main/P.A.R.A.M.Y_EXP_MATH_007_PROOF_COMPANION_AND_STATUS_2026-12-02_TH.md
- V0.17–V0.20 theorem dependency audit: https://github.com/number-theory-Lab/PAJAMY-EXP-MATH-007-Archives/blob/main/V0_17_TO_V0_20_THEOREM_DEPENDENCY_AUDIT_2026-12-02_TH.md
- NO99 n=25 source audit: https://github.com/number-theory-Lab/PAJAMY-EXP-MATH-007-Archives/blob/main/NO99_N25_UPLOADED_SOURCE_AUDIT_2026-12-04_TH.md
- NO99 D4 boundary-orbit reconstruction: https://github.com/number-theory-Lab/PAJAMY-EXP-MATH-007-Archives/blob/main/NO99_N25_BOUNDARY_ORBIT_RECONSTRUCTION_2026-12-04_TH.md
- NO99 reproduction gate and action plan: https://github.com/number-theory-Lab/PAJAMY-EXP-MATH-007-Archives/blob/main/NO99_NEXT_ACTION_PLAN_2026-12-03_TH.md
