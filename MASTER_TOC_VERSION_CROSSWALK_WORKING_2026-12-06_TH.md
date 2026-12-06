# P.A.R.A.M.Y — EXP-MATH-007
# Master Table of Contents และ Version-to-Chapter Crosswalk
## Working editorial document — 2026-12-06

สถานะเอกสาร: **ฉบับทำงานสำหรับตรวจเทียบต้นฉบับ (NOT FINAL TOC)**

เอกสารนี้กำหนดให้โครงสร้าง 7 ภาคที่ตกลงกันเป็นโครงหลักของหนังสือ และเชื่อมเนื้อหาจากแพ็กเกจต้นฉบับ V0.1–V0.23, Proof Companion, literature audits และเอกสารตรวจสอบ NO99 ที่ตามมาภายหลัง เป้าหมายคือไม่ให้บทพิสูจน์ ผลเชิงโครงสร้าง ข้อจำกัด ความผิดพลาดที่แก้ไขแล้ว หรือประวัติการพัฒนาสูญหายไปเมื่อเรียบเรียงเป็นหนังสือ

**หลักการสำคัญ:** เวอร์ชันเก่าเป็นหลักฐานทางประวัติศาสตร์ ไม่ได้หมายความว่าข้อความทุกข้อยังเป็นข้อสรุปที่ถูกต้องในฉบับปัจจุบัน หนังสือจะระบุให้ชัดว่าผลใดเป็นบทพิสูจน์ของโครงการ ผลใดเป็นทฤษฎีบทจากวรรณกรรม ผลใดเป็นการอนุมานจากทฤษฎีบทภายนอก ผลใดเป็น exact computational check และผลใดเป็นเพียงการทดลองหรือเส้นทางที่ถูกแทนที่

---

# Part I — พื้นฐานทางคณิตศาสตร์และการกำหนดปัญหา

### บทที่ 1 บทนำและที่มาของปัญหา
- ปัญหาการจัดวางจุดที่มีระยะห่างขั้นต่ำภายในบริเวณที่มีสิ่งกีดขวาง
- เหตุผลที่ต้องหาจำนวนจุดสูงสุด ไม่ใช่เพียงวางชุดจุดตัวอย่าง
- ขอบเขตของงาน P.A.R.A.M.Y EXP-MATH-007 และสิ่งที่ไม่ใช่เป้าหมายของเล่ม

### บทที่ 2 พื้นฐานเรขาคณิตยุคลิดและระยะทาง
- ระยะยุคลิด ระยะกำลังสอง วงกลมเปิด/ปิด และสมบัติอสมการสามเหลี่ยม
- ระยะห่างขั้นต่ำ (minimum pairwise separation)
- การแปลงสเกลและการรักษาระยะ

### บทที่ 3 เซตของจุดและปัญหา Point Packing
- finite point set, feasible configuration และ packing number
- lower bound, upper bound และ exact optimum
- เหตุใดการค้นหาไม่พบพยานจึงไม่ใช่บทพิสูจน์ว่าไม่มีพยาน

### บทที่ 4 แบบจำลองสี่เหลี่ยมที่มีบริเวณวงกลมต้องห้าม
- \(Q=[0,4]^2\), \(c=(2,2)\), และ \(\Omega_t=Q\setminus B^\circ(c,t)\)
- เงื่อนไขระยะห่างอย่างน้อย 1
- ขอบของหลุมเปิดยังเป็นบริเวณที่อนุญาต
- นิยาม \(N^*(t)\) และแบบจำลองต่อเนื่อง

### บทที่ 5 พารามิเตอร์ สมมติฐาน และขอบเขตการใช้
- รัศมีหลุม \(t\), ระยะห่างขั้นต่ำ และการเปลี่ยนหน่วย
- สมมติฐานที่ใช้เหมือนกันตลอดทั้งเล่ม
- ความแตกต่างระหว่างปัญหาต่อเนื่องกับปัญหาบนกริด

---

# Part II — พยานเริ่มต้น ขอบเขต และเส้นทางการสำรวจ

### บทที่ 6 การสร้างพยาน C24
- กริด \(5\times5\) ที่ตัดจุดศูนย์กลางออก
- การนับจำนวน 24 จุด
- การพิสูจน์ระยะห่างและการตรวจว่าอยู่นอกหรือบนขอบหลุม
- ความหมายของพยานในฐานะ lower-bound certificate

