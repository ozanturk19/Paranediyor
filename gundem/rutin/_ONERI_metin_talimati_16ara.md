# ÖNERİ — Bot metin talimatı (16 Aralık 2026)

Durum: ÖNERİ. Hiçbir rutine uygulanmadı, push edilmedi. Ozan onaylarsa C bölümü rutinlere yapıştırılır.
İncelenen: metin_hatti/bot_20261213…bot_20261216 (9 taslak), rutin/sabah.md, aksam.md, uzun.md, gundem/rehber.md, araclar/bot_taslak_aktar.py, stock/lib/claude_paketle.py. Karşılaştırma: Ozan'ın onayladığı turkiye_fakirlesiyor_mu, gumus_dongu, bist_en_ucuz (Ozan düzenlemesi) ve pirlanta.
Not: Bot taslaklarının hiçbirinde Ozan düzenlemesi ("duzenleme") yok; sunucuda hepsi null. Ozan bu metinleri düzeltmeye bile değer bulmamış. Kanıt bu yüzden metnin kendisi + lint + onaylı metinlerle karşılaştırma.

---

## Ölçüm: bot taslakları ve Ozan'ın onayladığı metinler

| Metin | Kelime | ~sn | Rakam | Etiket ("benim hesabım", "görüşüm net") | Lint |
|---|---|---|---|---|---|
| bot asgari_masa | 105 | 39 | 10 | 1 | 3 |
| bot akaryakit_otv | 138 | 51 | 10 | 1 | 5 |
| bot besici_hesabi | 153 | 57 | 10 | 0 | 5 |
| bot agaoglu_kisa | 188 | 70 | ~26 | 1 | 7 |
| bot besici_ithalat_kisa | 189 | 70 | ~25 | 2 | 5 |
| bot made_in_eu_kisa | 192 | 71 | ~8 (çoğu yazıyla) | 1 | 8 |
| Ozan onaylı turkiye_fakirlesiyor_mu | 239 | 89 | 9 | 0 | 2 |
| Ozan onaylı bist_en_ucuz | 255 | 94 | 9 | 0 | 1 |
| Ozan onaylı pirlanta | 185 | 69 | 7 | 1 | 3 |

Lint (9 bot taslağı, `claude_paketle.py`, yayınlamadan): toplam 100 uyarı. En çok tekrar edenler:
- 30 × satır 16 kelimeyi aşıyor (bot bir satıra 2-3 cümle yığıyor)
- 28 × işaret zamiriyle başlayan satır ("Bu…", "O…"; göndermesi belirsiz)
- 12 × kalıp geçiş fazla ("Yani" bir metinde 7 kez)
- 8 × kanca: ilk cümle soru değil
- 5 × "Benim görüşüm / Bence" girişi
- 4 × kesir ("dörtte üçü", "yarıdan fazla")
- 4 × alıntıda konuşan / konuşma fiili yok
- 3 × "itibarıyla", 3 × "ilgili" (yazı dili)
- 2 × "pahalandı / pahalanmadı" (yasaklı kelime)

---

## A) Teşhis: bot metinlerini kötü yapan 8 sorun

**1. Hikâye yok, haber bülteni var.** Bot olayı sırayla aktarıyor; "neden oldu, kim ödüyor, sana ne" zinciri kurulmuyor.
- Örnek (akaryakit_otv): "Gece Resmi Gazete'de bir karar yayımlandı. / ÖTV, benzinin ve motorinin içindeki devlet vergisi. / Motorinin ÖTV'si 12 liradan 16 liraya çıktı. / Benzinin ÖTV'si de arttı."
- Örnek (asgari_masa): toplantı var, Türk-İş yok, zam hesabı, talep. Üç ayrı bilgi, hiçbiri hikâyeye bağlanmıyor.
- Kanal kuralı: kanal-rehberi §4 "Hikâye anlatıcısının ağzı: her cümle bir öncekinin sonucu olur", 12 Ara AG dersi "veri bir taşıyıcı hikâyenin içinde akar"; feedback_tek-hikaye-anlatsin "metin kendi sorduğu soruya DOYURUCU cevap verir".

**2. Çok kısa.** 6 kısa taslağın 3'ü 40-57 saniye. asgari_masa 105 kelimeyle "EŞİĞİ GEÇMEDİ" yazılıp yine de Metinler'e düştü.
- Kanal kuralı: feedback_tek-hikaye-anlatsin (6 Ara Togg: 170 kelime "çok kısa, 60 saniyeye niye takılıyoruz"); kısa Reels ~200+ kelime, EN AZ 70-75 sn. Onaylı metinler 185-255 kelime.
- Rehber §8 hâlâ "180-220 kelime, 12-16 satır" diyor; bot alt sınırın da altına iniyor.

**3. Rakam yağmuru ve künye dili.** agaoglu_kisa 188 kelimede ~26, besici_ithalat_kisa ~25 rakam taşıyor. Gün-ay künyesi, kuruş, oy sayısı konuşmaya giriyor.
- Örnekler: "15 Ocak'ta bir kilo dana karkas eti 601 liraydı. / 3 Aralık'ta 600 lira." · "Nisan 2026'da hisse 21 lira 10 kuruştan satıldı." · "yüz altıya elli dört oyla yoluna koydu" · "10 Aralık itibarıyla hisse 6 lira 80 kuruş civarında."
- Kanal kuralı: kanal-rehberi §4 "genelde 3-6 rakam yeter" ve §7 "küsurat ve gün-ay künyesi yerine yuvarlak söylenir"; feedback_veri-dozu "orta bölümde ≤5 yuvarlak rakam". Onaylı metinlerde 7-9 rakam var.

