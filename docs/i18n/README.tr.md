# Firefox AI Agent
### Yapay zekâ destekli tarayıcı görüntü alanı analiz aracı

<p align="center">
  🌐 <strong>Diller</strong>
</p>

<p align="center">
  <a href="../../README.md">English</a> |
  <a href="README.ar.md">العربية</a> |
  <a href="README.cs.md">Čeština</a> |
  <a href="README.de.md">Deutsch</a> |
  <a href="README.es.md">Español</a> |
  <a href="README.fr.md">Français</a> |
  <a href="README.hi.md">हिन्दी</a> |
  <a href="README.id.md">Bahasa Indonesia</a> |
  <a href="README.it.md">Italiano</a> |
  <a href="README.ja.md">日本語</a>
  <br>
  <a href="README.ko.md">한국어</a> |
  <a href="README.nl.md">Nederlands</a> |
  <a href="README.pl.md">Polski</a> |
  <a href="README.pt.md">Português</a> |
  <a href="README.ru.md">Русский</a> |
  <a href="README.sv.md">Svenska</a> |
  <strong>Türkçe</strong> |
  <a href="README.uk.md">Українська</a> |
  <a href="README.zh-CN.md">简体中文</a> |
  <a href="README.zh-TW.md">繁體中文</a>
</p>

---

Firefox tarayıcısının görüntü alanını (viewport) yakalayan ve ekranda görüntülenen içeriği analiz ederek bağlama uygun yanıtlar sağlamak için OpenAI'ın görüntü analiz yeteneklerini kullanan, Python tabanlı hafif bir yapay zekâ ajanıdır.

Uygulama, kullanıcıların yapılandırılabilir bir klavye kısayoluna basarak tarayıcıda görünen içeriği analiz etmelerini sağlar. Uygulamanın davranışı özelleştirilebilir bir istem (prompt) aracılığıyla kontrol edilir. Böylece uygulama kodunda herhangi bir değişiklik yapılmadan farklı amaçlarla kullanılabilir.

Proje **foxagent** adıyla sunulmaktadır.

---

## 1. Giriş

Firefox AI Agent, ekran görüntüsü alma işlevini yapay zekâ destekli görüntü analiziyle birleştiren bir masaüstü uygulamasıdır.

Uygulama, tarayıcıdaki sayfanın iç yapısıyla doğrudan etkileşime girmez. Bunun yerine, görünür Firefox penceresinin ekran görüntüsünü alır ve elde edilen görüntüyü yapılandırılabilir bir görüntü analiz istemcisine gönderir.

Yapay zekâ modeli, ekran görüntüsünü `config.json` dosyasında tanımlanan talimatlara göre analiz eder.

Uygulama, yapay zekâ destekli bir analiz aracıdır; otonom bir tarayıcı otomasyon sistemi değildir.

Web sitelerinde bağımsız olarak gezinmez, sayfa öğelerine tıklamaz, formları doldurmaz veya tarayıcıda herhangi bir işlem gerçekleştirmez.

## 2. Özellikler

- Firefox tarayıcısının görünür görüntü alanının yakalanması.
- OpenAI'ın görüntü analiz yetenekleri kullanılarak ekran görüntülerinin analiz edilmesi.
- Uygulama kodunu değiştirmeden yapılandırılabilen yapay zekâ istemleri.
- Yapılandırılabilir ekran görüntüsü kayıt yolu.
- Yapılandırılabilir klavye kısayolları.
- Üç farklı görüntü analiz istemcisi uygulaması: OpenAI, Mock ve Manual.
- Tek bir uygulama oturumu sırasında birden fazla analizin art arda gerçekleştirilmesi.
- Eş zamanlı analiz isteklerinin yürütülmesine karşı koruma.
- Ekran görüntülerinin yerel olarak saklanması.
- Soyut VisionClient arayüzüne dayalı modüler mimari.
- Birim testleri ve entegrasyon testleri.

### Desteklenen görüntü analiz istemcileri

