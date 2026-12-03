# SABİT VE GLOBAL SINIFLAR

from enum import IntEnum

#IntEnum SINIFLAR

class ImajTip(IntEnum):
    GOZ_IMAJ=0
    RESEPTOR_IMAJ=1
    
class GozTip(IntEnum):
    GOZ1=1
    GOZ2=2
    GOZ3=3
    GOZ4=4

class GozAksiyon(IntEnum):
    BEKLE=0
    GIT=1
    PATLA=2
    SOLA_DON=3
    SAGA_DON=4

#reseptörler, gözün neresinde bulunabilir
class ReseptorKonum(IntEnum):#sıralama SOL,ARKA,SAG,ON olmalı. Matematiksel işlemler yapılıyor    
    SOL=0   #Yon.SOL'a tekabül ediyor
    ARKA=1  #Yon.ALT'a tekabül ediyor
    SAG=2   #Yon.SAG'a tekabül ediyor
    ON=3    #Yon.UST'a tekabül ediyor

    def __str__(self):
        return f"ReseptörKonum : {self.name}"

#Robotun önünün baktığı yön. Robotun varsayılan yönü Yon.UST 
class Yon(IntEnum):#sıralama SOL,ALT,SAG,UST olmalı. Matematiksel işlemler yapılıyor
    SOL=0
    ALT=1
    SAG=2
    UST=3

    __DONUS_ACI=90   #her dönüş 90 derece dönmesi anlamına geliyor
    __BASLANGIC=UST
    
    @staticmethod
    def baslangic():
        return Yon.__BASLANGIC
    
    @staticmethod
    def donus_aci():
        return Yon.__DONUS_ACI
    
    @staticmethod
    def sola_don(yon):
        return Yon((yon+1)%len(Yon))
    
    @staticmethod
    def saga_don(yon):
        return Yon((yon-1)%len(Yon))
    
    def __str__(self):
        return f"YÖN : {self.name}"

#Robotun yapabileceği hamleler
class Hareket(IntEnum):
    SAGA_DON=-1
    ILERI=0
    SOLA_DON=1

class DuvarDurum(IntEnum):
    KAPALI=0
    ACIK=1

class DosyaTip(IntEnum):
    ATLAS=0

class AtlasYuklemeBilgi(IntEnum):
    ACIKLAMA=0 #dosya yüklenirken, görüntülenmek istenen açıklama
    IMAJ_SINIF=1
    AKSIYON_SINIF=2
    TIP_SINIF=3
    YON_SINIF=4

class AcilirPencereTip(IntEnum):
    DOSYA_YUKLEME=0

class AcilirPencereDurum(IntEnum):
    YUKLENIYOR=0
    ACILMAYA_HAZIR=1
    ACIK=2
    ETIKET_ACIKLAMA_GUNCELLE = 3 
    ISLEM_DEVAM_EDIYOR=4
    ISLEM_BITTI=5
    KAPALI=6

class DikdortgenTip(IntEnum):#labirent ya da sahanın tipini belirlemek amacıyla kullanılıyor
    KARE=0
    YATAY=1
    DIKEY=2
    def __str__(self):
        return f"Tip : {self.name}"
    
    @staticmethod
    def belirle(genislik,yukseklik):#labirent için genislik:sütun sayısı, yukseklik=satır sayısı
        if yukseklik>genislik:
            return DikdortgenTip.DIKEY
        elif genislik>yukseklik:
            return DikdortgenTip.YATAY
        else:
            return DikdortgenTip.KARE

class HucreNokta(IntEnum):#hücrelerin sağ,sol,alt,üst kenarları ve merkez noktası. göz ve reseptörün hücre içinde konumlandırılabilmesinde kullanılıyor. sıralama SOL,ALT,SAG,UST... olmalı. Matematiksel işlemler yapılıyor
    SOL=0
    ALT=1
    SAG=2
    UST=3
    SOL_ALT=4
    SAG_ALT=5
    MERKEZ=6

    def __str__(self):
        return f"HücreNokta : {self.name}"

class EtiketTip(IntEnum):
    BASLIK=0
    LISTE=1
    YARISMACI_DURUM_LISTE=2
    SKOR_LISTE=3

class MadalyaTip(IntEnum):
    ALTIN=0
    GUMUS=1
    BRONZ=2
    YOK=3

