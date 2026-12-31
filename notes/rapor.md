# T_k'ye karşı K3: sonuç raporu

Etiketler: **[K]** kanıtlandı (ispatlar.md, ust_sinir.md) · **[H]** hesaplandı (çözücü, süre, sertifika) · **[S]** sanı.
Ek ispat dosyası bu oturuma ulaşmadı. A'da metin denetimi yapılamadı; inşa tanımından bağımsız bir ispat yazıldı.

## Özet
| Sonuç | Durum |
|---|---|
| **r<(T_k,K3) = 3k-2, her k >= 7** | alt sınır [K]; üst sınır aşağıdaki gibi |
| üst sınır, k >= 23 | [K], bilgisayarsız |
| üst sınır, 10 <= k <= 22 | [K] + bir yerel ifade [H], 26 küçük CNF, hepsi DRAT VERIFIED |
| üst sınır, k = 7, 8, 9 | [H], simetri kırma yok, DRAT VERIFIED |
| r<(T_k,K3) <= 4k-7 (k >= 5) ve <= 3k + sqrt(4k-3) (k >= 37) | [K], artık yalnız ara sonuç |

Hedef sanı böylece kapandı. İspat henüz başka bir insan tarafından okunmadı; hakem gözüyle okunması gereken yer ust_sinir.md Bölüm 2.

## A. Alt sınır [K]
Satır satır ispat: ispatlar.md §1. Boşluk bulunmadı. k >= 7 koşulu yalnızca L_s, R_s, (j,s) üçgeninde gerekli (l <= p+2 olmamalı); k = 5,6'da inşa
gerçekten mavi üçgen içeriyor. Ayrıca lb.py k = 7..40'ı polinom zamanda, k = 7,8'i tüm k-alt kümelerle doğruladı.

## B. Üst sınır (ust_sinir.md)
l = k-2, h_s(v) = s'den v'ye en uzun kırmızı artan yolun köşe sayısı. n = 3l+4 = 3k-2 köşeli iyi bir boyama olduğunu varsay.
- **Özellik (E):** x<s<t<y, xt, xy, sy kırmızı ve h_s(t) >= l olamaz. (Zorluk: T_k tam l köşeli yol ister, elde en az l köşeli yol var.)
- **(E) => n <= 3l+3** (Lemma 9-13, yarım sayfa). Kararlılık adımı şu: s'den önce mavi bir çift varsa s'nin en az 4 kırmızı ön komşusu olmalı.
  Buradan ilk üç köşe kırmızı üçgen çıkar, x_3'ten ulaşılamayan en fazla 1 köşe kalır. Sayım: (2l-3) + 2 + 1 + 2 + (l+1) = 3l+3.
- **(E)'nin ispatı** (Lemma 14-19): (E) bozulursa yol kısaltılamaz, o zaman yolun orta kısmı sıralamada ardışık olur ve geriye tek tarafta >= l+4 köşe kalır.
  Bu yerel durum (S_k) k >= 23 için elle, 10 <= k <= 22 için SAT ile imkânsız (her biri birkaç saniyeden kısa, drat-trim VERIFIED: logs/sk_cert.txt).
- (S_k) k = 7, 8'de ve k = 9'un C2 durumunda yanlış. k = 7, 8, 9 doğrudan SAT, simetri kırma yok.
  k = 9 için ikinci yol: iki taraflı problem (Lemma 20: 15 CNF, 4-69 s, logs/s9_cert.txt); makalede kullanılmıyor.