| İstemci | Açıklama |
|---|---|
| `openai` | OpenAI API'sini kullanarak gerçek görüntü analizi gerçekleştirir. |
| `mock` | Uygulamanın test edilmesi amacıyla yapay zekâ yanıtlarını simüle eder. |
| `manual` | Kullanıcı tarafından tanımlanan özel bir analiz işlevinin uygulanması için bir genişletme noktası sağlar. |

## 3. Gereksinimler

### Desteklenen platformlar

- İşletim sistemi: Windows 10 / Windows 11.
- Tarayıcı: Mozilla Firefox.
- Python: 3.12 veya daha yeni bir sürüm.
- PowerShell: Uygulamanın kurulumu ve çalıştırılması için gereklidir.

Uygulama şu anda yalnızca Windows ve Mozilla Firefox'u desteklemektedir.

### Python kurulumu

1. Python kurulum programını resmî web sitesinden indirin:

   https://www.python.org/downloads/windows/

2. Kurulum programını çalıştırın.
3. Python'u PATH ortam değişkenine ekleme seçeneğini etkinleştirin.
4. Python Launcher'ın kurulu olduğundan emin olun.
5. PowerShell'de kurulumu doğrulayın:

```powershell
py --version
```

Komut, Python 3.12 veya daha yeni bir sürümü göstermelidir.

## 4. Kurulum

### 4.1. Depoyu klonlama

```powershell
git clone https://github.com/spamaa/firefox-agentai.git
cd firefox-agentai
```

### 4.2. Bağımlılıkları yükleme

Uygulama, sistem genelinde kurulu olan Python'u kullanır. Sanal ortam gerektirmez.

Projenin bağımlılıkları `requirements.txt` dosyasında listelenmiştir.

Bağımlılıkları aşağıdaki komutu kullanarak yükleyin:

```powershell
py -m pip install -r requirements.txt
```

Gerekli Python paketleri şunlardır:

- `pywin32`
- `mss`
- `Pillow`
- `psutil`
- `pywinauto`
- `openai`

Gerekli bir kütüphane eksikse sistem genelindeki Python paket yöneticisini kullanarak yükleyin:

```powershell
py -m pip install package_name
```

**Önemli:** Yukarıdaki komutlar paketleri sanal bir ortama değil, sistem genelindeki Python ortamına yükler.

## 5. OpenAI yapılandırması

OpenAI görüntü analiz istemcisini kullanmak için bir OpenAI API anahtarına ihtiyacınız vardır.

### 5.1. API anahtarı alma

1. OpenAI API platformunu açın:

   https://platform.openai.com/

2. Hesabınızda oturum açın.
3. "API Keys" bölümüne gidin.
4. Yeni bir API anahtarı oluşturun.
5. Anahtarı kopyalayın ve güvenli bir yerde saklayın.

### 5.2. API anahtarını yapılandırma

Uygulama, API anahtarını `OPENAI_API_KEY` ortam değişkeninden okur.

Geçerli PowerShell oturumu için:

```powershell
$env:OPENAI_API_KEY = "your-api-key"
```

Değişkeni Windows kullanıcı hesabınız için kalıcı olarak yapılandırmak üzere:

```powershell
setx OPENAI_API_KEY "your-api-key"
```

`setx` komutunu kullandıktan sonra yeni bir PowerShell penceresi açın.

**Güvenlik uyarısı:**

- Gerçek API anahtarınızı asla `config.json` dosyasına eklemeyin.
- API anahtarlarını asla GitHub'a gönderilen commit'lere dahil etmeyin.
- API anahtarınızı asla herkese açık olarak paylaşmayın.
- Ekran görüntülerine veya belgelere gerçek API anahtarlarını dahil etmeyin.

### 5.3. API faturalandırması ve model seçimi

ChatGPT aboneliği, OpenAI API kullanımını otomatik olarak kapsamaz.

API erişimi ve faturalandırması, ChatGPT aboneliklerinden ayrı olarak yönetilir.

