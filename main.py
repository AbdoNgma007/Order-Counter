from flet import *
import flet_permission_handler as fph
import flet_webview as fwv
from flet import StoragePaths
import asyncio
import sys
import os
import getpass
import platform
import webbrowser
import json

DIR_BASE = None
DIR_APPDATA = None
URL = None

if getattr(sys, "frozen", False):
    DIR_BASE = sys._MEIPASS
else:
    DIR_BASE = os.path.dirname(os.path.abspath(__file__))

if platform.system().lower() == "windows":
    DIR_APPDATA = os.path.join( f"C:\\Users\\{getpass.getuser()}\\AppData\\Local", "order_counter" )
else:
    st = StoragePaths()
    DIR_APPDATA = "/storage/emulated/0/order_counter"

FILET_JSON = os.path.join(DIR_APPDATA, "orders.json")

def navigation(page, index: int):
    async def handel_route(event):
        if event.control.selected_index == 0 :
            await page.push_route("/")
        elif event.control.selected_index == 1:
            await page.push_route("/about")
    return NavigationBar(
        selected_index=index,
        on_change=handel_route,
        destinations=[
            NavigationBarDestination(Icons.HOME, "طلبيات اليوم"),
            NavigationBarDestination(Icons.HELP, "حول"),
        ]
    )

def createCustomAppBar(page, route, title):
    return AppBar(
        center_title = True,
        title = Text(
            title,
            size=14,
            font_family="font",
            color="white"
        ),
        leading=Container(
            content=Icon(Icons.ARROW_BACK, size=20, color="white"),
            on_click=lambda e: asyncio.create_task(page.push_route(route))
        )
    )

class Home( View ):

    def __init__(self, page):
        super(Home, self).__init__()
        self.__page = page
        self.navigation_bar = navigation(self.__page, 0)
        self.padding = Padding.symmetric(horizontal=20, vertical=35)
        self.horizontal_alignment = CrossAxisAlignment.CENTER
        self.vertical_alignment = MainAxisAlignment.CENTER
        
        self.c_text_orders = Text(
            "0",
            weight=FontWeight.BOLD,
            size=30,
            font_family="font",
            color="black"
        )
        self.controls = [
            Image(
                "brand.png",
                width=256,
                height=256,
            ),
            Container(
                content=self.c_text_orders,
                padding=10,
                border=Border.all(2, "#0678ff"),
                border_radius=10,
                alignment=Alignment.CENTER,
            ),
            ResponsiveRow(
                controls=[
                    Container(
                        col={"xs": 6, "sm": 6, "md": 6, "lg": 6},
                        border_radius=10,
                        bgcolor=Colors.RED_800,
                        content=Icon(Icons.REMOVE, color="white"),
                        padding=Padding.symmetric(vertical=35),
                        on_click=self.sub_order,
                        ink=True,
                    ),
                    Container(
                        col={"xs": 6, "sm": 6, "md": 6, "lg": 6},
                        border_radius=10,
                        bgcolor=Colors.GREEN_800,
                        content=Icon(Icons.ADD, color="white"),
                        padding=Padding.symmetric(vertical=35),
                        on_click=self.add_order,
                        ink=True,
                    ),
                ],
            )
        ]

        self.refresh()

    def add_order(self, event):
        orders = int(self.c_text_orders.value) + 1
        self.c_text_orders.value = f"{orders}"
        self.c_text_orders.update()

        with open(FILET_JSON, "w") as f:
            j = json.dump({"orders": orders}, f)
            f.close()

    def sub_order(self, event):
        orders = int(self.c_text_orders.value) - 1
        
        def handel_order(e):
            nonlocal orders
            
            self.c_text_orders.value = f"{orders}"
            self.c_text_orders.update()

            with open(FILET_JSON, "w") as f:
                j = json.dump({"orders": orders}, f)
                f.close()
                
            self.__page.pop_dialog()


        if orders >= 0:
            alert = AlertDialog(
                content=Text("هل انت متاكد من انك تريد تقليل عدد الطلبيات ؟", text_align=TextAlign.CENTER),
                actions=[
                    TextButton("نعم", on_click=handel_order),
                    TextButton("لا", on_click=self.__page.pop_dialog),
                ]
            )

            self.__page.show_dialog(alert)

    def refresh(self):
        with open(FILET_JSON, "r") as f:
            orders = json.load(f)
            f.close()

        self.c_text_orders.value = str(orders["orders"])