#Yarışmacının yarışma durumları
class YarismaciDurumTip(IntEnum):
    TAMAMLADI=0
    YARISIYOR=1
    SIRADA=2 #bekleyen yarışmacılar içerisindeki ilk yarışacak olan
    BEKLIYOR=3

class EtiketBaslikTip(IntEnum):
    BASLIK1=0   #en büyük başlık
    BASLIK2=1
    BASLIK3=2
        
#SABİT DEĞERLERİ İÇEREN STATİK SINIFLAR
class SabitMetaClass(type):#sadece sabit değerleri içerecek olan statik sınıflar, bu sınıftan metaclass ile kalıtım alacak
    """Sınıf seviyesindeki özniteliklerin değiştirilmesini veya silinmesini engeller."""
    def __setattr__(cls, name, value):
        raise AttributeError(f"'{cls.__name__}' statik bir sınıftır; '{name}' sabiti değiştirilemez.")

    def __delattr__(cls, name):
        raise AttributeError(f"'{cls.__name__}' statik bir sınıftır; '{name}' sabiti silinemez.")

class ImajSabit(metaclass=SabitMetaClass):
    DIZIN={ImajTip.RESEPTOR_IMAJ:"assets/reseptor",ImajTip.GOZ_IMAJ:"assets/goz"}
    ATLAS_DOSYA={
                    ImajTip.RESEPTOR_IMAJ:"reseptor.atlas",
                    ImajTip.GOZ_IMAJ:{GozTip.GOZ1:"goz1.atlas",GozTip.GOZ2:"goz2.atlas",GozTip.GOZ3:"goz3.atlas",GozTip.GOZ4:"goz4.atlas"}
                }
    KARE_AD={
                ImajTip.RESEPTOR_IMAJ:"reseptor-yesil-",
                ImajTip.GOZ_IMAJ:{
                    Yon.SOL:{GozAksiyon.BEKLE:"sol-bekle-",GozAksiyon.GIT:"sol-git-",GozAksiyon.PATLA:"sol-patla-",GozAksiyon.SOLA_DON:"sol-sola-don-",GozAksiyon.SAGA_DON:"sol-saga-don-"},
                    Yon.ALT:{GozAksiyon.BEKLE:"alt-bekle-",GozAksiyon.GIT:"alt-git-",GozAksiyon.PATLA:"alt-patla-",GozAksiyon.SOLA_DON:"alt-sola-don-",GozAksiyon.SAGA_DON:"alt-saga-don-"},
                    Yon.SAG:{GozAksiyon.BEKLE:"sag-bekle-",GozAksiyon.GIT:"sag-git-",GozAksiyon.PATLA:"sag-patla-",GozAksiyon.SOLA_DON:"sag-sola-don-",GozAksiyon.SAGA_DON:"sag-saga-don-"},
                    Yon.UST:{GozAksiyon.BEKLE:"ust-bekle-",GozAksiyon.GIT:"ust-git-",GozAksiyon.PATLA:"ust-patla-",GozAksiyon.SOLA_DON:"ust-sola-don-",GozAksiyon.SAGA_DON:"ust-saga-don-"},
                }
            }
    KARE_SAYISI={
                ImajTip.RESEPTOR_IMAJ:8,
                ImajTip.GOZ_IMAJ:{#animasyonların içerdiği resim sayısı.
                    Yon.SOL:{GozAksiyon.BEKLE:20,GozAksiyon.GIT:6,GozAksiyon.PATLA:11,GozAksiyon.SOLA_DON:11,GozAksiyon.SAGA_DON:11},
                    Yon.ALT:{GozAksiyon.BEKLE:20,GozAksiyon.GIT:6,GozAksiyon.PATLA:9,GozAksiyon.SOLA_DON:11,GozAksiyon.SAGA_DON:11},
                    Yon.SAG:{GozAksiyon.BEKLE:20,GozAksiyon.GIT:6,GozAksiyon.PATLA:11,GozAksiyon.SOLA_DON:11,GozAksiyon.SAGA_DON:11},
                    Yon.UST:{GozAksiyon.BEKLE:20,GozAksiyon.GIT:6,GozAksiyon.PATLA:9,GozAksiyon.SOLA_DON:11,GozAksiyon.SAGA_DON:11}
                }
            }
    GECIKME={
                ImajTip.RESEPTOR_IMAJ:1/60,
                ImajTip.GOZ_IMAJ:{GozAksiyon.BEKLE:2/60,GozAksiyon.GIT:2/60,GozAksiyon.PATLA:2/60,GozAksiyon.SOLA_DON:2/60,GozAksiyon.SAGA_DON:2/60}#minimum değer 3/60. Bunun altında bir değer verme
            }
    ORIJINAL_BOYUT={ImajTip.RESEPTOR_IMAJ:340,ImajTip.GOZ_IMAJ:{'patla':563,'yaris':293}}#genişlik,yükseklik aynı
    BOYUT_ORAN={ImajTip.RESEPTOR_IMAJ:1,ImajTip.GOZ_IMAJ:1}#hücre genişliğine oranı
    ANIMASYON_TEKRAR={
                ImajTip.RESEPTOR_IMAJ:1,
                ImajTip.GOZ_IMAJ:{GozAksiyon.BEKLE:1,GozAksiyon.GIT:3,GozAksiyon.PATLA:1,GozAksiyon.SOLA_DON:1,GozAksiyon.SAGA_DON:1}
    } # Animasyon kaç kere çalışacak
    
    BOS_KARE={
                ImajTip.RESEPTOR_IMAJ:[],
                ImajTip.GOZ_IMAJ:{#animasyonların içerdiği görseller. Yukle.atlas_dosya metodunda yüklenecek
                    GozTip.GOZ1:{
                        Yon.SOL:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.ALT:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.SAG:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.UST:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]}
                    },
                    GozTip.GOZ2:{
                        Yon.SOL:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.ALT:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.SAG:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.UST:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]}
                    },
                    GozTip.GOZ3:{
                        Yon.SOL:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.ALT:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.SAG:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.UST:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]}
                    },
                    GozTip.GOZ4:{
                        Yon.SOL:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.ALT:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.SAG:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.UST:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]}
                    }   
                }
            }

