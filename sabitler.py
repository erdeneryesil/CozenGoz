# SABİT VE GLOBAL SINIFLAR

from enum import IntEnum

#IntEnum SINIFLAR

class ImajTip(IntEnum):
    GOZ_IMAJ=0
    RESEPTOR_IMAJ=1
    
class GozTip(IntEnum):
    GOZ_1=1
    GOZ_2=2
    GOZ_3=3
    GOZ_4=4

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

class PanelTip(IntEnum):
    SOL=0
    YARISMA=1   #UST,SAHA,ALT
    YARISMA_UST=2
    YARISMA_SAHA=3
    YARISMA_ALT=4
    SAG=5

    DIGER=6
#Yarışmacının yarışma durumları
class YarismaciDurumTip(IntEnum):
    TAMAMLADI=0
    YARISIYOR=1
    SIRADA=2 #bekleyen yarışmacılar içerisindeki ilk yarışacak olan
    BEKLIYOR=3

class EtiketBaslikTip(IntEnum):
    BASLIK_1=0   #en büyük başlık
    BASLIK_2=1
    BASLIK_3=2
    BASLIK_4=3
        
#SABİT DEĞERLERİ İÇEREN STATİK SINIFLAR
class SabitMetaClass(type):#sadece sabit değerleri içerecek olan statik sınıflar, bu sınıftan metaclass ile kalıtım alacak
    """Sınıf seviyesindeki özniteliklerin değiştirilmesini veya silinmesini engeller."""
    def __setattr__(cls, name, value):
        raise AttributeError(f"'{cls.__name__}' statik bir sınıftır; '{name}' sabiti değiştirilemez.")

    def __delattr__(cls, name):
        raise AttributeError(f"'{cls.__name__}' statik bir sınıftır; '{name}' sabiti silinemez.")
class RenkSabit(metaclass=SabitMetaClass):
    SEFFAF=(0,0,0,0)

    SIYAH=(0,0,0,1)
    
    BEYAZ_1=(.945, .961, .976, 1)
    BEYAZ_2=(.972, .980, .988, 1)
    BEYAZ_3=(1,1,1,1)

    GRI_1=(.059, .090, .165, 1)
    GRI_2=(.118, .161, .231, 1)
    GRI_3=(.200, .255, .333, 1)
    GRI_4=(.392, .455, .545, 1)
    GRI_5=(.580, .639, .722, 1)
    GRI_6=(.796, .835, .882, 1)

    AMBER_1=(.851, .467, .024, 1)
    AMBER_2=(.918, .702, .031, 1)
    AMBER_3=(.984, .749, .141, 1)
    
    MAVI=(.220, .741, .973, 1)
    LACIVERT=(.086, .122, .188, 1)

    TURUNCU=(.984, .573, .235, 1)

    YESIL=(.204, .827, .600, 1)
    

class AnahtarSabit(metaclass=SabitMetaClass):
    BASLANGIC="baslangic"
    BITIS="bitis"
    YOL="yol"
    RENK="renk"
    UZUNLUK_CARPAN="uzunluk_carpan"
    SAYI="sayi"

    MAKS_SAHA_GENISLIK="maks_saha_genislik"
    MAKS_SAHA_YUKSEKLIK="maks_saha_yukseklik"
    MAKS_KENARLIK_YARIM="maks_kenarlik_yarim"
    
    METIN='metin'
    METIN_RENK='metin_renk'
    ARKA_PLAN_RENK='arka_plan_renk'

    BASLIK_TIP='etiket_baslik_tip'
    YUKSEKLIK_ORAN='yukseklik_oran'
    YAZI_BOYUT_ORAN='yazi_boyut'
    IC_BOSLUK='ic_bosluk'

    SATIR="satir"
    SUTUN="sutun"
    BASLANGIC_SATIR_NUMARA="baslangic_satir_numara"
    BASLANGIC_SUTUN_NUMARA="baslangic_sutun_numara"
    BITIS_SATIR_NUMARA="bitis_satir_numara"
    BITIS_SUTUN_NUMARA="bitis_sutun_numara"
    
