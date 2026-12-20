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

## Hafta 2026-12-20 (14–20 Aralık)
| Tarih | Video (kanca başı) | Mercek | Kanca türü | İzlenme | Geçme % | Paylaşım/1000 | Kayıt/1000 |
|---|---|---|---|---|---|---|---|
| 16.12 | Doğan ailesi şirket satmayı herkesten iyi bilir… | kişi hikâyesi (aile/şirket) | iddia | 149.466 | **31,0** | 18,0 | 7,8 |
| 14.12 | Almanya yedi yıldır her gün 150'den fazla sanayi… | sektör derdi | rakam | 74.464 | 35,0 | **26,5** | 4,6 |
| 20.12 | Ataşehir'in en büyük pazarlarından biri… | gündem açıklama (yerel) | sahne | 57.221 | **25,2** | 1,1 | 0,7 |
| 18.12 | Geçen yıl bu zamanlar fındığın kilosu 280 lira… | sektör derdi | rakam (kıyas) | 8.090 | 49,6 | 4,2 | 1,9 |
| 17.12 | Kişi başı gelir 18 bin dolarla rekor kırdı… | gündem açıklama | rakam | 6.145 | 53,3 | 5,5 | 5,4 |
| 19.12 | Maaş kelimesi tuzdan geliyor ama Romalı asker… | tarih | iddia | 3.910 | 55,7 | 1,8 | 1,0 |
| 20.12 | Kiğılı'nın başarısının sırrı neydi? (karosel/AG kopyası) | kişi hikâyesi | soru | 2.829 | 59,6 | 6,4 | 2,8 |

Hariç tutulanlar (ders çıkarılmadı): 14.12 kafe-restoran 60 binden… (173 izlenme, deneme), 15.12 "Partnerinden para saklamak aldatma mı?" (97, deneme), 20.12 Kiğılı ikinci kayıt (154).

**Bu haftanın 3 dersi**
1. **Tanıdık şirket/aile + tek iddia hem tuttu hem paylaşıldı.** Doğan ailesi: 149 bin, geçme %31, paylaşım 18,0 (~2.700 paylaşım), kayıt 7,8. Geçen haftanın en iyisi Aziz Yıldırım'dı (geçme %36,4, paylaşım 5,8); bu hafta aynı "tanınan isim" türü hem daha az geçildi hem 3 kat paylaşıldı. Fark: ilk satırda isim yetmedi, o ismin yaptığı bir iş hakkında karşı duran bir iddia vardı.
2. **Rakamlı sektör derdi paylaşımı getirdi.** Almanya sanayi: 74 bin, paylaşım 26,5 (haftanın en yükseği, ~1.970 paylaşım), geçme %35. Geçen haftanın tekstili 18,5/%46,2 idi; bu kez geçme de %40'ın altına indi. Aynı mercekte fındık (kilo 280 lira kıyası) zayıf kaldı: 8 bin, geçme %49,6, paylaşım 4,2. Aradaki fark: Almanya'da "sanayi işi gidiyor" geniş bir kayıp, fındıkta çiftçi dar bir kitle ve kıyas rakamı kaybı kişiye bağlamıyor.
3. **Düşük geçme tek başına yetmedi.** Ataşehir pazarı: geçme %25,2 (haftanın en iyisi), 57 bin ama paylaşım 1,1 ve kayıt 0,7. İzleyici sahnede kaldı, kimseye göndermedi: yerel sahne merak uyandırdı, "bunu birine anlatırım" cümlesi yok. Maaş-tuz tarih bilgisi (1,8) ve gelir rakamı haberi (5,5, geçme %53,3) de aynı grupta: genel bilgi, paylaşılmıyor, geçiliyor.

**Bot seçimi ile yayın karşılaştırması:** `secimler.csv`'deki sabah seçimlerinden yalnız fındık (17.12 sabah, paradoks) yayında görünüyor ve zayıf gitti (geçme %49,6, paylaşım 4,2). Et/besici, Türk-İş, akaryakıt ÖTV, mevduat sigortası ve altın seçimleri yayın listesinde yok ya da henüz ölçülemedi. Haftanın üç en iyisi (Doğan, Almanya, Ataşehir) secimler.csv'de yok; büyük olasılıkla Ozan'ın konuları, ama kayıtta kaynak tutulmadığı için kesin söylenemez.

