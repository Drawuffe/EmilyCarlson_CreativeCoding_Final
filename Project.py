

def GenerateImage():

  from Palette import palette_options, palette_names
  from Images import image_sel, image_names
  from PIL import Image, ImageChops

  #input for the image size
  width_size = int(input("Image width: "))
  while width_size < 200 or width_size > 600:
    print("Should be between 200 and 600.")
    width_size = int(input("Image width: "))

  height_size = int(input("Image height: "))
  while height_size < 200 or height_size > 600:
    print("Should be between 200 and 600.")
    height_size = int(input("Image height: "))

  #input for color palette for the image tint
  p_name = input("Enter the name of the color palette you wish to use: ").lower()
  while p_name not in palette_names:
    print(f"Invalid palette name. The valid names are {palette_names}.")
    p_name = input("Enter the name of the color palette you wish to use: ").lower()

  if p_name == "random":
    palette = palette_options[palette_names[0]]
  else:
    palette = palette_options[p_name]

  #input for the image selection
  image_selection = input("Enter the name of the images you wish to use: ").lower()
  while image_selection not in image_names:
    print(f"Invalid image name. The valid names are {image_names}.")
    image_selection = input("Enter the name of the images you wish to use: ").lower()

  #input for the image tint opacity
  image_alpha = float(input("Image opacity: "))
  while image_alpha < 0.4 or image_alpha > 0.8:
    print("Should be between 0.4 and 0.8.")
    image_alpha = float(input("Image opacity: "))
  # Resize the second image to match the first if their sizes differ
  custom_size = (width_size, height_size)

  #accesses the choosen images
  img1, img2, img3, img4 = image_sel(image_selection)

  #image resize
  img_1 = img1.resize(custom_size)
  img_2 = img2.resize(custom_size)
  img_3 = img3.resize(custom_size)
  img_4 = img4.resize(custom_size)

  #if original it bypasses the color tintin process and just keeps the original colors
  if p_name == "original":
    tinted_img1 = img_1
    tinted_img2 = img_2
    tinted_img3 = img_3
    tinted_img4 = img_4
  else:
    #image tints
    img1_tint = Image.new("RGBA", img_1.size, palette["img_1_color"])
    tinted_img1 = ImageChops.multiply(img_1, img1_tint)

    img2_tint = Image.new("RGBA", img_1.size, palette["img_2_color"])
    tinted_img2 = ImageChops.multiply(img_2, img2_tint)

    img3_tint = Image.new("RGBA", img_1.size, palette["img_3_color"])
    tinted_img3 = ImageChops.multiply(img_3, img3_tint)

    img4_tint = Image.new("RGBA", img_1.size, palette["img_4_color"])
    tinted_img4 = ImageChops.multiply(img_4, img4_tint)


  #image blend and layering
  blended1 = Image.blend(tinted_img1, tinted_img2, alpha= image_alpha)
  blended2 = Image.blend(tinted_img2, tinted_img3, alpha= image_alpha)
  blended3 = Image.blend(tinted_img3, tinted_img4, alpha= image_alpha)
  blended4 = Image.blend(blended1, blended2, alpha= image_alpha)
  blended5 = Image.blend(blended3, blended4, alpha= image_alpha)

  #final image is saved
  blended5.save("stacked_output.png")

  #final image is displayed
  my_picture = Image.open("/content/EmilyCarlson_CreativeCoding_Final/stacked_output.png")
  width, height = my_picture.size
  display(my_picture)