### บทที่ 7 การตรวจสอบความเป็นไปได้แบบ exact
- การตรวจพิกัด ความไม่ซ้ำ และระยะห่างทุกคู่
- เลขจำนวนเต็มและจำนวนตรรกยะ
- ความแตกต่างระหว่างการตรวจข้อมูลกับการพิสูจน์ขอบเขตบน

### บทที่ 8 ขอบเขตจากพื้นที่และทฤษฎีบทการบรรจุ
- diameter-cover argument ของ V0.1–V0.2
- area-packing upper bound ของ V0.3
- Oler (1961) และการใช้ convex hull เพื่อให้ continuous upper bound
- ข้อสมมติและเงื่อนไขของ Oler inequality
- ผล Oler (1966) “Packings with lacunae”: บันทึกสถานะแหล่งข้อมูลเท่านั้นจนกว่าจะอ่านต้นฉบับได้ ห้ามคาดเดาเนื้อหาทฤษฎีบท

### บทที่ 9 การค้นหาแบบกริดและเส้นทางเรขาคณิต–โทโพโลยี
- q=8, q=12 และ q=16: ขอบเขตของคำตอบบน finite grid
- symmetry, conflict graph, clique / weighted-clique-cover และ branch-and-bound
- เหตุใดผล finite-grid ไม่ใช่ผล continuous-domain
- Annular complex ของ C24 และการตรวจ \(V,E,F,A,P,\chi\)
- Folkman–Graham (1969): นิยาม simplicial complex, perimeter และทฤษฎีบทที่นำมาใช้
- Universal hole-aware subcomplex และ Pure Hole-Aware Complex
- dangling-edge deletion lemma และ counterexamples ต่อการสมมติว่า complex ทุกชุดเป็น annulus หรือมี \(\chi=0\)
- outer boundary / pond-cut boundary decomposition; counterexample ต่อข้อคาดเดา pond-cut perimeter \(\le2\pi\)
- triangulation local optimum, one-flip neighbourhood และ shortest separating cycle
- Convex-hull containment theorem V0.16
- สถานะของเส้นทางนี้: ผลเชิงโครงสร้างและบทเรียนจากข้อจำกัด ซึ่งยังไม่ลด continuous upper bound 27 ด้วยตัวเอง

> หมายเหตุบรรณาธิการ: บทที่ 9 เป็นบทใหญ่ที่อาจแยกเป็น 2 บทเมื่อจัดทำต้นฉบับเต็ม หากการอธิบาย proof ของ Folkman–Graham และเส้นทาง V0.11–V0.16 ต้องใช้พื้นที่มาก ห้ามตัดเนื้อหาเหล่านี้ทิ้งเพื่อรักษาจำนวนบท 36 บท

---

# Part III — Point Spreading, Circle Packing และฐาน P25

### บทที่ 10 Point Spreading และ Equal-Circle Packing
- นิยามปัญหาการกระจายจุดใน unit square
- นิยามการบรรจุวงกลมเท่ากันใน square
- เหตุใดสองปัญหาจึงเชื่อมโยงกันได้

### บทที่ 11 การแปลงระหว่างจุดกับวงกลม
- ความสัมพันธ์ \(r_n=d_n/(2d_n+2)\)
- affine map สำหรับกรณี \(d_{25}=1/4\) และ \(r=1/10\)
- พิสูจน์ทิศทางไป–กลับ ไม่ใช่เพียงแสดงตัวอย่างการแปลง

### บทที่ 12 P25-UB: ขอบเขตบนสำหรับ 25 จุด
- นิยาม \(d_{25}\)
- \(d_{25}\le1/4\) และกริด \(5\times5\) ที่ทำค่าเท่ากับ \(1/4\)
- ข้อจำกัดของ upper bound เพียงอย่างเดียว

### บทที่ 13 P25-EQ: ความเป็นเอกลักษณ์ของกรณีเท่ากัน
- ข้อความ equality-rigidity ที่บังคับให้เป็นกริด \(5\times5\)
- ความแตกต่างระหว่าง P25-UB กับ P25-EQ
- เหตุใดการตัดกรณี 25 จุดในโดเมนมีหลุมต้องใช้ equality rigidity