API kullanımı, uygun şekilde yapılandırılmış bir faturalandırma hesabı ve yeterli kullanılabilir bakiye gerektirebilir.

API maliyetleri, seçilen modele ve istek sayısına bağlıdır.

`OPENAI_MODEL` ortam değişkeni, analiz için hangi modelin kullanılacağını belirler.

Örneğin:

```powershell
$env:OPENAI_MODEL = "your-supported-model"
```

Uygulama tarafından desteklenen ve görüntü analizi yeteneklerine sahip bir model kullanın.

## 6. Uygulama yapılandırması

Uygulamanın davranışı `config.json` dosyası aracılığıyla kontrol edilir.

Yapılandırma dosyası, kullanıcıların kaynak kodunu değiştirmeden analiz talimatlarını ve uygulama ayarlarını değiştirmelerine olanak tanır.

### Yapılandırma alanları

| Alan | Açıklama |
|---|---|
| `prompt` | Yapay zekâ modelinin alınan ekran görüntüsüyle ne yapması gerektiğini tanımlayan talimatlar. |
| `viewport_path` | Alınan ekran görüntüsünün kaydedildiği dosya yolu. Bu konum özelleştirilebilir. |
| `vision_client` | Görüntü analiz istemcisini seçer: `manual`, `mock` veya `openai`. |
| `hotkey` | Analizi başlatmak için kullanılan yapılandırılabilir klavye kısayolu. |
| `exit_hotkey` | Uygulamayı konsoldan sonlandırmak için kullanılan yapılandırılabilir klavye kısayolu. |

### Yapılandırılabilir ekran görüntüsü kayıt konumu

`viewport_path` ayarı, Firefox'un görünür alanından alınan ekran görüntüsünün nereye kaydedileceğini belirtir.

Örneğin:

```json
"viewport_path": "captures/viewport.png"
```

`config.json` dosyası düzenlenerek farklı bir dosya yolu belirtilebilir.

Bu özellik, kullanıcıların uygulamanın kaynak kodunu değiştirmeden ekran görüntülerinin nerede saklanacağını seçmelerine olanak tanır.

### Yapılandırılabilir klavye kısayolları

Uygulamanın klavye kısayolları kaynak kodunda sabit olarak tanımlanmamıştır. Her iki kısayol da `config.json` dosyasında değiştirilebilir.

- `hotkey`, tarayıcının görünür alanının analizini başlatmak için kullanılacak kısayolu belirtir.
- `exit_hotkey`, uygulamayı sonlandırmak için kullanılacak kısayolu belirtir.

Örneğin:

```json
"hotkey": "ctrl+alt+f12",
"exit_hotkey": "ctrl+c"
```

Bunlar örnek yapılandırmada kullanılan değerlerdir. Kullanıcılar bu değerleri desteklenen diğer tuş kombinasyonlarıyla değiştirebilirler.

Yapılandırılan çıkış kısayolu, PowerShell konsolu odaktayken uygulamayı sonlandırır. Firefox'ta Ctrl+C tuş kombinasyonunun standart kopyalama işlevini geçersiz kılmaz.

### Yapılandırılabilir istemler

`prompt` alanı özellikle önemlidir.

Bu alan, analizin amacını tanımlar ve yapay zekâ modelinin yakalanan görüntüyü nasıl yorumlaması gerektiğini belirler.

Kullanıcılar, uygulamayı farklı görevlere uyarlamak için istemi özelleştirebilirler.

Örneğin, ajan aşağıdaki görevleri gerçekleştirmek üzere yapılandırılabilir:

- Teknik mülakat sorularını analiz etmek.
- İş görüşmesi sorularını yanıtlamak.
- Tarayıcıda görüntülenen kaynak kodunu açıklamak.
- Derleyici hatalarını ve tanılama mesajlarını analiz etmek.
- Makaleleri özetlemek.
- Görünür içeriği çevirmek veya açıklamak.
- Teknik belgeleri analiz etmek.

Uygulamayı bu farklı kullanım senaryolarına uyarlamak için kaynak kodunda herhangi bir değişiklik yapılması gerekmez.