**Ozan konularının ortak özelliği** (varsayım: yukarıdaki üç video): 
- Şirket, aile ya da sektör düzeyinde "kim ne kaybetti / kim neyi bilir" iddiası; bot'un seçtiği paradokslar (fındık) soyut kaldı.
- İlk cümlede tek rakam ya da tek iddia (150'den fazla sanayi, şirket satmak), ama izleyicinin kendi işine ya da cüzdanına dokunan bir sonuçla.
- Bot fındık gibi dar kitleli ürün paradoksunu değil, geniş kitlenin gördüğü ya da gelecek vaktini hissettiği konuyu (sanayi, büyük şirket) arasın.

**Gelecek hafta dene**
- Tanınan şirket/aile hikâyesinde ilk satırı "X şunu bilir" gibi tek iddiayla aç, kapanışa kimseye anlatılacak tek cümle koy; hedef geçme < %35, paylaşım > 15.
- Yerel sahne videolarına (Ataşehir tipi) kapanışta herkesi ilgilendiren bir genelleme ekle; hedef paylaşım > 5 (şu an 1,1).
- Fındık gibi dar ürün paradoksunu tek başına açma; ancak geniş bir kayba (örnek: "gelirin yarısı gidiyor") bağlanırsa dene.

**Rutin için öncelik:** şirket/aile hikâyesi ve sanayi-sektör derdi öne. Genel rakam haberi (kişi başı gelir tipi) ve tarih bilgisi aday olmaz.

### YouTube uzun (son 60 gün, 20 Ara ölçümü)
| Yayın | Video | Süre | İzlenme | Ort. izlenme % | 30. sn | En sert düşüş |
|---|---|---|---|---|---|---|
| 06.12 | Togg'a ne oldu? | 5:56 | 4.262 | 52 | %66 | 0:17 |
| 09.12 | Egea bitti, Tofaş lider oldu | 5:51 | 810 | 41 | %54 | 0:17 |
| 12.12 | Faiz mi, dolar mı? | 5:45 | 228 | 38 | %60 | 0:20 |
| 04.12 | Seçimden sonra 4 karar | 8:42 | 190 | 43 | %59 | 0:10 |
| 15.12 | Kemal Derviş kimdi? | 6:12 | 139 | 49 | %63 | 0:18 |
| 20.11 | Altın eridi | 8:37 | 118 | 44 | %63 | 0:10 |

1. **Ne tuttu:** Togg tek başına 4.262 izlenme ve %52 ortalama; kaynağın %86'sı abone, yalnız 489 "önerilen" ve 71 arama. Derviş (%49, 30. sn %63) ikinci en iyi süre ama 139 izlenme: izlenme değil dağıtım sorunu sürüyor. İki yeni video (Faiz-dolar 228, Derviş 139) abone dışına çıkmadı (abone 211 ve 118).
2. **En sert düşüş:** Dört videoda (Togg, Tofaş, Faiz-dolar, Derviş) düşüş 0:17-0:20 aralığında, konu ne olursa olsun. Metin dosyaları depoda olmadığı için hangi satıra denk geldiğini doğrulayamadım; aynı saniyede tekrarlaması konudan çok açılış yapısına işaret ediyor (giriş soruları/bağlam bittiğinde hikâye başlamıyor olabilir).
3. **Uzun masa için:** İlk 15 sn'de hikâyenin ilk olayına geç; 0:17-0:20 civarında yeni bir bilgi ya da sahne değişimi koy. 500 izlenme altındaki eğriler gürültülüdür, bu yüzden karar Togg ile yeni videolar aynı yöndeyse alınmalı: burada alınıyor.

## Hafta 2026-12-13 (7–13 Aralık)
| Tarih | Video (kanca başı) | Mercek | Kanca türü | İzlenme | Geçme % | Paylaşım/1000 | Kayıt/1000 |
|---|---|---|---|---|---|---|---|
| 10.12 | Aziz Yıldırım anlattı: Bakan, Saracoğlu'ndan… | kişi hikâyesi | isim | 719.022 | 36,4 | 5,8 | 2,9 |
| 11.12 | 15 yıllık müşteri yılda 250 milyon dolarlık… | sektör derdi | rakam (kayıp) | 89.682 | 46,2 | 18,5 | 5,8 |
| 10.12 | 8 Ekim 2022: "Faiz her geçen gün…" | tarih | sahne (tarih + söz) | 17.324 | 40,1 | **42,4** | 7,9 |
| 08.12 | İnsanlığın çıkardığı bütün altın… | varlık sorusu | rakam | 4.908 | 52,8 | 4,1 | 1,6 |
| 09.12 | Dünyanın en zengin 8. adamı, 95 yaşında… | kişi hikâyesi | rakam (sıralama) | 4.520 | 50,7 | 7,1 | 3,1 |
| 07.12 | Asgari ücreti 15 kişilik bir masa belirliyor | senin paran | iddia | 3.793 | 51,8 | 5,3 | 2,1 |
| 12.12 | Faizi yükseltince kasada para kalmıyor… * | gündem açıklama | iddia (paradoks) | 1.680 | 61,3 | 3,6 | 1,2 |
| 13.12 | "Hangi hisseyi alayım?" diye sormak… * | senin paran | soru | 1.485 | 81,3 | 0,0 | 0,0 |

\* 12.12 videosu yaklaşık 1 günlük, 13.12 videosu birkaç saatlikti (yayın planında deneme işaretli). 13.12'den ders çıkarılmadı.

**Bu haftanın 3 dersi**
1. **İsim + yeni olay izlenmeyi getirdi.** Aziz Yıldırım: 719 bin, geçme %36,4, ortalama 43 sn. Paylaşım oranı düşük (5,8) ama adet olarak haftanın en çoğu (4.158). Karşı örnek Buffett videosu: ilk satırda ne adı ne de yeni bir olay vardı (4,5 bin, geçme %50,7).
2. **Sektör derdi ve tarihli söz paylaşıldı.** Tekstil 18,5 paylaşım/1000 (89 bin); tarihli faiz sözü 42,4 (17 bin, 735 paylaşım). İkisinde de geçme %40'ın üstünde (46,2 ve 40,1); yüksek paylaşım oranı tek başına geniş erişim getirmedi.
3. **Kaybı ya da kahramanı görünmeyen açılış tutmadı.** Altın tonu, 95 yaşındaki zengin, 15 kişilik masa: 3,8-4,9 bin, geçme %51-53, ortalama 16-20 sn. Soyut paradoks daha zayıf: %61,3, ortalama 13 sn (erken ölçüm).

**Bot seçimi ile yayın karşılaştırması:** `secimler.csv`'de tek kayıt var (Ağaoğlu uzun, henüz yayınlanmadı); karşılaştırma yapılamadı.

**Ozan konularının ortak özelliği:** Konunun kimden geldiği kayıtta tutulmuyor, Ozan konuları ayrılamadı. Haftanın en iyi üç videosunun ortak özelliği (bot bunları arasın):
- İlk satırda tanınan bir isim, tarihli bir söz ya da tek bir kayıp rakamı.
- Birinin derdi ya da hesabı: kulüp, sektör, "faiz inecek" denen izleyici.
- Bugünkü tartışmaya bağlanan konu.

**Gelecek hafta dene**
- Sektör derdinde ilk cümleye kaybeden kişiyi ya da şehri ve tek rakamı koy; hedef geçme < %42.
- Tarihli söz biçimini tanınan bir isimle ve aynı günün gündemiyle (ör. faiz kararı) birlikte dene.
- 14.12 kafe ekonomisi videosunu sektör derdi testi olarak ölç.

**Rutin için öncelik:** sektör derdi ve tarihli söz bir adım öne. Genel bilgi ve öğüt aday olmaz. Kişi hikâyesi haftada en fazla 1.

### YouTube uzun (son 60 gün, 13 Ara ölçümü)
| Yayın/yükleme | Video | İzlenme | Ort. izlenme % | 30. sn | 60. sn | En sert erken düşüş |
|---|---|---|---|---|---|---|
| 06.12 | Togg'a ne oldu? (5:56) | 4.234 | 52 | %66 | %60 | 0:17 (üç soru) |
| 09.12 | Egea bitti, Tofaş nasıl lider oldu? (5:51) | 314 | 41 | %58 | %44 | 0:10-0:25 ve 0:30-0:45 |
| 04.12 | Seçimden sonra 4 karar (8:42) | 187 | 42 | %58 | %54 | 0:10 |
| 20.11 | Altın eridi (8:37) | 116 | 43 | %63 | %50 | 0:10 |

Faiz mi dolar mı (12.12) için veri henüz gelmemiş (0 görünüyor); Derviş 15.12'ye planlı. 500 izlenmenin altındaki eğriler gürültülüdür.

1. **"X'e ne oldu?" + taze olay tuttu.** Togg: 3 Aralık'taki ortak çıkışı ilk cümlede, üç soru 15. saniyede; 4.234 izlenme (diğerlerinin en az 13 katı), 3.658'i ana sayfa/abonelik akışından, 489'u ilgili videolardan.
2. **Kancadan sonra kronolojiye dönmek izleyiciyi götürdü.** Tofaş: "Gelin, en başından anlatayım. Hikâye 1968'de başlıyor" ve model listesi (Murat 124, 131, Şahin, Kartal, Doğan) boyunca 10. sn'de %88 → 25. sn'de %59 → 45. sn'de %45; sonrası neredeyse düz (60. sn %44, 4. dk %41).

**Uzun masa bir sonraki metinde:** kancadan hemen sonra biyografi ya da yıl sırası açma; ilk 45 saniyede ilk cevabın bir parçasını ver, "en başından" deme. Ağaoğlu taslağında b1 (Of doğumu, lise, 1975, 1977, 1981) bu riski taşıyor: b1 iki cümleye insin, 2013 zirvesi ve halka arz hesabı öne gelsin.
