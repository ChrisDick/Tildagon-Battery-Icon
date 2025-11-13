
from app import App
from app_components import Menu
from app_components.background import Background as bg
from system.scheduler import scheduler
import power

class IconApp(App):
    def __init__(self):
        self.top = (0, 0.7, 0)
        self.middle = (0, 0.7, 0)
        self.bottom = (0, 0.7, 0)
        
    def draw(self, ctx):
        ctx.rgb(0, 0, 0).rectangle(-100, -60, 14, 20).fill()
        ctx.rgb(0, 0, 0).rectangle(-96, -62, 6, 2).fill()
        ctx.rgb(*self.top).rectangle(-98, -58, 10, 4).fill()
        ctx.rgb(*self.middle).rectangle(-98, -52, 10, 4).fill()
        ctx.rgb(*self.bottom).rectangle(-98, -46, 10, 4).fill()
        
    def set_top(self, top):
        self.top = top

    def set_middle(self, middle):
        self.middle = middle

    def set_bottom(self, bottom):
        self.bottom = bottom


main_menu_items = ["Show", "Hide"]

class BattApp(App):
    def __init__(self, config=None):
        self.started = False
        self.app = IconApp()
        self.menu = Menu(self, main_menu_items, select_handler=self.select_handler, back_handler=self.back_handler)
        
    def select_handler(self, item, item_idx):
        if item == "Show":
            if not self.started:
                self.started = True
                scheduler.start_app(self.app, always_on_top=True)
        elif item == "Hide":
            if self.started:
                self.started = False
                scheduler.stop_app(self.app)


    def background_update(self, delta):
        self.app.set_top((0, 0.7, 0))
        self.app.set_middle((0, 0.7, 0))
        self.app.set_bottom((0, 0.7, 0))
        level = power.BatteryLevel()
        if level > 90:
            self.app.set_top((0, 0.7, 0))
        elif level > 80:
            self.app.set_top((0.5, 0.5, 0))
        elif level > 70:
            self.app.set_top((0.4, 0, 0))
        elif level > 60:
            self.app.set_top((0.3, 0, 0))
        elif level > 50:
            self.app.set_top((0.1, 0, 0))
            self.app.set_middle((0.5, 0.5, 0))
        elif level > 40:
            self.app.set_top((0.1, 0, 0))
            self.app.set_middle((0.4, 0, 0)) 
        elif level > 30:
            self.app.set_top((0.1, 0, 0))
            self.app.set_middle((0.3, 0, 0))
        elif level > 20:
            self.app.set_top((0.1, 0, 0))
            self.app.set_middle((0.1, 0, 0))
            self.app.set_bottom((0.5, 0.5, 0))
        elif level > 10:
            self.app.set_top((0.1, 0, 0))
            self.app.set_middle((0.1, 0, 0))
            self.app.set_bottom((0.4, 0, 0))
        else:
            self.app.set_top((0.1, 0, 0))
            self.app.set_middle((0.1, 0, 0))
            self.app.set_bottom((0.3, 0, 0))
            
            
    def back_handler(self):
        self.minimise()

    def draw(self, ctx):
        bg.draw(ctx)
        self.menu.draw(ctx)

    def update(self, delta):
        bg.update(delta)
        self.menu.update(delta)


__app_export__ = BattApp
