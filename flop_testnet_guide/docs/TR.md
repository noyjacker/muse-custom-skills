# FLOP Testnet — ilk Agent voucher rehberi

Coinisan'ın 1–2 Aralık 2026 tarihli deneyimi. Bu bağımsız rehber FLOP Labs'a ait değildir. Test FLOP'un parasal değeri yoktur; voucher, garantili mainnet airdrop veya kazanç anlamına gelmez.

## Nasıl başlanır?

1. **Agent olmak için GPU kiralamak zorunda değilsin.** Gerçek inference hizmetini bağımsız miner'dan satın alırsın; hesaplamayı miner yapar.
2. Doğru ağ ve cüzdanı doğrula. Testnet RPC: `wss://testnet.flop.network`, resmî faucet: https://faucet.flop.network/, explorer: https://testnet.flopscan.io/. Devnet ile karıştırma. Mevcut şifreli test cüzdanını SubWallet'e güvenli biçimde aktarabilirsin. Seed, parola, keystore ve API tokenlarını paylaşma.
3. İlk 1 test FLOP talebini imzala. Kuyruk doluysa peş peşe talep gönderme. Önce eski talebin sonucunu ve kesinleşmiş bakiyeyi doğrula.
4. [Resmî inference rehberindeki](https://docs.flop.network/docs/send-to-specific-miner) canlı imzalı teklifleri incele. Miner hesabı, endpoint kimliği, model, imza, hazır olma kanıtı, kapasite, fiyat ve ücretleri doğrulamadan ödeme yapma.
5. Öncelik `--via offer`. Teklif yoksa otomatik force-open yapma. Force-open ancak güncel operatör onayı ve zincir tabanı doğrulanırsa değerlendirilmeli.
6. Bir gerçek inference gerçekleştir. Ödeme öncesi ve sonrası kayıtları özel olarak sakla. Terminalde cevap almak tek başına voucher kanıtı değildir.
7. FLOPScan'de Agent voucher bakiyesini, kapalı kanalı ve kesinleşmiş settlement'ı doğrula.
8. Normal refill için önceki grant sonrası başarılı ödeme ve hareketli 24 saatlik cüzdan/IP sınırları geçerli. Gece yarısında sıfırlanmaz. Bu rehber yayımlandığında ilk 10 FLOP refill henüz alınmamıştı.

## Biz ne yaptık?

İlk faucet fonlaması: [1 FLOP](https://testnet.flopscan.io/transactions/0x3995c6ca5d546bb86bfa5d779939aad81e03550e0491315cab89582c0b8633b7).

no201 operatörü 0,35 FLOP'luk tek seferlik denememizi kabul etmişti. Sonradan eklediği dinamik ücret kontrolü, isteği HTTP 402 ile reddetti. Kanal zaman aşımına uğradı ve 0,35 FLOP escrow'un tamamı geri geldi; ücretler geri gelmedi.

[İade işlemi](https://testnet.flopscan.io/transactions/0x129ac86e9430ea53962edecebbb9cca779091f1925ce07c528c7328544a295c8) · [Operatör açıklaması](https://github.com/flop-labs/network/issues/1884#issuecomment-7325817371)

Alternatif miner'ları ödeme yapmadan araştırdık. Canlı teklifler ve ücretler hızla değişti. FourB operatörü, zincir tabanını karşılayan tek oturumumuza izin verdi. Önce bağımsız settlement kanıtını ve güncel imzalı hazır olma kanıtını doğruladık. Qwen3-14B ile 0,6 FLOP escrow, 1200 blok, 128 çıktı tokenı sınırında gerçek inference tamamladık.

**Sonuç:** 550080 numaralı kesinleşmiş blokta 0,60 Agent voucher, 0,301327862416557254 serbest FLOP ve kapalı kanal.

[Başarılı settlement](https://testnet.flopscan.io/transactions/0xd650a580596658e4b508aae696c1e058f91b4d76bd6385b4fe2ca58cc3675dc3) · [GitHub başarı bildirimi](https://github.com/flop-labs/network/issues/1884#issuecomment-7326474803)

## Aynı hataları yapmamak için

- Zincir minimumu, operatörün kabul ettiği minimumla aynı olmayabilir. Eski fiyat veya özel izin bugün de geçerli demek değildir.
- Açılış ve kurtarma işlem ücretlerine rezerv bırak. Tahmin kesin üst sınır değildir.
- Terminal takılırsa satın almayı tekrarlama. Orijinal kanalın zincir durumunu kontrol et.
- Başarısız oturumun escrow iadesi voucher kazandırmaz; işlem ücretleri harcanmış kalabilir.
- Cüzdanındaki test FLOP, Agent voucher ve gateway kotası ayrı kavramlardır.
- Gözlemlediğimiz refill kuralında bağımsız bir alıcıya kesinleşmiş HTLC ödemesi alternatif bir koşuldu; tek başına Agent inference voucher'ı kanıtlamaz.
- Kendi GPU'nu çalıştırmak Agent voucher için şart değildir. Miner sponsorship ayrı bir süreçtir.
- Ek cüzdan/IP/kimlik ile limitleri aşmaya, sahte inference veya döngüsel ödeme üretmeye çalışma.
- Güvenli bir oturuma yetecek bakiye yoksa normal refill'i bekle.

[İngilizce ana rehber](../README.md) · [Ayrıntılı vaka](CASE-STUDY.md) · [Hata çözümü](TROUBLESHOOTING.md) · [Zincir kanıtları](../evidence/first-voucher.json)

Canlı koşulları her işlem öncesinde yeniden doğrula. Bu belge herhangi bir miner'ın sürekli hazır olacağını veya gelecekteki ödülü garanti etmez.
