from django.views.generic import TemplateView
import httpx
from django.shortcuts import render


def about_me(request):
    return render(request, 'main/about_me.html')


def bio(request):
    return render(request, 'main/bio.html')


def facts(request):
    return render(request, 'main/facts.html')


def my_city(request):
    return render(request, 'main/my_city.html')


def city_info(request):
    return render(request, 'main/city_info.html')


def city_places(request):
    return render(request, 'main/city_places.html')


class WeatherAsyncTemplateView(TemplateView):
    template_name = "main/weather.html"

    async def get(self, request, *args, **kwargs):
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                response = await client.get(
                    "https://api.open-meteo.com/v1/forecast",
                    params={
                        "latitude": 46.477,
                        "longitude": 30.733,
                        "current_weather": "true",
                    },
                )
                response.raise_for_status()

            current = response.json().get("current_weather", {})
            context = {
                "city": "Одеса",
                "temperature": current.get("temperature"),
                "wind": current.get("windspeed"),
                "error": None,
            }
        except httpx.HTTPError as exc:
            context = {
                "city": "Одеса",
                "temperature": None,
                "wind": None,
                "error": f"Не вдалося отримати дані погоди: {exc}",
            }

        return self.render_to_response(context)


def alex_view(request, slug=None):
    return render(request, "main/alex.html", {"slug": slug})


def history_index(request):
    return render(request, "main/history.html")


def history_dates(request):
    return render(request, "main/history_dates.html")


def history_facts(request):
    return render(request, "main/history_facts.html")


class Product:
    def __init__(self, name, price_uah, discount_percent, category):
        self.name = name
        self.price_uah = price_uah
        self.discount_percent = discount_percent
        self.category = category


def catalog_view(request):
    products = [
        Product("Механічна клавіатура 75%", 3499, 15, "Периферія"),
        Product("Бездротова миша 2.4GHz", 1290, 0, "Периферія"),
        Product("Power Bank 20000 мА·год", 1850, 20, "Гаджети"),
        Product("USB-C хаб 6-в-1", 1420, 10, "Аксесуари"),
        Product("Ігрова гарнітура", 2650, 0, "Периферія"),
        Product("Кабель USB-C 100W (2 м)", 480, 25, "Аксесуари"),
    ]

    context = {
        "products": products,
    }
    return render(request, "main/catalog.html", context)


class Product:
    def __init__(self, name, price_uah, discount_percent=0, category="Загальне"):
        self.name = name
        self.price_uah = price_uah
        self.discount_percent = discount_percent
        self.category = category

    @property
    def final_price(self):
        return round(self.price_uah * (100 - self.discount_percent) / 100, 2)


def catalog_view(request):
    products = [
        Product("Механічна клавіатура 75%", 3499, 15, "Периферія"),
        Product("Бездротова миша 2.4GHz", 1290, 0, "Периферія"),
        Product("Power Bank 20000 мА·год", 1850, 20, "Гаджети"),
        Product("Ноутбук Pro 16\"", 58900, 10, "Гаджети"),
        Product("USB-C хаб 6-в-1", 1420, 0, "Аксесуари"),
        Product("Монітор 27\" 4K IPS", 14500, 5, "Периферія"),
    ]

    return render(request, "main/catalog.html", {"products": products})


class Product:
    def __init__(self, name, price_uah, discount_percent=0, category="Загальне", image_path=""):
        self.name = name
        self.price_uah = price_uah
        self.discount_percent = discount_percent
        self.category = category
        self.image_path = image_path  # наприклад "main/products/keyboard.jpg" або повний URL

    @property
    def final_price(self):
        return round(self.price_uah * (100 - self.discount_percent) / 100, 2)


def catalog_view(request):
    products = [
        Product("Механічна клавіатура 75%", 3499, 15,
                "Периферія", "main/products/keyboard.jpg"),
        Product("Бездротова миша 2.4GHz", 1290, 0,
                "Периферія", "main/products/mouse.jpg"),
        Product("Power Bank 20000 мА·год", 1850, 20,
                "Гаджети", "main/products/powerbank.jpg"),
        Product("Ноутбук Pro 16\"", 58900, 10,
                "Гаджети", "main/products/laptop.jpg"),
        Product("USB-C хаб 6-в-1", 1420, 0,
                "Аксесуари", "main/products/hub.jpg"),
        Product("Монітор 27\" 4K IPS", 14500, 5,
                "Периферія", "main/products/monitor.jpg"),
    ]
    return render(request, "main/catalog.html", {"products": products})
