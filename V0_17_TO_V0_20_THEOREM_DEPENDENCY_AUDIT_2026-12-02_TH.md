# P.A.R.A.M.Y EXP-MATH-007 — Theorem Dependency Audit: V0.17–V0.20
วันที่ตรวจ: 2026-12-02

เอกสารนี้เป็นการตรวจความถูกต้องของการนำทฤษฎีบทภายนอกมาใช้ใน V0.17–V0.20 โดยอ่านเอกสารพิสูจน์ รายงานผล สถานะข้ออ้าง ทะเบียนแหล่งอ้างอิง และ verifier ภายใน ZIP ของแต่ละรุ่น ไม่แก้ไขหรือลบแพ็กเกจประวัติศาสตร์เดิม

## เอกสาร Proof Companion และสถานะโครงการ

เอกสารฉบับรวมที่อธิบายแบบจำลอง P25-UB/P25-EQ, scaling proof, augmentation arguments, พัฒนาการ V0.1–V0.23, ผล exact/ช่วงที่ยังเป็น bounds และงาน reproducibility: [`P.A.R.A.M.Y_EXP_MATH_007_PROOF_COMPANION_AND_STATUS_2026-12-02_TH.md`](P.A.R.A.M.Y_EXP_MATH_007_PROOF_COMPANION_AND_STATUS_2026-12-02_TH.md).

## 1. ข้อสรุปสำหรับผู้วิจัย

**ผลการตรวจหลัก:** ขั้นตอนการปรับสเกล การสร้างพยาน C24 และเรขาคณิตของ Augmentation Lemma ใน V0.19–V0.20 ถูกต้องตามสมมติฐานที่ระบุ แต่ข้อสรุปที่คมที่สุดใน V0.17–V0.20 ต้องพึ่งพาข้ออ้างภายนอกที่แรงกว่าการรู้เพียงค่า (d_{25}=1/4) หรือ (d_{26}<1/4): ต้องรู้ว่า *ทุก* ชุด 25 จุดที่ทำระยะต่ำสุดได้ (1/4) เป็นกริด (5\times5) (up to symmetry).

เพื่อไม่ให้ปะปนกัน ต้องแยกผลภายนอกเป็นสองข้อความ:

- **P25-UB / ค่าขอบเขต:** สำหรับ 25 จุดในสี่เหลี่ยมหน่วย (d_{25}\le1/4), และกริด (5\times5) ทำได้จริง จึง (d_{25}=1/4).
- **P25-EQ / ความเป็นเอกลักษณ์ของกรณีเท่ากัน:** ถ้า 25 จุดมีระยะห่างทุกคู่ไม่น้อยกว่า (1/4), ชุดนั้นต้องเป็นกริด (5\times5) (ภายใต้สมมาตรของสี่เหลี่ยม).

P25-UB ไม่ได้ให้ P25-EQ โดยอัตโนมัติ การมีค่าขอบเขตที่คมไม่ได้แปลว่ารู้ว่าการจัดวางที่ทำค่านั้นมีเพียงแบบเดียว

การตรวจเชิงลึกในรอบนี้ทำให้สถานะ P25-EQ เปลี่ยนไปอย่างมีสาระสำคัญ: **Nurmela–Östergård (1999) ให้ฐานรองรับ P25-EQ ในฐานะ published computer-assisted global optimality/uniqueness proof ไม่ใช่เพียงรายงานค่า (d_{25}=1/4) หรือ (d_{26}<1/4)**. เส้นทางดังกล่าวไม่จำเป็นต้องพึ่งบทพิสูจน์ Wengerodt เพียงแหล่งเดียว

