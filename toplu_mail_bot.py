import smtplib
from email.message import EmailMessage
from getpass import getpass
import mimetypes
import os

# ================== AYARLAR ==================

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

SUBJECT = "Google Developer Group - Sponsorluk talebi"

# PDF dosyasının yolu (PY dosyasıyla aynı klasördeyse sadece dosya adını yazman yeterli)
PDF_PATH = "GDG on Campus Yaşar University - Sponsorluk Kataloğu 25-26.pdf"

# ================== MAİL METNİ ==================

BODY = """Merhaba ,

Ben Melis. Google Developer Group (GDG) On Campus Yaşar Üniversitesi topluluğunun Sponsorluk Takım Üyesi olarak sizinle iletişime geçiyorum. 

28 Kasım Cuma  günü düzenleyeceğimiz etkinliğimizde, sizin gibi değerli bir markayı da aramızda görmekten büyük mutluluk duyarız. Kısaca etkinliğimizden bahsetmek gerekirse;

Türkiye’nin en büyük dış yatırımcısı ve Azerbaycan devletinin en büyük kamu kuruluşu olan SOCAR’a özel olarak düzenlenen bu etkinlikte, enerji ve teknolojinin kesiştiği noktada güçlü bir vizyon sunmayı hedefliyoruz. Etkinlik kapsamında SOCAR Operasyon Teknolojileri ekibinden dört değerli konuşmacı, şirketin yenilikçi teknolojilerini, yazılımlarını ve kurumsal dönüşümünü katılımcılarla paylaşacak. 

Etkinlik Hakkında:

Tarih: 28 / 11 / 2025

Yer: Yaşar Üniversitesi, Selçuk Yaşar Kampüsü
Kazımdirik Mah., Üniversite Cad., Ağaçlı Yol No:37-39, 35100 Bornova/İzmir

Hedef Kitle: Teknoloji meraklıları öğrenciler, akademisyenler ve sektör profesyonelleri

Tahmini Katılımcı Sayısı: 250-300 kişi arası

Etkinliğimize Neden Sponsor Olmalısınız?

Birlikte Değer Yaratma: Teknolojiye ilgi duyan gençlerle ve sektördeki yenilikçi zihinlerle markanızı buluşturarak, geleceğin profesyonelleri ile kalıcı bir bağ kurabilirsiniz.

Görünürlük ve Etkileşim: Markanızı hem etkinlik ortamında hem de dijital platformlarda doğru hedef kitleyle buluşturacak görünürlük fırsatları sunuyoruz.

Geleceğe Yatırım: Etkinliğe destek vererek, teknolojiye ilgi duyan öğrenciler ve genç profesyonellerin gelişimine doğrudan katkıda bulunabilirsiniz.

Etkinlik Programı:

1. Konuşmacı: 13:00-13:45

Ara: 13:45 - 14:00

2. Konuşmacı: 14:00-14:45

Ara: 14:45 - 15:15

3. Konuşmacı: 15:15-16:00

Ara: 16:00 - 16:15

4. Konuşmacı: 16:15-17:00

Ekte, sizlere sunabileceğimiz sponsorluk fırsatlarının detaylı yer aldığı sunumu bulabilirsiniz.
Bu etkinliğe sponsor olarak marka görünürlüğünü artırabilir, yetenekli gençlerle birebir tanışabilirsiniz.

Daha fazla bilgi almak isterseniz memnuniyetle yardımcı olurum. 

Görüşmek ve işbirliği fırsatlarını değerlendirmek için en kısa sürede dönüşünüzü beklerim.

Teşekkür eder, iyi çalışmalar dilerim.

Saygılarımla,
Melis Babacan
Sponsorluk Takım Üyesi | GDG On Campus – Yaşar Üniversitesi
+90xxxxxxxxx 
"""

# ================== PDF EKLEME FONKSİYONU ==================

def attach_file(msg: EmailMessage, filepath: str):
    if not os.path.exists(filepath):
        print(f"⚠ Ek dosya bulunamadı: {filepath}")
        return

    mime_type, _ = mimetypes.guess_type(filepath)
    if mime_type is None:
        mime_type = "application/octet-stream"

    maintype, subtype = mime_type.split("/", 1)

    with open(filepath, "rb") as f:
        file_data = f.read()
        filename = os.path.basename(filepath)

        msg.add_attachment(
            file_data,
            maintype=maintype,
            subtype=subtype,
            filename=filename
        )

# ================== MAIN ==================

def main():
    print("💬 GDG Sponsorluk Mail Botu (PDF ekli)\n")

    # Gönderen bilgiler
    sender_email = input("Gönderen mail adresin (örn: seninmailin@gmail.com): ").strip()
    print("Şifreni / App Password'ünü gir (ekranda görünmeyecek):")
    sender_password = getpass("Şifre / App Password: ")

    # Alıcı mail adresleri
    print("\nMail göndereceğin adresleri virgülle ayırarak yaz:")
    print("Örnek: info@firma1.com, iletisim@firma2.com, marketing@firma3.com")
    recipients_input = input("Alıcı mail adresleri: ").strip()

    recipients = [r.strip() for r in recipients_input.split(",") if r.strip()]

    if not recipients:
        print("❌ Hiç alıcı girmedin, çıkılıyor.")
        return

    print("\n📨 SMTP sunucusuna bağlanılıyor...")

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            print("✅ Giriş başarılı! Mailler gönderiliyor...\n")

            for to_email in recipients:
                msg = EmailMessage()
                msg["From"] = sender_email
                msg["To"] = to_email
                msg["Subject"] = SUBJECT
                msg.set_content(BODY)

                # --- BURASI YENİ: PDF'Yİ EKLİYORUZ ---
                attach_file(msg, PDF_PATH)

                try:
                    server.send_message(msg)
                    print(f"✅ Gönderildi → {to_email}")
                except Exception as e:
                    print(f"❌ Hata ({to_email}): {e}")

        print("\n🎉 Bitti! Tüm mailler gönderilmeye çalışıldı.")
    except Exception as e:
        print(f"❌ SMTP bağlantı/giriş hatası: {e}")


if __name__ == "__main__":
    main()