### บทที่ 14 หลักฐานจาก Nurmela–Östergård (1999)
- tile-combination enumeration และการลดสมมาตร \(D_4\)
- initial elimination และ advanced elimination
- interval Newton/bisection และ error squares
- Theorem 3: ผล local optimality/uniqueness และข้อจำกัดของมัน
- การเปรียบเทียบ combinations ที่เหลือเพื่อให้ได้ global conclusion
- Table 3: จำนวนตั้งต้น 75,112,674 และตัวเลข 136 ในขั้นที่ระบุไว้ของบทความ
- แยกการพิสูจน์ที่ตีพิมพ์แล้วออกจากการทำซ้ำที่โครงการยังไม่ได้ทำ

### บทที่ 15 การใช้ P25-EQ พิสูจน์กรณีฐาน
- สมมติว่ามี 25 จุดแล้วปรับสเกลเป็น unit square
- equality rigidity บังคับให้เป็นกริดเต็ม
- กริดเต็มมีจุดศูนย์กลางซึ่งอยู่ใน open hole
- ประกบ upper bound 24 กับพยาน C24 เพื่อได้ \(N^*(t)=24\) เมื่อ \(0<t\le1\)
- Wengerodt (1987): เส้นทางอ้างอิงทางประวัติศาสตร์จาก V0.17–V0.18 และสถานะการตรวจสอบวรรณกรรม; ไม่ปะปนกับฐาน NO99 ที่ใช้ใน Proof Companion ปัจจุบัน

---

# Part IV — Augmentation Lemma และขอบเขตบนตามรัศมี

### บทที่ 16 Augmentation Lemma
- การเติม finite point set รอบศูนย์กลาง
- reverse triangle inequality
- เงื่อนไข \(t\ge1+R\), การอยู่ใน square และการรักษาระยะห่าง
- การนำ P25-UB และ P25-EQ มาใช้แยกกรณี equality

### บทที่ 17 ชุดเสริม T1, T7, T9 และ T13
- นิยามพิกัดและคุณสมบัติของแต่ละชุด
- รัศมีครอบ \(R\) และ threshold
- การอนุมาน upper bound จากจำนวนจุดเสริม
- กรณีพิเศษ T1 เมื่อ \(t>1\)

### บทที่ 18 ชุดเสริม T8–T16 และ exact rational certificates
- พิกัด rational ของแต่ละชุด
- การตรวจทุกคู่ด้วย Fraction
- การรับรอง separation และ radius
- ขอบเขตที่ได้และเงื่อนไขการใช้

### บทที่ 19 โปรไฟล์ขอบเขตบน–ล่างตามช่วงรัศมี
- ตาราง lower/upper bounds
- threshold ที่เกิดจากแต่ละ augmentation set
- แยก exact values ออกจาก intervals ที่ยังไม่ปิด
- การรวมผล V0.19–V0.20 เข้ากับผลที่อัปเดตภายหลัง

### บทที่ 20 ข้อจำกัดของการเติมจุดและปัญหาที่ยังเปิด
- เงื่อนไขที่ augmentation ใช้ไม่ได้
- เหตุใด upper bound ไม่จำเป็นต้องเป็น optimum
- ส่วนที่ต้องใช้วิธีเรขาคณิตเฉพาะโดเมนแทน

---

# Part V — คำตอบแน่นอนกรณีรัศมี \(t=2\)

### บทที่ 21 การแบ่งโดเมนเป็นสี่ Lobe และสี่ Seam
- การ normalize โดเมนและการสะท้อน/หมุน
- ส่วนมุมมาตรฐาน
- ตำแหน่งและบทบาทของ seam endpoints

### บทที่ 22 ความจุสูงสุดของแต่ละ Lobe
- การแบ่งส่วนมาตรฐานเป็น V, H และ C
- ขอบเขตความจุ 2, 2 และ 1
- พยาน 5 จุดและบทตั้งความจุสูงสุด 5 จุดต่อ lobe

### บทที่ 23 Corrected Seam-Proximity Lemma
- ค่าคงที่ \(w,\delta,\rho,\eta\)
- พิสูจน์ว่าชุด 5 จุดต้องมีจุดใกล้ปลาย seam ทั้งสองด้าน
- การแก้ข้อโต้แย้งที่ไม่ถูกต้องใน V0.22
- ผลที่ตามมาสำหรับ seam ว่างระหว่าง lobe ที่เต็ม