class About(View):

    def __init__(self, page):
        super().__init__()
        self.__page = page
        self.route = "/about"
        self.padding = Padding.symmetric(horizontal=20, vertical=35)
        self.spacing = 20
        self.scroll = ScrollMode.HIDDEN
        self.navigation_bar = navigation(self.__page, 1)
        self.horizontal_alignment = CrossAxisAlignment.CENTER
        self.vertical_alignment = MainAxisAlignment.CENTER

        self.controls = [
            Container(
                content=Image(
                    "author.jpg",
                    width=185,
                    height=185,
                    border_radius=200,
                    fit=BoxFit.COVER
                ),
                border_radius=200,
                border=Border.all(2,"#4f46e5")
            ),

            Container(
                border_radius=10,
                border=Border.all(1, Colors.with_opacity(.20, "#707070")),
                padding=10,
                on_click=lambda e: self.open_url("www.linkedin.com/in/abdongma"),
                ink=True,
                bgcolor="#DCDCDC",
                content=Row(
                    alignment=MainAxisAlignment.CENTER,
                    controls=[
                        Image(
                            "socials/linkedin.png",
                            width=30,
                            height=25
                        ),
                        Text(
                            "Linked In",
                            font_family="font-bold",
                            size=20,
                            color="white"
                        )
                    ],
                )
            ),
            
            Container(
                border_radius=10,
                border=Border.all(1, Colors.with_opacity(.20, "#707070")),
                padding=10,
                on_click=lambda e: self.open_url("https://www.youtube.com/@ngmascript"),
                ink=True,
                bgcolor="#DCDCDC",
                content=Row(
                    alignment=MainAxisAlignment.CENTER,
                    controls=[
                        Image(
                            "socials/youtube.png",
                            width=30,
                            height=25
                        ),
                        Text(
                            "Youtube",
                            font_family="font-bold",
                            size=20,
                            color="white"
                        )
                    ],
                )
            ),

            Container(
                border_radius=10,
                border=Border.all(1, Colors.with_opacity(.20, "#707070")),
                padding=10,
                on_click=lambda e: self.open_url("https://github.com/AbdoNgma007"),
                ink=True,
                bgcolor="#DCDCDC",
                content=Row(
                    alignment=MainAxisAlignment.CENTER,
                    controls=[
                        Image(
                            "socials/github.png",
                            width=30,
                            height=25,
                            color="white"
                        ),
                        Text(
                            "Github",
                            font_family="font-bold",
                            size=20,
                            color="white"
                        )
                    ],
                )
            ),

            Container(
                border_radius=10,
                border=Border.all(1, Colors.with_opacity(.20, "#707070")),
                padding=10,
                on_click=lambda e: self.open_url("https://www.facebook.com/@ngmascript"),
                ink=True,
                bgcolor="#DCDCDC",
                content=Row(
                    alignment=MainAxisAlignment.CENTER,
                    controls=[
                        Image(
                            "socials/facebook.png",
                            width=30,
                            height=25
                        ),
                        Text(
                            "Facebook",
                            font_family="font-bold",
                            size=20,
                            color="white"
                        )
                    ],
                )
            ),

            Container(
                border_radius=10,
                border=Border.all(1, Colors.with_opacity(.20, "#707070")),
                padding=10,
                on_click=lambda e: self.open_url("https://www.instagram.com/abdo_ngma/"),
                ink=True,
                bgcolor="#DCDCDC",
                content=Row(
                    alignment=MainAxisAlignment.CENTER,
                    controls=[
                        Image(
                            "socials/instagram.png",
                            width=30,
                            height=25
                        ),
                        Text(
                            "Instagram",
                            font_family="font-bold",
                            size=20,
                            color="white"
                        )
                    ],
                )
            ),

        ]

    def open_url(self, url: str):
        global URL

        current_platform = platform.system()

        if current_platform.lower() == 'windows':
            webbrowser.open_new_tab(url)
        else:
            URL = url
            asyncio.create_task( self.__page.push_route("/openurl") )

class OpenUrl(View):

    def __init__(self, page):
        super().__init__()
        self.__page = page
        self.route = "/openurl"
        self.scroll = ScrollMode.HIDDEN
        self.appbar = createCustomAppBar(self.__page, "/about", "About")
        self.padding = 0
        self.horizontal_alignment = CrossAxisAlignment.CENTER
        self.vertical_alignment = MainAxisAlignment.CENTER
        self.navigation_bar = navigation(self.__page, 2)
        self.expand=True
        self.height = self.__page.height
        self.controls = [
            fwv.WebView(
                url=URL,
                expand=True,
                height=self.__page.height,
            )
        ]

async def check_storage_permission(page):
    ph = fph.PermissionHandler()

    status = await ph.get_status(fph.Permission.MANAGE_EXTERNAL_STORAGE)

    if status == fph.PermissionStatus.GRANTED:
        return True

    status = await ph.request(fph.Permission.MANAGE_EXTERNAL_STORAGE)

    if status == fph.PermissionStatus.GRANTED:
        return True

    page.show_dialog(
        SnackBar(
            Text("يجب السماح للتطبيق بالوصول إلى التخزين ل تخزين الكلمات و المعاني و النتائج و الاحصائيات", text_align=TextAlign.CENTER)
        )
    )

    return False

async def main(page: Page):

    page.theme_mode = ThemeMode.LIGHT

    # ==============================
    # Permission
    # ==============================
    if platform.system().lower() != "windows":

        has_permission = await check_storage_permission(page)

        if not has_permission:
            os._exit(0)

    os.makedirs(DIR_APPDATA, exist_ok=True)

    if not os.path.exists(FILET_JSON):
        with open(FILET_JSON, "w") as f:
            j = json.dump({"orders": 0}, f)
            f.close()

    # ==============================
    # Routes
    # ==============================
    async def routeChange(event=None):
        page.views.clear()

        if page.route == "/":
            page.views.append(
                Home(page)
            )

        elif page.route == "/history":
            page.views.append(
                History(page)
            )

        elif page.route == "/about":
            page.views.append(
                About(page)
            )

        elif page.route == "/openurl":
            page.views.append(OpenUrl(page))

        page.update()

    async def viewPop(event):
        if page.views:
            page.views.remove(event.route)
            route = page.views[-1].route
            await page.push_route(route)

    page.on_route_change = routeChange
    page.on_view_pop = viewPop

    await routeChange()

if __name__ == "__main__":
    run(main, assets_dir=os.path.join(DIR_BASE, "assets"))
