# Poker Night at the Inventory — Türkçe yama

Pilot aşama: arayüz çevrildi, font Türkçe harfleri destekleyecek şekilde yamandı,
tek dosyalık kurulabilir arşiv üretildi.

## Kurulum

Yönetici PowerShell'de:

    .\kur.ps1

Oyunun kendi dosyalarına dokunulmaz; `Pack\` klasörüne tek bir yeni arşiv eklenir
(`5_CelebrityPoker_pc_tr.ttarch`). Geri almak için `.\kaldir.ps1`.

## Klasörler

| Klasör | İçerik |
|---|---|
| `tools/` | Çözümleyiciler ve ttarchext |
| `extract/landb` | Oyundan çıkarılmış 30 orijinal metin dosyası |
| `extract/font` | Oyundan çıkarılmış 13 orijinal font |
| `work/` | `ui_kaynak.json` (kaynak metinler), `ui_tr.json` (çeviri) |
| `build/` | Yamalı dosyalar ve kurulabilir arşiv |

## Nasıl çalışıyor

**Metin.** Diyaloglar `.landb` dosyalarında. Format tersine mühendislikle çözüldü:
`ERTM` imzası, tip hash tablosu, sonra boyutu kendine dahil iç içe bloklar.
Her dizgi `<u32 blok=len+8><u32 len><metin>` üçlüsü. Uzunluk değişince dizginin
bloğu, onu saran dış blok ve en dıştaki container güncelleniyor.
Kodlama Windows-1252. `tools/landb.py`

**Font.** Atlaslar DXT5, saf beyaz, şekil alfa kanalında; glif indeksi = bayt değeri.
cp1252'de `Ğ ğ İ ı Ş ş` yok, bu yüzden İngilizce metinde hiç kullanılmayan altı slot
kurban edildi:

| Harf | Slot | Bayt |
|---|---|---|
| Ş ş | Š š | 0x8A 0x9A |
| Ğ ğ | Œ œ | 0x8C 0x9C |
| İ ı | Ž ž | 0x8E 0x9E |

Slotlar genişliğe göre seçildi (Ğ geniş hücre ister, İ dar). Harfler dışarıdan
getirilmedi; fontun kendi parçalarından üretildi — Ş = S + Ç'nin sedili,
Ğ = G + `o` harfinin alt yayı, İ = I + `i`'nin noktası. Böylece kalınlık ve
karakter birebir tutuyor. Atlasta yalnızca değişen 4x4 bloklar yeniden kodlanıyor,
diğer harflerde kalite kaybı yok ve dosya boyutu birebir aynı kalıyor.
`tools/fontpatch.py`

## Doğrulanmış olanlar

- 30 `.landb` dosyasında round-trip testi: değiştirmeden yaz → bayt bayt aynı
- Mutasyon testi: uzunluk değiştirip yaz → yeniden ayrıştırma temiz, 30/30
- 13 fontun 12'si yamalandı, hepsinde dosya boyutu değişmedi
- Üretilen arşiv geri çıkarıldığında 43 dosyanın tamamı birebir aynı

## Bilinen eksikler

- **`lazy_dog_36.font` yamalanmadı.** El yazısı font; atlasta glif hücreleri
  birbirine girmiş, kaynak harfi kopyalarken komşu çizim de geliyor. Orijinali
  korunuyor. Yalnızca `ui_statistics_texthandwritten` stilinde kullanılıyor;
  o ekrandaki metinlerde Türkçe'ye özgü harflerden kaçınmak yeterli çözüm.
- **Diyaloglar henüz çevrilmedi.** 2.404 benzersiz satır / ~23.000 kelime kaldı.
- `ui_menu` içinde Puzzle Agent'tan kalma ortak motor metinleri var
  (`PUZZLES SOLVED:`, `AGENT RANK:`); bu oyunda kullanılmıyor olabilir.
- Özel isimler bilerek İngilizce bırakıldı: karakter adları, TF2 eşya adları
  (`The Iron Curtain` vb.) ve oyuncuya verilen şakalı poker takma adları.

## Çeviri kuralları

- Sansür yok. Küfür ve argo olduğu gibi çevriliyor.
- Diyaloglardaki `{happy1}`, `{sarcastic1}` gibi ruh hali etiketleri **aynen korunmalı** —
  yüz ifadesini ve animasyonu tetikliyorlar.
- Poker terimleri: kent, renk, kare, full, körler, pot. `All In`, `Flop`,
  `Turn`, `River` Türkçe'de de aynen kullanıldığı için korundu.