class HucreSabit(metaclass=SabitMetaClass):
    TIP_BASLANGIC_ANAHTAR="baslangic"
    TIP_BITIS_ANAHTAR="bitis"
    TIP_YOL_ANAHTAR="yol"
    TIP_RENK_ANAHTAR="renk"
    TIP_UZUNLUK_CARPAN_ANAHTAR="uzunluk_carpan"
    SAYI_ANAHTAR="sayi"
    TIP={
        TIP_BASLANGIC_ANAHTAR:{
            TIP_RENK_ANAHTAR:(56/255, 189/255, 248/255,1),
            TIP_UZUNLUK_CARPAN_ANAHTAR:.15},
        TIP_BITIS_ANAHTAR:{
            TIP_RENK_ANAHTAR:(245/255, 158/255, 11/255,1),
            TIP_UZUNLUK_CARPAN_ANAHTAR:.15},
        TIP_YOL_ANAHTAR:{
            TIP_RENK_ANAHTAR:(51/255, 65/255, 85/255,1),
            TIP_UZUNLUK_CARPAN_ANAHTAR:.1}
        }

class EkranSabit(metaclass=SabitMetaClass):

    MAKS_SAHA_GENISLIK_ANAHTAR="MAKS_SAHA_GENISLIK"
    MAKS_SAHA_YUKSEKLIK_ANAHTAR="MAKS_SAHA_YUKSEKLIK"
    MAKS_KENARLIK_YARIM_ANAHTAR="MAKS_KENARLIK_YARIM"
    
    #ekranın alabileceği maks genişlik, yükseklik değerleri
    MAKS_EKRAN_GENISLIK_YATAY=3840
    MAKS_EKRAN_YUKSEKLIK_YATAY=2160
    MAKS_EKRAN_GENISLIK_DIKEY=2160
    MAKS_EKRAN_YUKSEKLIK_DIKEY=3840
    MAKS_EKRAN_GENISLIK_KARE=3840
    MAKS_EKRAN_YUKSEKLIK_KARE=3840
        
    #PANEL_SOL, PANEL_SAG, PANEL_ALT, PANEL_UST, PANEL_YARISMA     
    PANEL_IC_BOSLUK_ORAN=50
    PANEL_DIS_BOSLUK_ORAN=50
    PANEL_KENARLIK_KALINLIK_ORAN=400

    #solPanel,yarismaPanel,sagPanel genişlik oranları
    PANEL_SOL_GENISLIK_ORAN=.15
    PANEL_YARISMA_GENISLIK_ORAN=.7 #aynı zamanda, sahanın; ekran genişliğine oranı.
    PANEL_SAG_GENISLIK_ORAN=.15

    #yarışma panelinde; sahanın altında ve üstünde alan bırakıldı
    PANEL_YARISMA_YUKSEKLIK_ORAN=.8
    PANEL_UST_YUKSEKLIK_ORAN=.1
    PANEL_ALT_YUKSEKLIK_ORAN=.1

    #panel renk ayarları
    PANEL_SOL_KENARLIK_RENK=(.118,.565,1,1)
    PANEL_SOL_AYIRICI_RENK=(.118,.565,1,.1)
    PANEL_SOL_ARKA_PLAN_RENK=(.2,.2,.2,.3)

    
    PANEL_SAG_KENARLIK_RENK=(1,.6,0,1)
    PANEL_SAG_AYIRICI_RENK=(1,.6,0,1)
    PANEL_SAG_ARKA_PLAN_RENK=(.2,.2,.2,.3)
    
    PANEL_SAG_ARKA_PLAN_RENK=(.2,.2,.2,.3)

    PANEL_ALT_KENARLIK_RENK=(.157,.843,.235,.5)
    PANEL_ALT_ARKA_PLAN_RENK=(.2,.2,.2,.3)
    PANEL_UST_KENARLIK_RENK=(.157,.843,.235,.5)
    PANEL_UST_ARKA_PLAN_RENK=(.2,.2,.2,.3)
    PANEL_YARISMA_KENARLIK_RENK=(.157,.843,.235,1)
    PANEL_YARISMA_ARKA_PLAN_RENK=(.2,.2,.2,.3)

    #etiket ayarları
    METIN_ANAHTAR='metin'
    METIN_RENK_ANAHTAR='metin_renk'
    ARKA_PLAN_RENK_ANAHTAR='arka_plan_renk'

    ETIKET_BASLIK_TIP_ANAHTAR='etiket_baslik_tip'
    ETIKET_YUKSEKLIK_ORAN_ANAHTAR='yukseklik_oran'
    ETIKET_YAZI_BOYUT_ORAN_ANAHTAR='yazi_boyut'
    ETIKET_IC_BOSLUK_ANAHTAR='ic_bosluk'


    ETIKET_AYAR={
        EtiketTip.BASLIK:{
        ETIKET_YUKSEKLIK_ORAN_ANAHTAR:{EtiketBaslikTip.BASLIK1:20,EtiketBaslikTip.BASLIK2:22,EtiketBaslikTip.BASLIK3:24},
        ETIKET_YAZI_BOYUT_ORAN_ANAHTAR:{EtiketBaslikTip.BASLIK1:3,EtiketBaslikTip.BASLIK2:3.25,EtiketBaslikTip.BASLIK3:3.5},
        ETIKET_IC_BOSLUK_ANAHTAR:{EtiketBaslikTip.BASLIK1:15,EtiketBaslikTip.BASLIK2:13,EtiketBaslikTip.BASLIK3:10}},

        EtiketTip.LISTE:{ETIKET_YUKSEKLIK_ORAN_ANAHTAR:25,ETIKET_YAZI_BOYUT_ORAN_ANAHTAR:3,ETIKET_IC_BOSLUK_ANAHTAR:24}
    }

    
    ETIKET_YARISMACI_DURUM_AYAR={
        METIN_RENK_ANAHTAR:{
            YarismaciDurumTip.TAMAMLADI:(1,.6,0,1),
            YarismaciDurumTip.YARISIYOR:(.157,.843,.235,1),
            YarismaciDurumTip.SIRADA:(.118,.565,1,1),
            YarismaciDurumTip.BEKLIYOR:(.059,.283,.5,1)
        },
        METIN_ANAHTAR:{
            YarismaciDurumTip.TAMAMLADI:' [Tamamladı] ',
            YarismaciDurumTip.YARISIYOR:' [Yarışıyor] ',
            YarismaciDurumTip.SIRADA:' [Sırada] ',
            YarismaciDurumTip.BEKLIYOR:' [Bekliyor] '
        }  
    }

    ETIKET_SKOR_AYAR={
        METIN_RENK_ANAHTAR:{
            MadalyaTip.ALTIN:(0,0,0,1),
            MadalyaTip.GUMUS:(0,0,0,1),
            MadalyaTip.BRONZ:(0,0,0,1),
            MadalyaTip.YOK:(1,1,1,1)
        },
        ARKA_PLAN_RENK_ANAHTAR:{
            MadalyaTip.ALTIN:(.937, .794, .015,1),
            MadalyaTip.GUMUS:(.769,.769,.769,1),
            MadalyaTip.BRONZ:(.804, .498, .196,1),
            MadalyaTip.YOK:(0,0,0,0)
        }
    }






    #labirent çizimi ile alakalı değerler
    LABIRENT_KENARLIK_YARIM_ORAN=10

    #labirent görseli için : alt-üst(2+2), sol-sağ(2+2) taraflardan kenarlık kalınlığının 2 katı kadar küçültme yapılacak
    RENDER_KUCULTME_CARPAN=2




    @staticmethod
    def maks_saha_boyut(labirent_tip):#sahanın maks w-h, kenarlık kalınlık maks değerleri döndürür
        match labirent_tip:
            case DikdortgenTip.YATAY:
                maks_ekran_genislik=EkranSabit.MAKS_EKRAN_GENISLIK_YATAY
                maks_ekran_yukseklik=EkranSabit.MAKS_EKRAN_YUKSEKLIK_YATAY
            case DikdortgenTip.DIKEY:
                maks_ekran_genislik=EkranSabit.MAKS_EKRAN_GENISLIK_DIKEY
                maks_ekran_yukseklik=EkranSabit.MAKS_EKRAN_YUKSEKLIK_DIKEY
            case DikdortgenTip.KARE:
                maks_ekran_genislik=EkranSabit.MAKS_EKRAN_GENISLIK_KARE
                maks_ekran_yukseklik=EkranSabit.MAKS_EKRAN_YUKSEKLIK_KARE

        
        maks_saha_genislik=maks_ekran_genislik*EkranSabit.PANEL_YARISMA_GENISLIK_ORAN
        maks_saha_yukseklik=maks_ekran_yukseklik*EkranSabit.PANEL_YARISMA_YUKSEKLIK_ORAN

        return {EkranSabit.MAKS_SAHA_GENISLIK_ANAHTAR:maks_saha_genislik,
            EkranSabit.MAKS_SAHA_YUKSEKLIK_ANAHTAR:maks_saha_yukseklik}
    

