from kivy.uix.screenmanager import ScreenManager,Screen
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.modalview import ModalView #Açılır Pencere
from kivy.uix.label import Label


import time
import threading
from kivy.clock import mainthread, Clock

from kivy.uix.boxlayout import BoxLayout
from kivy.core.window import Window

from kivy.properties import ObjectProperty

from grafik_dosya import YukleniyorGif,KaynakYukleyici,GozImaj,ReseptorImaj
from sabitler import AnaPencereSabit, AcilirPencereSabit, AtlasYuklemeBilgi,AcilirPencereTip,AcilirPencereDurum,DosyaTip,GozTip,GozAksiyon,Yon
from labirent import Yarisma
from kivy.uix.image import Image,CoreImage



class PencereYonetici(ScreenManager):
    def __init__(self,**kwargs):
        super().__init__(**kwargs)


class AcilirPencere(ModalView):
    #logo='assets/loading.gif'
    #logoOrijinalGenislik=2000
    #logoOrijinalYukseklik=2116

    #Her açılır pencere tipi için yalnızca tek bir Label nesnesi kullanılacak
    #etiketBoyutOran={'dosya yükle pencere':.05,'seviye yükle pencere':.05,'oyun başlat pencere':.15,'oyun kaybetti pencere':.15,'oyun kazandı pencere':.15}#Etiketin, yazı boyutunun pencere yüksekliğine oranı
    #etiketYazi={'dosya yükle pencere':u'DOSYALAR Y\u00dbKLEN\u00ceYOR','seviye yükle pencere':u'OYUN Y\u00dbKLEN\u00ceYOR','oyun başlat pencere':u'SEV\u00ceYE ','oyun kaybetti pencere':u'OYUN B\u00ceTT\u00ce','oyun kazandı pencere':u'TEBR\u00ceKLER'}
    
    def __init__(self,**kwargs):
        super().__init__(**kwargs)
        self.size_hint=None,None
        self.width=Window.width*AcilirPencereSabit.PENCERE_GENISLIK_ORAN
        self.height=Window.height*AcilirPencereSabit.PENCERE_YUKSEKLIK_ORAN

        self.background = ''
        self.background_color = AcilirPencereSabit.ARKA_PLAN_RENK

        self.__tip = None

        #pencerenin içeriği
        self.__yerlesim=None
        self.__logo_var=None
        self.__etiket_var=None
        self.__yukleniyor_gif_var=None

        self.__logo=None
        self.__etiket = None
        self.__yukleniyor_gif=None
        
        self.__durum = None
        self.__saat = None
        self.__dosya_tip = None
        self.__dosya_yukleme_bilgileri = None
        self.__dosya_yukleme_indis = 0
        self.__aktif_yukleyici = None  # Generator tutacak
        self.auto_dismiss = False

        

        self.bind(pos=self.boyut_ayarla, size=self.boyut_ayarla)

        
    def __dosya_yukleme_icin_ayarla(self):
        self.__yerlesim=BoxLayout(orientation='vertical')

        self.__logo_var=True
        self.__etiket_var=True
        self.__yukleniyor_gif_var=True


        self.__logo=Image(source="assets/logo.png")
        self.__logo.allow_stretch=True
        self.__logo.keep_ratio=False
        self.__logo.size_hint=None,None
        self.__logo.width=self.width
        #self.__logo.pos_hint={'x':0}
        self.__logo.pos_hint={}
        self.__logo.x=0

        #self.__logo.size_hint=None,None
        

        self.__yukleniyor_gif = YukleniyorGif(source=AcilirPencereSabit.YUKLENIYOR_GIF_DOSYA,anim_delay=AcilirPencereSabit.YUKLENIYOR_GIF_ANIMASYON_GECIKME)
        self.__yukleniyor_gif.size_hint=None,None


        self.__etiket=Label()

        self.__etiket.color = AcilirPencereSabit.ETIKET_RENK

        #self.logoBoyutAyarla()

        self.__logo_konum_boyut_ayarla()
        self.__yukleniyor_gif_konum_boyut_ayarla()
        self.__etiket_konum_boyut_ayarla()
        
        self.__yerlesim.add_widget(self.__logo)
        self.__yerlesim.add_widget(self.__yukleniyor_gif)
        self.__yerlesim.add_widget(self.__etiket)

        
        
        self.add_widget(self.__yerlesim)


        #self.__durum=AcilirPencereDurum.ACILMAYA_HAZIR
    def dosya_yukleme_baslat(self, dosya_tip, dosya_yukleme_bilgileri):
        self.__durum=AcilirPencereDurum.YUKLENIYOR
        self.__saat = Clock.schedule_interval(self.dosya_yukleme_tik_tak, 2/60)

        self.__dosya_yukleme_indis = 0
        self.__tip = AcilirPencereTip.DOSYA_YUKLEME
        self.__dosya_tip = dosya_tip
        self.__dosya_yukleme_bilgileri = dosya_yukleme_bilgileri
        self.__aktif_yukleyici = None
        

        
        self.__dosya_yukleme_icin_ayarla()
                
        
               
        

    def dosya_yukleme_tik_tak(self, dt):
        
        if self.__durum==AcilirPencereDurum.YUKLENIYOR:     
            if not self.__yukleniyor_gif.yuklendi:
                return
            else:
                self.__durum=AcilirPencereDurum.ACILMAYA_HAZIR
                   
        if self.__durum == AcilirPencereDurum.ACILMAYA_HAZIR:
            self.open()

        elif self.__durum == AcilirPencereDurum.ACIK:
            self.__durum = AcilirPencereDurum.ETIKET_ACIKLAMA_GUNCELLE
            
        elif self.__durum == AcilirPencereDurum.ETIKET_ACIKLAMA_GUNCELLE:
            if self.__dosya_yukleme_indis < len(self.__dosya_yukleme_bilgileri):
                bilgi = self.__dosya_yukleme_bilgileri[self.__dosya_yukleme_indis]
                self.__etiket.text = bilgi.get(AtlasYuklemeBilgi.ACIKLAMA)
                
                imaj_sinif = bilgi.get(AtlasYuklemeBilgi.IMAJ_SINIF)
                aksiyon_sinif = bilgi.get(AtlasYuklemeBilgi.AKSIYON_SINIF)
                tip_sinif = bilgi.get(AtlasYuklemeBilgi.TIP_SINIF)
                yon_sinif = bilgi.get(AtlasYuklemeBilgi.YON_SINIF)
                
                self.__aktif_yukleyici = KaynakYukleyici.atlas_dosya_adimli(imaj_sinif, aksiyon_sinif, tip_sinif, yon_sinif)

                self.__durum = AcilirPencereDurum.ISLEM_DEVAM_EDIYOR
            else:
                self.__durum = AcilirPencereDurum.ISLEM_BITTI
        elif self.__durum == AcilirPencereDurum.ISLEM_DEVAM_EDIYOR:
            try:
                # Tek bir UI karesinde (frame) 4 görsel karesi yükle (hız/akıcılık dengesi)
                for _ in range(4):
                    next(self.__aktif_yukleyici)
            except StopIteration:
                # Mevcut atlas dosyasının tüm kareleri bitti, bir sonrakine geç
                self.__aktif_yukleyici = None
                self.__dosya_yukleme_indis += 1
                self.__durum = AcilirPencereDurum.ETIKET_ACIKLAMA_GUNCELLE

        elif self.__durum == AcilirPencereDurum.ISLEM_BITTI:
            self.dismiss()

        elif self.__durum == AcilirPencereDurum.KAPALI:
            self.__saat.cancel()

    


    def __logo_konum_boyut_ayarla(self):
        self.__logo.width=self.width
        self.__logo.pos_hint={}
        self.__logo.x=0       

        #self.__logo.size_hint_x=1
        #self.__logo.width=self.width
        #print(self.__logo.width)
        #self.__logo.size_hint_x=AcilirPencereSabit.LOGO_GENISLIK_ORAN
        #self.__logo.width=self.width*AcilirPencereSabit.LOGO_GENISLIK_ORAN


    def __yukleniyor_gif_konum_boyut_ayarla(self):
        self.__yukleniyor_gif.width=self.width*AcilirPencereSabit.YUKLENIYOR_GIF_GENISLIK_ORAN

    def __etiket_konum_boyut_ayarla(self):
        self.__etiket.font_size=self.width*AcilirPencereSabit.ETIKET_BOYUT_ORAN
                          
    def boyut_ayarla(self,*args):
        self.size_hint=None,None
        self.width=Window.width*AcilirPencereSabit.PENCERE_GENISLIK_ORAN
        self.height=Window.height*AcilirPencereSabit.PENCERE_YUKSEKLIK_ORAN

        self.__logo_konum_boyut_ayarla()
        self.__yukleniyor_gif_konum_boyut_ayarla()
        self.__etiket_konum_boyut_ayarla()
        
    
    def on_pre_open(self):
        self.__durum=AcilirPencereDurum.ACIK
        return super().on_pre_open()

    #def on_pre_dismiss(self):
        #self.__durum=AcilirPencereDurum.KAPALI
        #return super().on_pre_dismiss()
    
    def on_dismiss(self):
        self.__durum=AcilirPencereDurum.KAPALI
        return super().on_dismiss()

