# P.A.R.A.M.Y EXP-MATH-007 — Theorem Dependency Audit: V0.17–V0.20
วันที่ตรวจ: 2026-12-02

เอกสารนี้เป็นการตรวจความถูกต้องของการนำทฤษฎีบทภายนอกมาใช้ใน V0.17–V0.20 โดยอ่านเอกสารพิสูจน์ รายงานผล สถานะข้ออ้าง ทะเบียนแหล่งอ้างอิง และ verifier ภายใน ZIP ของแต่ละรุ่น ไม่แก้ไขหรือลบแพ็กเกจประวัติศาสตร์เดิม

## 1. ข้อสรุปสำหรับผู้วิจัย

**ผลการตรวจหลัก:** ขั้นตอนการปรับสเกล การสร้างพยาน C24 และเรขาคณิตของ Augmentation Lemma ใน V0.19–V0.20 ถูกต้องตามสมมติฐานที่ระบุ แต่ข้อสรุปที่คมที่สุดใน V0.17–V0.20 ต้องพึ่งพาข้ออ้างภายนอกที่แรงกว่าการรู้เพียงค่า (d_{25}=1/4) หรือ (d_{26}<1/4): ต้องรู้ว่า *ทุก* ชุด 25 จุดที่ทำระยะต่ำสุดได้ (1/4) เป็นกริด (5\times5) (up to symmetry).

เพื่อไม่ให้ปะปนกัน ต้องแยกผลภายนอกเป็นสองข้อความ:

- **P25-UB / ค่าขอบเขต:** สำหรับ 25 จุดในสี่เหลี่ยมหน่วย (d_{25}\le1/4), และกริด (5\times5) ทำได้จริง จึง (d_{25}=1/4).
- **P25-EQ / ความเป็นเอกลักษณ์ของกรณีเท่ากัน:** ถ้า 25 จุดมีระยะห่างทุกคู่ไม่น้อยกว่า (1/4), ชุดนั้นต้องเป็นกริด (5\times5) (ภายใต้สมมาตรของสี่เหลี่ยม).

P25-UB ไม่ได้ให้ P25-EQ โดยอัตโนมัติ การมีค่าขอบเขตที่คมไม่ได้แปลว่ารู้ว่าการจัดวางที่ทำค่านั้นมีเพียงแบบเดียว

Nurmela–Östergård (1999) เป็นแหล่งสำคัญสำหรับผล computer-assisted ของ (d_{25}), (d_{26}) และการค้นหา global configurations ถึง (n=27). แต่เอกสาร P.A.R.A.M.Y ที่ตรวจยังไม่ได้แสดงการอนุมาน P25-EQ จากข้อมูล global enumeration ปี 1999 อย่างครบถ้วน ขณะที่บทความเองกล่าวถึงกริด 25 ว่าเคยได้รับการพิสูจน์ optimality โดย Wengerodt (1987). ดังนั้น **ยังไม่ควรเขียนว่า NO99 ได้แทนที่ Wengerodt สำหรับ equality uniqueness อย่างสมบูรณ์แล้ว** จนกว่าจะตรวจข้อมูลการคัดกรองชุด 25 จุดที่เหลือและแสดงว่าแต่ละกรณีให้กริดเดียวกันจริง

สถานะรวม:
- การปรับสเกลและพยาน C24: **ผ่าน**
- Augmentation Lemma เชิงเรขาคณิต: **ผ่านตามสมมติฐาน**
- พิกัดเสริม T7–T16 และการตรวจระยะ/รัศมีแบบ exact: **ผ่านในขอบเขตของ verifier**
- การใช้ P25-EQ เป็น imported theorem: **ยังมีเงื่อนไข/ต้องตรวจต่อ**
- การรันซ้ำการคำนวณต้นฉบับ NO99: **ยังไม่ได้ทำ**

## 2. สิ่งที่งาน Nurmela–Östergård (1999) รองรับจริง

แหล่งหลัก: K. J. Nurmela & P. R. J. Östergård, “More Optimal Packings of Equal Circles in a Square,” *Discrete & Computational Geometry* 22 (1999), 439–457, DOI: https://doi.org/10.1007/PL00009472

