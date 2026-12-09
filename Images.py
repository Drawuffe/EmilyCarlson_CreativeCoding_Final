from PIL import Image

image_names = ["face1"]

class _ImageDict(dict):

    def __getitem__(self, key):
        return super().__getitem__(key)

    def get(self, key, default=None):
        return super().get(key, default)


def image_sel(image_selection):
  if image_selection == "face1":
    img1 = Image.open("/content/EmilyCarlson_CreativeCoding_Final/Face_1.jpg").convert("RGBA")
    img2 = Image.open("/content/EmilyCarlson_CreativeCoding_Final/Face_2.jpg").convert("RGBA")
    img3 = Image.open("/content/EmilyCarlson_CreativeCoding_Final/Face_3.jpg").convert("RGBA")
    img4 = Image.open("/content/EmilyCarlson_CreativeCoding_Final/Face_4.jpg").convert("RGBA")
    return img1, img2, img3, img4
  #Here is where you ca add your own images to collage