### บทที่ 24 Clearance-Capacity Lemmas และ Vertex-Cover Reduction
- one-end clearance lemma
- two-end clearance lemma
- การนับ \(N+k=20-D\)
- กราฟ \(C_4\), vertex cover และการแบ่งกรณีตามจำนวน occupied seams
- ตาราง occupied-seam cases และการกำจัดกรณี 17 จุด

### บทที่ 25 บทพิสูจน์คำตอบแน่นอน \(N^*(2)=16\)
- upper bound 16 จากทุกกรณี
- exact witness 16 จุดและการตรวจระยะครบทุกคู่
- การประกบ upper/lower bounds
- ขอบเขตการพึ่งพาทฤษฎีบทภายนอก: proof V0.23 เป็นเส้นทางเรขาคณิตเฉพาะโดเมน ไม่พึ่ง Oler หรือ Wengerodt ตามข้อกำหนดในเอกสารรุ่นนี้

---

# Part VI — สังเคราะห์ผลลัพธ์และขอบเขตของทฤษฎี

### บทที่ 26 ทฤษฎีบทกรณีฐาน \(0<t\le1\)
- รวบรวม P25-EQ, scaling และ C24
- ระบุชัดว่าฐาน P25-EQ เป็นผล computer-assisted proof จากวรรณกรรมที่นำมาใช้ ไม่ใช่การคำนวณ 75 ล้านกรณีที่โครงการทำซ้ำเอง

### บทที่ 27 ครอบครัวพารามิเตอร์ทั่วไป
- square \([0,4s]^2\), separation \(s\), hole radius \(r\)
- การ normalize ด้วย \(s\)
- ผล \(N^*(s,r)=24\) เมื่อ \(s>0\) และ \(0<r\le s\)

### บทที่ 28 ตารางผลลัพธ์ exact
- \(N^*(t)=24\) เมื่อ \(0<t\le1\)
- \(N^*(2)=16\)
- \(N^*(\sqrt8)=4\)
- \(N^*(t)=0\) เมื่อ \(t>\sqrt8\)
- ขอบเขตและค่าที่แน่นอนของกรณีอื่นตามหลักฐานปัจจุบัน

### บทที่ 29 ช่วงพารามิเตอร์ที่ยังไม่ทราบคำตอบแน่นอน
- แสดง lower/upper bounds อย่างครบถ้วน
- ทำเครื่องหมายช่วงที่ผลเป็นเพียง bounds
- ห้ามเติมค่า optimum จาก heuristic หรือการคาดเดา

### บทที่ 30 ข้อจำกัด ความใหม่ และปัญหาเปิด
- ผลใดเป็น theorem ของโครงการ ผลใดเป็น imported theorem
- ขอบเขตของ novelty claim
- Oler (1966) และงานที่ยังเข้าไม่ถึง
- ปัญหาเปิดด้านช่วงรัศมีและการทำซ้ำ NO99

---

# Part VII — การตรวจสอบเชิงคำนวณและการทำซ้ำผลวิจัย

### บทที่ 31 Exact Arithmetic และ Independent Verifiers
- rational arithmetic, integer arithmetic และการหลีกเลี่ยง floating-point ใน certificate checks
- verifier ของ C24, T-sets และ V0.23
- ความแตกต่างระหว่าง program check กับ mathematical proof

### บทที่ 32 NO99: rank/binary-string records
- inverse-lexicographic / combinadic rank และ unrank
- ตรวจความยาวบิต, Hamming weight, uniqueness และ ordering
- ผลตรวจ 136 frozen-snapshot records
- ขอบเขตของการอ้างว่าเป็น record verification

### บทที่ 33 D4 Symmetry และ Burnside Reconstruction
- 6×6 tile assignment และ boundary ambiguity
- 1,024 assignments และ Burnside fixed-point counts
- 136 D4 orbits
- การเปรียบเทียบ canonical representatives กับรายการผู้เขียน
- เหตุใดการสร้าง 136 orbits จาก witness ไม่ใช่การทำซ้ำ 75,112,674-combination elimination

### บทที่ 34 Source Audit และ Provenance
- NO99 Appendix หน้า 456 และการยืนยัน 36-bit string
- 25.dat.pac: exact rational coordinate witness
- สถานะ byte-for-byte identity กับไฟล์ผู้เขียน
- Proceedings [17]: แหล่งอ้างอิงของ proof of correctness ที่ยังต้องได้รับและอ่าน
- source register, checksums และ provenance ของไฟล์

