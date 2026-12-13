from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button


class RootView(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.size_hint = (1, 0.1)
        self.pos_hint = {"center_x": 0.5, "y": 0.05}
        # 还没人告诉它切页函数,先留空
        self._switch = None

        # 按钮文字与对应屏幕名
        for text, screen_name in (("录入", "gitin"), ("查询", "Index"), ("修改", "Index")):
            btn = Button(text=text)
            btn.bind(on_release=lambda inst, n=screen_name: self._on_tab(n))
            self.add_widget(btn)

    def bind_switch(self, callback):
        """供外部注册切页回调：callback(screen_name)"""
        self._switch = callback
        print(self._switch)

    def _on_tab(self, screen_name):
        if self._switch is not None:
            self._switch(screen_name)
