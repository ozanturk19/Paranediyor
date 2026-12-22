#!/usr/bin/env python3
"""YouTube rakip radarı (anahtarsız, RSS). Kullanım: python3 -I gundem/araclar/yt_rakip.py [saat=72]
Her kanalın son 15 videosunun medyanını alır; son N saatte yüklenenleri izlenme/medyan oranıyla yazar.
Shorts/uzun ayrımı: youtube.com/shorts/<id> 200 dönerse Shorts."""
import sys, re, statistics, urllib.request, datetime as dt
import xml.etree.ElementTree as ET
KANALLAR = {  # grup: g=gündem/kısa, u=uzun/hikâye
 "Abdulkadir Genç":("UCim53_SbtMRlurYDf_fN7DQ","g"), "Melda Yücel":("UCfPSUchAr0qmlDIfdLz4ykA","g"),
 "Oğuzhan Güzelkaralar":("UC5lmPioEe36y2FWFRkda0Yw","g"), "Tahir Elkoca":("UCW1QzhwQ3srduRQr4oYDdtA","g"),
 "Batuğ Özdek":("UCGrbNrLp-GTsUENOluqN4_w","g"), "Yatırım 101":("UCWsudnBrEOJLQ1JpkdloxKg","g"),
 "Murat Muratoğlu":("UCJEzfyorQwES0hyNpqhym_Q","g"), "Selçuk Geçer":("UCqU4fCu2zSL8gamk2CgvjCQ","g"),
 "Devrim Akyıl":("UCDou5HvsE1AgL8yXzijbfxg","g"), "Barış Soydan":("UCangp_b14eyrFTGPqRe0APA","g"),
 "Emre Alkin":("UCq3M_HY-fZWJ_U_QnegqmbA","g"), "Emrah Lafçı":("UC5mQvCEn01GXkQxjWQcbQWg","g"),
 "BİZ":("UCHTILzG67rladFlE1RyJC_g","g"),
 "ÖZGÜR X":("UCaTQGVa3wheCSpuelR4_F3Q","u"), "Last Story Bender":("UC-ZbLCNjuCLC6vsMrzghrDQ","u"),
 "Hikayesi Neydi":("UCpaNvR_JqTahPhLF3pGDotA","u"), "Gece Gelen Tarih":("UCToMn-OBzjTPFxqggK6l3YQ","u"),
 "İbrahim Balsak":("UCBqQ3pvr89_TYO-jCBSz3OQ","u"), "Kadir Kuru":("UCtc0dJZahldqXz6wJEPevDA","u"),
 "Tolga Turan":("UCvYsBU3pidOhRQVAR_IMDag","u"), "Halil İbrahim Göker":("UC5VfcMtimzCTxWZkpkaTQOA","u"),
 "Fey":("UCXDPGKBmtGAjIaUrd7nYEOg","u"),
 "Teknik Medya (İ. B. Demirci)":("UC2pkj5n0yudZKRU9-05PLDw","g"),
}
NS = {"a":"http://www.w3.org/2005/Atom","m":"http://search.yahoo.com/mrss/","yt":"http://www.youtube.com/xml/schemas/2015"}
UA = {"User-Agent":"Mozilla/5.0"}
def get(u, t=20): return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=t)
def shorts_mu(vid):
    class NR(urllib.request.HTTPRedirectHandler):
        def redirect_request(self,*a,**k): return None
    try: return urllib.request.build_opener(NR).open(urllib.request.Request("https://www.youtube.com/shorts/"+vid, headers=UA), timeout=10).status == 200
    except Exception: return False
saat = float(sys.argv[1]) if len(sys.argv) > 1 else 72
sinir = dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=saat)
satirlar = []
for ad, (cid, grup) in KANALLAR.items():
    try: kok = ET.fromstring(get("https://www.youtube.com/feeds/videos.xml?channel_id="+cid).read())
    except Exception as e: print(f"! {ad}: okunamadı ({str(e)[:40]})"); continue
    vids = []
    for e in kok.findall("a:entry", NS):
        st = e.find("m:group/m:community/m:statistics", NS)
        vids.append((e.find("yt:videoId",NS).text, e.find("a:title",NS).text, e.find("a:published",NS).text, int(st.get("views",0)) if st is not None else 0))
    med = statistics.median([v[3] for v in vids]) if vids else 0
    for vid, bas, tar, izl in vids:
        t = dt.datetime.fromisoformat(tar.replace("Z","+00:00"))
        if t < sinir: continue
        oran = round(izl/med, 2) if med else 0
        satirlar.append((oran, ad, grup, bas, tar[:10], izl, int(med), vid))
satirlar.sort(reverse=True)
print(f"# YouTube rakip radarı – son {int(saat)} saat ({len(KANALLAR)} kanal; g=gündem/kısa, u=uzun hikâye)")
print("oran | kanal | grup | tür | tarih | izlenme | kanal medyanı | başlık | link")
for oran, ad, grup, bas, tar, izl, med, vid in satirlar:
    tur = "shorts" if shorts_mu(vid) else "video"
    print(f"{oran} | {ad} | {grup} | {tur} | {tar} | {izl} | {med} | {bas} | https://youtu.be/{vid}")
