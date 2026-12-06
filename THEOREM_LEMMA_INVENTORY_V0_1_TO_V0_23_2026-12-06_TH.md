# P.A.R.A.M.Y — EXP-MATH-007
# Theorem–Lemma Inventory
## บัญชีทฤษฎีบท บทตั้ง สูตร และใบรับรองจากต้นฉบับ V0.1–V0.23
### First consolidated audit — 2026-12-06

**สถานะ:** First-pass consolidated inventory. ใช้ตรวจสอบความครบถ้วนก่อนล็อกสารบัญฉบับสมบูรณ์ ยังไม่ใช่ฉบับพิสูจน์รวม (definitive proof edition)

เอกสารนี้รวบรวมรายการทางคณิตศาสตร์และผลการคำนวณที่ปรากฏในแพ็กเกจ POND V0.1–V0.3 และ P.A.R.A.M.Y EXP-MATH-007 V0.4–V0.23 รวมถึงการตรวจสอบ P25 / NO99 ที่พัฒนาต่อในวันที่ 2–4 ธันวาคม 2026 โดยจัดแต่ละรายการให้มี:
1. รหัสบัญชีถาวร (Inventory ID)
2. ข้อความผลลัพธ์และเงื่อนไข
3. สมมติฐานที่จำเป็น
4. ประเภทของหลักฐานและแหล่งที่มา
5. สถานะปัจจุบันว่าคงใช้ ถูกแทนที่ เป็นผลเชิงประวัติศาสตร์ หรือยังเปิดอยู่
6. บทที่ควรนำไปวางใน Master TOC ฉบับทำงาน

**ขอบเขตการตรวจ:** ตรวจโครงสร้างแพ็กเกจและเอกสารหลักประเภท proof, theorem, lemma, result report, methods/limitations, README และ audit ที่เกี่ยวข้องของทุกรุ่น เพื่อรวบรวมรายการผลลัพธ์ที่มีการกล่าวอ้างอย่างเป็นทางการแล้ว การตรวจนี้ยังไม่ใช่การตรวจทุกบรรทัดของไฟล์ Python, CSV, JSON, SVG และ historical duplicate ทุกไฟล์ ดังนั้นรายการที่ต้องตรวจ numerical certificate หรือ source provenance เพิ่มเติมจะถูกทำเครื่องหมายไว้ ห้ามถือว่าการมีชื่อในบัญชีนี้เท่ากับตรวจซ้ำทุกไบต์ของหลักฐานแล้ว

---

# A. รหัสสถานะที่ใช้ในบัญชี

| รหัส | ความหมาย | วิธีนำไปเขียนในหนังสือ |
|---|---|---|
| A — PROJECT PROOF | บทพิสูจน์เชิงวิเคราะห์/คณิตศาสตร์ที่โครงการจัดทำเอง | นำไปเขียนเป็นบทพิสูจน์เต็ม พร้อมสมมติฐานและขั้นอนุมาน |
| B — IMPORTED THEOREM | ทฤษฎีบทที่นำมาจากวรรณกรรมภายนอก | ระบุผู้เขียน ปี ข้อความ สมมติฐาน และแหล่งต้นฉบับ |
| C — PROJECT DEDUCTION | ผลอนุมานของโครงการจากทฤษฎีบทภายนอกและบทตั้งที่ระบุ | แยกส่วนที่นำเข้ากับส่วนที่โครงการอนุมาน |
| D — EXACT COMPUTATIONAL CERTIFICATE | ผลตรวจแบบ exact โดยจำนวนเต็ม/เศษส่วน/ใบรับรอง finite combinatorial | แสดง certificate, verifier และขอบเขตของชุดข้อมูล |
| E — EXPLORATORY / HEURISTIC | การค้นหาเชิงตัวเลขหรือ heuristic | แสดงเป็นการสำรวจ ห้ามใช้เป็นบทพิสูจน์ว่าไม่มีคำตอบ |
| F — CONDITIONAL / OPEN | ผลที่ขึ้นกับสมมติฐานที่ยังไม่พิสูจน์ หรือปัญหาที่ยังเปิด | แสดงเป็นข้อคาดการณ์/โจทย์เปิด ไม่ยกระดับเป็น theorem |

คำว่า **retained** หมายถึงยังมีคุณค่าทางคณิตศาสตร์และควรเก็บในหนังสือ ไม่จำเป็นต้องหมายความว่าเป็นฐานของคำตอบสุดท้าย คำว่า **superseded** หมายถึงมีผลรุ่นใหม่ที่แรงกว่าหรือแก้เหตุผลเดิมแล้ว แต่ต้องรักษาประวัติรุ่นเก่าในภาคผนวก

---

# B. ทฤษฎีบทภายนอกที่เป็นฐานของงาน

## EXT-01 — Oler inequality (Oler, 1961)
**ประเภท:** B — Imported theorem

**ข้อความที่ใช้ในรูป Euclidean specialization:**
สำหรับชุดจุดที่มีระยะห่างขั้นต่ำอย่างน้อย 1 ภายใน convex Jordan polygon ที่เข้าเงื่อนไข weakly admissible ของ Oler มีขอบเขตในรูป

\[
n\le \frac{2}{\sqrt3}A(H)+\frac12P(H)+1,
\]

โดย \(H\) คือ polygon/convex hull ที่ใช้เป็นโดเมน, \(A(H)\) คือพื้นที่ และ \(P(H)\) คือเส้นรอบรูปแบบ Euclidean ใน specialization ที่อ้างจาก Folkman–Graham

**สมมติฐานที่ต้องระบุ:**
- ใช้ Theorem 1 ของ Oler (1961) กับ weakly admissible pair ตามนิยามในบทความ
- convex hull ของชุดจุดจำกัดเป็น convex polygon เมื่อจุดไม่อยู่บนเส้นตรงเดียวกัน
- ทุก segment ระหว่างจุดในชุดอยู่ใน convex hull และทุกคู่ห่างกันอย่างน้อย 1
- กรณีจุดอยู่บนเส้นตรงเดียวกันต้องแยกพิสูจน์ ไม่ใช้สูตร polygon โดยตรง

**ผลอนุมานในโครงการ:**
- ใช้ \(H\subseteq[0,4]^2\), \(A(H)\le16\), \(P(H)\le16\)
- ได้ \(n\le32/\sqrt3+9<28\), จึง \(N^*\le27\)
- ใช้ต่อใน V0.16 เพื่อพิสูจน์ convex-hull containment เมื่อสมมติว่า hull พลาดบางส่วนของวงกลมต้องห้าม

**ขอบเขต:** Oler (1961) เป็นขอบเขตสำหรับ convex hull ที่ครอบชุดจุด ไม่ใช่ทฤษฎีบท lacuna สำหรับโดเมนวงแหวนโดยตรง การใช้ convex hull ทำให้รูตรงกลางไม่ได้ถูกนำมาใช้ใน bound 27

**ต้นฉบับในคลัง:** V0.10 THEOREM_AUDIT_OLER_1961_TH.md; V0.21 OLER_1961_THEOREM_SCOPE_TH.md; เอกสาร literature audits

**ตำแหน่ง:** บท 8, 9, 30 และภาคผนวก D

## EXT-02 — Folkman–Graham packing inequality (1969)
**ประเภท:** B — Imported theorem

**ข้อความที่ใช้:**
สำหรับ finite planar simplicial complex \(K\) ที่ vertex ทุกคู่ที่ต่างกันมีระยะ Euclidean อย่างน้อย 1,

\[
\alpha_0(K)\le \frac{2}{\sqrt3}A(K)+\frac12P(K)+\chi(K),
\]