- Sınama [H]: (S_10), (S_11) ikinci bir kodlamayla da UNSAT; Lemma 15-16, l = 6..12 için SAT ile tam verilen aralıkta doğru;
  (E) ve sayım adımları 3k-3 köşeli gerçek boyamalarda (k=7: 105, k=8: 1380, k=9: 4000 boyama; inşa k=60'a kadar) ihlalsiz.

## C. Ekstremal yapı [H] (Glucose, tam sayım, sertifika yok)
Mavi grafı maksimal üçgensiz olan boyamalar sayıldı (her iyi boyama, kırmızı kenarları maviye çevirerek böyle birine genişler). Ters çevirmeye göre:
| | sınıf | simetrik | mavi kenar | mavi grafın sırasız izomorfizm sınıfı |
|---|---|---|---|---|
| k=7, n=18 | 105 | 30 | hepsinde 53 | **1** (inşanınki) |
| k=8, n=21 | 1372 | 0 | hepsinde 72 | 2 (biri inşanınki) |
| k=9, n=24 | 14539 | 308 | hepsinde 94 | 7 (inşanınki maksimal değil, listede yok) |

- k = 7, 8'de inşa listede var ve zaten maksimal. k=7'de mavi grafın kromatik sayısı 4.
- k = 7, 8'de değişmez: v_3..v_(n-2) köşelerinin mavi derecesi hep tam k-1. {v_1,v_2} ile {v_(n-1),v_n} arası hep mavi.
  k >= 9 inşalarında iç dereceler k-2 veya k-1, uç dereceler ~k/2; yani tam düzgünlük genel bir kural değil.
- Seviye = köşede biten en uzun kırmızı artan yolun uzunluğu. k = 7, 8, 9'daki bütün uç boyamalarda ilk iki seviye tek köşeli, 3. ve 4. seviye çift köşeli.
  B'deki ispat bu gözlemden çıktı.

## D, E. Kesin değerler ve sertifikalar [H]
| Örnek | Çözücü, süre | DRAT (drat-trim) |
|---|---|---|
| k=7, n=19 UNSAT | CaDiCaL 15 s | VERIFIED, 9 s |
| k=7, n=19, doğrudan kodlama (yardımcı değişkensiz) | CaDiCaL 218 s | VERIFIED, 195 s |
| k=8, n=22 UNSAT | CaDiCaL 220 s | VERIFIED, 165 s |
| k=9, n=25 UNSAT | CaDiCaL 1923 s | VERIFIED; küçültülmüş 201 MB, xz 52 MB |
| k=9, n=25 UNSAT, simetri kırmalı (yalnız kontrol) | Kissat 686 s | VERIFIED, 897 s |
| k=10, n=28 UNSAT, simetri kırmalı | Kissat 5941 s | YOK (B'deki ispat k=10'u ayrıca veriyor) |

- Simetri kırma yalnız öyle yazılan satırlarda var; tek ek koşul: v_1'in satırı <= v_n'in ters satırı (sözlük sırası). T_k simetrik olduğu için boyama ile
  tersinden biri bunu sağlar; bu adım DRAT'ın değil, bu cümlenin sorumluluğunda.
- DRAT, CNF'nin çözümsüzlüğünü kanıtlar; CNF'nin problemi doğru kodladığı enc.py'ye dayanır (k=7'de iki farklı kodlama aynı sonucu verdi).
- n = 18, 21, 24, 27 tanıkları wit/T7..T10 dosyalarında; bağımsız kaba kuvvetle yeniden sayıldı.

## F. 7-çevrimin 192 sınıfı [H] (Kissat, DRAT yok)
Tüm sınıflarda kesin değer bulundu; toplam 192, tanıkların hepsi (r-1 köşede) ikinci bir programla yeniden sayıldı (logs/c7_exact.txt).
| r | sınıf sayısı | simetrik olan |
|---|---|---|
| 16 | 23 | 1 |
| 17 | 165 | 20 |
| 18 | 3 | 2 |
| 19 | 1 | 1 |

- **En büyük değer 19 ve onu yalnız T_7 alıyor**; 20 veya üstü yok.
- 18 verenler: monoton M_7; 13,17,24,25,36,47,56 (simetrik değil); 15,16,26,27,34,37,45 (simetrik).
- En zor örnek (14,17,25,26,35,37,46; n=17) Kissat'ta ~2871 s sürdü. "Simetrik mi + sabit" örüntüsü (C5) k=7'de geçerli değil.

