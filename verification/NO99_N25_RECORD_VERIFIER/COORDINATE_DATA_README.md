## n=25 coordinate witness (user-supplied file)

The file `25.dat.user_supplied.txt` is the text content of the file uploaded in
this conversation as `25.dat.pac`. It is 928 bytes of ASCII text, containing
a header `25` followed by 25 coordinate pairs.

Its byte size matches the 928-byte size shown for the author's `25.dat` entry
in the author-hosted directory listing, but the remote file is still not
directly accessible through the browser route used here. Therefore byte-for-byte
identity with the author's remote file has **not** been confirmed.

Run:
  python verify_no99_25dat.py 25.dat.user_supplied.txt

The verifier uses exact `Fraction` arithmetic and checks all 300 unordered
point pairs. For this supplied file it reports:
- 25 distinct points in the unit square;
- the complete 5x5 grid with coordinates 0, 1/4, 1/2, 3/4, 1 in each axis;
- minimum point distance exactly 1/4 (40 pairs attain it);
- under the NO99 correspondence, circle radius 1/10 and minimum centre
  distance 1/5, so the transformed equal circles lie within the unit square
  and do not overlap.

This is a verified constructive witness. It does not itself prove the upper
bound, establish the formal association between this coordinate file and
rank 397525108, or reproduce the authors' search. The rank-to-coordinate
crosswalk remains to be checked against the paper's tile-boundary convention.


The user also supplied a scan of journal p. 456. It visually confirms that the n=25 row prints rank 397525108 with the same 36-bit, 25-one string as the author-hosted `25` listing. The earlier 38-bit string was a machine text-extraction artefact.