### Örnek 1: Gömülü C (Embedded C) hakkında teknik mülakat

```json
{
    "prompt": "Ekli ekran görüntüsünü analiz et.\n\nEkran görüntüsünde Gömülü C (Embedded C) hakkında bir teknik mülakat sorusu bulunmaktadır.\n\nSoruyu oku ve İngilizce, kısa ve öz bir yanıt hazırla. Yanıtın okunması 2 dakikadan fazla sürmemelidir.\n\nSoruyu çevirme. Gerçek bir iş görüşmesinde yanıt veriyormuş gibi doğrudan bir yanıt ver.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

### Örnek 2: Lehçe yanıtlar içeren genel iş görüşmesi soruları

```json
{
    "prompt": "Ekli ekran görüntüsünü analiz et.\n\nEkran görüntüsünde bir iş görüşmesi sorusu bulunmaktadır.\n\nSoruyu oku ve Lehçe, kısa ve öz bir yanıt hazırla. Yanıtın okunması 2 dakikadan fazla sürmemelidir.\n\nSoruyu çevirme. Gerçek bir iş görüşmesinde yanıt veriyormuş gibi doğrudan bir yanıt ver.",
    "viewport_path": "captures/viewport.png",
    "vision_client": "openai",
    "hotkey": "ctrl+alt+f12",
    "exit_hotkey": "ctrl+c"
}
```

İstemler Türkçe olarak yazılmıştır ancak modele belirtilen herhangi bir dilde yanıt vermesi için talimat verebilirler.

**Önemli:** `config.json` dosyası serbestçe değiştirilebilir. FoxAgent Shareware License hükümleri uyarınca bu yapılandırma dosyasında yapılan değişiklikler kaynak kodu değişikliği olarak kabul edilmez.

## 7. Kullanım

### 7.1. Firefox'u hazırlama

Örnek HTML sayfaları aşağıdaki dizinde bulunmaktadır:

```text
sample_questions/
```

Örneklerden biri:

```text
sample_questions/embedded_c_test_02.html
```

Analizi başlatmadan önce aşağıdaki koşulların sağlandığından emin olun:

1. Firefox penceresinde yalnızca bir sekme açık olmalıdır: analiz edilecek sayfa.
2. Firefox penceresinin tamamı ekranda görünür olmalıdır.
3. Başka hiçbir pencere Firefox penceresinin herhangi bir bölümünü kapatmamalıdır.
4. Firefox penceresi etkin olmalı ve klavye odağı bu pencerede bulunmalıdır.
5. Tüm analiz süreci boyunca odak Firefox penceresinde kalmalıdır.

**Önemli:**

- Yapılandırılan analiz kısayoluna, klavye odağı PowerShell konsolundayken değil, analiz edilecek Firefox penceresindeyken basın.
- Analiz sırasında başka bir uygulamaya veya pencereye geçmeyin.
- Ekran görüntüsü alınırken Firefox penceresini simge durumuna küçültmeyin veya başka bir pencereyle kapatmayın.

Birden fazla Firefox penceresi açıksa analiz kısayoluna basmadan önce analiz etmek istediğiniz sayfayı içeren pencereyi etkinleştirin.

### 7.2. Uygulamayı başlatma

Projenin kök dizininden aşağıdaki komutu çalıştırın:

```powershell
py .\src\main.py
```

Uygulama, lisans bilgilerini ve başlangıç mesajlarını PowerShell konsolunda görüntüler.

### 7.3. Analiz başlatma

`config.json` dosyasının `hotkey` alanında yapılandırılan klavye kısayoluna basın.

Örnek yapılandırmada aşağıdaki kısayol kullanılmaktadır:

```text
Ctrl + Alt + F12
```

Uygulama aşağıdaki işlemleri gerçekleştirecektir:

1. Etkin Firefox penceresini belirler.
2. Tarayıcının görüntü alanını belirler.
3. Görünür alanın ekran görüntüsünü alır.
4. Ekran görüntüsünü `viewport_path` ile belirtilen konuma kaydeder.
5. Ekran görüntüsünü yapılandırılmış görüntü analiz istemcisine gönderir.
6. Alınan yanıtı konsolda görüntüler.

### 7.4. Birden fazla analiz gerçekleştirme

Tek bir uygulama oturumu sırasında Firefox'un o anda görünür olan alanını yeniden analiz etmek için yapılandırılmış analiz kısayoluna birden fazla kez basabilirsiniz.

Her istekte mevcut görüntü alanının ekran görüntüsü alınır ve yapılandırılmış yapay zekâ modeline gönderilir.

Analizler sıralı olarak gerçekleştirilir.

Uygulama aynı anda birden fazla analiz isteğini yürütmez.

Önceki analiz hâlâ devam ediyorsa analiz kısayoluna tekrar basılması dikkate alınmaz ve aşağıdaki mesaj görüntülenir:

```text
Analysis already running. Hotkey ignored.
```

Önceki analiz tamamlandıktan sonra kısayol yeniden kullanılabilir.

### 7.5. Klavye kısayolları

Klavye kısayolları `config.json` dosyası aracılığıyla yapılandırılabilir.

| Yapılandırma alanı | Örnek değer | İşlem |
|---|---|---|
| `hotkey` | `Ctrl+Alt+F12` | Tarayıcının görünür alanı için yeni bir analiz başlatır. |
| `exit_hotkey` | `Ctrl+C` | Uygulamayı sonlandırır. |

Yukarıda gösterilen değerler, sağlanan yapılandırmadan alınmış örneklerdir. Bunlar uygulamanın sabit kısayolları değildir.

**Önemli:** Yapılandırılan çıkış kısayolu, PowerShell konsolu odaktayken uygulamayı sonlandırır. Ctrl+C, Firefox'taki standart kopyalama işlevini korur.

## 8. Örnek sorular

`sample_questions/` dizini, uygulamanın yeteneklerini göstermek ve test etmek amacıyla hazırlanmış örnek HTML sayfaları içerir.

Bu sayfalar Firefox'ta açılabilir ve yapılandırılan yapay zekâ istemi kullanılarak analiz edilebilir.

Örnek:

```text
sample_questions/
    embedded_c_test_02.html
