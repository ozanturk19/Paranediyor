# Dersler: ne tuttu, ne tutmadı (haftalık, ölçülmüş)

Rutinler bu dosyayı okur, yazmaz. Yerel haftalık analiz her pazar akşamı son 7 günün Instagram Reels verisini ekler (Instagram API; bulut erişemez).
Ölçüler 1.000 izlenme başına verilir:
- **Paylaşım/1000:** en güçlü yayılma sinyali.
- **Kayıt/1000:** "işe yarar" sinyali.
- **Geçme %:** ilk saniyelerde kaydırıp geçenlerin oranı, yani ilk 3 saniye ölçüsü; düşük olan iyidir.

Etiketler: mercek (rehber §2), kanca türü (rehber §7), iskelet.

## Kalıcı eşikler (Kasım–Aralık verisi)
- **Geçme oranı:** %42'nin üstündeyse video hit olmuyor. Hedef %40'ın altı. Bunu kanca belirler.
- **Paylaşım/1000:**
  - 15'in üstü: sektör derdi ve "kült söz + tarih".
  - 3-6: kişi ve olay haberleri. Çok izlenseler de az paylaşılıyor.
  - 5'in altı: genel bilgi.
- **Takip:** 1.000 izlenmede 4-7 takip, "varlık sorusu + net cevap" videolarından geliyor. Viral haber 1-2 takip getiriyor (7 Ara analizi).

## Hafta 2026-12-13 (7–13 Aralık)
| Tarih | Video (kanca başı) | Mercek | Kanca türü | İzlenme | Geçme % | Paylaşım/1000 | Kayıt/1000 |
|---|---|---|---|---|---|---|---|
| 10.12 | Aziz Yıldırım anlattı: Bakan, Saracoğlu'ndan… | kişi hikâyesi | isim | 716.110 | 36,4 | 5,8 | 2,9 |
| 11.12 | 15 yıllık müşteri yılda 250 milyon dolarlık… | sektör derdi | rakam (kayıp) | 88.492 | 46,2 | 18,6 | 5,8 |
| 10.12 | 8 Ekim 2022: "Faiz her geçen gün…" | tarih | sahne (tarih + söz) | 17.242 | 40,1 | **42,3** | 7,9 |
| 08.12 | İnsanlığın çıkardığı bütün altın… | varlık sorusu | rakam | 4.880 | 52,8 | 4,1 | 1,6 |
| 09.12 | Dünyanın en zengin 8. adamı, 95 yaşında… | kişi hikâyesi | isim | 4.484 | 50,6 | 7,1 | 3,1 |
| 07.12 | Asgari ücreti 15 kişilik bir masa belirliyor | senin paran | iddia | 3.770 | 51,8 | 5,3 | 2,1 |
| 12.12 | Faizi yükseltince kasada para kalmıyor… * | gündem açıklama | iddia (paradoks) | 1.619 | 61,3 | 3,7 | 1,2 |
| 13.12 | "Hangi hisseyi alayım?" diye sormak… * | senin paran | soru | 1.426 | 80,9 | 0,0 | 0,0 |

\* Ölçüm anında 12.12 videosu yaklaşık 1 günlük, 13.12 videosu 4 saatlikti (yayın planında deneme işaretli). 13.12'den ders çıkarılmadı.

**Bu haftanın dersleri**
1. **İsim + gündem izlenmeyi getirdi.** Aziz Yıldırım: 716 bin izlenme, geçme %36,4, ortalama 43 sn. Oranı düşük (5,8 paylaşım/1000) ama adet olarak haftanın en çok paylaşılanı (4.145).
2. **Sektör derdi ve tarihli söz paylaşıldı.**
   - Tekstil: 88 bin izlenme, 18,6 paylaşım/1000. Geçme %46,2; kanca %40'ın altına inerse daha da açılabilir.
   - Tarihli söz: 42,3 paylaşım/1000 ama 17 bin izlenmede kaldı (729 paylaşım). Yüksek oran tek başına geniş erişim demek değil.
3. **Kahramanı ve kaybı olmayan konu tutmadı.** Altın tonu, Buffett, 15 kişilik masa: 3,8-4,9 bin izlenme, geçme %50-53. Soyut paradoks ("kasada para kalmıyor") daha da zayıf: %61,3 (erken ölçüm). Paradoksta somut bir isim ya da rakam olmalı.

**Bot seçimi ile yayın karşılaştırması:** `secimler.csv`'de henüz kayıt yok, karşılaştırma yapılamadı.

**Ozan konularının ortak özelliği:** Konunun kimden geldiği kayıtta tutulmuyor, bu yüzden Ozan konuları ayrılamadı. Haftanın en iyi üç videosunun ortak özelliği (bot bunları arasın):
- İlk satırda tanınan bir isim, tarihli bir söz ya da tek bir kayıp rakamı var.
- Birinin derdi ya da hesabı var: kulüp, sektör, "faiz inecek" denen izleyici.
- Konu bugünkü tartışmaya bağlanıyor.

**Gelecek hafta dene**
- Sektör derdinde ilk cümleye kaybeden kişiyi/şehri ve tek rakamı koy; hedef geçme < %42.
- Tarihli söz biçimini tanınan bir isimle ve aynı günün gündemiyle (ör. faiz kararı) birlikte dene.
- 14.12 kafe ekonomisi videosunu sektör derdi testi olarak ölç.

**Rutin için öncelik:** sektör derdi ve tarih (tarihli söz) bir adım öne. Genel bilgi ve öğüt aday olmaz. Kişi hikâyesi haftada en fazla 1.
