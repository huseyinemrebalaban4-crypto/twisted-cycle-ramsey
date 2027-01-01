# The ordered Ramsey number of a twisted cycle versus a triangle: data package

Author: Hüseyin Emre Balaban (Middle East Technical University, Ankara, Türkiye), emre.balaban@metu.edu.tr

Data DOI: https://doi.org/10.5281/zenodo.25871999. Paper DOI: https://doi.org/10.5281/zenodo.25872110.

License: the programs in `code/` are under the MIT License (`LICENSE`); everything else (paper, formulas, proofs, colourings, logs, notes) is under CC BY 4.0 (`LICENSE-CC-BY-4.0.md`). To cite, see `CITATION.cff`.

T_k is the ordered cycle on 1<...<k with edges {i,i+1} (2<=i<=k-2), {1,k-1}, {1,k}, {2,k}.
The paper proves r_<(T_k,K_3) = 3k-2 for every k >= 7. For k >= 23 the proof uses no computer.
This package holds the paper, the programs, every formula and proof used for 7 <= k <= 22, the colourings and the logs.

## Files

| Folder | Content |
|---|---|
| `paper/` | `paper.tex`, `refs.bib`, `paper.bbl`, `figures/`, `paper.pdf` |
| `code/` | programs for the proof and its checks; `code/exploration/` holds programs from the search phase, not used by the paper |
| `certificates/cnf/` | the formulas (DIMACS, xz) |
| `certificates/drat/` | shrunk DRAT proofs (binary DRAT, xz) |
| `witnesses/` | good colourings |
| `logs/` | output of the original runs and of the checks; `logs/author_verification_mac.txt` is the author's complete run of `verify_certificates.sh` on a MacBook (environment in `logs/author_verification_mac_environment.txt`), and `logs/verify_certificates.txt` is a complete run on a further machine |
| `notes/` | working notes (partly in Turkish); the paper supersedes them |
| `SHA256SUMS` | SHA-256 of every file (`sha256sum -c SHA256SUMS`) |

The Zenodo record holds this folder as one archive. If `certificates/drat/k9n25.drat.xz` (52 MB, the k=9 proof) is left out, `sha256sum -c --ignore-missing SHA256SUMS` checks what is there, and `code/verify_certificates.sh --present` verifies the remaining certificates.

## Software

| Program | Version | Source |
|---|---|---|
| Python | 3.13.18 | |
| python-sat | 1.9.dev28 (its CaDiCaL 1.5.3 and Glucose 4) | `pip install python-sat==1.9.dev28` |
| CaDiCaL | 3.1.1, tag rel-3.1.1, commit 601d873c26b9061c6f35a5a39d59a18ed175010e | https://github.com/arminbiere/cadical |
| Kissat | 4.0.5, tag rel-4.0.5, commit 33c079a734580d31b0b11ed1552e7579b00ffe95 | https://github.com/arminbiere/kissat |
| drat-trim | commit 2e3b2dc0ecf938addbd779d42877b6ed69d9a985 | https://github.com/marijnheule/drat-trim |

The runs used Linux on a 4-core 2.6 GHz Intel Xeon machine. The scripts look for `cadical`, `kissat` and `drat-trim` on the PATH, or at `$CADICAL`, `$KISSAT` and `$DRAT_TRIM`.
Kissat is used only for the 7-cycle computation in the questions at the end of the paper, not in the proof.

