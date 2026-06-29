class ChaiUtils:
    @staticmethod
    def cleaned_ingredients(text):
        return [item.strip() for item in text.split(",")]


raw = "water , milk , honey , ginger"

print(ChaiUtils.cleaned_ingredients(raw))
