# -*- coding: utf-8 -*-
from kivy.config import Config
Config.set('graphics', 'width', '320')
Config.set('graphics', 'height', '711')
Config.set('graphics', 'resizable', '1')

from kivy.app import App
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.screenmanager import ScreenManager, Screen, NoTransition
from kivy.metrics import dp, sp

KV = '''
<Page1>:
    name: 'p1'
    BoxLayout:
        orientation: 'vertical'
        padding: dp(14)
        spacing: dp(10)
        Label:
            text: '页面一 · 长列表'
            font_size: sp(20)
            bold: True
            size_hint_y: None
            height: dp(46)
        ScrollView:
            do_scroll_x: False
            GridLayout:
                id: grid
                cols: 1
                size_hint_y: None
                height: self.minimum_height
                spacing: dp(6)

<Page2>:
    name: 'p2'
    BoxLayout:
        orientation: 'vertical'
        padding: dp(14)
        spacing: dp(12)
        Label:
            text: '页面二 · 输入'
            font_size: sp(20)
            bold: True
            size_hint_y: None
            height: dp(46)
        TextInput:
            hint_text: '第一行'
            multiline: False
            size_hint_y: None
            height: dp(54)
            font_size: sp(17)
        TextInput:
            hint_text: '第二行'
            multiline: False
            size_hint_y: None
            height: dp(54)
            font_size: sp(17)
        Widget:

<Page3>:
    name: 'p3'
    BoxLayout:
        orientation: 'vertical'
        padding: dp(14)
        spacing: dp(10)
        Label:
            text: '页面三 · 关于'
            font_size: sp(20)
            bold: True
            size_hint_y: None
            height: dp(46)
        Label:
            text: '底部三个按钮常驻，切页时不会消失。'
            font_size: sp(16)
            halign: 'left'
            valign: 'top'
            text_size: self.size
        Widget:

<Root>:
    orientation: 'vertical'
    ScreenManager:
        id: sm
        Page1:
        Page2:
        Page3:
    BoxLayout:
        id: bar
        orientation: 'horizontal'
        size_hint_y: None
        height: dp(64)
        spacing: dp(2)
        padding: dp(4)
        canvas.before:
            Color:
                rgba: 0.07, 0.08, 0.10, 1
            Rectangle:
                pos: self.pos
                size: self.size
            Color:
                rgba: 1, 1, 1, 0.12
            Line:
                points: self.x, self.top, self.right, self.top
                width: 1
'''


class Page1(Screen):
    def on_kv_post(self, base_widget):
        for i in range(1, 61):
            self.ids.grid.add_widget(Label(
                text='列表项 %d' % i,
                size_hint_y=None,
                height=dp(46),
                font_size=sp(16),
            ))


class Page2(Screen):
    pass


class Page3(Screen):
    pass


class Root(BoxLayout):
    pass


class TabApp(App):
    def build(self):
        Builder.load_string(KV)
        root = Root()
        self.sm = root.ids.sm
        self.sm.transition = NoTransition()      # 必须在 Python 里设
        bar = root.ids.bar

        self.tabs = {}
        for name, text in (('p1', '列表'), ('p2', '输入'), ('p3', '关于')):
            btn = Button(
                text=text,
                font_size=sp(16),
                background_normal='',
                background_down='',
                background_color=(0.13, 0.14, 0.17, 1),   # 深灰底
                color=(0.62, 0.65, 0.72, 1),              # 浅灰字
            )
            btn.bind(on_release=lambda inst, n=name: self.switch_to(n))
            bar.add_widget(btn)
            self.tabs[name] = btn

        Window.bind(on_keyboard=self.on_key)
        self.switch_to('p1')
        return root

    def switch_to(self, name):
        self.sm.current = name
        for n, btn in self.tabs.items():
            if n == name:
                btn.background_color = (0.16, 0.45, 0.90, 1)   # 选中蓝
                btn.color = (1, 1, 1, 1)
                btn.bold = True
            else:
                btn.background_color = (0.13, 0.14, 0.17, 1)   # 未选深灰
                btn.color = (0.62, 0.65, 0.72, 1)
                btn.bold = False

    def on_key(self, window, key, scancode, codepoint, modifiers):
        if key == 27:                     # Android BACK / 桌面 ESC
            if self.sm.current != 'p1':
                self.switch_to('p1')
                return True               # 拦截，别退出
            return False                  # 已在第一个 Tab，允许退出
        return False


TabApp().run()