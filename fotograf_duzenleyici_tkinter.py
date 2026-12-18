import os
import tkinter as tk
from tkinter import filedialog, messagebox

from PIL import (
    Image,
    ImageEnhance,
    ImageFilter,
    ImageOps,
    ImageDraw,
    ImageFont,
    ImageTk
)


class FotografDuzenleyici:
    def __init__(self, pencere):
        self.pencere = pencere
        self.pencere.title("Fotoğraf Düzenleme Programı")
        self.pencere.geometry("1150x850")
        self.pencere.minsize(850, 700)
        self.pencere.configure(bg="#1d2735")

        # Fotoğraf bilgileri
        self.orijinal_fotograf = None
        self.fotograf = None
        self.parlaklik_temel = None
        self.fotograf_onizleme = None
        self.dosya_yolu = ""

        # Arayüz elemanlarını oluştur
        self.arayuz_olustur()

    def arayuz_olustur(self):
        # Fotoğrafın gösterileceği çerçeve
        onizleme_cercevesi = tk.Frame(
            self.pencere,
            bg="#101923",
            bd=2,
            relief="solid"
        )
        onizleme_cercevesi.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(20, 10)
        )

        self.fotograf_etiketi = tk.Label(
            onizleme_cercevesi,
            text="Fotoğraf açmak için 'Aç' butonuna tıklayın",
            bg="#101923",
            fg="white",
            font=("Arial", 16)
        )
        self.fotograf_etiketi.pack(
            fill="both",
            expand=True
        )

        # İlk buton satırı
        ilk_satir = tk.Frame(self.pencere, bg="#1d2735")
        ilk_satir.pack(fill="x", padx=18, pady=5)

        self.buton_olustur(ilk_satir, "Aç", self.fotograf_ac)
        self.buton_olustur(ilk_satir, "Sıfırla", self.fotografi_sifirla)
        self.buton_olustur(ilk_satir, "Döndür", self.fotografi_dondur)
        self.buton_olustur(ilk_satir, "Aynala", self.fotografi_aynala)
        self.buton_olustur(ilk_satir, "Kaydet", self.fotografi_kaydet)

        # İkinci buton satırı
        ikinci_satir = tk.Frame(self.pencere, bg="#1d2735")
        ikinci_satir.pack(fill="x", padx=100, pady=5)

        self.buton_olustur(ikinci_satir, "Gri", self.gri_yap)
        self.buton_olustur(ikinci_satir, "Parlak +", self.parlaklik_artir)
        self.buton_olustur(ikinci_satir, "Karart -", self.parlaklik_azalt)
        self.buton_olustur(ikinci_satir, "Negatif", self.negatif_yap)

        # Üçüncü buton satırı
        ucuncu_satir = tk.Frame(self.pencere, bg="#1d2735")
        ucuncu_satir.pack(fill="x", padx=18, pady=5)

        self.buton_olustur(ucuncu_satir, "Eşikle", self.esikleme_yap)
        self.buton_olustur(ucuncu_satir, "Sepya", self.sepya_yap)
        self.buton_olustur(ucuncu_satir, "Bulanık", self.bulanik_yap)
        self.buton_olustur(ucuncu_satir, "Kenar", self.kenar_bul)
        self.buton_olustur(ucuncu_satir, "Keskinleştir", self.keskinlestir)

        # Filigran yazısı ve butonu
        filigran_satiri = tk.Frame(self.pencere, bg="#1d2735")
        filigran_satiri.pack(pady=10)

        self.filigran_girdisi = tk.Entry(
            filigran_satiri,
            width=27,
            font=("Arial", 13),
            bg="#101923",
            fg="white",
            insertbackground="white",
            relief="flat"
        )
        self.filigran_girdisi.insert(0, "© Adınız")
        self.filigran_girdisi.pack(
            side="left",
            padx=7,
            ipady=12
        )

        self.buton_olustur(
            filigran_satiri,
            "Damga Ekle",
            self.filigran_ekle,
            renk="#2876ad"
        )

        # Parlaklık ayarı
        parlaklik_satiri = tk.Frame(self.pencere, bg="#1d2735")
        parlaklik_satiri.pack(
            fill="x",
            padx=100,
            pady=(5, 10)
        )

        tk.Label(
            parlaklik_satiri,
            text="Parlaklık",
            bg="#1d2735",
            fg="white",
            font=("Arial", 12)
        ).pack(side="left", padx=10)

        self.parlaklik_degeri = tk.DoubleVar(value=1.0)

        self.parlaklik_cubugu = tk.Scale(
            parlaklik_satiri,
            from_=0,
            to=2,
            resolution=0.1,
            orient="horizontal",
            variable=self.parlaklik_degeri,
            command=self.parlaklik_ayarla,
            showvalue=True,
            bg="#1d2735",
            fg="white",
            troughcolor="#101923",
            highlightthickness=0,
            length=550
        )
        self.parlaklik_cubugu.pack(
            side="left",
            fill="x",
            expand=True
        )

        # Programın altındaki bilgi yazısı
        self.durum_etiketi = tk.Label(
            self.pencere,
            text="Henüz fotoğraf açılmadı.",
            bg="#1d2735",
            fg="#aebdce",
            font=("Arial", 11),
            anchor="w"
        )
        self.durum_etiketi.pack(
            fill="x",
            padx=25,
            pady=(5, 15)
        )

    def buton_olustur(self, cerceve, yazi, komut, renk="#293849"):
        buton = tk.Button(
            cerceve,
            text=yazi,
            command=komut,
            bg=renk,
            fg="white",
            activebackground="#40566d",
            activeforeground="white",
            relief="flat",
            font=("Arial", 12),
            cursor="hand2",
            padx=12,
            pady=13
        )
        buton.pack(
            side="left",
            fill="x",
            expand=True,
            padx=5
        )
        return buton

    def fotograf_var_mi(self):
        if self.fotograf is None:
            messagebox.showwarning(
                "Uyarı",
                "Önce Aç butonuna tıklayarak bir fotoğraf seçin."
            )
            return False
        return True

    def fotograf_ac(self):
        dosya = filedialog.askopenfilename(
            title="Fotoğraf seç",
            filetypes=[
                ("Fotoğraf dosyaları", "*.png *.jpg *.jpeg *.bmp *.gif"),
                ("Tüm dosyalar", "*.*")
            ]
        )

        if dosya == "":
            return

        try:
            acilan_fotograf = Image.open(dosya).convert("RGB")

            self.orijinal_fotograf = acilan_fotograf.copy()
            self.fotograf = acilan_fotograf.copy()
            self.parlaklik_temel = acilan_fotograf.copy()
            self.dosya_yolu = dosya

            self.parlaklik_degeri.set(1.0)
            self.fotografi_goster()

        except Exception as hata:
            messagebox.showerror(
                "Hata",
                "Fotoğraf açılamadı.\n" + str(hata)
            )

    def fotografi_goster(self):
        if self.fotograf is None:
            return

        # Büyük fotoğrafları pencereye sığacak şekilde küçült.
        onizleme = self.fotograf.copy()
        onizleme.thumbnail((900, 520))

        self.fotograf_onizleme = ImageTk.PhotoImage(onizleme)
        self.fotograf_etiketi.configure(
            image=self.fotograf_onizleme,
            text=""
        )

        dosya_adi = os.path.basename(self.dosya_yolu)
        bilgi = (
            f"Açıldı: {dosya_adi}   |   "
            f"{self.fotograf.width} x {self.fotograf.height} piksel"
        )
        self.durum_etiketi.configure(text=bilgi)

    def islemi_uygula(self, yeni_fotograf):
        self.fotograf = yeni_fotograf
        self.parlaklik_temel = yeni_fotograf.copy()
        self.parlaklik_degeri.set(1.0)
        self.fotografi_goster()

    def fotografi_sifirla(self):
        if not self.fotograf_var_mi():
            return

        self.fotograf = self.orijinal_fotograf.copy()
        self.parlaklik_temel = self.orijinal_fotograf.copy()
        self.parlaklik_degeri.set(1.0)
        self.fotografi_goster()

    def fotografi_dondur(self):
        if self.fotograf_var_mi():
            yeni = self.fotograf.rotate(90, expand=True)
            self.islemi_uygula(yeni)

    def fotografi_aynala(self):
        if self.fotograf_var_mi():
            yeni = ImageOps.mirror(self.fotograf)
            self.islemi_uygula(yeni)

    def gri_yap(self):
        if self.fotograf_var_mi():
            yeni = ImageOps.grayscale(self.fotograf).convert("RGB")
            self.islemi_uygula(yeni)

    def parlaklik_artir(self):
        if self.fotograf_var_mi():
            yeni = ImageEnhance.Brightness(self.fotograf).enhance(1.2)
            self.islemi_uygula(yeni)

    def parlaklik_azalt(self):
        if self.fotograf_var_mi():
            yeni = ImageEnhance.Brightness(self.fotograf).enhance(0.8)
            self.islemi_uygula(yeni)

    def negatif_yap(self):
        if self.fotograf_var_mi():
            yeni = ImageOps.invert(self.fotograf)
            self.islemi_uygula(yeni)

    def esikleme_yap(self):
        if self.fotograf_var_mi():
            gri = ImageOps.grayscale(self.fotograf)

            # 128 ve üzerindeki pikseller beyaz, altındakiler siyah olur.
            yeni = gri.point(
                lambda piksel: 255 if piksel >= 128 else 0
            ).convert("RGB")

            self.islemi_uygula(yeni)

    def sepya_yap(self):
        if self.fotograf_var_mi():
            gri = ImageOps.grayscale(self.fotograf)
            yeni = ImageOps.colorize(
                gri,
                black="#3b2416",
                white="#f5d9a6"
            ).convert("RGB")

            self.islemi_uygula(yeni)

    def bulanik_yap(self):
        if self.fotograf_var_mi():
            yeni = self.fotograf.filter(
                ImageFilter.GaussianBlur(radius=2)
            )
            self.islemi_uygula(yeni)

    def kenar_bul(self):
        if self.fotograf_var_mi():
            yeni = self.fotograf.filter(ImageFilter.FIND_EDGES)
            self.islemi_uygula(yeni)

    def keskinlestir(self):
        if self.fotograf_var_mi():
            yeni = self.fotograf.filter(ImageFilter.SHARPEN)
            self.islemi_uygula(yeni)

    def filigran_ekle(self):
        if not self.fotograf_var_mi():
            return

        yazi = self.filigran_girdisi.get().strip()

        if yazi == "":
            messagebox.showwarning(
                "Uyarı",
                "Lütfen filigran yazısını girin."
            )
            return

        yeni = self.fotograf.copy()
        cizim = ImageDraw.Draw(yeni)

        font_boyutu = max(18, yeni.width // 35)

        try:
            font = ImageFont.truetype("arial.ttf", font_boyutu)
        except OSError:
            font = ImageFont.load_default()

        # Yazıyı fotoğrafın sağ alt köşesine yerleştir.
        sinir = cizim.textbbox((0, 0), yazi, font=font)
        yazi_genisligi = sinir[2] - sinir[0]
        yazi_yuksekligi = sinir[3] - sinir[1]

        bosluk = max(12, yeni.width // 40)
        x = yeni.width - yazi_genisligi - bosluk
        y = yeni.height - yazi_yuksekligi - bosluk

        cizim.text(
            (x, y),
            yazi,
            fill="white",
            font=font,
            stroke_width=2,
            stroke_fill="black"
        )

        self.islemi_uygula(yeni)

    def parlaklik_ayarla(self, deger):
        if self.parlaklik_temel is None:
            return

        oran = float(deger)

        yeni = ImageEnhance.Brightness(
            self.parlaklik_temel
        ).enhance(oran)

        self.fotograf = yeni
        self.fotografi_goster()

    def fotografi_kaydet(self):
        if not self.fotograf_var_mi():
            return

        dosya = filedialog.asksaveasfilename(
            title="Fotoğrafı kaydet",
            defaultextension=".png",
            filetypes=[
                ("PNG dosyası", "*.png"),
                ("JPEG dosyası", "*.jpg"),
                ("BMP dosyası", "*.bmp")
            ]
        )

        if dosya == "":
            return

        try:
            self.fotograf.save(dosya)
            messagebox.showinfo(
                "Başarılı",
                "Fotoğraf başarıyla kaydedildi."
            )
        except Exception as hata:
            messagebox.showerror(
                "Kaydetme hatası",
                str(hata)
            )


# Programın başlangıç noktası
if __name__ == "__main__":
    pencere = tk.Tk()
    uygulama = FotografDuzenleyici(pencere)
    pencere.mainloop()
