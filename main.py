import os
from kivy.config import Config
Config.set('graphics', 'width','320')
Config.set('graphics', 'height','711')
Config.set('graphics', 'resizable', 'True')
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, NoTransition
from kivy.uix.floatlayout import FloatLayout
from kivy.core.text import LabelBase

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LabelBase.register("Roboto", fn_regular=os.path.join(BASE_DIR, "font", "146.ttf"))

from tabs import root_veiw
from index import index_veiw
from one import gitin

route_veiw = {
    index_veiw.name: index_veiw.View(),
    gitin.name: gitin.View(),
}


class Root_Veiw(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # 屏幕管理器：加载页面 + 挂载到界面
        self.sm = ScreenManager(transition=NoTransition())
        for screen_view in route_veiw.values():
            self.sm.add_widget(screen_view)
        self.add_widget(self.sm)

        # 底部 tab 栏，绑定切页回调
        self.tabs = root_veiw.RootView()
        self.tabs.bind_switch(self.switch_to)
        self.add_widget(self.tabs)

    def switch_to(self, name):
        self.sm.current = name
        print(self.sm.current)


class Message_Client_App(App):
    def build(self):
        return Root_Veiw()


Main = Message_Client_App()
Main.run()