ประเด็นที่ตรวจจากบทความ:

1. บทความนิยามปัญหา point spreading ด้วย (d_n) เป็นระยะห่างต่ำสุดสูงสุดของจุด (n) จุดในสี่เหลี่ยมหน่วย และอธิบายความสัมพันธ์กับ circle packing.
2. Table 2 ให้ (d_{25}=1/4) และ (d_{26}\approx0.2387347572). ค่า (d_{26}) ที่พิมพ์เป็นค่าประมาณต้องอ่านร่วมกับข้ออ้าง global computer-assisted optimality ของบทความ ไม่ใช่ใช้การเปรียบเทียบทศนิยมที่ verifier เขียน hard-code เป็นหลักฐานพิสูจน์ global bound ด้วยตัวมันเอง.
3. Section 2.5 อธิบายขั้น optimality/uniqueness โดยใช้การลด active areas และ interval Newton/bisection. Theorem 3 ให้ความเป็นเอกลักษณ์ภายใน error squares ที่กำหนดไว้เท่านั้น; ผู้เขียนย้ำว่าต้องเปรียบเทียบชุด combinations ที่ยังเหลือทั้งหมดเพื่อสรุป global optimum.
4. Table 3 แสดงกรณี (n=25) ใช้ tiling (6\times6), มี 75,112,674 initial combinations และ 136 combinations หลัง initial elimination. หลัง advanced elimination ผู้เขียนระบุว่าเหลือเฉพาะ optimal combinations.
5. Appendix ระบุว่ากรณี (n=25) มีมากกว่าหนึ่ง surviving combinations ที่ทั้งหมดนำไปสู่ optimal packing และบทความกล่าวว่า optimal packings สำหรับ (21\le n\le27) แสดงใน Figure 5.
6. ใน Conclusion ผู้เขียนกล่าวว่าการบรรจุ 25 วงแบบ square lattice เคยได้รับการพิสูจน์ optimality โดย Wengerodt (1987).

ดังนั้น NO99 เป็น **published computer-assisted optimality evidence** ที่สำคัญมากสำหรับค่า (d_{25}) และ (d_{26}). อย่างไรก็ดี P.A.R.A.M.Y ยังไม่ได้ดึงชุดข้อมูล/ไฟล์ run ของ (n=25) จาก URL เก่าที่บทความระบุ หรือทำซ้ำการกำจัด combinations ทั้งหมด และยังไม่ได้แปลงข้อความ “all remaining combinations lead to the optimal packing” เป็นบทพิสูจน์ P25-EQ ที่ตรวจสอบได้ด้วยตัวเอง

**การจำแนกที่ควรใช้**
- NO99: ใช้รองรับค่าที่ดีที่สุด (d_{25}=1/4) และผล (d_{26}<1/4) ในฐานะผล computer-assisted ที่ตีพิมพ์.
- NO99: เป็นหลักฐานประกอบที่แข็งแรงต่อรูปแบบ 5×5 และการค้นหา global configurations แต่ในเอกสารโครงการขณะนี้ยังไม่ให้ถือว่า P25-EQ ถูก formalize/reproduce แล้ว.
- Wengerodt (1987): เป็นแหล่งที่ V0.17–V0.20 อ้างโดยตรงสำหรับ uniqueness/equality case. มีรายงานทุติยภูมิว่าบทพิสูจน์กรณี 25 จุดมีช่องว่าง แต่เราไม่ได้รับข้อความรีวิว MR1453444 ฉบับจริง จึงยังระบุจุดผิดหรือผลกระทบต่อข้อสรุปไม่ได้.

## 3. ตรวจรายรุ่น

### V0.17 — Wengerodt equality และเส้นทาง d26

**ไฟล์ที่ตรวจ:** `FINAL_PROOF_TH.md`, `SQUARE_PACKING_REDUCTION_TH.md`, `RESULTS_REPORT_TH.md`, `CLAIM_STATUS.csv`, `SOURCE_REGISTER.csv`, `verify_v017.py`, `verify_d26_route.py`, `V0_17_CHECK_LOG.txt`.

