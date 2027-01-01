import webbrowser

from kivy.core.window import Window
from kivy.lang import Builder
from kivy.utils import platform
from kivymd.app import MDApp

URL = "https://www.google.com"

if platform == "android":
    from android.runnable import run_on_ui_thread
    from jnius import autoclass

    WebView = autoclass("android.webkit.WebView")
    WebViewClient = autoclass("android.webkit.WebViewClient")
    LayoutParams = autoclass("android.widget.FrameLayout$LayoutParams")
    PythonActivity = autoclass("org.kivy.android.PythonActivity")
else:
    def run_on_ui_thread(func):
        return func

KV = """
MDScreen:

    MDTopAppBar:
        id: barre
        title: "Mon WebView"
        pos_hint: {"top": 1}
        left_action_items: [["arrow-left", lambda x: app.retour()]]
        right_action_items: [["home", lambda x: app.accueil()], ["refresh", lambda x: app.actualiser()]]

    MDRaisedButton:
        text: "Ouvrir la page"
        pos_hint: {"center_x": .5, "center_y": .5}
        on_release: app.ouvrir()
"""


class WebViewApp(MDApp):
    webview = None

    def build(self):
        Window.bind(on_keyboard=self.touche)
        return Builder.load_string(KV)

    def on_start(self):
        if platform == "android":
            # petit délai : la hauteur de la barre est connue après l'affichage
            from kivy.clock import Clock
            Clock.schedule_once(lambda dt: self.creer_webview(), 0.5)

    @run_on_ui_thread
    def creer_webview(self):
        if self.webview:
            return
        activity = PythonActivity.mActivity
        self.webview = WebView(activity)
        reglages = self.webview.getSettings()
        reglages.setJavaScriptEnabled(True)
        reglages.setDomStorageEnabled(True)
        # garde les liens dans l'application
        self.webview.setWebViewClient(WebViewClient())

        params = LayoutParams(-1, -1)
        params.setMargins(0, int(self.root.ids.barre.height), 0, 0)
        activity.addContentView(self.webview, params)
        self.webview.loadUrl(URL)

    def ouvrir(self):
        if platform == "android":
            self.creer_webview()
        else:
            webbrowser.open(URL)

    @run_on_ui_thread
    def retour(self):
        if self.webview and self.webview.canGoBack():
            self.webview.goBack()
        else:
            self.stop()
        

    @run_on_ui_thread
    def accueil(self):
        if self.webview:
            self.webview.loadUrl(URL)

    @run_on_ui_thread
    def actualiser(self):
        if self.webview:
            self.webview.reload()

    def touche(self, window, key, *args):
        if key == 27:  # bouton retour d'Android
            self.retour()
            return True
        return False

    def on_pause(self):
        return True


if __name__ == "__main__":
    WebViewApp().run()
    
