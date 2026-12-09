from PIL import Image

#If you are adding your own images to collage, insert your desired name into the list below 
#(make sure to use the same name in the function below in the if statement
#vvvvvv
image_names = ["face1"] #INSERT YOUR NAME IN THE BRACKETS

class _ImageDict(dict):

    def __getitem__(self, key):
        return super().__getitem__(key)

    def get(self, key, default=None):
        return super().get(key, default)

#function filters through your image selection and sets the variables to the corilating images
def image_sel(image_selection):
  if image_selection == "face1":
    img1 = Image.open("/content/EmilyCarlson_CreativeCoding_Final/Face_1.jpg").convert("RGBA")
    img2 = Image.open("/content/EmilyCarlson_CreativeCoding_Final/Face_2.jpg").convert("RGBA")
    img3 = Image.open("/content/EmilyCarlson_CreativeCoding_Final/Face_3.jpg").convert("RGBA")
    img4 = Image.open("/content/EmilyCarlson_CreativeCoding_Final/Face_4.jpg").convert("RGBA")
    return img1, img2, img3, img4
  #Here is where you ca add your own images to collage
  #if image_selection == "INSERT YOUR NAME HERE":
    #img1 = Image.open("/content/EmilyCarlson_CreativeCoding_Final/*INSERT FILE NAME HERE*.jpg").convert("RGBA")
    #img2 = Image.open("/content/EmilyCarlson_CreativeCoding_Final/*INSERT FILE NAME HERE*.jpg").convert("RGBA")
    #img3 = Image.open("/content/EmilyCarlson_CreativeCoding_Final/*INSERT FILE NAME HERE*.jpg").convert("RGBA")
    #img4 = Image.open("/content/EmilyCarlson_CreativeCoding_Final/*INSERT FILE NAME HERE*.jpg").convert("RGBA")
    #return img1, img2, img3, img4
    