**เส้นทาง A — บทพิสูจน์ final:** ใช้ P25-UB + P25-EQ ของ Wengerodt. ถ้ามี 25 จุดใน ([0,4]^2) ที่ระยะห่างอย่างน้อย 1 การปรับสเกลด้วย 1/4 ให้ 25 จุดใน unit square ที่ระยะห่างอย่างน้อย 1/4; P25-UB บังคับ equality และ P25-EQ บังคับให้เป็นกริด 5×5; เมื่อปรับกลับมีจุด ((2,2)) อยู่ในหลุมเปิด จึงเป็นไปไม่ได้. เมื่อประกบกับ C24 ได้ (N^*=24).

ตรรกะการปรับสเกลและข้อขัดแย้งจากจุดกลาง **ถูกต้องแบบมีเงื่อนไข**. จุดอ่อนมิใช่ algebra หรือ geometry แต่คือ P25-EQ ซึ่งเป็น imported theorem ที่ยังมีข้อกังวลทางประวัติศาสตร์จากรายงานช่องว่างของ proof.

**เส้นทาง B — `SQUARE_PACKING_REDUCTION_TH.md`:** ใช้ NO99 (d_{26}<1/4). เมื่อปรับสเกลจะตัดความเป็นไปได้ของ 26 จุดใน ([0,4]^2) จึงให้เพียง (N^*\le25). เมื่อรวม C24 ได้ (24\le N^*\le25). ตัวเอกสารนี้ระบุอย่างถูกต้องแล้วว่าเส้นทาง d26 ไม่พอจะตัดกรณี 25 จุดในโดเมนมีหลุม.

**ประเด็น verifier:** `verify_v017.py` ตรวจกริดตัวอย่าง 25 จุด, scaling, จุดกลาง และ C24; ไม่ได้พิสูจน์ P25-UB/P25-EQ. `verify_d26_route.py` parse ค่า decimal (0.2387347572) ที่รายงานแล้วเปรียบเทียบกับ 1/4 แบบ exact; การเปรียบเทียบเลขที่พิมพ์ไม่ใช่การทำซ้ำ global computer-assisted proof ของ NO99.

**คำตัดสิน V0.17:** final (N^*=24) ใช้ได้เมื่อรับ P25-EQ ของ Wengerodt; NO99 d26 route ที่แยกต่างหากให้เพียง (24\le N^*\le25). เอกสารและ check log ควรแยกสองเส้นทางนี้ชัดเจน ไม่เรียก d26 route ว่าเป็นฐานของ exact 24.

### V0.18 — Parameter family

**ไฟล์ที่ตรวจ:** `FINAL_PROOF_TH.md`, `PARAMETER_FAMILY_THEOREM_TH.md`, `RESULTS_REPORT_TH.md`, `CLAIM_STATUS.csv`, `SOURCE_REGISTER.csv`, `GRID_WITNESS_PROFILE_TH.md`, verifier และ check log.

V0.18 นำ final proof ของ V0.17 มาใช้และขยายสเกลเป็น
[
\Omega_{s,r}=[0,4s]^2\setminus B^\circ((2s,2s),r),
\quad s>0,\quad 0<r\le s,
]
โดย minimum separation คือ (s). การหารพิกัดด้วย (4s) ทำให้ระยะขั้นต่ำเป็น (1/4); ถ้ามี 25 จุด P25-EQ จะบังคับให้เป็นกริดที่มีจุด ((2s,2s)) ซึ่งต้องห้ามเมื่อ (r>0). พยาน 24 จุดจากกริดลบจุดกลางยังอยู่นอก/บนขอบหลุมเมื่อ (r\le s). ส่วนนี้ถูกต้องภายใต้ P25-EQ; โดยเฉพาะกรณี (r=s) จุดบนขอบยังใช้ได้เพราะหลุมเป็นจานเปิด.

การตรวจตัวอย่าง rational 6 ชุดใน verifier เป็นเพียง smoke tests ไม่ใช่หลักฐานสำหรับทุก real (s,r); ความเป็นสากลเกิดจากบทพิสูจน์ scaling ที่เขียนไว้ ไม่ใช่จำนวนตัวอย่าง.