โดย
- \(\alpha_0(K)\) คือจำนวน vertices
- \(A(K)\) คือผลรวมพื้นที่ของ 2-simplexes
- \(\chi(K)=\alpha_0-\alpha_1+\alpha_2\) คือ Euler characteristic
- \(P(K)=\sum_{e\in K^1}(2-\epsilon(e,K))\,|e|\)
- \(\epsilon(e,K)\) คือจำนวน 2-simplexes ที่มี edge \(e\) เป็น face

**เงื่อนไข:** \(K\) ต้องเป็น finite planar simplicial complex ตามนิยามของบทความ และทุกคู่ vertex ต้องมีระยะห่างอย่างน้อย 1 การใช้ \(P(K)\) ต้องคำนวณจาก incidence จริง ไม่ใช่แทนด้วยเส้นรอบรูปที่เดาเอา

**การใช้ในโครงการ:** V0.11–V0.15 พยายามสร้าง complex ที่ support ไม่เข้า open hole และหาขอบเขต uniform ของ \(A,P,\chi\) สำหรับทุก packing แต่ยังไม่ได้ bound ที่คมพอจะลด global upper bound 27

**ขอบเขต:** ผล F-G บน C24 complex หนึ่งชุดไม่ใช่ upper bound ของ packing ทุกชุด และการสร้าง universal hole-aware subcomplex ไม่รับรองว่า \(\chi=0\)

**ต้นฉบับในคลัง:** V0.11 FOLKMAN_GRAHAM_AUDIT_TH.md; V0.12 FG_THEOREM_AUDIT_TH.md; V0.13 UNIFORM_APCHI_CONTROL_TH.md; V0.14 BOUNDARY_EDGE_DECOMPOSITION_TH.md

**ตำแหน่ง:** บท 9, ภาคผนวก A และ D

## EXT-03 — Wengerodt 25-point square equality theorem (1987)
**ประเภท:** B — Imported theorem; historical proof route

**ข้อความที่ถูกนำมาใช้ใน V0.17–V0.20:**
สำหรับจุด 25 จุดใน unit square ระยะห่างต่ำสุดระหว่างคู่จุดไม่เกิน \(1/4\); หากระยะห่างต่ำสุดเท่ากับ \(1/4\) การจัดวางต้องเป็นกริด \(5\times5\) ตามสมมาตรของสี่เหลี่ยม

**การใช้:** สเกลจาก \([0,4]^2\) ไปยัง unit square โดยหารพิกัดด้วย 4 หากมี 25 จุดที่ระยะห่างอย่างน้อย 1 จะต้องเป็น equality configuration ซึ่งเมื่อสเกลกลับจะมีจุดกลาง \((2,2)\) อยู่ใน open hole

**ข้อควรระวัง:** ผลนี้เป็นเส้นทางหลักในเอกสาร V0.17–V0.20 เดิม แต่ใน Proof Companion และ literature audit ล่าสุดมีฐาน P25-EQ อีกทางจาก Nurmela–Östergård (1999) ซึ่งผ่าน audit คอมพิวเตอร์และข้อมูลประกอบภายหลัง จึงต้องแสดงประวัติการพึ่งพา Wengerodt และแยกฐาน NO99 ที่ใช้ในฉบับสถานะปัจจุบัน ห้ามนำสองแหล่งมาอ้างเหมือนเป็นการพิสูจน์เดียวกัน

**ตำแหน่ง:** บท 15, 16, 26 และภาคผนวก D

## EXT-04 — Nurmela–Östergård, More Optimal Packings of Equal Circles in a Square (1999)
**ประเภท:** B — Published computer-assisted result

**P25-UB:** บทความให้ผลสำหรับ \(n=25\) ว่าค่าระยะกระจายจุดสูงสุด \(d_{25}=1/4\) โดยกริด \(5\times5\) ทำค่าได้

**P25-EQ:** บทความและขั้นตอนคอมพิวเตอร์ที่ใช้รับรองการจัดวาง optimum ของ 25 จุดใน square มีความเป็นเอกลักษณ์ของรูปแบบกริด \(5\times5\) ภายใต้สมมาตรและการเปลี่ยนชื่อจุด เป็นฐานวรรณกรรมที่ใช้ตรวจ P25-EQ ใน Proof Companion ปัจจุบัน

**การแปลงระหว่าง point spreading กับ equal-circle packing:**
\[
r_n=\frac{d_n}{2d_n+2}.
\]
สำหรับ \(d_{25}=1/4\), ได้ \(r=1/10\). affine transformation ที่สอดคล้องคือ
\[
F(x,y)=\left(\frac1{10}+\frac45x,\frac1{10}+\frac45y\right).
\]
ระยะระหว่างจุดถูกคูณด้วย \(4/5\); \(1/4\) จึงสอดคล้องกับเส้นผ่านศูนย์กลางวงกลม \(1/5\). ต้องแสดงการแปลงไป–กลับเพื่อถ่ายโอน uniqueness ของ circle packing กลับมาเป็น point-spreading uniqueness

**วิธีพิสูจน์เชิงคอมพิวเตอร์ที่บทความใช้:**
- แบ่ง square เป็น 6×6 tiles และ enumerate tile combinations
- ใช้สมมาตร \(D_4\) ลดกรณีที่เทียบเท่ากัน
- initial elimination และ advanced elimination
- interval Newton/bisection (INTBIS) และ error squares
- Theorem 3 ใช้ยืนยัน existence/local uniqueness ภายใน error-square neighborhoods ที่กำหนด
- global conclusion ต้องเปรียบเทียบ combinations ที่เหลือทั้งหมด ไม่ใช่อาศัย local uniqueness ของ Theorem 3 เพียงอย่างเดียว