**4. Dürüstlük notu metnin içine sızıyor (etiket ve savunma).** Doğrulama kuralı ("hesap olan rakamı işaretle") sesli metne yazılıyor.
- Örnekler: "Bu benim hesabım. Açıklanan bir rakam değil." · "Benim hesabım, açıklanmış rakam değil: …" · "Vergi hariç hesap bu." · "Bu bir hesap." (besici uzunda iki kez) · "Bu benim yorumum." · "Benim görüşüm net." (4 metinde) · "Bence çözüm…"
- Kanal kuralı: kanal-rehberi §8.3 "hesapladım / görüşüm şu etiketi şart değil, görüş etiketle değil cümlenin kendisiyle söylenir"; feedback_taraf-ol "'Benim görüşüm net:' varsayılan olarak YOK"; turkce-editor 2j etiket avı.

**5. Kanca konuyu söylemiyor ya da yumuşak.**
- "Senin 2027 maaşın bugün bir masada konuşuluyor." (yumuşak; aynı "15 kişilik masa" açılışı 7 Aralık'ta 3,8 bin izlenmeyle kaldı, dersler.md)
- "Avrupa'da bir Transit alana devlet destek verecek." (Transit ne? Konu, yani Türk arabasının Avrupa listesinden çıkması, 3. satırda geliyor.)
- agaoglu_kisa: "Nisan 2013. Bir Suudi iş insanı tek seferde 469 daire alıyor." Konu (hisse alanların zararı) 4. satırda.
- "Cevap tek bir hesapta." (boş köprü)
- Kanal kuralı: kanal-rehberi §3 "Giriş konuyu açıkça ve canlı söyler… 'Ha, bu konu mu? Dinleyeyim'"; "Konuyu söylemeyen şok sahnesi" ve "yumuşak soru" zayıf girişler listesinde; feedback_kanca-kulak-testi.

**6. AG tekniklerinin ezberlenmesi: kalıp cümleler.** Rehber §14'teki yüzdeli analiz (ilk cevap %35-40, asıl cevap %75-80, itirazı seslendir, terim %50-65'te "bunun adı") zorunlu iskelet gibi uygulanıyor. Sonuç: aynı cümleler birebir tekrar ediyor.
- "İlk cevap şu: Ağaoğlu batmadı. Asıl cevap ise borsada saklı." (iskelet etiketi seslendirmeye girmiş)
- "E kardeşim, ithalat olmasa et daha pahalı olmaz mıydı?" (besici kısa VE uzun) · "Şimdi biri diyecek ki:" (made_in_eu kısa VE uzun) · "Bunun adı maliyet makası." · "Bunun adı geri alım."
- Kanal kuralı: kanal-rehberi 12 Ara "Bunlar alet çantası, kalıp değil… aynı numara art arda metinlerde tekrar etmez, hepsi aynı metne doldurulmaz"; turkce-editor 2g "Numaralı iskelet etiketleri konuşmaya girmez" ve kalıp denetimi.

**7. Taraf yok ya da zorlama final.** Görüş ya iki tarafı dengeleyen bir cümle, ya kancanın tekrarı, ya da çağrı.
- Denge: "Benim görüşüm net. Panik yok, ama rehavet de yok." (made_in_eu); "Teknik olarak bu bir zam değil. Ama indirim bekleyen sürücü için sonuç aynı." (akaryakıt)
- Çağrı ve kanca tekrarı: "Sen de kendi maaşına bak: zam yüzde kaç gelirse cebine ne girer? / Senin maaşın bugün konuşuluyor." (asgari)
- Havada ya da zekice antitez: "Yarın kimin ödeyeceği, sana kalmış." · "Gümrükte Avrupalıyız. Destek masasında henüz değiliz." · "21 liralık hisse ise bir sözdü."
- Kanal kuralı: feedback_taraf-ol ("öyle de olur böyle de" kapanışı yasak); kanal-rehberi §5 zayıf finaller (kancanın tekrarı, refleks soru); turkce-editor 2i (zekice antitez olmaz).

**8. Sesli okumaya uymayan, yer yer bozuk Türkçe.**
- Yasaklı kelime ve kesir: "Hayvan pahalandı, et aynı kaldı." · "Ama besicinin hesabında et hiç pahalanmadı." · "parçaların dörtte üçü" · "servet neden yarıdan fazla küçüldü?"
- Anlam hatası: "Besici 100 liralık et satıyor. Bunun 88 lirası… / Ocak'ta bu oran 71 liraydı." (oran lira olmaz)
- Açılmayan terim ve kısaltma: "üretici enflasyonu kadar zamlanıyor", "GYO", "ESK", "TÜİK"
- Yazı dili: "itibarıyla", "ilgili", "yoluna koydu"; soyut mecaz: "Kapı kapanmıyor. Masa bir yana eğiliyor."
- Satıra 2-3 cümle yığma: 30 satır 16 kelimeyi aşıyor.
- Bağlam unutuluyor: akaryakıt metninde 2026 İran savaşı / Hürmüz bağlamı hiç yok (Ozan 8 Kas: petrol/akaryakıt metinlerinde atlanmaz).
- Kanal kuralı: feedback_sesli-okuma-rakam-dili, feedback_yigilmis-cumle-yok, kanal-rehberi §7, turkce-editor 2e-2f.

