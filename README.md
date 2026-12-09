# Creative Coding Final

![Example final poster](stacked_output_example.png)

**Created by:** Emily Carlson
**Course:** Creative Coding, Pratt Institute  
**Semester:** Fall 2026

## About the Project

This proposal was to create a customizable photo collage system that takes inputs for color, alpha, and images to curate 1 collaged overlapping image that can be used as a reference for drawings and painting. This interested me the most because I often create art pieces that reflect this style of overlapping of images to make movement in a still image, and I think this tool would be very useful for me to make multiple reference images faster and test different variations when curating a final image for an art piece.

## How to use your own images

1. Clone the project.
2. Upload 4 image files that you would like to create a collaged image with.
3. Go into the `Palette.py` and uncomment/edit it where the comments tell you to edit it (make sure to add the name of the palette to the list of names at the top of the script.
4. Run the code and make your own collage!

## Try it yourself

Copy this code into a Colab Notebook.

```python
!git clone https://github.com/Drawuffe/EmilyCarlson_CreativeCoding_Final.git
%cd EmilyCarlson_CreativeCoding_Final
from Project import GenerateImage
GenerateImage()
```

Or click below to open an example notebook in Google Colab and generate your own poster!

[![Open In Colab](https://colab.research.google.com/drive/1TgnoAaXC-FwHS_abmn8ev9TKgyVZXXxN?usp=sharing)

### How to Use

1. Open the notebook in Google Colab.
2. Run the setup cells to download the project code and install the required libraries.
3. Run the cell that calls the function and prompts the user to choose a size, color palette, image references, and desired opacity for the overlap.
4. Your own poster will be saved as stacked_output.png!

## Files

- `Project.py` – Main poster-generation program.
- `Palette.py` – Collection of Emily's custom tile-drawing functions.
- `Images.py` – Collection of Cream's custom tile-drawing functions.