```

Örnekler yalnızca Gömülü C ile sınırlı değildir. Firefox'un görüntü alanında açık ve okunaklı bir şekilde görüntülenebilen her türlü içerik potansiyel olarak analiz edilebilir.

## 9. Hata yönetimi ve sorun giderme

Uygulama, yaygın çalışma sorunları için hata yönetimi mekanizmaları içerir.

Aşağıdaki tabloda bazı tipik sorunlar açıklanmaktadır.

| Sorun | Olası neden | Önerilen çözüm |
|---|---|---|
| `OPENAI_API_KEY is not set` | API anahtarına ait ortam değişkeni tanımlanmamış. | PowerShell'de `OPENAI_API_KEY` ortam değişkenini yapılandırın. |
| `401 Incorrect API key` | API anahtarı geçersiz, süresi dolmuş veya hatalı. | Yeni bir API anahtarı oluşturun ve ortam değişkenini güncelleyin. |
| Analiz yanıtı alınamıyor | Yapılandırma sorunu veya API iletişim hatası. | Ortam değişkenlerini, API yapılandırmasını ve ağ bağlantısını kontrol edin. |
| Firefox penceresi bulunamadı | Firefox çalışmıyor veya penceresi algılanamıyor. | Firefox'u başlatın ve tekrar deneyin. |
| Görüntü alanı belirlenemiyor | Firefox penceresinin konumu ve boyutları belirlenemedi. | Firefox penceresinin durumunu ve görünürlüğünü kontrol edin. |
| Geçersiz yapılandırma | `config.json` dosyasında hatalı veya eksik değerler bulunuyor. | JSON söz dizimini ve yapılandırma alanlarını kontrol edin. |
| `Analysis already running. Hotkey ignored.` | Önceki analiz isteği henüz tamamlanmadı. | Mevcut analizin tamamlanmasını bekleyin. |

Gerçek API anahtarlarını asla tanılama günlüklerine, ekran görüntülerine veya herkese açık olarak paylaşılan raporlara dahil etmeyin.

## 10. Mimari

Uygulama, her bileşenin sorumluluklarının açıkça ayrıldığı modüler bir mimariye sahiptir.

### İşlem akışı

```text
HotkeyListener
     |
     v