## G. Literatür
Taranan kaynaklarda T_k ya da monoton dışı bir çevrim sıralamasının üçgene karşı değeri **bulunmadı**.
- [Balko anketi](https://arxiv.org/abs/2502.02155) §2.5.3: monoton çevrim dışında hiçbir çevrim sıralaması için kesin formül bilinmediğini yazıyor.
  Theorem 9: r<(MC_r,MC_s) = 2rs-3r-3s+6; s=3 için 3r-3.
- [Balko–Cibulka–Král–Kynčl](https://arxiv.org/abs/1310.7208): monoton çevrimler ve C4'ün üç sıralamasının diyagonal değerleri (14, 10, 11).
- [Bašić vd.](https://arxiv.org/abs/2604.16188): Tablo 17 tam graf–monoton çevrim. Cor. 4.3 her C_a sıralaması için, ama monoton *yola* karşı.
- [Kucheriya–Petr–Yan](https://arxiv.org/abs/2611.08375), [Damnjanović–Ðorđević](https://arxiv.org/abs/2607.06817), [arXiv:2611.26896](https://arxiv.org/abs/2611.26896): çevrim olarak yalnız monoton çevrim.
- [Rohatgi](https://arxiv.org/abs/1808.04025), [Balko–Poljak](https://arxiv.org/abs/2305.17933), [Chen–Lin–You](https://arxiv.org/abs/2609.19632): eşleşmelere karşı üçgen; çevrim yok.
- [Brosch vd.](https://arxiv.org/abs/2511.04364): Tablo 6–7 diyagonal; üçgene karşı çevrim yok.
- [Damnjanović–Gupta–Maccarello](https://arxiv.org/abs/2612.45604) (28 Aralık 2026, tam metin okundu): yalnız iç içe eşleşmelerin döngüsel sayıları; çevrim ve üçgen yok.
- Tezler (metin araması): [Poljak 2020](https://dspace.cuni.cz/handle/20.500.11956/119412), [Poljak 2023](https://dspace.cuni.cz/handle/20.500.11956/182079), [Grinerová 2024](https://dspace.cuni.cz/handle/20.500.11956/193039): eşleşmeler; belirli bir çevrim sıralaması için değer yok.
- Damnjanović'e ait bir 2026 tezi bulunamadı (üç web araması, arXiv yazar listesi).
Sınır: arXiv'de "ordered Ramsey" geçen 36 makalenin başlıkları, ilgili 22'sinin metni (metin araması + ilgili bölümler) tarandı. Dergi sürümleri ve atıf ağacı taranmadı.

Döngüsel sürüm [H] (cyc.py, DRAT yok): T_k'nin K3'e karşı döngüsel Ramsey sayısı k = 4,...,8 için 8, 9, 12, 15, 18; k = 5..8'de 3k-6. Monoton çevrimde 3k-3 (kontrol: k = 5, 6'da kod da bunu veriyor).

## H. House 12,13,23,25,34,45
- Brosch Tablo 7, satır 6 (şekil görsel olarak kontrol edildi): 24 <= r <= 33.
- [H] 25 köşeli tanık bulundu ve yeniden sayıldı: r >= 26 (logs/house.txt). 26 köşede iki tohumla 1500'er s: sonuç yok.
- r <= 31 ispatı elimde olmadığı için kontrol edilmedi.
- n=30 için öneri: v_1'in kırmızı/mavi komşuluk örüntüsüne göre küplere böl (renk değişimiyle yarıya iner; bu sıralama ters çevirmeye simetrik değil).
  Her küpte v_1'in kırmızı komşuluğunda {2,3,4,5} üzerindeki kalan graf (23,25,34,45) kısıtlanır. Küpleri n=22–24'te ölçekleyip süreyi tahmin etmeden 30'a geçme.

## I. C5 diyagonal [H] (DRAT yok; Kissat ve CaDiCaL aynı değeri verdi)
| Sıralama | r |
|---|---|
| 12,14,25,34,35 | 16 |
| 12,15,24,34,35 | 17 |
| 14,15,23,25,34 | 15 |
| 12,13,25,34,45 | >= 19; n=19'da 400 s sonuçsuz |

Kodlama, C4'ün yayımlanmış 14, 10, 11 değerlerini ve r<(M_k,K3) = 3k-3'ü (k=4..7) yeniden üretiyor.

## Yeniden üretim
cyc.py (döngüsel sürüm), s9.py / s9_cert.sh / s9_sane.py (k = 9, Lemma 20), sk2.py / sk_cert.sh ((S_k) CNF + DRAT), sk_direct.py, claims.py, main_E.py, check_main.py (B'nin sınamaları).
enc.py (T_k CNF), genc.py (genel F), cert.sh (çöz + drat-trim), enumk.py / analyze.py / iso.py (C), climbF.py / recountF.py (F), diag.py / house.py (H, I).
Yayın paketi: twisted-cycle-package (README.md); k=9 sertifikası ayrı arşivde.