**ตัวเลขและการตีความ:**
- Table 3 ระบุ \(T=75,112,674\) initial symmetry-reduced combinations และ \(T'=136\) หลัง initial elimination ตามนิยามในตาราง
- Appendix แยกรายการ n=25 optimal combinations; ห้ามเหมารวมจำนวน 136 ของแต่ละ stage โดยไม่ระบุ stage
- บทความระบุว่าหลัง advanced elimination เหลือเฉพาะ optimal combinations

**สถานะการทำซ้ำของโครงการ:**
- ยังไม่ได้ทำซ้ำการค้นหา/การกำจัด 75,112,674 combinations
- การตรวจ rank/string 136 รายการและการสร้าง D4 orbit 136 รายการเป็นงานตรวจสอบของโครงการ ไม่ใช่การทำซ้ำ elimination algorithm ของบทความ

**ตำแหน่ง:** บท 11–15, 26, 32–35 และภาคผนวก D/F

## EXT-05 — Oler (1966), Packings with lacunae
**ประเภท:** F — Open source/theorem audit

ยืนยันข้อมูลบรรณานุกรมได้ แต่ยังไม่อ่าน full text และยังไม่ยืนยันนิยาม lacunae หรือข้อความ theorem จึงไม่มีสูตรหรือ theorem จาก Oler (1966) ที่ได้รับอนุญาตให้นำไปใช้ใน proof ปัจจุบัน ห้ามเดาเนื้อหาจากชื่อเรื่อง

**ตำแหน่ง:** บท 8, 30 และภาคผนวก D

---

# C. บัญชีผลลัพธ์ ทฤษฎีบท และบทตั้งของโครงการ

## IN-001 — C24 feasible witness
**รุ่นแรก:** V0.1 (รักษาต่อในทุกรุ่น)

ให้
\[
G=\{(i,j):i,j\in\{0,1,2,3,4\}\}\setminus\{(2,2)\}.
\]
มี 24 จุดใน \([0,4]^2\). จุดทุกคู่มีระยะอย่างน้อย 1 และทุกจุดห่างจากศูนย์กลาง \((2,2)\) อย่างน้อย 1

**เงื่อนไข:** open hole radius \(t\le1\); boundary allowed; minimum pairwise distance 1

**หลักฐาน:** exact integer witness; ตรวจความไม่ซ้ำและ 276 คู่

**สถานะ:** A+D — ACTIVE lower-bound witness

**ตำแหน่ง:** บท 6–7, 15, 26, 31

## IN-002 — Diameter-cover pigeonhole bound
**รุ่น:** V0.1–V0.2

- V0.1: 60 retained half-unit cells; each cell diameter squared \(1/2<1\); at most one point per cell จึง \(N^*\le60\)
- V0.2: 6×6 cells ตัด central 2×2 cells ที่อยู่ใน forbidden disk เหลือ 32 cells; each retained cell diameter squared \(8/9<1\); จึง \(N^*\le32\)

**เงื่อนไข:** cover ต้องครอบคลุม feasible domain ทุกจุด และ cell ทุก cell ต้องมี diameter strictly less than 1

**สถานะ:** A+D — HISTORICAL VALID bounds, superseded by sharper bounds

**ตำแหน่ง:** บท 8, ภาคผนวก B

## IN-003 — Theorem AB-01: Area-packing upper bound
**รุ่น:** V0.3

วาง disk รัศมี \(1/2\) รอบจุดทุกจุด:
- interiors ไม่ทับกัน
- disk ทุกวงอยู่ใน parallel body ของ square ที่ขยายออก \(1/2\)
- ไม่มี disk ใดเข้า open disk รัศมี \(1/2\) รอบ pond center
- พื้นที่ใช้ได้ไม่เกิน \(24\), จึง \(N\pi/4\le24\), และ \(N\le96/\pi<31\)
- เพราะ \(N\) เป็นจำนวนเต็ม ได้ \(N\le30\)

**เงื่อนไข:** center points อยู่ใน square และมีระยะอย่างน้อย 1 จากกันและจาก center ตามแบบจำลอง V0.3

**สถานะ:** A — HISTORICAL VALID, superseded by Oler upper bound 27

**ต้นฉบับ:** V0.3 PROOF_TH.md, Theorem AB-01

**ตำแหน่ง:** บท 8

## IN-004 — Finite-grid optimum certificates q=8, q=12, q=16
**รุ่น:** V0.4–V0.7

- q=8: finite-grid MILP optimum 24
- q=12: finite-grid MILP optimum 24; MIP gap 0
- q=16: exact weighted midpoint-clique cover certificate รวม weight 24 และครอบคลุม candidate points ทุกจุดของ denominator-16 grid; witness 24 จุดให้ lower bound

**เงื่อนไข:** ข้อสรุปครอบคลุมเฉพาะ candidate grid ที่กำหนด ไม่ได้ครอบคลุมพิกัด real/continuous โดยอัตโนมัติ

**ข้อผิดพลาดที่แก้แล้ว:** ห้ามนำ q=16 weighted clique cover ไปใช้เป็น continuous cover; V0.7 ตรวจพบ rational point \((7/10,7/10)\) ที่ coverage ต่ำกว่า 1

**สถานะ:** D — ACTIVE HISTORICAL COMPUTATIONAL RESULT; finite-grid only

**ต้นฉบับ:** V0.4 search/refinement bundles; V0.5 METHODS_AND_LIMITATIONS_TH.md; V0.6 PROOF_TH.md และ exact_clique_cover_certificate_q16.json; V0.7 FINITE_GRID_PROOF_Q16.md

**ตำแหน่ง:** บท 9, 31, ภาคผนวก B

## IN-005 — Continuous Oler upper bound \(N^*\le27\)
**รุ่น:** V0.7 และตรวจซ้ำ V0.8–V0.10

จาก EXT-01:
\[
N^*\le\frac{2}{\sqrt3}\,16+\frac12\,16+1
=\frac{32}{\sqrt3}+9<28.
\]
เพราะ \(1024<1083=3\cdot19^2\), ได้ \(32/\sqrt3<19\); จำนวนจุดเป็นจำนวนเต็มจึง \(N^*\le27\)

รวม IN-001:
\[
24\le N^*\le27.
\]

**เงื่อนไข:** ใช้ Oler inequality กับ convex hull ที่เข้า weakly admissible conditions; กรณี collinear แยกพิสูจน์

**สถานะ:** B+C — ACTIVE GLOBAL CONTINUOUS UPPER BOUND (ก่อน exact closure); ยังเป็น bound ที่ถูกต้องแม้หลัง base case exact

**ต้นฉบับ:** V0.7 CONTINUOUS_BOUND_PROOF_TH.md; V0.10 THEOREM_AUDIT_OLER_1961_TH.md

**ตำแหน่ง:** บท 8, 28–30

## IN-006 — Alternate continuous bounds 30 และ 32
**รุ่น:** V0.8–V0.10

- expanded-disk / integral cover bound: \(N^*\le30\) (valid but weaker than 27)
- 6×6 continuous diameter cover: ตัด 4 central cells เหลือ 32 cells; ได้ \(N^*\le32\)

**สถานะ:** A+D — HISTORICAL VALID but dominated by IN-005

**ต้นฉบับ:** V0.8 DOMAIN_DECOMPOSITION_AND_CERTIFICATES_TH.md; V0.10 RESULTS_REPORT_TH.md

**ตำแหน่ง:** บท 8, ภาคผนวก B

## IN-007 — Annular C24 simplicial complex certificate
**รุ่น:** V0.11

จาก C24 สร้าง square-annulus complex:
- \(V=24,E=48,F=24\)
- \(\chi=V-E+F=0\)
- \(A=12\)
- boundary edge 24 เส้น ยาวเส้นละ 1 จึง \(P=24\) ตาม Folkman–Graham definition

**เงื่อนไข:** เป็น complex สำหรับ witness C24 เฉพาะชุดนี้; ต้องตรวจ incidence และ support

**การใช้:** ตรวจว่า \(12+8\sqrt3<26\) ใน F-G expression สำหรับ complex นี้

**สถานะ:** A+D — ACTIVE HISTORICAL EXAMPLE, not universal upper-bound theorem

**ต้นฉบับ:** V0.11 ANNULAR_COMPLEX_C24_TH.md

**ตำแหน่ง:** บท 9, ภาคผนวก A

## IN-008 — Proposition V12-UHC: Universal Hole-Aware Subcomplex
**รุ่น:** V0.12

ให้ finite packing \(S\subset\Omega\), เลือก straight-line triangulation \(T\) ของ \(H=\operatorname{conv}(S)\) ที่ใช้ vertices เท่ากับ S และไม่มี Steiner vertices; retain ทุก simplex whose closed realization is disjoint from forbidden open disk. ผลเป็น finite simplicial subcomplex ที่มี vertex set เท่ากับ S และ support อยู่ใน allowed domain

**เงื่อนไข:** triangulation ของ convex hull ใช้จุด S ครบ; retention ใช้ closed geometric realization และ open forbidden disk

**ข้อจำกัด:** ไม่รับรองว่า support เป็น annulus, connected หรือมี \(\chi=0\); อาจมีหลาย components, isolated vertices หรือไม่มี 2-simplexes

**สถานะ:** A — ACTIVE CONSTRUCTION THEOREM; not enough for a uniform F-G bound

**ต้นฉบับ:** V0.12 UNIVERSAL_HOLE_AWARE_CONSTRUCTION_TH.md

**ตำแหน่ง:** บท 9, ภาคผนวก A

## IN-009 — Theorem V13-1: Pure Hole-Aware Complex
**รุ่น:** V0.13

สร้าง \(K_{\rm pure}(S,T)\) โดยเก็บ:
- singleton vertex ของทุกจุดใน S
- safe triangles whose closed realization avoids forbidden open disk
- all faces of those safe triangles
- ไม่เก็บ parent edges ที่ไม่เป็น face ของ safe triangle

ผลเป็น finite simplicial subcomplex ที่มี vertex set S, support อยู่ใน allowed domain และไม่มี dangling 1-simplex

**เงื่อนไข:** parent straight-line triangulation ของ convex hull; safe triangles เลือกจาก closed realization ที่ไม่ตัด open hole

**สถานะ:** A — ACTIVE STRUCTURAL THEOREM

**ต้นฉบับ:** V0.13 UNIFORM_APCHI_CONTROL_TH.md, Theorem V13-1

**ตำแหน่ง:** บท 9, ภาคผนวก A

## IN-010 — Dangling-edge deletion lemma
**รุ่น:** V0.13

ถ้า edge \(e\) มี incident 2-simplex เป็นศูนย์ \((\epsilon(e,K)=0)\), ลบ edge โดยคง vertices และ triangles:
\[
\Delta P=-2|e|,\qquad \Delta\chi=+1,
\]
จึง
\[
\Delta\left(\frac12P+\chi\right)=1-|e|\le0,
\]
เพราะ endpoints เป็น packing vertices และ \(|e|\ge1\)

**เงื่อนไข:** edge ไม่มี incident triangle; endpoints เป็น distinct packing points ที่ห่างกันอย่างน้อย 1

**สถานะ:** A — ACTIVE LEMMA

**ต้นฉบับ:** V0.13 UNIFORM_APCHI_CONTROL_TH.md; COUNTEREXAMPLES_AND_TOPOLOGY_TH.md

**ตำแหน่ง:** บท 9, ภาคผนวก A

## IN-011 — Uniform triangulation counts and perimeter controls
**รุ่น:** V0.13–V0.14

สำหรับ parent triangulation ของ convex polygon ที่มี n vertices รวม h boundary vertices:
\[
E_T=3n-h-3,\qquad E_{\rm int}=3n-2h-3.
\]

V0.13 ได้ขอบเขตหยาบ:
\[
A\le16-\pi,\quad P\le4\sqrt2(3n-6),\quad \chi\le n.
\]

V0.14 แยกขอบ Pure Complex:
\[
P=P_{\rm outer}+P_{\rm cut},
\]
และได้
\[
P(K_{\rm pure})\le16+4\sqrt2(3n-2h-3).
\]

**เงื่อนไข:** straight-line triangulation ของ convex hull, ไม่มี Steiner vertices, นับ boundary vertices h ให้ตรงกับ incidence formula; แต่ละ parent edge ยาวไม่เกิน square diagonal \(4\sqrt2\)

**สถานะ:** A — ACTIVE STRUCTURAL BOUNDS, too crude to improve 27

**ต้นฉบับ:** V0.13 UNIFORM_APCHI_CONTROL_TH.md; V0.14 UNIFORM_BOUNDARY_CONTROL_TH.md

**ตำแหน่ง:** บท 9, ภาคผนวก A

## IN-012 — Boundary decomposition and cut-perimeter counterexample
**รุ่น:** V0.14

แยก F-G perimeter ของ Pure Complex เป็น outer-boundary contribution และ pond-cut contribution. สำหรับ C24:
\[
P_{\rm outer}=16,\quad P_{\rm cut}=8,\quad P=24.
\]

จึงเป็น counterexample ต่อ conjecture ที่ว่า pond-cut boundary รวมต้องไม่เกิน \(2\pi\), เพราะ \(8>2\pi\)

**เงื่อนไข:** คำนวณจาก edge incidence ของ C24 complex; ไม่ใช่ universal lower bound ของทุก packing

**สถานะ:** A+D — ACTIVE NEGATIVE RESULT / COUNTEREXAMPLE

**ต้นฉบับ:** V0.14 BOUNDARY_EDGE_DECOMPOSITION_TH.md; edge_ledger_C24.csv

**ตำแหน่ง:** บท 9, ภาคผนวก A

## IN-013 — One-edge-flip local minimum and shortest separating cycle
**รุ่น:** V0.15

สองผลที่ต้องแยก:
1. ตรวจ one-edge-flip neighborhood ของ parent triangulation C24: มี 26 triangulations ที่ให้ค่า certificate เดียวกัน และ 3 ที่แย่กว่า จึงเป็น local minimum ใน neighborhood ที่กำหนด
2. shortest separating polygonal cycle ที่ใช้ vertices จาก C24 และล้อม disk มีความยาวต่ำสุด 8; ใช้ exact dynamic programming/cycle certificate และเหตุผลว่าอาจพิจารณา convex hull ของ cycle ได้

**เงื่อนไข:** ทั้งสองผลผูกกับ C24 และ neighborhood/candidate vertices ที่กำหนด ไม่ใช่ global minimum ของ triangulations ทุกชุดหรือ universal perimeter bound ของ arbitrary packing

**สถานะ:** D+A — ACTIVE LOCAL/FINITE-STRUCTURE RESULTS; not global upper bound

**ต้นฉบับ:** V0.15 TRIANGULATION_LOCAL_OPTIMUM_TH.md; SHORTEST_SEPARATING_CYCLE_TH.md; UNIFORMITY_LIMITATIONS_TH.md

**ตำแหน่ง:** บท 9, ภาคผนวก A

## IN-014 — Convex-hull containment theorem
**รุ่น:** V0.16

ถ้า S เป็น feasible packing ใน
\[
\Omega=[0,4]^2\setminus B^\circ((2,2),1)
\]
และ \(|S|\ge24\), แล้ว
\[
B((2,2),1)\subseteq \operatorname{conv}(S).
\]

แนวพิสูจน์: สมมติ hull พลาดจุดหนึ่งของ disk; ใช้ separating hyperplane เพื่อจำกัดพื้นที่ hull ที่เป็นไปได้; จำกัด perimeter; ใช้ Oler inequality ให้จำนวนจุดน้อยกว่า 24 ซึ่งขัดแย้ง

**เงื่อนไข:** ใช้ Oler (1961) ภายใต้ hypotheses ที่อธิบายในเอกสาร; มีการแยกกรณี collinear; numerical scan 20,001 directions เป็น sanity check ไม่ใช่ proof

**สถานะ:** A+C — ACTIVE PROJECT THEOREM; does not by itself reduce global bound 27 or establish \(N^*=24\)

**ต้นฉบับ:** V0.16 STRUCTURAL_HULL_THEOREM_TH.md

**ตำแหน่ง:** บท 9, ภาคผนวก D

## IN-015 — P25-UB: 25-point square upper bound
**รุ่นที่ใช้อ้างครั้งแรก:** V0.17; re-audited via NO99 2026-12-02–04

สำหรับ 25 จุดใน unit square:
\[
d_{25}\le\frac14,
\]
และตาราง \(5\times5\) ทำระยะต่ำสุด \(1/4\) ได้ จึง \(d_{25}=1/4\)

**เงื่อนไข:** square is the closed unit square; d25 เป็น maximum possible minimum pairwise separation among 25 points

**สถานะ:** B — ACTIVE IMPORTED THEOREM/BOUND

**ตำแหน่ง:** บท 10–14

## IN-016 — P25-EQ: 25-point square equality rigidity
**รุ่นที่ใช้ครั้งแรกในโครงการ:** V0.17 ผ่าน Wengerodt (1987); ฐานปัจจุบันตรวจเพิ่มผ่าน NO99 (1999)

ถ้า 25 จุดใน unit square มีระยะห่างทุกคู่ไม่น้อยกว่า \(1/4\), แล้วการจัดวางต้องเป็น 5×5 square grid, up to square symmetries and relabeling

**ความสำคัญ:** P25-UB เพียงอย่างเดียวบอกแค่ว่ามี 25 จุดได้ก็ต่อเมื่อ equality; P25-EQ บังคับว่าตำแหน่งกลาง \((1/2,1/2)\) ต้องเป็นหนึ่งในจุด จึงตัด 25-point packing ในโดเมนที่ตัด open central hole ออก

**ฐานหลักฐานปัจจุบัน:** NO99 (1999) computer-assisted global optimality result. ต้องอธิบายความเชื่อมโยง circle packing ↔ point spreading ผ่าน affine map, global tile-combination elimination และ Theorem 3 ที่เป็น local interval-Newton certification ไม่ใช่ global proof เพียงลำพัง

**ข้อจำกัดการทำซ้ำ:** โครงการยังไม่ได้รัน elimination ของ 75,112,674 initial combinations เอง; project record/D4 checks เป็นการตรวจโครงสร้างและ data ที่เหลือ ไม่ใช่ reproduction ของ search ทั้งชุด

**สถานะ:** B — ACTIVE IMPORTED PUBLISHED COMPUTER-ASSISTED RESULT; project has audited important data and structural reconstruction, not reproduced original full computation

**ตำแหน่ง:** บท 12–15, 26, 32–35

## IN-017 — Scaling lemma and exact base-domain deduction
**รุ่น:** V0.17–V0.18

ให้ 25-point feasible set in \([0,4]^2\) มี minimum separation \(\ge1\). Scaling \(T(x,y)=(x/4,y/4)\) ให้ 25 points in unit square with separation \(\ge1/4\). By P25-EQ it must be full 5×5 grid, so after scaling back it includes \((2,2)\), forbidden by positive-radius open hole. Thus \(N^*(t)\le24\). Combine with C24 for \(0<t\le1\):
\[
N^*(t)=24\qquad(0<t\le1).
\]

**เงื่อนไข:** central open hole radius \(t>0\); square side 4; separation 1; P25-EQ applies

**สถานะ:** C — ACTIVE DEDUCTION (current P25 basis should cite NO99; preserve Wengerodt as historical earlier route)

**ตำแหน่ง:** บท 15, 26

## IN-018 — Parameter-family theorem
**รุ่น:** V0.18

สำหรับ
\[
\Omega_{s,r}=[0,4s]^2\setminus B^\circ((2s,2s),r),
\]
เมื่อ \(s>0\), \(0<r\le s\), และ minimum separation \(s\),
\[
N^*(s,r)=24.
\]

พิสูจน์ด้วยการ normalize ด้วย \(1/(4s)\) หรือสเกลให้ separation เป็น 1; upper bound ใช้ P25-EQ และ positive central hole; lower bound ใช้ scaled C24 ซึ่งอยู่ภายนอก/บน hole เมื่อ \(r\le s\)

**เงื่อนไข:** \(s>0\), \(0<r\le s\), square side \(4s\), hole center at square center, open hole, separation \(s\)

**สถานะ:** C — ACTIVE PARAMETER THEOREM; source dependency must be updated to current P25-EQ basis

**ต้นฉบับ:** V0.18 PARAMETER_FAMILY_THEOREM_TH.md

**ตำแหน่ง:** บท 27

## IN-019 — Augmentation Lemma
**รุ่น:** V0.19; restated/refined V0.20

Normalize to square \([0,4]^2\), center c, unit separation. Let S be feasible outside/on hole radius t. Let T be a finite unit-separated set in the closed disk of radius \(R\) about the center, with \(R<2\) so \(c+T\subset Q\). If \(t\ge1+R\), then for all p in S and u in T:
\[
|p-(c+u)|\ge |p-c|-|u|\ge t-R\ge1.
\]
Thus \(S\cup(c+T)\) is a unit-separated packing in the full square and contains \(|S|+|T|\) points.

By P25-UB, total \(\le25\). If equality occurs, P25-EQ forces the full 5×5 grid. If the chosen supplemental set is not a subset of that grid, equality is impossible; hence
\[
|S|+|T|\le24,\qquad |S|\le24-|T|.
\]

**เงื่อนไข:** T internally unit-separated; T inside closed radius-R disk; R<2; c+T lies in square; t≥1+R; use P25-EQ only when excluding equality 25

**สถานะ:** A+C — ACTIVE GENERAL LEMMA / UPPER-BOUND ENGINE

**ต้นฉบับ:** V0.19 AUGMENTATION_LEMMA_TH.md; V0.20 AUGMENTATION_THEOREM_TH.md

**ตำแหน่ง:** บท 16

## IN-020 — Augmentation bounds T1, T7, T9, T13
**รุ่น:** V0.19

- T1: one central point; \(t>1\) gives \(N^*(t)\le23\). At equality 24 the full grid would be forced, but its nearest ring is not feasible for t>1.
- T7: 7-point hexagonal cluster, radius R=1; \(t\ge2\) gives \(N^*(t)\le17\).
- T9: rotated 3×3 grid, radius \(R=\sqrt2\); \(t\ge1+\sqrt2\) gives \(N^*(t)\le15\).
- T13: triangular-lattice cluster of 13 points, radius \(R=\sqrt3\); \(t\ge1+\sqrt3\) gives \(N^*(t)\le11\).

**เงื่อนไข:** each T_i must be verified as unit-separated and enclosed in radius R; apply IN-019

**สถานะ:** A+C+D — ACTIVE HISTORICAL AUGMENTATION CERTIFICATES; some thresholds improved in V0.20

**ต้นฉบับ:** V0.19 AUGMENTATION_LEMMA_TH.md; v019_certificate.json

**ตำแหน่ง:** บท 17–19, ภาคผนวก C

## IN-021 — Circular Augmentation certificates T7–T16
**รุ่น:** V0.20

Each T_m is a rational/unit-separated supplemental set and is contained in a certified disk of radius R_m. Use \(t\ge1+R_m\) with IN-019; if T_m is not a subset of the 5×5 equality grid, equality 25 is impossible, so \(N^*(t)\le24-m\).

| Set | Number of supplemental points | Certified R / threshold t | Upper bound |
|---|---:|---:|---:|
| T7 | 7 | R=1; t≥2.000 | 17 |
| T8 | 8 | R≈1.154; t≥2.154 | 16 |
| T9 | 9 | R≈1.308; t≥2.308 | 15 |
| T10 | 10 | R≈1.407; t≥2.407 | 14 |
| T11 | 11 | R≈1.463; t≥2.463 | 13 |
| T12 | 12 | R≈1.516; t≥2.516 | 12 |
| T13 | 13 | R≈1.620; t≥2.620 | 11 |
| T14 | 14 | R≈1.666; t≥2.666 | 10 |
| T15 | 15 | R≈1.765; t≥2.765 | 9 |
| T16 | 16 | R≈1.809; t≥2.809 | 8 |

**ข้อควรระวัง:** ค่า R เป็น certified rational enclosure ตาม certificate และอาจไม่ใช่ radius ที่เล็กที่สุดจริง; threshold numbers are rounded display values from the source table. The full certificate must be checked before typesetting exact algebraic/rational values. T10–T16 candidate generation used numerical search, then fixed rational coordinates and exact verification; the heuristic itself is not part of the proof.

**สถานะ:** A+C+D — ACTIVE CERTIFICATE FAMILY; not exact optima for all radii

**ต้นฉบับ:** V0.20 AUGMENTATION_THEOREM_TH.md; AUGMENTATION_POINTS.csv; v020_certificate.json; verify_v020.py

**ตำแหน่ง:** บท 18–20, ภาคผนวก C

## IN-022 — Exact geometric endpoints \(t=\sqrt8\) and \(t>\sqrt8\)
**รุ่น:** V0.19 onward

At \(t=\sqrt8\), only the four square corners have distance at least \(\sqrt8\) from center, so \(N^*(\sqrt8)=4\). For \(t>\sqrt8\), the open disk covers the entire square, so the feasible domain is empty and \(N^*(t)=0\).

**สถานะ:** A — ACTIVE ELEMENTARY EXACT RESULTS

**ตำแหน่ง:** บท 28

## IN-023 — Lobe-capacity theorem
**รุ่น:** V0.21 (used in V0.22–V0.23)

For
\[
Q=\{(x,y)\in[0,2]^2:x^2+y^2\ge4\},
\]
a 1-separated point set has at most 5 points. Split Q into V, H, C with capacities at most 2, 2, and 1 respectively; a 5-point witness shows the bound is sharp.

**เงื่อนไข:** normalized corner lobe Q; Euclidean pairwise separation ≥1

**สถานะ:** A — ACTIVE CORE LEMMA FOR T2 PROOF

**ต้นฉบับ:** V0.21 T2_LOBE_DECOMPOSITION_TH.md; restated in V0.22/V0.23 proof bundles

**ตำแหน่ง:** บท 22

## IN-024 — Original Seam-Proximity Lemma (V0.22)
**รุ่น:** V0.22

สำหรับ 5-point 1-separated set in Q, at least one point lies within
\[
\rho_0=\frac{\sqrt{104}}{25}<\frac12
\]
of each seam endpoint E=(2,0), N=(0,2); the two points need not be the same point. This prevents two adjacent full lobes from being joined across an empty seam.

**สถานะ:** F→SUPERSEDED PROOF — retained historical statement, but the V0.22 derivation contains a step later identified as invalid and corrected in V0.23. Do not reproduce the old proof as valid.

**ต้นฉบับ:** V0.22 SEAM_PROXIMITY_LEMMA_TH.md; RESULTS_REPORT_TH.md

**ตำแหน่ง:** ภาคผนวก E; corrected proof in บท 23

## IN-025 — Corrected Seam-Proximity Lemma
**รุ่น:** V0.23

ใช้
\[
w=2-\sqrt2,\quad \delta=\sqrt{1-w^2},\quad
\rho=\frac{\sqrt{104}}{25},\quad \eta=1-\rho.
\]
แบ่ง Q เป็น V, H, C with capacities 2,2,1. For every 5-point 1-separated set X in Q:
\[
\operatorname{dist}(X,E)<\rho,\qquad
\operatorname{dist}(X,N)<\rho.
\]
The proof uses \(\sqrt2>7/5\) to get \(\delta>4/5\), then shows the lower y-coordinate in V is <2/5; if not, the higher point in V would be within distance <1 of the unique point in C. It then derives \(|p-E|^2<104/625=\rho^2\). Coordinate symmetry gives the N statement.

**เงื่อนไข:** exactly 5 points in standard lobe Q, pairwise distances ≥1; endpoint locations E,N as defined; strict inequalities must be maintained

**สถานะ:** A — ACTIVE CORRECTED LEMMA; supersedes old V0.22 proof

**ต้นฉบับ:** V0.23 CORRECTED_SEAM_PROXIMITY_LEMMA_TH.md

**ตำแหน่ง:** บท 23

## IN-026 — Empty-seam incompatibility for two full lobes
**รุ่น:** V0.22, proof corrected/reused in V0.23

If the common seam is empty and both adjacent lobes have 5 points, IN-025 supplies one point from each lobe within \(\rho\) of their common seam endpoint. Their distance is <\(2\rho<1\), contradiction. Therefore an empty seam cannot join two full 5-point lobes.

**เงื่อนไข:** two adjacent normalized lobes; seam endpoint shared; seam itself unoccupied; each lobe has 5 points

**สถานะ:** C — ACTIVE DEDUCTION FROM IN-025

**ตำแหน่ง:** บท 23–24

## IN-027 — One-end clearance lemma
**รุ่น:** V0.23

For a 4-point 1-separated set \(Y\subset Q\), if every point has clearance at least \(\eta\) from one endpoint E, then at least one point lies within \(\rho\) of the other endpoint N:
\[
\min_{y\in Y}|y-N|<\rho.
\]

**เงื่อนไข:** 4 points in Q; pairwise separation ≥1; all four points have distance ≥η from E; constants \(\rho,\eta\) from IN-025

**สถานะ:** A — ACTIVE CLEARANCE LEMMA

**ต้นฉบับ:** V0.23 CLEARANCE_CAPACITY_LEMMAS_TH.md

**ตำแหน่ง:** บท 24

## IN-028 — Two-end clearance capacity theorem
**รุ่น:** V0.23

If a 1-separated set \(Y\subset Q\) has every point at distance at least \(\eta\) from both E and N, then
\[
|Y|\le3.
\]

Proof by contradiction: if 4 points existed, IN-027 would force a point within \(\rho\) of N, contradicting the assumed clearance \(\eta=1-\rho>\rho\).

**เงื่อนไข:** standard lobe Q; pairwise separation ≥1; two-end clearance ≥η

**สถานะ:** A — ACTIVE CAPACITY THEOREM

**ต้นฉบับ:** V0.23 CLEARANCE_CAPACITY_LEMMAS_TH.md

**ตำแหน่ง:** บท 24

## IN-029 — Seam counting identity and vertex-cover reduction
**รุ่น:** V0.22–V0.23

Let \(n_i\le5\) be occupancy in each of four lobes including seam endpoints assigned to adjacent lobes; let k be number of occupied seam endpoints; let \(d_i=5-n_i\), \(D=\sum_i d_i\). Since each occupied seam endpoint is counted twice in \(\sum_i n_i\),
\[
N+k=\sum_{i=1}^4n_i=20-D,
\qquad N=20-k-D.
\]

Every empty seam edge must be incident to at least one deficient lobe by IN-026. Thus deficient lobes form a vertex cover of the graph made from empty edges of cycle \(C_4\).

**เงื่อนไข:** lobe count convention includes each seam endpoint in its two incident lobes; N counts actual distinct points; k corrects duplicate seam counting

**สถานะ:** A — ACTIVE COUNTING IDENTITY AND GRAPH REDUCTION

**ต้นฉบับ:** V0.22 T2_VERTEX_COVER_REDUCTION_TH.md; V0.23 T2_EXACT_OPTIMUM_PROOF_TH.md

**ตำแหน่ง:** บท 24

## IN-030 — Exact T2 upper bound \(N^*(2)\le16\)
**รุ่น:** V0.23

Use k=0,1,2,3,4 and identity N=20−k−D:
- k=4: N≤16 directly
- k=3: at least one deficient lobe, D≥1, so N≤16
- k=2: opposite empty seams require D≥2 by vertex cover; adjacent empty seams with D=1 are ruled out by two-end clearance capacity; hence D≥2 and N≤16
- k=1: empty-edge graph is path P4; exclude all three minimum vertex-cover patterns for N=17 by two-end or one-end clearance, forcing D≥3; then N≤16
- k=0: empty-edge graph is C4; exclude D=2 and D=3 cases using IN-027/028 and the lobe/endpoint proximity constraints; hence N≤16

**เงื่อนไข:** all preceding lemmas and correct seam counting; case table must be reproduced without omitting the k=0 cases

**สถานะ:** A — ACTIVE PROJECT PROOF

**ต้นฉบับ:** V0.23 T2_EXACT_OPTIMUM_PROOF_TH.md; OCCUPIED_SEAM_CASE_TABLE_TH.md

**ตำแหน่ง:** บท 25

## IN-031 — Exact T2 lower witness and optimum
**รุ่น:** V0.21 witness, V0.23 exact closure

A 16-point rational/integer witness in the domain \(D_2=[-2,2]^2\setminus B^\circ((0,0),2)\) has all pairwise distances at least 1. Combined with IN-030:
\[
\boxed{N^*(2)=16}.
\]

**เงื่อนไข:** witness must lie in square, outside/on open radius-2 disk, and all 120 pairs satisfy separation ≥1

**สถานะ:** A+D — ACTIVE EXACT RESULT

**ต้นฉบับ:** V0.23 t2_witness_16.csv; verify_v023.py; T2_EXACT_OPTIMUM_PROOF_TH.md

**ตำแหน่ง:** บท 25, 31

## IN-032 — NO99 136-record boundary-assignment orbit reconstruction
**วันที่ตรวจ:** 2026-12-04

For n=25 in the 6×6 tiling, nine points lie on internal tile boundaries. Choosing one incident tile for each boundary point gives 1024 representative assignments. Under \(D_4\), Burnside fixed counts yield:
\[
(1024+0+0+0+0+0+32+32)/8=136.
\]
Project verifier generates 136 canonical orbit representatives and matches all 136 records in the author-hosted “25” listing exactly, with no missing records, extras or rank mismatches. A representative maps to the 36-bit string/rank 397525108 matching the supplied journal page 456.

**เงื่อนไข:** use the stated 6×6 tile order, boundary assignment convention, D4 actions, inverse-lex rank rule and frozen author-hosted listing; exact enumeration and comparison are required

**สถานะ:** D — PROJECT-DERIVED EXACT DATA/STRUCTURE RECONSTRUCTION; not the original global elimination proof

**Does not prove:** It does not reproduce the 75,112,674 initial-combination elimination, does not independently prove that no other 25-point configurations exist, and does not replace Proceedings [17]

**ต้นฉบับ:** NO99_N25_UPLOADED_SOURCE_AUDIT_2026-12-04_TH.md; NO99_N25_BOUNDARY_ORBIT_RECONSTRUCTION_2026-12-04_TH.md; verification/NO99_N25_RECORD_VERIFIER/

**ตำแหน่ง:** บท 32–34, ภาคผนวก F

---

# D. สูตร ตัวตน และผลเชิงคำนวณที่ไม่ควรเรียกเป็นทฤษฎีบทใหม่

| ID | รายการ | Formula / result | รุ่น | สถานะและตำแหน่ง |
|---|---|---|---|---|
| FX-01 | Minimum separation | \(\delta(S)=\min_{p\ne q}|p-q|\) | ทุกเล่ม | นิยาม; บท 2–4 |
| FX-02 | Packing number | \(N^*(t)=\max\{|S|:S\subset\Omega_t,\ |p-q|\ge1\}\) | ทุกเล่ม | นิยาม; บท 4 |
| FX-03 | Grid candidate model | binary independent-set / conflict graph on q-grid | V0.4–0.6 | finite model; บท 9 |
| FX-04 | Clique-cover inequality | \(|S|\le\sum_m w_m|S\cap C_m|\le\sum_m w_m\) | V0.6 | finite certificate; บท 9,31 |
| FX-05 | Folkman–Graham perimeter | \(P(K)=\sum_e(2-\epsilon(e,K))|e|\) | V0.11 onward | imported definition; บท 9 |
| FX-06 | Euler characteristic | \(\chi=V-E+F\) | V0.11 onward | topological identity; บท 9 |
| FX-07 | Parent triangulation edge count | \(E_T=3n-h-3\), \(E_{\rm int}=3n-2h-3\) | V0.14 | derived count; บท 9 |
| FX-08 | Circle/point transform | \(r_n=d_n/(2d_n+2)\) | V0.17/NO99 audit | imported conversion; บท 11 |
| FX-09 | Parameter normalization | scale square by \(1/(4s)\) | V0.18 | scaling identity; บท 27 |
| FX-10 | Augmentation counting | \(|S|+|T|\le25\), or \(\le24\) when equality grid excluded | V0.19–20 | follows from IN-019 and P25; บท 16 |
| FX-11 | Lobe deficit | \(d_i=5-n_i,\ D=\sum_i d_i\) | V0.22–23 | case-count notation; บท 24 |
| FX-12 | Seam count correction | \(N=20-k-D\) | V0.22–23 | identity; IN-029 |
| FX-13 | NO99 Burnside count | 136 orbits from 1024 assignments | 2026-12-04 | exact reconstruction; IN-032 |

---

# E. Version-by-version inventory and TOC reconciliation

| รุ่น | รายการหลักที่เพิ่ม/แก้ | สถานะเมื่อใช้ในหนังสือ | TOC |
|---|---|---|---|
| POND V0.1 | IN-001, IN-002 (60-cell cover), model definitions | C24 witness active; bound 60 historical | บท 4,6,8 |
| POND V0.2 | 32-cell cover and independent witness audit | historical valid bound | บท 7–8 |
| V0.3 | IN-003 Theorem AB-01, continuous upper bound 30 | valid but superseded | บท 8 |
| V0.4 (all q-grid bundles) | q=8,12 MILP; q=16 witness and search attempts | finite-grid only; q16 full MILP initially inconclusive | บท 9, ภาคผนวก B |
| V0.5 | D4 symmetry, clique constraints, spatial branches | method/candidate reduction, not theorem closing continuous case | บท 9 |
| V0.6 | IN-004 exact 644-clique weighted certificate, total weight 24 | exact finite q=16 result only | บท 9,31 |
| V0.7 | IN-005 Oler UB 27; finite/continuous scope correction | active continuous bound; explicit no transfer of q16 proof | บท 8–9 |
| V0.8 | IN-006 alternate bounds 30/32; literature review | valid but weaker; Oler 1966 still unverified | บท 8–9 |
| V0.9 | FG annulus route as conditional target; rational witness search | conditional F only; no UB25 theorem | บท 9,30 |
| V0.10 | EXT-01 source audit, continuous integral cover, exact Oler arithmetic | retain imported theorem and scope audit | บท 8,30 |
| V0.11 | IN-007 C24 annular complex and F-G audit | exact for C24, not universal | บท 9, App A |
| V0.12 | IN-008 universal hole-aware subcomplex | active construction; no universal annulus/chi | บท 9, App A |
| V0.13 | IN-009 Pure Complex; IN-010 dangling-edge deletion; counterexamples | active structural results | บท 9, App A |
| V0.14 | IN-011 perimeter formulas; IN-012 boundary decomposition and cut=8 | active coarse bounds and negative result | บท 9, App A |
| V0.15 | IN-013 one-flip local result; shortest separating cycle 8 | C24-local/finite structural results | บท 9, App A |
| V0.16 | IN-014 convex-hull containment | active theorem; does not close optimum | บท 9 |
| V0.17 | IN-015/016 via Wengerodt; IN-017 exact base \(N^*=24\) | historical proof route; current P25 source audit also uses NO99 | บท 15,26 |
| V0.18 | IN-018 parameter family theorem; P25 literature audit | active family result; update citation basis to current P25-EQ audit | บท 27 |
| V0.19 | IN-019 augmentation lemma; IN-020 T1/T7/T9/T13 | active upper bounds; preserve imported dependency | บท 16–19 |
| V0.20 | IN-021 T8–T16; exact rational certificates | active upper-bound certificates; not optima | บท 18–20 |
| V0.21 | IN-023 lobe capacity 5; T7 bound 17 at t=2 | active intermediate lobe lemma; 16/17 gap open | บท 21–22 |
| V0.22 | IN-024 seam proximity; IN-029 reduction to C4 vertex cover | keep as historical; one proof step invalid and corrected | บท 23–24 / App E |
| V0.23 | IN-025–031 corrected seam, clearance, case proof, exact T2 | active exact proof \(N^*(2)=16\) | บท 23–25,31 |
| NO99 audits 2026-12-02–04 | EXT-04 P25-EQ review; IN-032 136-record D4 reconstruction | strong source/data audit; full search reproduction not done | บท 13–15,32–35 |

---

# F. รายการที่ต้องจัดการเป็นพิเศษก่อนล็อกสารบัญ

## F1. V0.22 → V0.23 erratum
- Preserve V0.22's seam-proximity statement as a historical result.
- Do not reproduce its invalid intermediate comparison involving the V/H/C partition as a valid proof.
- Replace the main-text proof with V0.23 CORRECTED_SEAM_PROXIMITY_LEMMA_TH.md.
- Include a short erratum note and a detailed historical explanation in Appendix E.

## F2. Wengerodt → NO99 proof dependency
- V0.17–V0.20 historically used Wengerodt (1987).
- Current Proof Companion / literature audit separates P25-UB and P25-EQ and uses NO99 (1999) as a published computer-assisted alternative basis.
- The final book must state which source is the principal imported theorem for the current argument, while retaining Wengerodt as the earlier proof route and documenting source concerns separately.
- Do not claim our project repeated 75,112,674 combinations.

## F3. NO99 stage counts
Keep three distinct ideas separate:
1. Table 3 T=75,112,674 initial symmetry-reduced combinations.
2. Table 3 T'=136 after the stated initial elimination stage.
3. Appendix / author-hosted listing of 136 n=25 optimal combinations; project reconstructs 136 D4 boundary-assignment orbits from 1024 assignments and matches all 136 frozen records.

Do not collapse the three stages into one sentence saying "136 remained after all elimination" unless the primary article explicitly supports that statement with its exact stage.

## F4. Exact values versus bounds
- Exact: \(N^*(t)=24\) for \(0<t\le1\); \(N^*(2)=16\); \(N^*(\sqrt8)=4\); \(N^*(t)=0\) for \(t>\sqrt8\); \(N^*(s,r)=24\) for \(s>0,0<r\le s\).
- Bounds only: all other intervals in V0.19–V0.20 unless a later exact proof exists.
- V0.20's T8–T16 numbers are upper-bound certificates, not actual optima.
- q-grid optimum 24 is finite-grid only.

## F5. Oler (1966)
The bibliography can be included; theorem content cannot be cited until the source is read and audited. Keep this as a research-status note, not a proved theorem.

## F6. NO99 full computational reproduction
The current checks establish exact data/structure for the uploaded 25-point coordinate witness and 136 records. They do not reproduce the full initial and advanced elimination. The full reproduction requires the underlying algorithm details and Proceedings [17] proof-of-correctness source, which remains an open work package.

---

# G. File-to-entry source register

| Source file / bundle | Inventory entries | Notes |
|---|---|---|
| POND V0.1 README, certificate.json, candidate/cover CSV | IN-001, IN-002 | 60-cell cover; 24-point witness |
| POND V0.2 README, independent audit, certificate and 32-cell CSV | IN-001, IN-002 | 32-cell cover |
| V0.3 PROOF_TH.md | IN-003 | Theorem AB-01 |
| V0.4 q8/q12/q16 search bundles | IN-004 | finite-grid MILP and witness checks |
| V0.5 METHODS_AND_LIMITATIONS_TH.md | IN-004 | D4, clique, spatial branch |
| V0.6 PROOF_TH.md, RESULTS_REPORT_TH.md, exact clique JSON | IN-004, FX-04 | 644-clique exact finite certificate |
| V0.7 CONTINUOUS_BOUND_PROOF_TH.md | IN-005 | Oler UB 27 |
| V0.8 DOMAIN_DECOMPOSITION_AND_CERTIFICATES_TH.md | IN-006 | 30/32 bounds |
| V0.9 LITERATURE_REVIEW_TH.md, RESULTS_REPORT_TH.md | EXT-01, EXT-02, EXT-05, IN-005 | conditional annular route |
| V0.10 THEOREM_AUDIT_OLER_1961_TH.md | EXT-01, IN-005, IN-006 | theorem hypotheses / exact arithmetic |
| V0.11 ANNULAR_COMPLEX_C24_TH.md, FOLKMAN_GRAHAM_AUDIT_TH.md | EXT-02, IN-007 | specific complex |
| V0.12 UNIVERSAL_HOLE_AWARE_CONSTRUCTION_TH.md, FG_THEOREM_AUDIT_TH.md | EXT-02, IN-008 | universal subcomplex proposition |
| V0.13 UNIFORM_APCHI_CONTROL_TH.md, COUNTEREXAMPLES_AND_TOPOLOGY_TH.md | IN-009, IN-010, IN-011 | pure complex and dangling-edge lemma |
| V0.14 BOUNDARY_EDGE_DECOMPOSITION_TH.md, UNIFORM_BOUNDARY_CONTROL_TH.md | IN-011, IN-012 | outer/cut boundaries |
| V0.15 TRIANGULATION_LOCAL_OPTIMUM_TH.md, SHORTEST_SEPARATING_CYCLE_TH.md | IN-013 | local/cycle certificates |
| V0.16 STRUCTURAL_HULL_THEOREM_TH.md | IN-014 | full project theorem |
| V0.17 FINAL_PROOF_TH.md, WENGERODT_PROOF_GUIDE_TH.md | EXT-03, IN-015–017 | earlier imported proof route |
| V0.18 PARAMETER_FAMILY_THEOREM_TH.md | IN-018 | parameter family |
| V0.19 AUGMENTATION_LEMMA_TH.md | IN-019, IN-020 | T1/T7/T9/T13 |
| V0.20 AUGMENTATION_THEOREM_TH.md, AUGMENTATION_POINTS.csv | IN-019, IN-021 | T7–T16 exact rational sets |
| V0.21 T2_LOBE_DECOMPOSITION_TH.md, T7_AUGMENTATION_PROOF_TH.md | IN-023, IN-020 | lobe capacity and 17-point bound |
| V0.22 SEAM_PROXIMITY_LEMMA_TH.md, T2_VERTEX_COVER_REDUCTION_TH.md | IN-024, IN-029 | historical version; proof erratum |
| V0.23 CORRECTED_SEAM_PROXIMITY_LEMMA_TH.md, CLEARANCE_CAPACITY_LEMMAS_TH.md, OCCUPIED_SEAM_CASE_TABLE_TH.md, T2_EXACT_OPTIMUM_PROOF_TH.md | IN-025–031 | current exact T2 proof chain |
| NO99 source audit / boundary-orbit reconstruction / verifier directory | EXT-04, IN-032 | 136 record audit; not 75m-search reproduction |

---

# H. Final TOC placement checklist

| Inventory cluster | Master TOC | Required before final lock |
|---|---|---|
| Definitions, C24, early bounds | Part I–II, Chapters 1–8 | Check original definitions remain consistent |
| Finite-grid and topology/complex line | Part II, Chapter 9 + Appendix A/B | Decide whether Chapter 9 needs splitting into separate chapters |
| Oler, F-G, P25, NO99 | Part III and Appendix D/F | Confirm precise source pages, theorem numbers and translations |
| Augmentation and T1–T16 | Part IV, Chapters 16–20 | Verify each coordinate certificate and exact threshold |
| Lobe/seam/clearance/T2 | Part V, Chapters 21–25 | Reproduce all case tables and 120-pair witness check |
| Parameter family and exact-value table | Part VI, Chapters 26–30 | Reconcile all intervals and distinguish exact values from bounds |
| Verifiers, NO99 audit, reproduction | Part VII, Chapters 31–36 | Keep exact data audit separate from full computational reproduction |

---

# I. Audit conclusion and next pass

**Completed in this first consolidated pass:**
- Identified the principal named theorem/proposition/lemma statements in each release V0.1–V0.23.
- Recorded assumptions and the dependencies that matter for the current proof.
- Separated imported theorems from project proofs and exact computational checks.
- Identified the V0.22 proof correction, the V0.17–V0.18 historical Wengerodt dependency, the current NO99 P25 basis, and the unfinished full NO99 reproduction.
- Mapped every inventory cluster to the working Master TOC and the original bundle/file where the relevant proof appears.

**Not yet complete:**
- Line-by-line comparison of every formula and every proof step against all duplicated historical files.
- Independent rerun of every version's verifier and re-validation of every CSV/JSON certificate.
- Full source/proof-of-correctness audit of NO99 Proceedings [17] and a reproduction of its 75,112,674-combination elimination.
- Finalized exact values of every T8–T16 radius certificate for publication typography; use the attached rational certificates rather than rounded display values.

**Decision:** The Master TOC should remain a working version. The next stage is a proof-level audit sheet for each inventory entry (statement → assumptions → proof steps → verifier → source → supersession). Only after those sheets are complete should chapter numbering be locked and the main book manuscript begin.