### บทที่ 35 แผน Computational Reproduction
- pre-reproduction gate และการได้ Proceedings [17]
- สร้าง rank/unrank และ initial combinations
- ทำซ้ำ initial elimination, advanced elimination และ final error-square stage
- ตรวจ local-to-global comparison
- เกณฑ์รับรองการทำซ้ำแต่ละระยะ
- สถานะปัจจุบัน: ยังไม่ได้ทำซ้ำการค้นหา 75,112,674 combinations

### บทที่ 36 บทสรุปและทิศทางวิจัยต่อไป
- ผลที่พิสูจน์ได้แล้ว
- ข้อจำกัดและผลที่ยังไม่ปิด
- หลักฐานที่ต้องได้ก่อนขยายคำกล่าวอ้าง
- แนวทางต่อยอดโดยไม่ปะปนโครงการอื่น

---

# Version-to-Chapter Crosswalk

| รุ่น/แพ็กเกจ | เนื้อหาและผลที่ต้องเก็บ | ตำแหน่งในหนังสือ | สถานะบรรณาธิการ |
|---|---|---|---|
| V0.1 | แบบจำลองบ่อ, C24, 60-cell diameter cover, \(24\le N^*\le60\) | บท 4, 6, 8 | จุดเริ่มต้นและ lower/upper bound รุ่นแรก |
| V0.2 | cover 32 cells, audit พยาน C24, \(24\le N^*\le32\) | บท 7–8 | เก็บเป็นพัฒนาการของ certificate |
| V0.3 | area-packing upper bound \(N^*\le30\) | บท 8 | บทพิสูจน์ขอบเขตบนที่ใช้ได้ในรุ่นนั้น ต่อมาถูกขอบเขตที่คมกว่าทดแทน |
| V0.4 (all bundles) | q=8, q=12 finite-grid optimum 24; q=16 unresolved; heuristic inconclusive | บท 9 | ต้องเน้น finite-grid scope |
| V0.5 | symmetry, clique, branch-and-bound | บท 9, ภาคผนวก B | วิธีคำนวณบน finite grid |
| V0.6 | exact weighted-clique-cover certificate q=16 | บท 9, 31, ภาคผนวก B | exact เฉพาะ finite grid ไม่ใช่ continuous proof |
| V0.7 | audit ข้อจำกัด q=16 certificate เมื่อใช้กับ continuous domain | บท 9, 30 | เก็บเป็นบทเรียนสำคัญเรื่องขอบเขตการใช้ certificate |
| V0.8 | continuous domain decomposition, rational witness protocol, continuous covers | บท 8–9, 31 | ผลและแนวทางตรวจสอบ |
| V0.9 | Oler (1961), Folkman–Graham, continuous bound 27, literature audit | บท 8–9, 30 | Oler upper bound 27 เป็นฐาน historical/current bound; annular F-G route ยังมี gap |
| V0.10 | Oler proof audit, continuous integral-cover bound 30, claim status | บท 8–9, 30 | เก็บผลที่อ่อนกว่าและเหตุผลที่ไม่ใช้เป็น final bound |
| V0.11 | annular C24 complex; exact \(V,E,F,A,P,\chi\); F-G audit | บท 9, ภาคผนวก A | exact complex สำหรับ C24 เท่านั้น ไม่ใช่ universal construction |
| V0.12 | universal hole-aware subcomplex construction | บท 9, ภาคผนวก A | universal as subcomplex construction; ไม่ได้พิสูจน์ annular topology หรือ uniform perimeter/chi |
| V0.13 | Pure Complex, dangling-edge lemma, topology counterexamples | บท 9, ภาคผนวก A | เก็บ theorem และ counterexamples; ห้ามอ้าง universal \(\chi=0\) |
| V0.14 | outer/cut boundary decomposition, C24 cut length 8, refutation of \(\le2\pi\) conjecture | บท 9, ภาคผนวก A | เก็บ negative result และขอบเขต uniform ที่ยังหยาบ |
| V0.15 | triangulation one-flip local optimum, shortest separating cycle | บท 9, ภาคผนวก A | ผลเชิงโครงสร้าง/local only; ไม่ใช่ global optimum proof |
| V0.16 | convex-hull containment theorem | บท 9 | theorem ที่พิสูจน์แล้วแต่ไม่ลด 27 ด้วยตัวเอง |
| V0.17 | exact base proof ผ่าน Wengerodt equality route; D26 intermediate route; novelty review | บท 15, 26, ภาคผนวก D | เก็บเป็น historical proof route; D26 route ได้เพียง \(24\le N^*\le25\) |
| V0.18 | P.A.R.A.M.Y identity, parameter theorem \(N^*(s,r)=24\), literature audit | บท 15, 27, 30 | ผลพารามิเตอร์ยังใช้ได้; dependency ถูกปรับปรุงภายหลังจาก Wengerodt เป็น P25-EQ ที่อาศัย NO99 |
| V0.19 | Augmentation Lemma, T1/T7/T9/T13, upper/lower profile | บท 16–19 | เก็บ proof และ exact certificates |
| V0.20 | T8–T16 rational sets, exact verifier, bounds | บท 18–20, 31 | เก็บค่าพิกัด/threshold และจำกัด claim เป็น upper bounds |
| V0.21 | lobe capacity 5, T7 augmentation, \(16\le N^*(2)\le17\) | บท 21–22, ภาคผนวก E | intermediate theorem และ open target |
| V0.22 | seam-proximity, vertex-cover reduction, still \(16\le N^*(2)\le17\) | บท 23–24, ภาคผนวก E | ประวัติการลดกรณี; หนึ่งข้อโต้แย้งถูกแก้ใน V0.23 |
| V0.23 | corrected seam lemma, clearance-capacity lemmas, occupied-seam cases, exact \(N^*(2)=16\) | บท 23–25, 31 | current exact proof; V0.23 supersedes the invalid V0.22 reasoning |
| NO99 follow-up 2026-12-02 to 2026-12-04 | P25-UB/P25-EQ audit, 136 record verifier, coordinate data check, 1,024-to-136 D4 reconstruction | บท 13–15, 32–34, 35 | source/data verification; not the 75m search reproduction |
| Proof Companion / Dependency Audit | integrated model, P25 dependency, scaling, augmentation, status and limitations | บท 4–5, 13–20, 26–30 | central reference for current mathematical status |