class AnimasyonImajSabit(metaclass=SabitMetaClass):
    EPSILON=1/120 #Epsilon Değeri (Hassas Zamanlama Payı)
    ANIMASYON_GECIKME=1/60

    DIZIN={ImajTip.RESEPTOR_IMAJ:"assets/reseptor",ImajTip.GOZ_IMAJ:"assets/goz"}
    ATLAS_DOSYA={
                    ImajTip.RESEPTOR_IMAJ:"reseptor.atlas",
                    ImajTip.GOZ_IMAJ:{GozTip.GOZ_1:"goz1.atlas",GozTip.GOZ_2:"goz2.atlas",GozTip.GOZ_3:"goz3.atlas",GozTip.GOZ_4:"goz4.atlas"}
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
                    GozTip.GOZ_1:{
                        Yon.SOL:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.ALT:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.SAG:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.UST:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]}
                    },
                    GozTip.GOZ_2:{
                        Yon.SOL:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.ALT:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.SAG:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.UST:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]}
                    },
                    GozTip.GOZ_3:{
                        Yon.SOL:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.ALT:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.SAG:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.UST:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]}
                    },
                    GozTip.GOZ_4:{
                        Yon.SOL:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.ALT:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.SAG:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]},
                        Yon.UST:{GozAksiyon.BEKLE:[],GozAksiyon.GIT:[],GozAksiyon.PATLA:[],GozAksiyon.SOLA_DON:[],GozAksiyon.SAGA_DON:[]}
                    }   
                }
            }

class HucreSabit(metaclass=SabitMetaClass):
    TIP={
        AnahtarSabit.BASLANGIC:{
            AnahtarSabit.RENK:RenkSabit.MAVI,

            AnahtarSabit.UZUNLUK_CARPAN:.15},
        AnahtarSabit.BITIS:{
            AnahtarSabit.RENK:RenkSabit.TURUNCU,
            AnahtarSabit.UZUNLUK_CARPAN:.25},
        AnahtarSabit.YOL:{
            AnahtarSabit.RENK:RenkSabit.GRI_3,
            AnahtarSabit.UZUNLUK_CARPAN:.1}
        }
class PanelSabit(metaclass=SabitMetaClass): 
    IC_BOSLUK_ORAN=50
    DIS_BOSLUK_ORAN=50
    KENARLIK_KALINLIK_ORAN=400

    ARKA_PLAN_RENK=RenkSabit.GRI_2
    GENISLIK_ORAN={PanelTip.SOL:.15,PanelTip.SAG:.15,PanelTip.YARISMA:.7}
    YUKSEKLIK_ORAN={PanelTip.YARISMA_UST:.05,PanelTip.YARISMA_SAHA:.9,PanelTip.YARISMA_ALT:.05}
    KENARLIK_RENK={PanelTip.SOL:RenkSabit.MAVI,PanelTip.SAG:RenkSabit.AMBER_3,PanelTip.YARISMA:RenkSabit.YESIL}
    
class AyiriciSabit(metaclass=SabitMetaClass):
    KENARLIK_KALINLIK_ORAN=300
    RENK=RenkSabit.GRI_3

class EkranSabit(metaclass=SabitMetaClass):

    #ekranın alabileceği maks genişlik, yükseklik değerleri
    MAKS_EKRAN_GENISLIK_YATAY=3840
    MAKS_EKRAN_YUKSEKLIK_YATAY=2160
    MAKS_EKRAN_GENISLIK_DIKEY=2160
    MAKS_EKRAN_YUKSEKLIK_DIKEY=3840
    MAKS_EKRAN_GENISLIK_KARE=3840
    MAKS_EKRAN_YUKSEKLIK_KARE=3840
        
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

        maks_saha_genislik=maks_ekran_genislik*PanelSabit.GENISLIK_ORAN[PanelTip.YARISMA]
        maks_saha_yukseklik=maks_ekran_yukseklik*PanelSabit.YUKSEKLIK_ORAN[PanelTip.YARISMA_SAHA]

        return {AnahtarSabit.MAKS_SAHA_GENISLIK:maks_saha_genislik,
            AnahtarSabit.MAKS_SAHA_YUKSEKLIK:maks_saha_yukseklik}
    