(Ek: konu seçimi. asgari_masa, dersler.md'de 3,8 bin izlenmeyle kalan "15 kişilik masa" çerçevesini tekrar etti. Bot bülten puanıyla en "haber" olanı seçiyor, hikâye çıkıp çıkmayacağını test etmiyor.)

---

## B) Kök neden: talimatta ne eksik, ne yanlış

1. **Metin yazımı rutinin yan ürünü.** sabah.md'nin yaklaşık %90'ı tarama, 8 aday, 5 koltuk, Telegram ve arşiv. Metin 3 satırlık ADIM 3'te, 40'tan fazla aramanın ve uzun bir bültenin ARDINDAN yazılıyor. Kalan dikkat azalıyor, tarama notları (künye, kuruş, oy sayısı) metne olduğu gibi dökülüyor.
2. **Kanalın gerçek kuralları bulutta yok.** kanal-rehberi.md, turkce-editor ve feedback notları yerelde. Bot yalnız rehber §8'i görüyor. §8 kısmen eksik: sesli okuma, künye, kısaltma, etiket avı, kapanış türleri, taraf, "doyurucu cevap" yok. Bir kısmı da eski: 180-220 kelime, 12-16 satır.
3. **Rehber §14 (AG analizi) iskelet gibi okunuyor.** Yüzdeli bulgular ("ilk cevap %35-40'ta", "terim %50-65'te 'bunun adı' diye") bota yapılacaklar listesi gibi geliyor. Bot da bunları birebir cümleye döküyor ("İlk cevap şu… Asıl cevap ise…"). Kanal-rehberinin "alet çantası, kalıp değil" uyarısı rehberde yok.
4. **Doğrulama kuralı metne sızıyor.** "Her rakamın yanına kaynak ve 'hesap' yaz" kuralı lead için. Ama "metin dışı" diye açıkça ayrılmadığı için bot dürüstlüğü seslendirmeye taşıyor ("Bu benim hesabım").
5. **Kör puanlama yanlış hakem.** Simüle 28 yaşındaki dinleyicinin 12'lik puanı karar veriyor. Eşik geçilmese de metin "EŞİĞİ GEÇMEDİ" etiketiyle yazılıyor ve aktarım betiği bunu Metinler'e koyuyor. Ozan'ın önüne en kötü metinler de geliyor. Kanal-rehberi §9: "Simüle soğuk dinleyici yardımcıdır, hakem değil."
6. **Konu testi bülten puanı.** 13'lük puan haber değerini ölçüyor. "Bunu bilmiyordum" cümlesi, itiraz edilebilir tez ve taşıyıcı hikâye testi yok. Süreç haberi (komisyon toplandı) doğrudan Reels'e dönüyor.
7. **Kısa türev = uzunun özeti.** uzun.md "açılış + en güçlü bölüm + görüş" diyor. Sonuç: made_in_eu_kisa ve agaoglu_kisa, uzun metnin sıkıştırılmış listesi. Kendi hikâyesi olan bir Reels değil.
8. **Örnek yok.** Bot, Ozan'ın onayladığı tek bir metni bile görmüyor. Kural listesi büyüdükçe metin daha da mekanikleşiyor. Ozan 15 Ara'da bunu söyledi: istenen kural listesi değil, "sıradan bir vatandaşın rahatça anlayacağı, akıcı konuşma diliyle yazılmış metin" ve "acaba ne anlatacak?" dedirten açılış.

Format notu: rehber §12'deki kısa taslak örneğinde `"bolum_basliklari":[]` liste. 15 Ara'da paketleyici buna karşı korundu (liste gelirse boş sözlüğe çeviriyor). Yeni talimat ikisini de sözlük yazdırıyor; alan adları değişmiyor.

---

## C) Yeni talimat metni

**Nereye konur:**
- `rutin/sabah.md` → "ADIM 3 — TASLAK VE KÖR PUANLAMA" bölümünün TAMAMI aşağıdaki "ADIM 3 — METİN" ile değişir. ADIM 2'deki 4. madde ("5 tür kanca") kalabilir; kancalar aşağıdaki kurala göre yazılır.
- `rutin/aksam.md` ADIM 3: "rehber §7 (3 açı, 5 kanca), §8 (metin çerçevesi) ve §9 (kör puanlama: … ) uygulanır" yerine "sabah.md ADIM 3 — METİN aynen uygulanır (dosya adı -oglen.json)".
- `rutin/uzun.md` ADIM 5'teki reels_turevi cümlesi yerine aşağıdaki "Kısa türev" paragrafı. Uzun metnin dil kuralları için ADIM 3'e "Dil ve sesli okuma kuralları: sabah.md ADIM 3 §6-§7 aynen geçerli; künye, kuruş ve etiket yok" satırı eklenir.
- `rehber.md` §8'in başına tek satır: "Metin yazımında sabah.md ADIM 3 — METİN geçerlidir; §8, §9 ve §14 ile çelişirse o kazanır. §14 konu ve fikir ilhamıdır, iskelet değildir."
- Telegram'daki "Taslak: arşivde, metin puanı [y]/12." satırı aynı kalır. Taslak yazılmadıysa yerine: "Taslak yazılmadı: [tek cümle neden]."

Aşağıdaki blok kendi başına çalışır. Kopyalanacak metin `=== BAŞLA ===` ile `=== BİTİR ===` arasıdır.

=== BAŞLA ===

ADIM 3 — METİN (Reels taslağı; öğleden sonra rutini ve uzun masanın kısa türevi de bunu kullanır)

Bu adımda gazeteci gibi değil, Ozan gibi yazarsın. Tarama bitti; artık notlarını bir kenara koy. Metin bir haber özeti değil, bir arkadaşa anlatılan tek bir hikâye. Ozan bu metni sesli okuyacak, izleyici bir kez duyacak ve geri saramayacak. Aşağıdakiler kalıp değil, muhakeme. Sert sınır yalnız §5'teki dört madde.

**§0 Kanal ne?** "Para Ne Diyor?", herkesin konuştuğu haberin arkasındaki parayı rakamla ve bir duruşla anlatır. Değeri iki şeyden gelir: "bunu bilmiyordum" bilgisi ve paranın izi. İzleyici çoğunlukla 25-44 yaşında, finansçı olmayan biri. Ozan'ın ölçüsü şu: "Sıradan bir vatandaş rahatça anlıyor mu, açılışta 'acaba ne anlatacak?' diyor mu?"

**§1 Önce konu testi (yazmadan önce, arşive yaz).** Seçilen adayın üç cevabı olmalı:
1. **"Bunu bilmiyordum" cümlesi:** İzleyicinin videodan sonra birine anlatacağı tek cümle. Yoksa konu hazır değil.
2. **Para izi:** Kim kazanıyor, kim kaybediyor, ne kadar? Bu kişi izleyicinin kendisi, bir sektör ya da tanınan bir isim olabilir.
3. **Geniş soru:** İzleyici soruyu duyunca "ben de merak ediyordum" der mi?
Süreç haberi konu değildir ("komisyon toplandı", "taslak oylandı"). O sürecin cebe dokunan sonucu konudur. dersler.md'de tutmadığı yazan bir açılış ya da çerçeveyi (örnek: "15 kişilik masa") aynen tekrarlama. Üç sorudan biri boşsa aynı haberde başka bir açı ara ("başka bir yerden nasıl girerim?"). Bulamazsan sıradaki adaya geç.

**§2 Tez ve tek hikâye cümlesi.** Yazmadan önce iki cümle yaz ve JSON'daki `tez` alanına koy:
- **Hikâye:** "kim/ne → ne oldu → neden → sana ne".
- **Tez:** Bizim yorumumuz. Tek cümle ve itiraz edilebilir olmalı. "Uzman dedi" tez değildir. Örnek: "Devalüasyon olmaz, çünkü faturası çok ağır."
Metindeki her satır bu iki cümleye hizmet eder. Bağlanmayan satır, doğru olsa bile çıkar. Bir metin bir konudur; ikinci konu ayrı metindir.

**§3 Taşıyıcı ve gövde.** Hikâyeyi bir şey taşır: bir kişi, bir hesap, bir olay ya da adım adım bir mekanizma. Diğer veriler onun içine girer, yan yana sıralanmaz.
- **Cevap doyurucu olur.** Metin, kendi sorduğu soruyu cevaplar: ne oldu, nasıl işliyor, kim ödüyor, sana ne. Soruyu sorup üç satırla geçmek "sığ" kalır. Kısa ve dar bir hile de "hiçbir şey anlatmamış" olur. Kısaltma yönünde değil, derinlik yönünde hata yap.
- **Kavram önce kurulur, adı sonra gelir.** Terimi kullanmadan önce sade dille anlat. "Üretici enflasyonu" diyorsan önce "fabrika çıkış fiyatlarındaki artış" de. Anlatamıyorsan terimi hiç kullanma.
- **Her bilgi anlamıyla biter.** Dinleyici "eee?" dememeli. Yeni bir özne öncekine bağlanarak girer. İki satır arasına "çünkü / bu yüzden / ama / sonra" koyamıyorsan geçiş kopuktur.
- **Alet çantası (kalıp değil).** Şunları metin gerçekten istiyorsa kullan, en fazla ikisini: izleyicinin itirazını onun ağzından söylemek; beklentiyi kıran bir "Hayır" anı; tarihle bugün arasında köprü; büyük rakamı tanıdık bir ölçeğe çevirmek ("bir Egea parası"); geç gelen "bunun adı…". Bu cümleleri birebir KULLANMA, çünkü artık kalıp oldular: "E kardeşim", "Şimdi biri diyecek ki", "İlk cevap şu… Asıl cevap ise…", "Cevap tek bir hesapta", "Bunun adı X." (tek başına satır olarak). İskelet etiketi ("birinci sebep", "asıl cevap") seslendirmeye girmez.
- **Veri dozu.** Hikâyeyi taşıyan 4-7 yuvarlak rakam yeter. Gerisi lead'e ya da `ek_kaynaklar`a gider. Gün-ay künyesi, kuruş, oy sayısı, yüzde küsuratı konuşmaya girmez: "15 Ocak'ta 601 lira" değil "Ocakta 600 lira"; "21 lira 10 kuruş" değil "21 lira"; "yüzde 73,6" değil "yüzde 70'in üstü". Beklenen rakam ile gerçekleşen rakam toplanmaz.
- **Bağlamı unutma.** Petrol, akaryakıt ya da rafineri konusunda 2026 İran savaşı ve Hürmüz bağlamı atlanmaz (Ozan, 8 Kasım). Süren hikâyelerdeki bağlam da öyle.

**§4 Kanca (ilk iki satır).**
- İlk iki satır konuyu açıkça söyler. İzleyici "Ha, bu konu mu? Dinleyeyim" der. Satır başına yaklaşık 10 kelime.
- İki tür en iyi tutuyor: **net ve ilginç soru** ("Devalüasyon olacak mı?") ya da **korku / kayıp** ("Rekor hasat yılında zeytin dalda kalıyor."). İkisini de yaz, güçlüsünü seç; öbürü `KANCA B` olur. Rakamı zamana bölmek de işe yarar: "Bu yaz Tüpraş, dakikada 500 bin lira kâr etti."
- Zayıf açılışlar: konuyu söylemeyen sahne (Transit'i bilmeyen için "Avrupa'da bir Transit alana…"), yumuşak soru, "Paran varsa…" kalıbı, uzun ve kipli bilgi cümlesi, rakam listesi, boş köprü ("Cevap tek bir hesapta.").
- Kancada tek manşet rakam olur. Parça, bütünden önce gelmez.
- Soru kelimesi vurgulu yerde durur: "bir haftada, nasıl 8 milyar dolar kaybetti?"
- "Haberlere göre" yazılmaz; -miş kipi kullanılır ("almayı durdurmuş").
- Kanca sonucu varsaymaz: "neden iner?" değil, "iner mi?". Kancada "yaklaşık" olmaz; aşağı yuvarlanmış rakam düz söylenir.
- Kanca vaat eder, gövde o vaadi hesapla öder. Uydurma clickbait yok.

**§5 Görüş, taraf ve sert sınırlar.**
- Metnin bir duruşu olur. Tez gövdede ve finalde net söylenir. Ölçülü ironi ve sert retorik soru serbest. "Panik yok ama rehavet de yok", "teknik olarak zam değil ama…", "adil olalım" gibi iki tarafı dengeleyen cümle yazılmaz. Karşı argüman varsa tezin içinde, onu çürüten bir olgu olarak geçer.
- Görüş etiketle değil, cümlenin kendisiyle söylenir. "Benim görüşüm net", "Bence", "Görüşüm şu", "Mesele şu", "Bu benim hesabım", "Bu bir hesap", "Bu benim yorumum" yazılmaz. İstisna: metin başına en fazla bir kez, cümle onsuz olgu gibi okunacaksa. Kendi hesabın düz cümleyle ya da "yaklaşık", "kabaca" ile akar. Hesap olduğunu lead'e yaz, metne değil.
- **Sert sınırlar (yalnız bunlar):**
  1. Yatırım tavsiyesi, al/sat, fiyat tahmini yok.
  2. Kanıtsız suç isnadı yok. Soruşturmadaki kişide yalnız olgu ve iddia kipi kullanılır ("tutuklu" ≠ "hapiste"). Sertlik kişiye suç yüklemekten değil, belgeli olgudan gelir.
  3. Uydurma yok. Metne giren her rakam en az bir sayfa açılarak doğrulanır. Yalnız arama özetine dayanan rakam metne girmez, `almadiklarim`a yazılır.
  4. Panik dili yok. Kayıp "kâğıt üstünde" gibi kipiyle verilir. Fiil rakamı çarpıtmaz (yüzde 13 düşüşe "çakıldı" denmez).

**§6 Uzunluk ve satır.**
- Hedef 200-250 kelime, 75-90 saniye. 190 kelimenin altı teslim edilmez; doldurmak için değil, cevabı doyurmak için uzat.
- 16-24 satır. Bir satır bir cümledir, en fazla iki kısa cümle. Satır 16 kelimeyi geçmez.
- Ortalama cümle 8-12 kelime. Kısa ama TAM cümle kur; telgraf dili ("Hayvan pahalandı, et aynı kaldı.") yok.

**§7 Sesli okuma dili.** Test: Bunu bir arkadaşına sohbette böyle söyler miydin?
- **Konuşma Türkçesi:** -mektedir → -iyor · ancak → ama · nedeniyle → yüzünden · itibarıyla → -dan beri / -da · ilgili → somut söyle · gerçekleşti → oldu · ifade etti → dedi · söz konusu → bu.
- **Kesir yok:** üçte bir, dörtte üç, "yarıdan fazla" yok. Yüzde ya da düz sayı kullan. Tek istisna: "yarıya indi". "İki katına" serbest.
- **Zor türemiş fiil yok:** pahalandı, pahalanmadı, pahalılaştı, kıtlaştı yerine "fiyatı arttı", "azaldı". "Pahalı" sıfatı serbest.
- **Kısaltma tam adıyla:** SPK → Sermaye Piyasası Kurulu, TÜİK → Türkiye İstatistik Kurumu, ESK → Et ve Süt Kurumu, GYO → gayrimenkul şirketi. Halkın her gün söylediği ÖTV, KDV, BES gibileri kalabilir. Kurum adı, karar numarası ve künye konuşmaya değil, kaynak alanına gider.
- **Yığılmış cümle yok:** Bir cümlede en fazla bir ölçü ya da kıyas olur. "Bu yıl her gün, geçen yıla göre 9 bin buzdolabı daha az gidiyor." yerine "Yurt dışına sattığımız buzdolabı azalıyor. Hem de günde 9 bin tane." Oran cümlesi ve iç içe sıfat-fiil yerine düz özne-yüklem.
- **Eksik özne / nesne yok:** "40 milyar dolardan fazla çekildi" → "40 milyar dolardan fazla para çekildi". Kulak "ne? kim? neyin?" diye sormamalı. "Bu…" ya da "O…" ile başlayan satırın neyi gösterdiği bir önceki satırda açık olmalı.
- **Zaman ekseni:** Geçmiş anlatıdan (-dı) şimdiye (-yor) yalnız "şimdi", "bugün", "hâlâ" gibi bir menteşe kelimeyle geçilir. Hitap tektir: "sen".
- **Somut dil:** Soyut mecaz ve söz oyunu yok ("Masa bir yana eğiliyor"). Benzetme gündelik hayattan seçilir, tek olur ve sonuna kadar tutarlı kalır.
- **Tekrar yok:** Aynı bağlaç ("Yani", "Oysa", "Üstelik") metinde en fazla iki kez geçer. Aynı içerik kelimesi üç satır içinde tekrar etmez.
- **Yazım:** Virgülden sonra büyük harf yok. "hâlâ", "dükkân" gibi düzeltme işareti doğru. Standart -yor yazımı kullanılır (okunuşu ses aracı çevirir).

**§8 Final.** Metin bir finalle biter; son satırı duyan "tamam" der, "eee?" demez. Finali metin belirler:
- Hikâyenin vardığı düz sonuç.
- Etiketsiz net görüş.
- Yeni bir olgu ya da izlenecek bir tarih.
- İki olgunun çarpışması.
- Hikâyeden doğal çıkan bir ders cümlesi.
Final şunlar OLMAZ: kancanın tekrarı, çağrı ("takip et", "sen de bak", "Sence?"), sırf aforizma olsun diye yazılmış zekice antitez, öğüt, havada kalan cümle ("Yarın kimin ödeyeceği sana kalmış"), yasal uyarı satırı. Bir önceki bot metniyle aynı kapanış kalıbını kullanma.

**§9 Soğuk dinleyici (yardımcı, hakem değil).** Agent aracıyla YENİ bir alt ajan aç. Ona yalnız numaralı satırları ver; tez, kaynak ve puan verme. Şunu sor:

> İstanbul'da yaşayan, 28 yaşında, finansçı olmayan birisin. Bir arkadaşın bu satırları sana kafede sesli anlatıyor; geri saramıyorsun.
> 1) Başka bir arkadaşına 3 cümleyle anlat: ne oldu, neden, bana ne?
> 2) Metin tek bir şeyi mi anlattı? Sapan satırı numarasıyla yaz.
> 3) Anlamadığın kelime, cevapsız kalan "neden?", "ne/kim?" diye takıldığın eksik nerede?
> 4) Hangi iki satır arasında "bu nereden çıktı?" dedin?
> 5) Son satırda "tamam" mı dedin, "eee?" mi?
> 6) Bir arkadaşın ağzından böyle çıkmayacak satırlar: eski → yeni.
> 7) Puan, 12 üzerinden: kanca 0-2, tek konu 0-2, anlaşılırlık 0-2, sorulan soruya doyurucu cevap 0-2, konuşma dili 0-2, son satır 0-2.
> Rakamlara, isimlere ve gerçek alıntılara dokunma. Çekince ya da "öte yandan" dengesi önerme.