FirefoxDetector
     |
     v
FirefoxViewport
     |
     v
ScreenCapture
     |
     v
VisionClient
     |
     +---- ManualVisionClient
     |
     +---- MockVisionClient
     |
     +---- OpenAIVisionClient
     |
     v
Konsol çıktısı
```

### Bileşenlerin sorumlulukları

| Bileşen | Sorumluluk |
|---|---|
| `HotkeyListener` | Yapılandırılmış klavye kısayollarını algılar. |
| `FirefoxDetector` | Firefox pencerelerini belirler. |
| `FirefoxViewport` | Firefox görüntü alanının konumunu ve boyutlarını belirler. |
| `ScreenCapture` | Ekranın belirtilen bölgesinin görüntüsünü alır. |
| `VisionClient` | Görüntü analizi için soyut arayüzü tanımlar. |
| `ManualVisionClient` | Manuel analiz için bir uygulama sağlar. |
| `MockVisionClient` | Test amacıyla yanıtları simüle eder. |
| `OpenAIVisionClient` | OpenAI API'siyle iletişim kurar. |

### Genişletilebilirlik

`VisionClient` soyut bir arayüzdür.

Bu tasarım, uygulamanın diğer bileşenlerini yeniden tasarlamaya gerek kalmadan ek görüntü analiz istemcilerinin veya özel analiz işlevlerinin eklenmesine olanak tanır.

## 11. Testleri çalıştırma

Proje, uygulamanın ayrı ayrı bileşenleri için birim testleri ve OpenAI istemcisi için entegrasyon testleri içerir.

Testler, sistem genelinde kurulu olan Python kullanılarak çalıştırılır.

Tüm test paketini projenin kök dizininden çalıştırmak için:

```powershell
py -m unittest discover -s tests -v
```

`-v` seçeneği ayrıntılı çıktıyı etkinleştirerek her bir testin sonucunu görüntüler.

Sistem genelindeki Python ortamında gerekli bağımlılıkların kurulu olması gerekir.

## 12. Sınırlamalar

Uygulamanın çalışmasıyla ilgili bazı önemli sınırlamalar bulunmaktadır.

### Ekran görüntüsüne dayalı analiz

Ajan, sayfa içeriğini doğrudan Firefox'tan almak yerine ekranda görünen içeriğin görüntüsünü alır.

Aşağıdaki işlemleri gerçekleştirmez:

- Bir sayfanın HTML kaynak kodunu okuma.
- Tarayıcının DOM yapısına erişme.
- Sayfadaki gizli öğeleri alma.
- Sayfayı otomatik olarak kaydırma.
- Yakalanan görüntü alanının dışındaki içeriği analiz etme.

### Pencere görünürlüğü gereksinimleri

Analiz edilen sayfayı içeren Firefox penceresinin tamamı görünür olmalıdır.

Başka hiçbir pencere Firefox penceresini kısmen bile kapatmamalıdır.

Uygulama, ayrı olarak alınmış bir tarayıcı belgesini değil, ekranın yakalanan bölgesini analiz eder.

### Görüntünün okunabilirliği

Analiz kalitesi çeşitli faktörlere bağlıdır:

- Ekran çözünürlüğü.
- Metin boyutu.
- Görüntü kalitesi.
- İçeriğin görünürlüğü.
- Kontrast ve okunabilirlik.

Çok küçük, başka bir öğeyle örtülmüş veya görünür görüntü alanının dışında kalan içerikler doğru şekilde yorumlanamayabilir.

### Yapay zekâ yanıtlarının sınırlamaları

Yapay zekâ tarafından oluşturulan yanıtlar hatalar veya yanlış bilgiler içerebilir.

Kullanıcılar önemli teknik bilgileri bağımsız olarak doğrulamalı ve yapay zekâ tarafından oluşturulan içerikleri doğruluğu garanti edilmiş bir bilgi kaynağı olarak değerlendirmemelidir.

## 13. Gizlilik ve güvenlik

### Ekran görüntülerinin saklanması

Uygulama, alınan ekran görüntülerini yerel olarak kaydeder.

Varsayılan kayıt konumu `config.json` dosyasında belirtilmiştir:

```json
"viewport_path": "captures/viewport.png"
```

Ekran görüntüleri için farklı bir kayıt konumu belirtmek üzere `viewport_path` ayarı değiştirilebilir.

Ekran görüntüsü, Firefox'un görünür alanında bulunan her türlü bilgiyi içerebilir.

Kullanıcılar, analizi başlatmadan önce ekranda hassas veya gizli bilgilerin bulunmadığından emin olmalıdır.

### OpenAI API'sine veri aktarımı

`openai` görüntü analiz istemcisi kullanıldığında alınan ekran görüntüsü analiz edilmek üzere OpenAI API'sine gönderilir.

Bu, ekran görüntüsünde görünen bilgilerin harici bir hizmetle paylaşılabileceği anlamına gelir.

Kullanıcılar, uygulamayı gizli bilgilerle kullanmadan önce OpenAI API'si için geçerli olan veri kullanımı ve gizlilik politikalarını incelemelidir.

### API anahtarı güvenliği

OpenAI API anahtarı bir ortam değişkeninde saklanmalıdır.

API anahtarlarını asla depoya yapılan commit'lere dahil etmeyin veya yapılandırma dosyalarına eklemeyin.

### Depo yönetimi için iyi uygulamalar

Depoyu yayımlamadan önce aşağıdaki öğeleri içermediğinden emin olun:

- Gerçek API anahtarları.
- Özel ekran görüntüleri.
- Hassas yapılandırma verileri.
- Kişisel veya gizli bilgiler.

`captures/` dizini, ekran görüntülerinin yerel olarak saklanması amacıyla kullanılmaktadır. Herkese açık depolara gönderilen commit'lerde bu dizindeki özel görüntüler yer almamalıdır.

## 14. Lisans

Firefox AI Agent, **FoxAgent Shareware License, Sürüm 1.0** kapsamında dağıtılmaktadır.

Program ücretsiz yazılım (freeware) DEĞİLDİR.

Programı kurma ve kullanma hakkı, her kullanıcı ve her iş istasyonu için tek seferlik en az 1,00 ABD doları (USD) lisans ücretinin ödenmesini gerektirir.

Programın kurulduğu her bir kullanıcı hesabı için ayrı bir lisans ücreti ödenmesi gerekir.

Her fiziksel bilgisayar ve her sanal makine ayrı bir iş istasyonu olarak kabul edilir.

Programın orijinal ve değiştirilmemiş sürümünün yeniden dağıtılmasına, herhangi bir ödeme yapılmaksızın veya Yazardan önceden izin alınmaksızın izin verilir.

Kaynak kodunda değişiklik yapılması, Yazarın önceden verilmiş açık ve yazılı onayını ve ayrıca kararlaştırılan lisans ücretinin ödenmesini gerektirir.

`config.json` dosyasında değişiklik yapılmasına ek bir onay veya ödeme gerekmeksizin açıkça izin verilmektedir.

Lisans koşullarının tamamı aşağıdaki dosyada bulunmaktadır:

```text
LICENSE.md
```

### Yazar

**Grzegorz Dymek – GJP.data**

E-posta: g_dymek@o2.pl

PayPal: https://paypal.me/foxagentai

---

**Firefox AI Agent – Yapay zekâ destekli tarayıcı görüntü alanı analiz aracı**

**FoxAgent Shareware License – Sürüm 1.0**