เหตุผลคือบทความ NO99 ระบุว่า (d_{\\mathrm{low}}=0.2499999<1/4) ในกรณี (n=25), ใช้การแบ่งสี่เหลี่ยมเป็น (6\\times6) tiles, พิจารณา 75,112,674 combinations หลังลดด้วยสมมาตร, เหลือ 136 combinations หลัง initial elimination, แล้วใช้ advanced elimination และขั้น optimality/uniqueness ภายใน error squares. Theorem 3 รับรอง uniqueness ภายในแต่ละ error-square neighborhood; ผู้เขียนย้ำว่าต้องเปรียบเทียบทุก combination ที่เหลือเพื่อให้ได้ global result. Appendix แยกส่วน n=25 เป็น “Optimal combinations” และให้รายการ rank ซึ่งลงท้ายด้วย 401151969; Figure 5 แสดง optimal (n=25) เป็น square lattice (5\\times5).

ข้อมูลเสริมจากเว็บไซต์ของผู้เขียนที่เพิ่งค้นพบ: publication list ของ Östergård ลิงก์ไปยัง directory https://users.aalto.fi/~pat/old/square/. ไฟล์ `25` มี 136 rank/binary-string records (บรรทัด L0–L135 บนหน้า text) และ footer `75112674` ซึ่งตรงกับจำนวน combinations เริ่มต้น T=75,112,674 ใน Table 3; first/last ranks ตรงกับส่วนหัวและท้ายของรายการ n=25 “Optimal combinations” ใน Appendix. Directory ยังแสดงไฟล์ `25.dat` ขนาด 928 bytes แต่ยังไม่ได้อ่านเนื้อหา. การพบ listing นี้ยืนยันว่าโครงการเข้าถึง author-hosted search-data record ได้แล้ว แต่ยังไม่ได้ independently parse ตรวจ bitstrings ทั้งหมดหรือ rerun ขั้น elimination/computation.

ข้อจำกัดที่ยังคงมี: NO99 อ้างให้ดูเอกสารประชุมของผู้เขียนเอง [17] สำหรับ proof of correctness ของวิธี Theorem 3; เอกสารประชุมนั้นมีข้อมูลบรรณานุกรมยืนยันแล้ว แต่ยังไม่ได้รับฉบับเต็มในการตรวจครั้งนี้. ขณะนี้เราเข้าถึงไฟล์รายการ `25` ของผู้เขียนแล้ว แต่ยังไม่ได้อ่าน `25.dat`, ยังไม่ได้ตรวจ bitstrings ทั้ง 136 รายการด้วย verifier ของ P.A.R.A.M.Y และยังไม่ได้รันซ้ำการคำนวณ 75,112,674 combinations. ดังนั้นเราอ้างได้ว่าเป็น **published computer-assisted proof** ที่มี author-hosted combination listing ให้ตรวจสอบตามรอยได้ แต่ห้ามอ้างว่าโครงการได้ independently reproduced computational proof.

สถานะรวม:
- การปรับสเกลและพยาน C24: **ผ่าน**
- Augmentation Lemma เชิงเรขาคณิต: **ผ่าน**
- พิกัดเสริม T7–T16 และการตรวจระยะ/รัศมีแบบ exact: **ผ่านในขอบเขตของ verifier**
- P25-EQ: **รองรับโดย published computer-assisted proof ของ NO99; ไม่ได้ rerun โดย P.A.R.A.M.Y**
- การทำซ้ำข้อมูลคำนวณต้นฉบับ NO99 และการได้ proceedings [17]: **ยังเปิดเป็นงาน reproducibility/source-completeness ไม่ใช่เงื่อนไขที่ทำให้ผลตีพิมพ์ไม่มีอยู่**

## 2. สิ่งที่งาน Nurmela–Östergård (1999) รองรับจริง

แหล่งหลัก: K. J. Nurmela & P. R. J. Östergård, “More Optimal Packings of Equal Circles in a Square,” *Discrete & Computational Geometry* 22 (1999), 439–457, DOI: https://doi.org/10.1007/PL00009472

ประเด็นที่ตรวจจากบทความ (ดูโดยเฉพาะ Section 2.2–2.5, Table 2–3, Section 3, Conclusion และ Appendix):