## Quick check

    cd code
    ./verify_certificates.sh            # all shipped proofs; regenerates every CNF first
    python3 verify_witnesses.py ../witnesses/*.txt
    python3 construction_check.py 7 40

Expected: `verified 32, failed 0`; `bad 0` for every file; `failures 0`.
`verify_certificates.sh` needs only Python's standard library, xz and drat-trim. Without arguments it expects all 32 certificates and fails if a formula or a proof is missing. For a copy without the k=9 proof, `./verify_certificates.sh --present` checks the 31 certificates that are present. The k=9 proof takes 6 to 30 minutes, depending on the machine; the others take about one minute together.

## Which command proves which statement

Run from `code/`. `Phi_k(n)` is the formula of Section 7.1.

| Statement in the paper | Command | Expected output |
|---|---|---|
| Prop. 3.1, colouring on 3k-3 vertices (proved by hand; check only) | `python3 construction_check.py 7 40` | 34 lines ending in `OK`, then `failures 0` |
| Prop. 7.1, S^i_k for k = 10,...,22 and i = 1,2 | `./verify_certificates.sh S10_C1` (and so on up to `S22_C2`) | `CNF identical, drat-trim: s VERIFIED` |
| Prop. 7.2, k = 7 | `./verify_certificates.sh k7n19` | same |
| Prop. 7.2, k = 8 | `./verify_certificates.sh k8n22` | same |
| Prop. 7.2, k = 9 | `./verify_certificates.sh k9n25` | same |
| r_<(T_5,K_3) <= 12 and r_<(T_6,K_3) <= 15 | `./verify_certificates.sh k5n12 k6n15` | same |
| r_<(T_5,K_3) > 11 and r_<(T_6,K_3) > 14 | `python3 verify_witnesses.py ../witnesses/ext_k5_n11.txt ../witnesses/ext_k6_n14.txt` | 88 and 2019 colourings, `bad 0` |
| S^1_9 is true (Section 7.2, not used in the proof) | `./verify_certificates.sh S9_C1` | same |
| S^i_k is false for (k,i) = (7,1), (7,2), (8,1), (8,2), (9,2) and S^1_9 is true | `python3 sk2.py 1 7 8 9; python3 sk2.py 2 7 8 9` | SAT SAT UNSAT; SAT SAT SAT |
| S^i_k for k = 23,...,26 agrees with Prop. 6.2 | `python3 sk2.py 1 23 24 25 26; python3 sk2.py 2 23 24 25 26` | UNSAT eight times |

To solve a formula again and make a new proof:

    ./make_cnf.sh k8n22 k8n22.cnf                 # byte-identical to certificates/cnf/k8n22.cnf.xz
    ./cert.sh k8n22.cnf k8n22.drat                # CaDiCaL, then drat-trim
    ./trim_cert.sh k8n22.cnf k8n22.drat k8n22.trimmed.drat

A new solver run may give a different proof file. The CNF files do not change.

## Checks named in Section 7.4

| Check | Command | Expected output |
|---|---|---|
| second program, other encoding | `python3 independent_check.py sk 7 26` | k = 7, 8: SAT, SAT; k = 9: UNSAT, SAT; k = 10,...,26: UNSAT, UNSAT |
| | `python3 independent_check.py values` | T_5: 11 SAT, 12 UNSAT; T_6: 14 SAT, 15 UNSAT; T_7: 18 SAT, 19 UNSAT |
| | `python3 independent_check.py full 9 24` and `full 9 25` | SAT; UNSAT (1104 s here) |
| encoding without auxiliary variables | `python3 sk_direct.py 9:1 9:2 10:1 10:2 11:1 11:2` | UNSAT SAT UNSAT UNSAT UNSAT UNSAT |
| Lemmas 5.2 and 5.3, 6 <= l <= 12 | `python3 claims.py` | `claim1 True claim2 True` on every line |

`independent_check.py` was written separately from the other programs and is shipped unchanged (SHA-256 886139020f5f343216ba980d854de57c7b9883639c2091977a331b9c7477059a).

## Further computations

| Topic | Command | Expected output |
|---|---|---|
| property (E) as an axiom | `python3 main_E.py 7:18 7:19 8:21` | SAT, UNSAT, SAT |
| steps of Section 4 on real colourings | `python3 check_main.py` | `Efail`, `P1`, `P2` equal 0; `tri`, `clique`, `zok` True |
| formulas rewritten from the text of the paper | `python3 paper_check.py` | as in `logs/paper_check.txt` |
| Table 2, colourings with maximal triangle-free blue graph | `python3 enumk.py 7 18 100000 out.txt`; `python3 iso.py 7 18 out.txt` | `count 105 complete`; 1 class with 53 blue edges |
| the same for k = 8 and 9 | `python3 enumk.py 8 21 100000 out.txt`; `python3 enumk.py 9 24 100000 out.txt` | counts 1380 and 14555; up to reversal 1372 and 14539 |
| orderings of the 7-cycle (needs Kissat) | `python3 climbF.py WORKERS`; `python3 recountF.py` | `logs/original/recountF.txt` |
| cyclic version, k = 5,...,8 | `python3 cyc.py 7 14; python3 cyc.py 7 15` | SAT, UNSAT; all values in `logs/original/cyc.txt` |
| k = 9 by a structural argument (not in the paper) | `./s9_cert.sh L` for L = 4,...,18 | UNSAT, `s VERIFIED`; `logs/original/s9_cert.txt` |

None of these computations is used in the proof of the main theorem, and they have no certificates in this package. `climbF.py` and `recountF.py` read and write `logs/` below the current folder; run `mkdir logs` first.

## Formats

* **CNF.** The first n(n-1)/2 variables are the edges 12, 13, ..., 1n, 23, ...; true means red.
* **Colourings.** One 0/1 string per line, same edge order, 1 = red. `T7_n18`, `T8_n21`, `T9_n24` and `T10_n27` are the colouring of Section 3 for k = 7, 8, 9, 10.
  `ext_kK_nN.txt` lists all good colourings on N = 3k-3 vertices with a maximal triangle-free blue graph (for k = 5: N = 11, for k = 6: N = 14), one per pair of reversed colourings up to a few repeats.
* **DRAT.** Binary format. `drat-trim FILE.cnf FILE.drat -i`. The proofs were shrunk by drat-trim itself (`-l`, core lemmas) and verified again afterwards; `logs/trim.txt` gives sizes before and after.
* **Names.** `S<k>_C<i>` is S^i_k. `k<k>n<n>` is Phi_k(n).
