from kivy.config import Config
#Config.set('graphics', 'width', '1080')
#Config.set('graphics', 'height', '1920')

# Manuel konumlandırmayı aktif et
#Config.set('graphics', 'position', 'custom')

# Sol ve Üst koordinatları belirle
# Örneğin 2. monitörünüz ana monitörün sağındaysa ve ana monitör 1920px genişliğindeyse:
#Config.set('graphics', 'left', '1920') 
#Config.set('graphics', 'top', '0')
#Config.set('graphics', 'left', '2180') 
#Config.set('graphics', 'top', '1')
#Config.set('graphics', 'window_state', 'maximized') 
#Config.set('graphics', 'fullscreen', 'auto')

#Config.set('graphics', 'width', '480')
Config.set('graphics', 'height', '640')
import time

from kivy.app import App
from kivy.lang import Builder
from pencereler import PencereYonetici





    

class Uygulama(App):
    def build(self):
        Builder.load_file('dizayn.kv')
        self.title="ÇözenGöz"
        #self.roboLabirent=CozenGoz()
        #return self.roboLabirent
        self.pencereYonetici=PencereYonetici()
        return self.pencereYonetici

    



if __name__=="__main__":    
    Uygulama().run()