class EtiketSabit(metaclass=SabitMetaClass):
    AYAR={
        EtiketTip.BASLIK:{
            AnahtarSabit.METIN_RENK:RenkSabit.BEYAZ_1,
            AnahtarSabit.ARKA_PLAN_RENK:RenkSabit.SEFFAF,
            AnahtarSabit.YUKSEKLIK_ORAN:{EtiketBaslikTip.BASLIK_1:20,EtiketBaslikTip.BASLIK_2:20,EtiketBaslikTip.BASLIK_3:22,EtiketBaslikTip.BASLIK_4:24},
            AnahtarSabit.YAZI_BOYUT_ORAN:{EtiketBaslikTip.BASLIK_1:2.75,EtiketBaslikTip.BASLIK_2:3,EtiketBaslikTip.BASLIK_3:3.25,EtiketBaslikTip.BASLIK_4:3.5},
            AnahtarSabit.IC_BOSLUK:{EtiketBaslikTip.BASLIK_1:18,EtiketBaslikTip.BASLIK_2:15,EtiketBaslikTip.BASLIK_3:13,EtiketBaslikTip.BASLIK_4:10}},

        EtiketTip.LISTE:{
            AnahtarSabit.METIN_RENK:RenkSabit.BEYAZ_3,
            AnahtarSabit.ARKA_PLAN_RENK:RenkSabit.SEFFAF,
            AnahtarSabit.YUKSEKLIK_ORAN:25,
            AnahtarSabit.YAZI_BOYUT_ORAN:3,
            AnahtarSabit.IC_BOSLUK:24}
    }

    YARISMACI_DURUM_AYAR={
        AnahtarSabit.METIN_RENK:{
            YarismaciDurumTip.TAMAMLADI:RenkSabit.AMBER_3,
            YarismaciDurumTip.YARISIYOR:RenkSabit.YESIL,
            YarismaciDurumTip.SIRADA:RenkSabit.MAVI,
            YarismaciDurumTip.BEKLIYOR:RenkSabit.GRI_5
        },
        AnahtarSabit.METIN:{
            YarismaciDurumTip.TAMAMLADI:' [Tamamladı] ',
            YarismaciDurumTip.YARISIYOR:' [Yarışıyor] ',
            YarismaciDurumTip.SIRADA:' [Sırada] ',
            YarismaciDurumTip.BEKLIYOR:' [Bekliyor] '
        }  
    }

    SKOR_AYAR={
        AnahtarSabit.METIN_RENK:{
            MadalyaTip.ALTIN:RenkSabit.GRI_1,
            MadalyaTip.GUMUS:RenkSabit.GRI_1,
            MadalyaTip.BRONZ:RenkSabit.BEYAZ_2,
            MadalyaTip.YOK:RenkSabit.GRI_6
        },
        AnahtarSabit.ARKA_PLAN_RENK:{
            MadalyaTip.ALTIN:RenkSabit.AMBER_2,
            MadalyaTip.GUMUS:RenkSabit.GRI_6,
            MadalyaTip.BRONZ:RenkSabit.AMBER_1,
            MadalyaTip.YOK:RenkSabit.SEFFAF
        }
    }

class DugmeSabit(metaclass=SabitMetaClass):
    PASIF_RENK=RenkSabit.GRI_3

class LabirentSabit(metaclass=SabitMetaClass):
    MINIMUM_COZUM_UZUNLUGU_ORAN=.5

class LabirentImajSabit(metaclass=SabitMetaClass):
    KENARLIK_RENK=RenkSabit.GRI_4
    ARKA_PLAN_RENK=RenkSabit.LACIVERT
    
class AnaPencereSabit(metaclass=SabitMetaClass):
    RENK=RenkSabit.GRI_1
    ACIKLAMA_GOZ_GORSEL_YUKLEME="Göz görselleri yükleniyor"
    ACIKLAMA_RESEPTOR_GORSEL_YUKLEME="Reseptör görselleri yükleniyor"

class AcilirPencereSabit(metaclass=SabitMetaClass):
    PENCERE_GENISLIK_ORAN=.9            #Açılır pencerenin genişliğinin, ana pencerenin genişliğine oranı
    PENCERE_YUKSEKLIK_ORAN=.9           #Açılır pencerenin yüksekliğinin, ana pencerenin yüksekliğine oranı
    ARKA_PLAN_RENK=[.8,.8,.8,.7]

    ETIKET_BOYUT_ORAN=.05               #Etiket yazı boyutunun, açılır pencerenin genişliğine oranı
    ETIKET_RENK=[.694,.157,.157,1]      #etiketin yazı rengi

    YUKLENIYOR_GIF_DOSYA="assets/loading.gif"
    YUKLENIYOR_GIF_ANIMASYON_GECIKME=10/60
    YUKLENIYOR_GIF_GENISLIK_ORAN=PENCERE_GENISLIK_ORAN*.9

    LOGO_DOSYA="assets/logo.png"
    LOGO_GENISLIK_ORAN=1#PENCERE_GENISLIK_ORAN*1