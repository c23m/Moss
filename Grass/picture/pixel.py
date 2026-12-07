from PIL import Image
while True:
    name = input()+'.png'
    if name == '.png':break
    pic = Image.open(name)
    pic = pic.convert('RGBA')
    width,height = pic.size
    array = pic.load()
    for i in range(width):
        for j in range(height):
            pos = array[i,j]
            if pos[:3] == (255,)*3:
                array[i,j] = (255,255,255,0)
    pic.save(name)