สำหรับ (r>s), ตาราง shell ของกริดเป็นเพียง lower-bound witnesses ยกเว้น endpoint (t=\sqrt8) และ (t>\sqrt8) ที่มีเหตุผลทางเรขาคณิตแยกต่างหาก. ห้ามอ่าน 20, 16, 12 หรือ 4 ในช่วงกลางว่าเป็น optimum.

**คำตัดสิน V0.18:** Parameter theorem ถูกต้องเชิงอนุมาน แต่ไม่ได้เป็น proof route อิสระจาก V0.17; ยังคง conditional on P25-EQ. พบข้อผิดพลาดทางรูปแบบใน `RESULTS_REPORT_TH.md` จาก backslash ของ LaTeX บางตำแหน่ง (เช่นคำสั่ง boxed/times แสดงเป็น control/tab characters) ควรแก้ในฉบับถัดไปโดยไม่เขียนทับ ZIP ประวัติศาสตร์.

### V0.19 — Augmentation Lemma

**ไฟล์ที่ตรวจ:** `AUGMENTATION_LEMMA_TH.md`, `RESULTS_REPORT_TH.md`, `CLAIM_STATUS.csv`, `SOURCE_REGISTER.csv`, `UPPER_LOWER_PROFILE.csv`, `verify_v019.py`.

กำหนด (S) อยู่ภายนอก/บนหลุมรัศมี (t), และชุดเสริม (T) อยู่ในจานปิดรัศมี (t-1) โดยจุดใน (T) ห่างกันอย่างน้อย 1. สำหรับ (p\in S), (q\in T), reverse triangle inequality ให้
[
|p-q|\ge \big||p-c|-|q-c|\big|\ge t-(t-1)=1.
]
ดังนั้น (S\cup T) เป็น packing ในสี่เหลี่ยมเต็ม. เงื่อนไขจานปิด/หลุมเปิดจัดการจุดบนขอบได้ถูกต้อง.

แต่การอนุมานแบบเข้มว่า (|S|+|T|\le24) เมื่อ (T\) ไม่ใช่ส่วนย่อยของกริด G ต้องใช้ P25-EQ: ถ้าผลรวมเป็น 25 ชุดรวมต้องเท่ากับ G. หากมีเพียงข้อเท็จจริงว่า square capacity ไม่เกิน 25 จาก (d_{26}<1/4), จะได้เพียง (|S|+|T|\le25).

ผลที่ต้องปรับหากยังไม่มี P25-EQ:
- T1: ขอบเขต (N(t)\le24) แทน (\le23).
- T7: (N(t)\le18) แทน (\le17).
- T9: (N(t)\le16) แทน (\le15).
- T13: (N(t)\le12) แทน (\le11).

**คำตัดสิน V0.19:** Reverse-triangle lemma และชุด T7/T9/T13 เป็น constructions ที่ถูกต้องตาม finite checks; การลด upper bound ลงอีกหนึ่งจุดเป็น conditional on P25-EQ. ในช่วงที่ lower/upper ไม่ตรงกัน รายงานเองระบุถูกต้องว่ายังไม่ใช่ exact optimum. กรณี (t=2) ใน V0.19 ยังเป็น (16\le N^*(2)\le17).

### V0.20 — Circular Augmentation T8–T16