---

# Appendices — เนื้อหาที่ต้องเก็บเพื่อไม่ให้หลักฐานสูญหาย

**ภาคผนวก A — รายละเอียดการพัฒนา simplicial/annular complex V0.11–V0.15**
- parent triangulations, safe/unsafe simplexes, pure complex construction
- exact examples and counterexamples
- dangling-edge deletion identity
- all edge ledgers, boundary decomposition, shortest-cycle certificates
- one-flip neighbourhood and limitations

**ภาคผนวก B — Finite-grid and exact certificate archive**
- q=8, q=12, q=16 search specifications
- conflict graphs, clique certificates, branch logs, solver outcomes
- scripts and machine-readable certificates
- explicit declaration of finite-grid scope

**ภาคผนวก C — รายการ T1–T16**
- complete coordinates, rational representations, radius certificates, thresholds
- exact verification output and corresponding theorem references

**ภาคผนวก D — Literature and theorem dependency register**
- Oler (1961), Oler (1966), Folkman–Graham (1969)
- Wengerodt (1987), Nurmela–Östergård (1999), Markót (2021)
- theorem hypotheses, source-access status, imported vs project-derived claims
- preserve unresolved bibliographic/access issues without guessing missing theorem contents

**ภาคผนวก E — V0.21–V0.23 seam-case proof ledger**
- all lobe cases, seam configurations, clearance inequalities and case tables
- V0.22 superseded argument and V0.23 correction, with a clear erratum note
- exact verifier inputs and outputs

**ภาคผนวก F — NO99 data and verification records**
- author-hosted 25 list, 136 rank/string records, rank/unrank specification
- 25-point coordinate witness and its exact audit
- D4 transformations, Burnside fixed counts and canonical orbit comparison
- hashes, timestamps, source URLs and data provenance
- explicitly state which original source bytes have not been independently authenticated

**ภาคผนวก G — Development chronology and version supersession**
- full timeline V0.1–V0.23
- what each version attempted, achieved, failed to establish, and what later version superseded
- record changes to mathematical claims rather than silently rewriting history

**ภาคผนวก H — Notation, glossary, references and reproducibility instructions**
- complete symbol list
- Thai-first terminology with English in parentheses
- bibliography
- software environment and commands for each verifier

