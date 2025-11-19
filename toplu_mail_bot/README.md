📩 GDG Sponsorluk Mail Botu

Bu proje, GDG On Campus – Yaşar Üniversitesi topluluğu adına sponsorluk talebi göndermek için hazırlanmış bir Python otomasyon mail botudur.
Bot, sabit sponsorluk metnini ve ekli PDF kataloğunu birden fazla alıcıya tek tek, güvenli, görünmez (BCC’siz) şekilde gönderir.

🚀 Özellikler

📎 PDF ekli toplu e-posta gönderimi

👤 Her mail ayrı gönderilir (alıcılar birbirini görmez)

🔐 Google Gmail + 2FA + App Password ile uyumlu

📧 Outlook / Office365 SMTP ile App Password’süz kullanabilirsiniz

🛡 Terminalde gizli şifre girişi (getpass)

🧩 Ekstra kütüphane gerektirmez

📁 Eklenen Dosya

Gönderilen her mailin eki aşağıdaki PDF’tir:

📄 GDG on Campus Yaşar University - Sponsorluk Kataloğu 25-26.pdf
(Proje dizininde aynı isimle bulunmalıdır)

🛠 Kurulum
1. Depoyu klonla
git clone https://github.com/kullanici/gdg-sponsorluk-mail-bot
cd gdg-sponsorluk-mail-bot

2. Python ile çalıştır
python gdg_sponsorluk_mail_bot.py

▶️ Kullanım

Terminal sizi sırasıyla yönlendirir:

Gönderen mail adresi

Şifre / App Password

Virgülle ayrılmış alıcı listesi

Örnek:

Gönderen mail: melis@gmail.com
Şifre: ************
Alıcılar: info@firma1.com, iletisim@firma2.com


Bot, tüm girişlerden sonra PDF ekini maile ekleyerek tek tek mesajları gönderir.

📧 SMTP Ayarları
☑ Gmail Kullanıyorsanız

Google 2022’den beri “Less Secure Apps” özelliğini kapattığı için, SMTP ile giriş yapmak için 2FA açık olmalıdır.

Gmail SMTP ile çalışması için ŞARTLAR:

✔ 1) Google hesabında 2FA (Two-Factor Authentication) açık olmalı

Hesap → Güvenlik → "2 Adımlı Doğrulama" → Aç

✔ 2) App Password oluşturmalısınız

Şu adresten oluşturulur:
👉 https://myaccount.google.com/apppasswords

Adımlar:

“Mail” uygulamasını seç

“Cihaz” kısmında “Other” → “Python Mail Bot” yaz

Google size 16 karakterlik bir şifre verecek

Bu şifreyi terminalde şifre kısmına yapıştır

Not: Normal Gmail şifresi ile çalışmaz.

☑ Outlook / Office365 Kullanıyorsanız (Tavsiye Edilir)

App Password gerekmez, normal şifrenizle çalışır.

SMTP ayarını kodda şöyle değiştirin:

SMTP_SERVER = "smtp.office365.com"
SMTP_PORT = 587


Gönderen mail adresi:

adiniz@stu.yasar.edu.tr

📜 Gönderilen Sponsorluk Metni

Bot, tüm maillere aşağıdaki sabit yazıyı gönderir:

Merhaba ,

Ben xxxx, Google Developer Group (GDG) On Campus Yaşar Üniversitesi topluluğunun Sponsorluk Takım Üyesi olarak sizinle iletişime geçiyorum. 

28 Kasım Cuma günü düzenleyeceğimiz etkinliğimizde, sizin gibi değerli bir markayı …
Saygılarımla,
Melis Babacan
Sponsorluk Takım Üyesi | GDG On Campus – Yaşar Üniversitesi



Ayrıca maile otomatik olarak şu PDF eklenir:
📎 GDG on Campus Yaşar University - Sponsorluk Kataloğu 25-26.pdf

🔐 Güvenlik

Şifrenizi kod içine yazmayın

App Password public repolara kesinlikle yüklenmez

Terminalde şifre girişiniz gizlidir (getpass kullanılır)