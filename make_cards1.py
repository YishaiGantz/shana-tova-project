from PIL import Image, ImageDraw, ImageFont
from bidi.algorithm import get_display
# open files - picture and names:
my_picture = Image.open("my_picture.png")
file = open("names.txt", "r", encoding="utf-8") # i did not understand why i needed the 'usf-8' but it did not work without it...
names = file.readlines()
file.close()
# set a font:
font = ImageFont.truetype("arial.ttf", 65) 
# create card for each name:
for name in names:
    name = name.strip() # remove '/n'
    my_image = my_picture.copy()
    draw = ImageDraw.Draw(my_image) # draw creates object of picture so you can add things on top of it like text
    # create greeting text in hebrew:
    text = get_display("ל" + name + ", שנה טובה!")
    
    # print(text) # debug

    # write the text in the middle (it is not exact):
    draw.text((650, 650), text, font=font, fill="red") # where the text will be placed, what would be writen, font of text and fill of text is given
    # save the cards:
    my_image.save(name + ".png")