1. บทความนิยามปัญหา point spreading ด้วย (d_n) เป็นระยะห่างต่ำสุดสูงสุดของจุด (n) จุดในสี่เหลี่ยมหน่วย และระบุความสัมพันธ์ที่เทียบเท่ากับ circle packing.
2. Table 2 ให้ (d_{25}=1/4) และ (d_{26}\approx0.2387347572). สำหรับ P25-EQ สิ่งสำคัญไม่ใช่ค่า (d_{26}) แต่เป็นการตรวจ global configurations ของ (n=25).
3. ใน Section 2.2 ผู้เขียนเลือก tiles ที่มีเส้นผ่านศูนย์กลางเล็กกว่า (d_n), นับทุกการเลือก tiles ที่เป็นไปได้ และลดกรณีด้วยสมมาตร (D_4). จุดบนขอบ tile ถูกนับเป็นสมาชิกของ tile ที่ติดกันได้ จึงไม่ตกหล่นจากการ enumerate.
4. Table 3 ระบุ (d_{\mathrm{low}}=0.2499999), tiling (6\times6), (T=75,112,674) combinations และ (T'=136) หลัง initial elimination สำหรับ (n=25). เนื่องจาก (d_{\mathrm{low}}<1/4), ทุก configuration ที่มี minimum distance อย่างน้อย (1/4) อยู่ในขอบเขตของการค้นหานี้.
5. Section 2.4 ระบุว่า advanced elimination แบ่ง hard cases เป็น subcases และกำจัด combinations ที่ไม่สามารถรองรับ packing ที่เหมาะที่สุดได้. ผู้เขียนสรุปว่าเมื่อจบขั้นนี้เหลือเฉพาะ optimal combinations.
6. Section 2.5 อธิบายการตรวจ local optimality/uniqueness: INTBIS/interval Newton-bisection รับรองการมีอยู่ของ solution จริงใกล้ candidate; Theorem 3 ระบุว่าไม่มี equally good packing อื่นภายใน original error squares. ผู้เขียนเตือนว่า theorem นี้เป็น local result เท่านั้น จึงต้องเปรียบเทียบทุก remaining combination เพื่อสรุป global optimum.
7. ในกรณี (n=25), Appendix ให้รายชื่อ ranks ของ combinations ที่เหลือและระบุว่ากรณีที่เหลือทั้งหมดนำไปสู่ optimal packing. Figure 6 แสดงรูปแบบการเลือก tiles A–I. บทความอธิบายว่า multiple combinations สำหรับ (n=25) เกิดเมื่อจุด optimal อยู่ตรงขอบระหว่าง tiles จึงถูกแทนได้จากหลายทิศทาง/หลายรหัส แต่เป็น optimal packing เดียวกัน.
8. Figure 5 แสดง (n=25) เป็นกริดสี่เหลี่ยม 5 แถว 5 หลัก. Table 2 ให้ (d_{25}=1/4). เมื่อประกอบกับการ enumerate ทั่วโลกและ local uniqueness ข้างต้น ผลจึงรองรับว่าคำตอบ global ที่เหมาะที่สุดเป็น 5×5 square lattice up to symmetry.
9. บทความใช้ (d_{\mathrm{low}}) ที่ต่ำกว่าค่าจริงและอธิบาย error margins ของ floating-point operations. อย่างไรก็ตาม Section 2.5 อ้างให้ดูเอกสารประชุม [17] สำหรับ proof of correctness ของวิธี Theorem 3; ตัว Proceedings ปี 1999 นี้ยืนยันข้อมูลบรรณานุกรมแล้ว แต่ full text ยังไม่ได้รับในการตรวจครั้งนี้.
10. ผู้เขียนกล่าวว่าขั้น initial elimination สำหรับทุก (n\le27) เสร็จในเวลารวมประมาณหนึ่งเดือน CPU และว่าขั้น optimality proof ใน §2.5 ทำงานได้ทุกกรณียกเว้น (n=21). กรณี (n=25) จึงไม่ใช่ข้อยกเว้น.

**ข้อสรุปจากเอกสารต้นฉบับ:** NO99 รองรับ P25-UB และ P25-EQ ในฐานะ **published computer-assisted global optimality/uniqueness proof**. นี่เป็นเส้นทางคอมพิวเตอร์ภายหลังที่ไม่ต้องพึ่ง Wengerodt 1987 เป็นฐานเดียว แม้ว่าบทความจะกล่าวถึง Wengerodt ว่าเป็นแหล่งพิสูจน์เชิงทฤษฎีในอดีต.

**การจำแนกที่ควรใช้**
- NO99: รองรับ (d_{25}=1/4), (d_{26}<1/4), และ P25-EQ ผ่าน computer-assisted global search + local uniqueness + comparison of all surviving combinations.
- NO99: เป็น published proof basis; P.A.R.A.M.Y ได้อ่านบทความและตรวจเส้นทางพิสูจน์ที่อธิบายไว้ แต่ **ยังไม่ได้ rerun** ข้อมูลต้นฉบับหรือพิสูจน์ correctness ของโปรแกรมขึ้นใหม่.
- Proceedings [17] “Optimal packings of equal circles in a square” (1999), หน้า 671–680: เป็นแหล่งที่ NO99 อ้างสำหรับ proof of correctness ของ Theorem 3; ข้อมูลบรรณานุกรมยืนยันจาก Aalto Research Portal แต่ฉบับเต็มยังไม่พบ.
- Wengerodt (1987): เป็นเส้นทาง proof เชิงทฤษฎีเดิมที่ถูกแหล่งทุติยภูมิระบุว่ามี gap; ไม่จำเป็นต้องใช้เป็นแหล่งเดียวสำหรับ P25-EQ อีกต่อไป. เรายังไม่ได้รับข้อความ MR1453444 ฉบับจริง จึงไม่ทราบจุดบกพร่องแน่ชัด.

## 3. ตรวจรายรุ่น

### V0.17 — Wengerodt equality และเส้นทาง d26

**ไฟล์ที่ตรวจ:** `FINAL_PROOF_TH.md`, `SQUARE_PACKING_REDUCTION_TH.md`, `RESULTS_REPORT_TH.md`, `CLAIM_STATUS.csv`, `SOURCE_REGISTER.csv`, `verify_v017.py`, `verify_d26_route.py`, `V0_17_CHECK_LOG.txt`.

**เส้นทาง A — บทพิสูจน์ final ใน ZIP เดิม:** เดิมอ้าง P25-UB + P25-EQ ของ Wengerodt. ตรรกะ scaling ถูกต้อง: ถ้ามี 25 จุดใน ([0,4]^2) ที่ระยะห่างอย่างน้อย 1 การปรับสเกลด้วย 1/4 ให้ 25 จุดใน unit square ที่ระยะห่างอย่างน้อย 1/4; P25-UB บังคับ equality และ P25-EQ บังคับให้เป็นกริด 5×5; เมื่อปรับกลับมีจุด ((2,2)) อยู่ในหลุมเปิด จึงเป็นไปไม่ได้. เมื่อประกบกับ C24 ได้ (N^*=24). **การแก้ไข dependency ที่แนะนำ:** ให้อ้าง NO99 (1999) เป็นแหล่ง P25-UB/P25-EQ แบบ published computer-assisted proof และเก็บ Wengerodt เป็นแหล่งประวัติศาสตร์/ทฤษฎีเดิมที่มีรายงาน gap.

ตรรกะการปรับสเกลและข้อขัดแย้งจากจุดกลาง **ถูกต้อง**. P25-EQ สามารถอ้างจาก NO99 ในฐานะ published computer-assisted proof ได้ โดยไม่ต้องอาศัย Wengerodt เป็นแหล่งเดียว. อย่างไรก็ดี P.A.R.A.M.Y ยังไม่ได้ rerun ข้อมูล computation และไม่ควรอ้างว่า verifier ภายในโครงการพิสูจน์ P25-EQ เอง.

**เส้นทาง B — `SQUARE_PACKING_REDUCTION_TH.md`:** ใช้ NO99 (d_{26}<1/4). เมื่อปรับสเกลจะตัดความเป็นไปได้ของ 26 จุดใน ([0,4]^2) จึงให้เพียง (N^*\le25). เมื่อรวม C24 ได้ (24\le N^*\le25). ตัวเอกสารนี้ระบุอย่างถูกต้องแล้วว่าเส้นทาง d26 ไม่พอจะตัดกรณี 25 จุดในโดเมนมีหลุม.

**ประเด็น verifier:** `verify_v017.py` ตรวจกริดตัวอย่าง 25 จุด, scaling, จุดกลาง และ C24; ไม่ได้พิสูจน์ P25-UB/P25-EQ. `verify_d26_route.py` parse ค่า decimal (0.2387347572) ที่รายงานแล้วเปรียบเทียบกับ 1/4 แบบ exact; การเปรียบเทียบเลขที่พิมพ์ไม่ใช่การทำซ้ำ global computer-assisted proof ของ NO99.

**คำตัดสิน V0.17:** final (N^*=24) มีฐานวรรณกรรม computer-assisted จาก NO99 P25-EQ ร่วมกับ C24; ไม่จำเป็นต้องพึ่ง Wengerodt เพียงลำพัง. อย่างไรก็ดีเส้นทาง `SQUARE_PACKING_REDUCTION_TH.md` ที่ใช้เฉพาะ (d_{26}<1/4) ยังให้เพียง (24\le N^*\le25). เอกสารรุ่นถัดไปควรรวม NO99 P25-EQ เข้ากับ final proof อย่างชัดเจน.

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

**คำตัดสิน V0.18:** Parameter theorem ถูกต้องเชิงอนุมานและใช้ P25-EQ ที่มีฐาน published computer-assisted proof จาก NO99; ไม่ใช่ proof route อิสระจาก V0.17 แต่เป็นการขยาย scaling ของผลฐาน. ผลตัวอย่าง 6 ชุดเป็น smoke tests เท่านั้น. พบข้อผิดพลาดทางรูปแบบใน `RESULTS_REPORT_TH.md` จาก backslash ของ LaTeX บางตำแหน่ง (เช่นคำสั่ง boxed/times แสดงเป็น control/tab characters) ควรแก้ในรุ่นถัดไปโดยไม่เขียนทับ ZIP ประวัติศาสตร์.

### V0.19 — Augmentation Lemma

**ไฟล์ที่ตรวจ:** `AUGMENTATION_LEMMA_TH.md`, `RESULTS_REPORT_TH.md`, `CLAIM_STATUS.csv`, `SOURCE_REGISTER.csv`, `UPPER_LOWER_PROFILE.csv`, `verify_v019.py`.

กำหนด (S) อยู่ภายนอก/บนหลุมรัศมี (t), และชุดเสริม (T) อยู่ในจานปิดรัศมี (t-1) โดยจุดใน (T) ห่างกันอย่างน้อย 1. สำหรับ (p\in S), (q\in T), reverse triangle inequality ให้
[
|p-q|\ge \big||p-c|-|q-c|\big|\ge t-(t-1)=1.
]
ดังนั้น (S\cup T) เป็น packing ในสี่เหลี่ยมเต็ม. เงื่อนไขจานปิด/หลุมเปิดจัดการจุดบนขอบได้ถูกต้อง.

การอนุมานแบบเข้มว่า (|S|+|T|\le24) เมื่อ T ไม่ใช่ส่วนย่อยของกริด G ต้องใช้ P25-EQ: ถ้าผลรวมเป็น 25 ชุดรวมต้องเท่ากับ G. ข้อกำหนดนี้มีฐานจาก NO99 published computer-assisted proof ตาม Section 2.5, Table 3 และ Appendix. หากนักวิจัยเลือกอ้างเพียง P25-UB/ความจุเต็มไม่เกิน 25 โดยไม่อ้าง P25-EQ จะได้ขอบเขตที่อ่อนกว่าหนึ่งจุดดังนี้:

ขอบเขต counterfactual หากยังไม่มี P25-EQ:
- T1: ขอบเขต (N(t)\le24) แทน (\le23).
- T7: (N(t)\le18) แทน (\le17).
- T9: (N(t)\le16) แทน (\le15).
- T13: (N(t)\le12) แทน (\le11).

**คำตัดสิน V0.19:** Reverse-triangle lemma และชุด T7/T9/T13 เป็น constructions ที่ถูกต้องตาม finite checks. ขอบเขตที่ลดลงหนึ่งจุดมีฐานจาก P25-EQ ซึ่งรองรับโดย NO99 ในฐานะ published computer-assisted proof; ข้อจำกัดคือ P.A.R.A.M.Y ยังไม่ได้ rerun การคำนวณต้นฉบับ. ในช่วงที่ lower/upper ไม่ตรงกัน รายงานเองระบุถูกต้องว่ายังไม่ใช่ exact optimum. กรณี (t=2) ใน V0.19 ยังเป็น (16\le N^*(2)\le17).

### V0.20 — Circular Augmentation T8–T16

**ไฟล์ที่ตรวจ:** `AUGMENTATION_THEOREM_TH.md`, `RESULTS_REPORT_TH.md`, `CLAIM_STATUS.csv`, `SOURCE_REGISTER.csv`, `UPPER_LOWER_PROFILE.csv`, `verify_v020.py`, `V0_20_CHECK_LOG.txt`, `AUGMENTATION_POINTS.csv).

ทฤษฎีบททั่วไปใช้จุดสัมพัทธ์ (T) ที่ทุกคู่ห่างกันอย่างน้อย 1, ทุกจุดมีรัศมีไม่เกิน (R<2), และ (t\ge1+R). เงื่อนไข (R<2) ทำให้จุดที่เลื่อนด้วยศูนย์กลางอยู่ในสี่เหลี่ยม; reverse triangle inequality ทำให้ทุกจุดใน S กับ T ห่างกันอย่างน้อย 1. ดังนั้น union เป็น packing ใน full square.

เช่นเดียวกับ V0.19 การสรุป (|S|+|T|\le24) ต้องอาศัย P25-EQ และเงื่อนไขว่า translated T ไม่เป็น subset ของ G. P25-EQ มีฐานจาก NO99 published computer-assisted proof. ถ้าเลือกไม่อ้าง P25-EQ และใช้เพียง square capacity ≤25 จะได้ (|S|\le25-|T|), อ่อนกว่าขอบเขตในไฟล์หนึ่งหน่วย.

สำหรับ T8–T16:
- `verify_v020.py` อ่านพิกัด rational จาก CSV และตรวจทุกคู่ด้วย `Fraction`, ตรวจรัศมีสูงสุดเทียบ R, จำนวนจุด, (R<2), และมีพิกัดไม่เป็นจำนวนเต็มเพื่อแสดงว่า translated T ไม่ใช่ส่วนย่อยของ integer grid.
- `V0_20_CHECK_LOG.txt` บันทึกผล PASS สำหรับทุกชุด.
- การตรวจเหล่านี้รับรองเฉพาะ point-set certificates ที่ให้มาและ arithmetic; ไม่ได้พิสูจน์ P25-EQ ขึ้นเองหรือทำซ้ำ global search ของ NO99. P25-EQ ถูกนำเข้าจาก published computer-assisted result.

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

**คำตัดสิน V0.20:** construction/certificate ใหม่ผ่านในระดับ finite exact checks; upper bounds ที่คมกว่าหนึ่งหน่วยใช้ P25-EQ ซึ่งมีฐาน published computer-assisted proof จาก NO99. การทำซ้ำ computational proof โดย P.A.R.A.M.Y ยังไม่เสร็จ.

## 4. ตาราง dependency ที่ควรนำไปใช้ต่อ

| Claim | ต้องใช้ premise ใด | ผลที่ P.A.R.A.M.Y ทำเอง | สถานะ |
|---|---|---|---|---|
| (d_{25}=1/4) | P25-UB + grid witness | อธิบายนิยาม/ใช้ผล | published computer-assisted result (NO99); not rerun |
| (d_{26}<1/4) | global computer-assisted NO99 | scaling และ strict comparison | published computer-assisted result; verifier เดิมตรวจเพียง decimal/arithmetic |
| ทุก 25-point extremizer คือ G | P25-EQ: global tile enumeration + Theorem 3 local uniqueness + comparison of all surviving combinations | ใช้ใน hole contradiction/augmentation | supported by published computer-assisted proof (NO99); not independently rerun |
| (N^*(t)=24, 0<t\le1) | P25-EQ + C24 | scaling, forbidden center, C24 | imported published proof + exact witness |
| (N^*(s,r)=24, 0<r\le s) | P25-EQ + scaled C24 | parameter scaling and witness | corollary of imported published proof |
| V0.19/V0.20 stronger augmentation bounds | full-square capacity 25 + P25-EQ | reverse triangle + exact T certificates | published theorem dependency + exact finite certificates |
| C24 / T7–T16 certificates | no global theorem | exact rational/integer verification | exact finite checks passed |

## 5. ข้อผิดพลาดในการอ้าง verifier และบันทึกที่ควรแก้ในรุ่นถัดไป

1. ห้ามใช้ `verify_d26_route.py` ที่ hard-code decimal (0.2387347572) มาอ้างว่าโปรเจ็กต์ได้ verify global (d_{26}<1/4). สคริปต์ยืนยันเพียงว่า decimal ที่พิมพ์ต่ำกว่า 1/4; premise global optimality มาจากบทความ NO99.
2. `verify_v017.py`, `verify_v018.py`, `verify_v019.py`, และ `verify_v020.py` ไม่ได้ prove imported packing theorem/equality uniqueness. คำว่า PASS ต้องจำกัดความหมายให้อยู่ที่ arithmetic, scaling, witnesses, และ finite auxiliary sets.
3. V0.20 `SOURCE_REGISTER.csv` ควรเพิ่ม NO99 (1999) เป็นแหล่ง P25-UB/P25-EQ แบบ computer-assisted; ระบุ Wengerodt เป็นแหล่ง historical theoretical proof ที่มีรายงาน gap. ห้ามให้ข้อความ “original proof reviewed” สื่อว่าการตรวจสอบแหล่งคอมพิวเตอร์หรือการ rerun โดยโครงการเสร็จแล้ว.
4. V0.20 `RESULTS_REPORT_TH.md` มีบรรทัดสูตร circle-packing conversion ซ้ำ/เสียรูปแบบ. สูตรที่ตั้งใจคือ (r_n=d_n/[2(d_n+1)]); เมื่อ (d_{25}=1/4), ได้ (r_{25}=1/10).
5. รักษา ZIP เดิมทุกเวอร์ชันไว้เป็น history; ลง correction ใน audit note หรือรุ่นใหม่เท่านั้น.

## 6. งานถัดไปที่แนะนำ

1. สร้าง verifier ของ P.A.R.A.M.Y สำหรับ listing `25` ที่ผู้เขียนเผยแพร่: ตรวจจำนวน 136 records, rank uniqueness/order, ความยาว binary strings, decode rank ↔ bitstring และความสอดคล้องกับรายการ “Optimal combinations” ใน Appendix.
2. พยายามดึง `25.dat` จาก official Aalto directory และตรวจ format/hash; directory แสดงไฟล์นี้ขนาด 928 bytes แต่เนื้อหายังไม่ถูกอ่าน.
3. ขอฉบับเต็มของ Proceedings [17], “Optimal packings of equal circles in a square,” pp. 671–680, ซึ่ง NO99 อ้างเป็นแหล่ง proof of correctness ของ Theorem 3. Aalto Research Portal ยืนยันข้อมูลบรรณานุกรมแล้ว แต่ full text ยังไม่พบ.
4. หากได้ไฟล์และ source/method [17], ออกแบบ reproduction protocol ที่แยกจาก published result และบันทึก environment, run time, hashes และ verifier results. การทำซ้ำ 75,112,674 combinations เป็นงานเพิ่มความสามารถตรวจซ้ำของโครงการ ไม่ใช่เงื่อนไขที่ทำให้ published proof ไม่มีอยู่.
5. รักษาสถานะ Wengerodt/MR1453444 เป็น historical proof route under review; ไม่ต้องรอให้ทราบจุด gap ที่แน่นอนก่อนอ้าง P25-EQ จาก NO99. หากจะอ้างว่าเรา independently reproduced ให้มี run archive และ verifier ของเราเองก่อน.
## 7. แหล่งอ้างอิง

- Nurmela, K. J. & Östergård, P. R. J. (1999). “More Optimal Packings of Equal Circles in a Square.” *Discrete & Computational Geometry*, 22, 439–457. https://doi.org/10.1007/PL00009472. จุดที่ใช้ตรวจ: §2.2 (complete tile-combination enumeration), §2.4 (elimination of hard cases), §2.5 (optimality and uniqueness), Theorem 3, Tables 2–3, §3, Conclusion และ Appendix.
- Östergård, P. R. J. publication list and author-hosted search data: https://users.aalto.fi/~pat/patric_pub.html ; directory https://users.aalto.fi/~pat/old/square/ ; n=25 listing https://users.aalto.fi/~pat/old/square/25 ; supplementary `25.dat` (listed; contents not yet inspected) https://users.aalto.fi/~pat/old/square/25.dat.
- Nurmela, K. & Östergård, P. (1999). “Optimal packings of equal circles in a square.” In *Eighth Quadrennial International Conference on Graph Theory, Combinatorics, Algorithms and Applications*, pp. 671–680, New Issues Press. Aalto metadata: https://research.aalto.fi/en/publications/optimal-packings-of-equal-circles-in-a-square-3/ . เป็นแหล่งที่ NO99 อ้างสำหรับ proof of correctness ของ Theorem 3; full text ยังไม่พบ.
- Markót, M. Cs. (2021). “Improved interval methods for solving circle packing problems in the unit square.” *Journal of Global Optimization*, 81, 773–803. https://doi.org/10.1007/s10898-021-01086-z. Introduction §2 ระบุ computer-assisted optimality proofs for (21\le n\le27) และแยกออกจาก packings ที่มี proof แบบ theoretical.
- Wengerodt, G. (1987). “Die dichteste Packung von 25 Kreisen in einem Quadrat.” *Annales Universitatis Scientiarum Budapestinensis de Rolando Eötvös Nominatae, Sectio Mathematica*, 30, 3–15. https://annalesm.elte.hu/annales30-1987/Annales_1987_T-XXX.pdf.
- Szabó, P. G. & Specht, E. (2007). “Packing up to 200 Equal Circles in a Square.” DOI: https://doi.org/10.1007/978-0-387-36721-7_9. ใช้เป็นแหล่งทุติยภูมิที่รายงานว่ามี gap ใน proof สำหรับ 25 และ 36; ไม่ใช่ข้อความรีวิว MR1453444 ฉบับจริง.