---

# Editorial rules for the final book

1. **Proof priority:** Every theorem in the main text must have a complete proof or a precisely identified external source. A verifier does not replace a proof.
2. **Claim labels:** Mark each result as (A) project proof, (B) imported published theorem, (C) project deduction from an imported theorem, (D) exact computational verification, (E) numerical/heuristic exploration, or (F) open/unverified claim.
3. **Version provenance:** State the first version in which a result appeared and identify later corrections or supersession.
4. **No silent deletion:** Failed routes and counterexamples remain in the historical/research-method sections or appendices, with their status clearly stated.
5. **No scope inflation:** Do not present q-grid optimum as continuous optimum, local uniqueness as global uniqueness, no-witness search as impossibility, or an inaccessible article as an established theorem.
6. **Self-study standard:** Define every symbol when first used in a chapter; give assumptions before each theorem; show derivations line by line; include conditions of use, limitations, worked examples and exercises.
7. **Separation of workstreams:** EXP-MATH-005 U-shape, FLP, PROUVÉ Spatial, and other unrelated projects are excluded from the mathematical content of EXP-MATH-007.
8. **Reproducibility gate:** The NO99 full computational reproduction remains a separate unfinished work package until Proceedings [17], authoritative data interpretation and algorithm hypotheses have been audited.

# Audit status and next editorial pass

**Completed at the crosswalk level:** inventory of the archived POND V0.1–V0.3 packages and EXP-MATH-007 V0.4–V0.23 packages; inspection of version README/result/proof documents and the current Proof Companion, dependency audit, NO99 source audits and verifier records sufficient to map the contents above.

**Not yet completed:** a line-by-line theorem/proof audit of every file inside every ZIP, including every script, CSV, certificate and historical duplicate. The crosswalk is therefore an audited working map, not a claim that every file has already been transcribed into the book.

Next pass:
1. Extract a theorem/lemma inventory from each version's primary proof files.
2. Compare exact statements and hypotheses against the current proof companion.
3. Mark each item as retained, superseded, historical, or excluded.
4. Finalize whether Part II, Chapter 9 should be split into separate chapters for the V0.11–V0.16 structural line.
5. Only after the theorem inventory is reconciled, lock the final chapter numbering and write the complete textbook manuscript.

---

## Main archive references

- [Repository README](https://github.com/number-theory-Lab/PAJAMY-EXP-MATH-007-Archives/blob/main/README.md)
- [Proof Companion and project status](https://github.com/number-theory-Lab/PAJAMY-EXP-MATH-007-Archives/blob/main/P.A.R.A.M.Y_EXP_MATH_007_PROOF_COMPANION_AND_STATUS_2026-12-02_TH.md)
- [V0.17–V0.20 theorem dependency audit](https://github.com/number-theory-Lab/PAJAMY-EXP-MATH-007-Archives/blob/main/V0_17_TO_V0_20_THEOREM_DEPENDENCY_AUDIT_2026-12-02_TH.md)
- [NO99 n=25 source audit](https://github.com/number-theory-Lab/PAJAMY-EXP-MATH-007-Archives/blob/main/NO99_N25_UPLOADED_SOURCE_AUDIT_2026-12-04_TH.md)
- [NO99 D4 boundary-orbit reconstruction](https://github.com/number-theory-Lab/PAJAMY-EXP-MATH-007-Archives/blob/main/NO99_N25_BOUNDARY_ORBIT_RECONSTRUCTION_2026-12-04_TH.md)
- [NO99 reproduction gate and action plan](https://github.com/number-theory-Lab/PAJAMY-EXP-MATH-007-Archives/blob/main/NO99_NEXT_ACTION_PLAN_2026-12-03_TH.md)


## Theorem–Lemma Inventory (first consolidated pass, 2026-12-06)

Before locking the final TOC, use [THEOREM_LEMMA_INVENTORY_V0_1_TO_V0_23_2026-12-06_TH.md](THEOREM_LEMMA_INVENTORY_V0_1_TO_V0_23_2026-12-06_TH.md). It records imported theorems, project proofs, exact computational certificates, hypotheses, superseded arguments, and TOC destinations for V0.1–V0.23 and the NO99 follow-up. It remains a first-pass inventory: duplicated historical proof files, every script/CSV/JSON certificate, and all source bytes still require their own validation pass.
