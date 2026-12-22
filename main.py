from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

GOLD=(1,0.84,0,1)
WHITE=(1,1,1,1)
def gold_btn(t):
    return Button(text=t,size_hint_y=None,height=55,background_color=(0,0.6,0.3,1),color=WHITE,bold=True,font_size=17)

class Splash(Screen):
    def __init__(self,**kw):
        super().__init__(**kw)
        l=BoxLayout(orientation='vertical',padding=30,spacing=15)
        l.add_widget(Label(text='K.E IA',font_size=55,color=GOLD,bold=True))
        l.add_widget(Label(text='Takulandirani ku\nK.E IA',font_size=28,color=WHITE))
        l.add_widget(Label(text='Mphamvu ya Anzeru\nYopangidwa ndi AI',font_size=16,color=WHITE))
        b=gold_btn('Yambani Tsopano ->')
        b.bind(on_press=lambda x:setattr(self.manager,'current','home'))
        l.add_widget(b)
        l.add_widget(Label(text='Version 1.0.0 | Made in Malawi',font_size=12,color=GOLD))
        self.add_widget(l)

class Home(Screen):
    def __init__(self,**kw):
        super().__init__(**kw)
        l=BoxLayout(orientation='vertical',padding=20,spacing=12)
        l.add_widget(Label(text='K.E IA',font_size=32,color=GOLD,bold=True,size_hint_y=None,height=50))
        l.add_widget(Label(text='Takulandirani ku K.E IA',font_size=24,color=WHITE,bold=True))
        l.add_widget(Label(text='Welcome to your smart AI assistant',font_size=14,color=WHITE))
        for txt,scr in [('Chat ndi MOM','chat'),('Premium MK500 / month','premium'),('Calls & Status','calls'),('Admin Dashboard','admin')]:
            b=gold_btn(txt)
            b.bind(on_press=lambda x,s=scr:setattr(self.manager,'current',s))
            l.add_widget(b)
        l.add_widget(Label(text='Zikomo! Made in Malawi',font_size=14,color=GOLD))
        self.add_widget(l)

class Chat(Screen):
    def __init__(self,**kw):
        super().__init__(**kw)
        l=BoxLayout(orientation='vertical',padding=15,spacing=10)
        l.add_widget(Label(text='MOM AI - Online',font_size=22,color=GOLD,bold=True,size_hint_y=None,height=40))
        self.lbl=Label(text='MOM: Monile! Ine ndine MOM, wanu AI wothandiza. Ndili pano kuti ndikuthandizeni ndi maphunziro ndi za tsiku ndi tsiku.',font_size=16,color=WHITE)
        l.add_widget(self.lbl)
        self.inp=TextInput(hint_text='Lembani uthenga wanu...',size_hint_y=None,height=50,multiline=False)
        l.add_widget(self.inp)
        b=gold_btn('Tumizani ->');b.bind(on_press=self.reply);l.add_widget(b)
        back=Button(text='< Bwererani',size_hint_y=None,height=40,background_color=(0.2,0.2,0.2,1));back.bind(on_press=lambda x:setattr(self.manager,'current','home'));l.add_widget(back)
        self.add_widget(l)
    def reply(self,inst):
        t=self.inp.text
        if t.strip():
            self.lbl.text+=f"\n\nInu: {t}\nMOM: Zikomo! Ndamva '{t}'. Ndiuzeni zambiri ndikuthandizeni!"
            self.inp.text=''

class Premium(Screen):
    def __init__(self,**kw):
        super().__init__(**kw)
        l=BoxLayout(orientation='vertical',padding=20,spacing=12)
        l.add_widget(Label(text='Lanimbe Premium',font_size=26,color=GOLD,bold=True))
        l.add_widget(Label(text='GOLD MEMBER\nMK500 / month\n~ K16.7 / tsiku',font_size=22,color=GOLD,bold=True))
        l.add_widget(Label(text='AI Yopanda Malire | No Ads',font_size=16,color=WHITE))
        l.add_widget(Label(text='Lipira ndi TNM Mpamba',font_size=18,color=WHITE,bold=True))
        self.phone=TextInput(hint_text='Namba ya Mpamba: 0881234567',size_hint_y=None,height=50,multiline=False);l.add_widget(self.phone)
        b=gold_btn('Liparani ndi Mpamba');b.bind(on_press=self.pay);l.add_widget(b)
        self.msg=Label(text='Total: MK500 / mwezi',font_size=16,color=GOLD);l.add_widget(self.msg)
        back=Button(text='< Bwererani',size_hint_y=None,height=40,background_color=(0.2,0.2,0.2,1));back.bind(on_press=lambda x:setattr(self.manager,'current','home'));l.add_widget(back)
        self.add_widget(l)
    def pay(self,inst):
        self.msg.text=f"Zikomo! Pempho latumizidwa ku {self.phone.text}. Tsimikizirani pa Mpamba!"

class Calls(Screen):
    def __init__(self,**kw):
        super().__init__(**kw)
        l=BoxLayout(orientation='vertical',padding=20,spacing=10)
        l.add_widget(Label(text='Calls & Status - Malawi',font_size=22,color=GOLD,bold=True))
        for n,i in [('Chisomo Banda','Today, 8:24 AM'),('Grace Phiri','Today, 7:15 AM'),('Lucky Mwafulirwa','Yesterday, 9:42 PM'),('Tiwonge Kumwenda','Yesterday, 6:03 PM')]:
            l.add_widget(Label(text=f'{n}\n{i}',font_size=16,color=WHITE))
        back=Button(text='< Bwererani',size_hint_y=None,height=40,background_color=(0.2,0.2,0.2,1));back.bind(on_press=lambda x:setattr(self.manager,'current','home'));l.add_widget(back)
        self.add_widget(l)

class Admin(Screen):
    def __init__(self,**kw):
        super().__init__(**kw)
        l=BoxLayout(orientation='vertical',padding=20,spacing=10)
        l.add_widget(Label(text='ADMIN DASHBOARD',font_size=22,color=GOLD,bold=True))
        l.add_widget(Label(text='Boss Kawinga Edward',font_size=18,color=WHITE))
        l.add_widget(Label(text='Total Users: 12,847\nPremium Users: 3,296\nRevenue: MK 8.4M\nActive Today: 2,431',font_size=18,color=WHITE))
        back=Button(text='< Bwererani',size_hint_y=None,height=40,background_color=(0.2,0.2,0.2,1));back.bind(on_press=lambda x:setattr(self.manager,'current','home'));l.add_widget(back)
        self.add_widget(l)

class KEIAApp(App):
    def build(self):
        sm=ScreenManager()
        sm.add_widget(Splash(name='splash'));sm.add_widget(Home(name='home'));sm.add_widget(Chat(name='chat'));sm.add_widget(Premium(name='premium'));sm.add_widget(Calls(name='calls'));sm.add_widget(Admin(name='admin'))
        return sm
if __name__=='__main__':
    KEIAApp().run()