class AnaPencere(Screen):
    def __init__(self,**kwargs):
        super().__init__(**kwargs)
        self.__yarisma=None #Yarışmaya argüman olarak geçirilecek olan Saha nesnesi .kv dosyasından çekileceği için __yarisma nesnesi on_kv_post olayında oluşturulacak         

    def on_kv_post(self, base_widget):
        super().on_kv_post(base_widget)
        self.__yarisma=Yarisma(self.ids.saha)
    
    def yaris_baslat_tiklama(self):
        self.__yarisma.baslat() 

    def on_enter(self, *args):
        self.__dosya_yukleme_baslat()
        
    def __dosya_yukleme_baslat(self):
        #önce dosyalar yüklensin
        goz_atlas_yukleme_bilgi={AtlasYuklemeBilgi.ACIKLAMA:AnaPencereSabit.ACIKLAMA_GOZ_GORSEL_YUKLEME,AtlasYuklemeBilgi.IMAJ_SINIF:GozImaj,AtlasYuklemeBilgi.AKSIYON_SINIF:GozAksiyon,AtlasYuklemeBilgi.TIP_SINIF:GozTip,AtlasYuklemeBilgi.YON_SINIF:Yon}
        reseptor_atlas_yukleme_bilgi={AtlasYuklemeBilgi.ACIKLAMA:AnaPencereSabit.ACIKLAMA_RESEPTOR_GORSEL_YUKLEME,AtlasYuklemeBilgi.IMAJ_SINIF:ReseptorImaj}
        atlas_dosya_bilgileri=[goz_atlas_yukleme_bilgi,reseptor_atlas_yukleme_bilgi]

        dosya_yukleme_pencere=AcilirPencere()

        #dosya yükleme penceresi kapandığında, diğer işlemler başlasın
        dosya_yukleme_pencere.dosya_yukleme_baslat(DosyaTip.ATLAS,atlas_dosya_bilgileri)