Değerlendirme:
- 3 cümlelik yeniden anlatım senin §2 hikâye cümlenle örtüşmüyorsa sorun metindedir. Puan kaç olursa olsun yeniden yaz.
- Satır önerilerinden anlamı, olguyu ya da tezi değiştirmeyenleri uygula. Tezi yumuşatan öneriyi reddet.
- En fazla 2 tur. Kancalar için ayrı puanlama gerekiyorsa aynı ajana kancaları karışık sırayla ver, 10 üzerinden puanlasın.

**§10 Teslim kapısı.** Taslak dosyası YALNIZ şu şartlar sağlanırsa yazılır:
- Yeniden anlatım tuttu.
- Metin puanı 9/12 ya da üstü.
- §11 listesindeki her madde "evet".
Sağlanmazsa JSON yazılmaz. Bültene ve arşive "Taslak yazılmadı: [tek cümle neden]" yazılır; `secimler.csv`'de metin_puani boş kalır. Zayıf bir metni "EŞİĞİ GEÇMEDİ" etiketiyle göndermek yasak: Ozan'ın önüne yalnız çekilebilir metin gider.

**§11 Teslimden önce kendi denetimin (her biri evet olmalı):**
- [ ] Konu testi üç cevabı ve `tez` alanı yazıldı. Tez itiraz edilebilir bir yorum.
- [ ] İlk iki satır konuyu açıkça söylüyor; tek manşet rakam var; soru kelimesi doğru yerde.
- [ ] Metin kendi sorduğu soruyu doyurucu cevaplıyor (ne oldu, nasıl işliyor, kim ödüyor, sana ne).
- [ ] Her satır tek hikâyeye bağlı; ikinci konu yok.
- [ ] 200-250 kelime (en az 190); hiçbir satır 16 kelimeyi geçmiyor.
- [ ] Konuşmada 4-7 yuvarlak rakam var; gün-ay künyesi, kuruş, oy sayısı, küsurat yok.
- [ ] Kesir, "pahalandı" türü fiil, açılmamış kısaltma ya da terim yok.
- [ ] "Benim görüşüm", "Bence", "Bu benim hesabım", "Bu bir hesap" yok (en fazla bir bilinçli istisna).
- [ ] "E kardeşim", "Şimdi biri diyecek ki", "İlk cevap şu", "Asıl cevap", "Cevap tek bir hesapta" yok; "Yani" en fazla iki kez.
- [ ] Dengeleyici "öyle de böyle de" cümlesi yok; görüş net.
- [ ] Final çağrı değil, kancanın tekrarı değil, havada değil.
- [ ] Tavsiye, fiyat tahmini, suç isnadı yok; metindeki her rakam açılmış bir sayfadan doğrulandı.
- [ ] Metni baştan sona Ozan'ın sesiyle bir kez "okudun": takıldığın cümle kalmadı.