**ไฟล์ที่ตรวจ:** `AUGMENTATION_THEOREM_TH.md`, `RESULTS_REPORT_TH.md`, `CLAIM_STATUS.csv`, `SOURCE_REGISTER.csv`, `UPPER_LOWER_PROFILE.csv`, `verify_v020.py`, `V0_20_CHECK_LOG.txt`, `AUGMENTATION_POINTS.csv).

ทฤษฎีบททั่วไปใช้จุดสัมพัทธ์ (T) ที่ทุกคู่ห่างกันอย่างน้อย 1, ทุกจุดมีรัศมีไม่เกิน (R<2), และ (t\ge1+R). เงื่อนไข (R<2) ทำให้จุดที่เลื่อนด้วยศูนย์กลางอยู่ในสี่เหลี่ยม; reverse triangle inequality ทำให้ทุกจุดใน S กับ T ห่างกันอย่างน้อย 1. ดังนั้น union เป็น packing ใน full square.

เช่นเดียวกับ V0.19 การสรุป (|S|+|T|\le24) ต้องอาศัย P25-EQ และเงื่อนไขว่า translated (T) ไม่เป็น subset ของ G. ถ้ามีเพียง square capacity ≤25 จะได้ (|S|\le25-|T|), อ่อนกว่าขอบเขตในไฟล์หนึ่งหน่วย.

สำหรับ T8–T16:
- `verify_v020.py` อ่านพิกัด rational จาก CSV และตรวจทุกคู่ด้วย `Fraction`, ตรวจรัศมีสูงสุดเทียบ R, จำนวนจุด, (R<2), และมีพิกัดไม่เป็นจำนวนเต็มเพื่อแสดงว่า translated T ไม่ใช่ส่วนย่อยของ integer grid.
- `V0_20_CHECK_LOG.txt` บันทึกผล PASS สำหรับทุกชุด.
- การตรวจเหล่านี้รับรองเฉพาะ point-set certificates ที่ให้มาและ arithmetic ไม่ได้พิสูจน์ P25-EQ หรือทำซ้ำ global search ของ NO99.

ขอบเขตที่ต้องปรับหากยังไม่มี P25-EQ:
- T8: (N^*(t)\le17) แทน 16.
- T9: ≤16 แทน 15.
- T10: ≤15 แทน 14.
- T11: ≤14 แทน 13.
- T12: ≤13 แทน 12.
- T13: ≤12 แทน 11.
- T14: ≤11 แทน 10.
- T15: ≤10 แทน 9.
- T16: ≤9 แทน 8.

เงื่อนไข threshold (t\ge1+R) และ exact finite checks ยังคงใช้ได้. V0.20 ยังระบุถูกต้องว่า (N^*(2)) เปิดอยู่ที่ (16\le N^*(2)\le17); ผล (N^*(2)=16) ใน V0.23 เป็นเส้นทางเรขาคณิตเฉพาะโดเมนคนละชุด ไม่ควรย้อนหลังไปใส่ในสถานะ V0.20.

**คำตัดสิน V0.20:** construction/certificate ใหม่ผ่านในระดับ finite exact checks; upper bounds ที่คมกว่าหนึ่งหน่วยยัง conditional on P25-EQ.

## 4. ตาราง dependency ที่ควรนำไปใช้ต่อ

| Claim | ต้องใช้ premise ใด | ผลที่ P.A.R.A.M.Y ทำเอง | สถานะ |
|---|---|---|---|
| (d_{25}=1/4) | P25-UB + grid witness | อธิบายนิยาม/ใช้ผล | imported literature |
| (d_{26}<1/4) | ผล global computer-assisted NO99 | scaling และ strict comparison | published computer-assisted result; not rerun |
| ทุก 25-point extremizer คือ G | P25-EQ | ใช้ใน hole contradiction/augmentation | conditional; needs explicit audit |
| (N^*(t)=24, 0<t\le1) | P25-EQ + C24 | scaling, forbidden center, C24 | conditional on P25-EQ |
| (N^*(s,r)=24, 0<r\le s) | P25-EQ + C24 | parameter scaling and witness | conditional on P25-EQ |
| V0.19/V0.20 stronger augmentation bounds | full-square capacity 25 + P25-EQ | reverse triangle + exact T certificates | conditional on P25-EQ |
| C24 / T7–T16 certificates | no global theorem | exact rational/integer verification | exact finite checks passed |

## 5. ข้อผิดพลาดในการอ้าง verifier และบันทึกที่ควรแก้ในรุ่นถัดไป

1. ห้ามใช้ `verify_d26_route.py` ที่ hard-code decimal (0.2387347572) มาอ้างว่าโปรเจ็กต์ได้ verify global (d_{26}<1/4). สคริปต์ยืนยันเพียงว่า decimal ที่พิมพ์ต่ำกว่า 1/4; premise global optimality มาจากบทความ NO99.
2. `verify_v017.py`, `verify_v018.py`, `verify_v019.py`, และ `verify_v020.py` ไม่ได้ prove imported packing theorem/equality uniqueness. คำว่า PASS ต้องจำกัดความหมายให้อยู่ที่ arithmetic, scaling, witnesses, และ finite auxiliary sets.
3. V0.20 `SOURCE_REGISTER.csv` ควรระบุ Wengerodt ว่าเป็น source ของ P25-EQ ที่ถูกนำเข้าและอยู่ระหว่าง audit ไม่ควรให้ข้อความ “original proof reviewed” สื่อว่าปิดประเด็นช่องว่างแล้ว.
4. V0.20 `RESULTS_REPORT_TH.md` มีบรรทัดสูตร circle-packing conversion ซ้ำ/เสียรูปแบบ. สูตรที่ตั้งใจคือ (r_n=d_n/[2(d_n+1)]); เมื่อ (d_{25}=1/4), ได้ (r_{25}=1/10).
5. รักษา ZIP เดิมทุกเวอร์ชันไว้เป็น history; ลง correction ใน audit note หรือรุ่นใหม่เท่านั้น.

## 6. งานถัดไปที่แนะนำ

1. แยก theorem dependency เป็น 3 รายการใน Proof Companion: P25-UB, P26-UB, และ P25-EQ. ห้ามรวมเป็น “Nurmela–Östergård/Wengerodt theorem” ก้อนเดียว.
2. ขอ/ค้นชุด data files ของ NO99 ที่ผู้เขียนระบุว่าเผยแพร่ไว้ในเว็บไซต์เก่า (บทความระบุว่าไฟล์ (6\le n\le27) หาได้จากผู้เขียนหรือเว็บไซต์). URL เก่าไม่สามารถเปิดผ่านการตรวจครั้งนี้ได้.
3. ตรวจ 136 surviving combinations ของ (n=25), และเอกสาร Appendix, ให้แสดงอย่างตรวจสอบได้ว่าทุก combination หลัง global elimination ให้ square-lattice placement เดียวกันหรือมีรูปแบบอื่นที่เท่าเทียมกัน. หากทำไม่ได้ ห้ามใช้ NO99 เป็นแหล่ง P25-EQ อย่างเด็ดขาด.
4. ทางเลือกอีกทางคือหาข้อพิสูจน์อิสระเฉพาะโดเมนที่มีรู หรือทำ audit Wengerodt ต้นฉบับ/รีวิว MR ให้เสร็จ.
5. จนกว่าจะปิด P25-EQ ให้ระบุผล exact (N^*(t)=24) และขอบเขต augmentation แบบเข้มว่าเป็น **conditional on P25-EQ**; หากต้องรายงานผลที่พึ่งเพียง (d_{26}<1/4), ให้ใช้ upper bounds แบบอ่อนกว่าหนึ่งหน่วยตามที่แจกแจงไว้.

## 7. แหล่งอ้างอิง

- Nurmela, K. J. & Östergård, P. R. J. (1999). “More Optimal Packings of Equal Circles in a Square.” *Discrete & Computational Geometry*, 22, 439–457. https://doi.org/10.1007/PL00009472. จุดที่ใช้ตรวจ: Section 2.5 (optimality and uniqueness), Theorem 3, Table 2, Table 3, Section 3, Conclusion และ Appendix.
- Wengerodt, G. (1987). “Die dichteste Packung von 25 Kreisen in einem Quadrat.” *Annales Universitatis Scientiarum Budapestinensis de Rolando Eötvös Nominatae, Sectio Mathematica*, 30, 3–15. https://annalesm.elte.hu/annales30-1987/Annales_1987_T-XXX.pdf.
- Szabó, P. G. & Specht, E. (2007). “Packing up to 200 Equal Circles in a Square.” DOI: https://doi.org/10.1007/978-0-387-36721-7_9. ใช้เป็นแหล่งทุติยภูมิที่รายงานว่ามี gap ใน proof สำหรับ 25 และ 36; ไม่ใช่ข้อความรีวิว MR1453444 ฉบับจริง.
