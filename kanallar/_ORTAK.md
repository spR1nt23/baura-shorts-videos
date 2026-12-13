# Yeni 3 kanal — ortak üretim kuralları (SIGNED, Scale Atlas, Sealed Archive)

Hepsi İNGİLİZCE, yüzsüz, SVG sahne + yapay ses + büyük altyazı. Render aracı Macikuri'ninki, **temiz modda**:
```
cd baura-shorts-videos/kanallar/macikuri && bash tools/setup.sh      # bir kez
python3 tools/render.py <spec.json> /tmp/out.mp4
```
spec.json'a mutlaka `"style": "clean"` ve kanalın `"accent"` rengini yaz (korku intro/dron/gren KAPALI olur, geçişte yumuşak "whoosh").
Short = `"format":"short"` 1080x1920, 30–50 sn. Uzun = `"format":"long"` 1920x1080; SVG viewBox `0 0 1920 1080`.
Ses: `am_michael` (hız 1.0) — her kanal kendi dosyasındakini kullanır. Vurgulanacak kelimeyi BÜYÜK yaz (altyazıda accent renginde yanar).

## Değişmez kurallar
- Gerçek fotoğraf, maç/film görüntüsü, kulüp/lig/marka logosu, gerçek kişi portresi YOK. Her şey senin çizdiğin düz SVG (şekil, harita, grafik, silüet, kart).
- Her bilgi doğrulanmış olacak: en az 2 güvenilir kaynak (resmî site, BBC/ESPN/Reuters/AP, Wikipedia + birincil kaynak). Kaynakları açıklamanın sonuna "Sources:" başlığıyla yaz. Emin olmadığın şeyi söyleme.
- Her video ÖZGÜN senaryo: aynı şablonu kelimesi kelimesine tekrar etme; konu, açılış cümlesi ve sahne düzeni her seferinde değişsin (YouTube seri üretim içeriğe para ödemiyor).
- İlk 1.5 sn kanca (soru/şaşırtıcı rakam), logo/selam/giriş yok. Son cümle yorum sorusu veya başa dönen döngü.
- Kontrol: ffprobe ile çözünürlük/süre; en az 5 kare çıkarıp bak (yazı taşmış mı, sahne boş mu, altyazı okunuyor mu). Bozuksa düzelt, yeniden render et.
- Kullandığın konuları kanalın `TOPICS.md` dosyasına tarihle yaz; 30 gün içinde aynı konuyu tekrar etme.

## Dosya ve yayın
- Videoyu `baura-shorts-videos` main dalında `<klasör>/<targetDate>/short<N>.mp4` (klasör: signed, scale-atlas, sealed-archive) (uzunsa `long.mp4`) olarak pushla.
- Yükleme ayarları: dil English, "çocuklara özel değil", yapay/sentetik içerik: **Evet** (yapay ses), açıklamanın sonunda kanalın sabit hashtag satırı.
- publishAt saatleri kanal dosyasında (Türkiye saati, +03:00). Hedef kitle ABD/İngiltere: saatler buna göre seçildi, değiştirme.