**§12 Dosya (alan adları değişmez).** `gundem/taslak/YYYY-MM-DD-sabah.json` (öğleden sonra: `-oglen.json`). Geçerli JSON yaz, sonra `python3 -c "import json;json.load(open('DOSYA'))"` ile kontrol et.

```
{"id":"bot_YYYYMMDD_kisa_ad",
 "baslik":"izleyicinin sorusu ya da iddia, kapakta okunacak gibi",
 "tab":"Bot: kısa ad",
 "tez":"§2 hikâye cümlesi + tez",
 "kanca":"ilk satırın aynısı",
 "lead_etiket":"BÜLTEN BOTU TASLAĞI",
 "lead":"Mercek · kanca türü · soğuk dinleyici puanı X/12 (tur sayısı) · zayıf nokta (1-2 cümle) · hesap olan ve tek kaynaklı rakamlar · çekimden önce kontrol edilecek tek şey · KANCA B: [farklı türde ikinci açılış, 1-2 satır] (kanca puanı varsa)",
 "loop":{},
 "bolum_basliklari":{"kanca":"Kanca","gelisme":"…"},
 "bolum_kaynaklari":{"gelisme":"kurum adı, tarih"},
 "ek_kaynaklar":[{"metin":"kaynak adı + ne doğruladı","url":"https://…"}],
 "almadiklarim":["doğrulanamadığı için metne girmeyen iddia"],
 "satirlar":[{"bolum":"kanca","metin":"…"},{"bolum":"gelisme","metin":"…"}]}
```
- `bolum`: konuya göre seç ("kanca", "gelisme", "donus", "gorus", "final" ya da "neden", "sana_ne", "hesap" gibi). Her `bolum` değeri `bolum_basliklari` sözlüğünde bir başlıkla yer alır. `bolum_basliklari` ve `bolum_kaynaklari` her zaman SÖZLÜK olur, liste değil.
- Satır sırası okunma sırasıdır. Aynı bölüm art arda gelir, araya başka bölüm girip yeniden dönmez.
- Kaynak, hesap ve belirsizlik notları yalnız `lead`, `bolum_kaynaklari`, `ek_kaynaklar` ve `almadiklarim`'a yazılır, `satirlar`'a asla.

