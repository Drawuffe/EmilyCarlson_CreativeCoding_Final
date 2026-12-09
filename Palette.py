palette_options = {}
#color palette for random
import numpy as np


def random_rgb():
    return (
        np.random.randint(0, 255),
        np.random.randint(0, 255),
        np.random.randint(0, 255),
    )


def make_random_palette():
    return {
        "img_1_color": random_rgb(),
        "img_2_color": random_rgb(),
        "img_3_color": random_rgb(),
        "img_4_color": random_rgb(),
    }


class _PaletteDict(dict):

    def __getitem__(self, key):
        if key == "random":
            return make_random_palette()
        return super().__getitem__(key)

    def get(self, key, default=None):
        if key == "random":
            return make_random_palette()
        return super().get(key, default)


palette_options = _PaletteDict()

palette_options["random"] = None

primary_palette = {
        "img_1_color": 	(17,17,17),
        "img_2_color": (201,0,0),
        "img_3_color": (255,244,0),
        "img_4_color": (0,4,255)
    }
palette_options["primary"] = primary_palette

secondary_palette = {
    "img_1_color": 	(17,17,17),
    "img_2_color": (255,129,0),
    "img_3_color": (9,148,32),
    "img_4_color": (255,129,0)
}
palette_options["secondary"] = secondary_palette

grey_palette = {
        "img_1_color": (17,17,17),
        "img_2_color": (85,85,85),
        "img_3_color": (153,153,153),
        "img_4_color": (218,218,218)
    }
palette_options["grey"] = grey_palette

original_palette = {
    #keeps orignal image color information/no color edits
}
palette_options["original"] = original_palette

palette_names = list(palette_options)