class LabirentSabit(metaclass=SabitMetaClass):
    KENARLIK_RENK=(148/255, 163/255, 184/255,1)
    MINIMUM_COZUM_UZUNLUGU_ORAN=0.5
    SATIR_ANAHTAR="SATIR"
    SUTUN_ANAHTAR="SUTUN"
    BASLANGIC_SATIR_NUMARA_ANAHTAR="BASLANGIC_SATIR_NUMARA"
    BASLANGIC_SUTUN_NUMARA_ANAHTAR="BASLANGIC_SUTUN_NUMARA"
    BITIS_SATIR_NUMARA_ANAHTAR="BITIS_SATIR_NUMARA"
    BITIS_SUTUN_NUMARA_ANAHTAR="BITIS_SUTUN_NUMARA"

#Yarışmadaki animasyona ilişkin sabit değerler
class AnimasyonSabit(metaclass=SabitMetaClass):
    # Epsilon Değeri (Hassas Zamanlama Payı)
    EPSILON=1/120

    ANIMASYON_GECIKME=1/60
    GERI_SAYIM_GECIKME=1

class AnaPencereSabit(metaclass=SabitMetaClass):
    RENK=(15/255, 23/255, 42/255,1)
    ACIKLAMA_GOZ_GORSEL_YUKLEME="Göz görselleri yükleniyor"
    ACIKLAMA_RESEPTOR_GORSEL_YUKLEME="Reseptör görselleri yükleniyor"


class AcilirPencereSabit(metaclass=SabitMetaClass):
    PENCERE_GENISLIK_ORAN=.9     #Açılır pencerenin genişliğinin, ana pencerenin genişliğine oranı
    PENCERE_YUKSEKLIK_ORAN=.9    #Açılır pencerenin yüksekliğinin, ana pencerenin yüksekliğine oranı
    ETIKET_BOYUT_ORAN=.03         #Etiket yazı boyutunun, açılır pencerenin genişliğine oranı
    ETIKET_RENK=[.694,.157,.157,1]       #etiketin yazı rengi
    ARKAPLAN_RENK=[.8,.8,.8,.7]