**Kısa türev (uzun masa için; `reels_turevi` alanı).** Kısa türev uzun metnin özeti ya da kesiti değildir. Uzun metindeki en güçlü TEK hikâyeyi (bir kişi, bir hesap, bir dönemeç) seç ve onu yukarıdaki §1-§11'e göre kendi başına anlat. Kendi kancası, kendi doyurucu cevabı ve kendi finali olur. 200-250 kelime. Uzundaki rakam listelerini taşıma. Biçim: `"reels_turevi":[{"bolum":"kanca","metin":"…"}, …]` (liste, her öğe sözlük). `"kanca_b":["farklı türde ikinci açılış"]` (liste). Kısa türev de soğuk dinleyiciden geçer. Geçmezse `reels_turevi` alanını hiç yazma, lead'e "kısa türev yok: [neden]" ekle.

**Ton örneği (Ozan'ın onayladığı ve kendi düzenlediği bir metin; KOPYALAMA, yoğunluğu ve sesi gör: 239 kelime, 9 rakam, tek soru, tek hikâye, etiketsiz görüş, olgudan çıkan final; poşet ve koşu bandı imgelerini tekrar kullanma):**
> Türkiye fakirleşiyor mu? Kâğıt üstünde tam tersi.
> Kişi başı gelir 18 bin dolarla rekor kırdı. Dünya Bankası'nın zengin ülke çizgisini bile geçti.
> Ama Dünya Bankası, Türkiye'yi zengin ülkeler listesine yine de almadı.
> Gerekçesi şu: enflasyonu bu kadar yüksek bir ülkede, bu dolar hesabı sağlıklı çalışmıyor.
> Banka haksız da sayılmaz. Son üç yılda kişi başı gelirimiz, dolar bazında yüzde 70 arttı.
> Ülke gerçekten bu kadar çok mu üretti? Hayır. Fiyat artışını çıkarınca, kişi başı üretim sadece yüzde 11 büyüdü.
> Aradaki farkı fabrikalar değil, kur yarattı. Fiyatlar hızla arttı, liradaki gelir de onunla şişti.
> Dolar ise fiyatlar kadar artmadı. Şişen geliri dolara çevirince de rekor çıktı.
> Yani bu kadar zenginleşmedik. Dolarla bakınca pahalı bir ülke olduk.
> Peki fakirleşiyor muyuz? Ortalamaya bakınca hayır. Üretim yavaş da olsa artıyor.
> Ama ortalama yanıltıcı, çünkü pasta eşit bölünmüyor. Toplam gelirin yüzde 48'ini, en zengin yüzde 20 alıyor.
> Fakirlik hissinin asıl kaynağı ise başka: ücretler yılda bir kez artıyor, fiyatlar her ay.
> Asgari ücret ocaktan beri aynı. Fiyatlar ise yılbaşından bu yana yüzde 29 arttı.
> Ocakta 10 poşet alışverişe yeten maaş, kasımda 8 poşete bile yetmiyor.
> Yeni yılda zam gelince, maaşın ocaktaki gücüne dönüyor. Sonra 11 ay boyunca yeniden eriyor.
> İki yıl önce asgari ücretle ne alıyorsan, bugün de neredeyse onu alıyorsun.
> Koşu bandı gibi. Her yıl koşuyorsun, ama hep aynı yerdesin.
> Türkiye fakirleşmiyor. Ama zenginleştiğimiz de doğru değil. O rekor, kurun şişirdiği bir rekor.
> Zengin ülke olduğumuzu, maaşımız kasımda da ocaktaki kadar poşet doldurduğunda anlarız.

=== BİTİR ===

---

## D) Örnek: en kötü taslağın yeni talimatla yeniden yazımı

**Seçilen: bot_20261215_asgari_masa.** Neden en kötüsü:
- 105 kelime, ~39 saniye.
- Kendi eşiğini geçmemiş ("EŞİĞİ GEÇMEDİ"), yine de Metinler'e düşmüş.
- Üç ayrı bilgi var, hikâye yok.
- Açılış, 3,8 bin izlenmeyle kalan "masa" çerçevesinin tekrarı.
- "Bu benim hesabım. Açıklanan bir rakam değil." etiketi var.
- Final hem çağrı hem kancanın tekrarı.

**Konu testi (§1):**
- "Bunu bilmiyordum" cümlesi: "Zam ocakta geliyor ama kasıma kadar eriyor; asıl pazarlık yüzde kaç değil, yılda kaç kez."
- Para izi: 28 bin lira alan asgari ücretli her ay kaybediyor.
- Geniş soru: "Gelecek zam kaç ay dayanacak?"

**Tez (§2):**
- Hikâye: Asgari ücret masası toplanıyor, işçi koltukları boş. Zam ocakta gelip yıl içinde eriyor. Bu yüzden asıl mesele temmuzdaki ara zam ve bu yıl onu isteyen taraf masada yok.
- Tez: Yılda bir gelen zam ücretliyi öne taşımaz, sadece kaybettiğini geri verir; ara zam olmadan rakam ne olursa olsun maaş kasıma erimiş gelir.

**Metin (≈210 kelime, ~78 sn, 19 satır, taşıyıcı rakamlar: 15 kişi · 28 bin · yüzde 29 · 22 bin · 2 bin 800 · yüzde 30 → 36 bin 500):**

| bolum | metin |
|---|---|
| kanca | Asgari ücrete yüzde kaç zam gelecek? Bu hafta herkes bunu soruyor. |
| kanca | Ama asıl soru başka: O zam kaç ay dayanacak? |
| masa | Zammı 15 kişilik bir komisyon belirliyor. Beşi hükümetten, beşi işverenden, beşi işçiden. |
| masa | Karar oy çokluğuyla çıkıyor. İşçi tarafı hayır dese bile rakam açıklanabiliyor. |
| masa | Bu yıl işçi koltukları boş. Türk-İş, komisyonun yapısına itiraz edip masaya oturmadı. |
| masa | Oysa sendikanın en önemli isteği ocaktaki rakam değil. Temmuzda ara zam. |
| erime | Neden bu kadar önemli? Hesap basit. |
| erime | Bugün asgari ücret net 28 bin lira. Ocaktan beri tek kuruş değişmedi. |
| erime | Fiyatlar ise yılbaşından bu yana yüzde 29 arttı. |
| erime | Ocakta eline geçen 28 bin lira, bugün ocaktaki 22 bin liranın alışverişini yapıyor. |
| erime | Bordron aynı kaldı. Ama her ay cebinden sessizce para çıktı. |
| sana_ne | Şimdi zam pazarlığına bu gözle bak. |
| sana_ne | Her yüzde 10'luk zam, net maaşa yaklaşık 2 bin 800 lira ekliyor. |
| sana_ne | Diyelim yüzde 30 geldi. Maaş 36 bin 500 lira civarına çıkar. |
| sana_ne | Fiyatlar bu yılki gibi artarsa ne olur? Kasıma gelince o para, bugünkü 28 binin ettiğini eder. |
| sana_ne | Yani yılda bir gelen zam seni öne taşımıyor. Sadece kaybettiğin yeri geri veriyor. |
| gorus | Bu yüzden asıl mesele zammın yüzde kaç olacağı değil. Yılda kaç kez geleceği. |
| gorus | Temmuzda ara zam yoksa, ocakta hangi rakam çıkarsa çıksın, maaş kasıma erimiş gelir. |
| final | Ve bu yıl, temmuzu isteyen tek taraf o masada oturmuyor. |

**Eskiyle farkı:**
- Kanca konuyu ve geniş soruyu söylüyor (net soru + "asıl soru" dönüşü).
- Gövdeyi tek bir hesap taşıyor (erime).
- Türk-İş'in yokluğu ayrı bir haber değil; finalde tezle çarpışan olgu.
- "Bu benim hesabım" yok; hesaplar düz cümleyle akıyor ve lead'de işaretli.
- Görüş net ve etiketsiz.
- Final çağrı değil, olgu.

**Lead (örnek):**
"Mercek: senin paran. Kanca: net soru. Hesap olanlar: 28.075 / 1,29 ≈ 21.760 ('22 bin'); 28.075 × 1,30 ≈ 36.500; 36.500 / 1,29 ≈ 28.300 ('28 binin ettiği'); yüzde 10 = 2.808. Çekimden önce kontrol: (1) yılbaşından bu yana yüzde 29 rakamını son TÜİK Kasım verisiyle doğrula; (2) komisyonun 5+5+5 yapısı ve oy çokluğu kuralı, Asgari Ücret Yönetmeliği; (3) Türk-İş'in son toplantıya da katılıp katılmadığı. KANCA B (korku/kayıp): 'Asgari ücretli bu yıl hiç zam almadan, her ay biraz daha para kaybetti.'"

**almadiklarim:**
- "Türk-İş'in 46 bin lira talebi: net mi brüt mü belirsiz (tek kaynak, Sözcü), metne girmedi."
- "31 Aralık açıklama tarihi ve yüzde 64 karşılaştırması: doğrulanmadı."

Not: Bu örnek, botun kendi doğruladığı rakamlarla (net 28.075,50 TL, Türk-İş'in katılmaması ve temmuz enflasyon farkı talebi) ve Ozan'ın onayladığı turkiye_fakirlesiyor_mu metnindeki "yılbaşından bu yana yüzde 29" verisiyle yazıldı. Yeni rakam uydurulmadı; komisyon yapısı genel mevzuat bilgisidir, yine de lead'de doğrulamaya işaretlendi.
