from pyautogui import hotkey
from time import sleep
from PIL import ImageGrab
from keyboard import add_hotkey
from keyboard import wait


start_shortcut = "`" ##
end_shortcut = "p" ##

def main():
    cooldown = 3 ##
    image = get_image(cooldown) 
    max_colors = 100000 ##
    get_color(image, max_colors)
def get_image(cooldown):
    hotkey('win', 'shift', 's')
    sleep(cooldown)
    img = ImageGrab.grabclipboard()
    if img is not None:
        return(img)
    else:
        print("No image was found in the clipboard")

def get_color(image, max_colors):
    colors = image.getcolors(maxcolors=max_colors)

    if colors is None:
        print("Too many colors!")
    else:
        for count, (R,G,B,opacity) in colors:
            print(f"Color {R}, {G}, {B} occurs {count} time(s) with an opacity of {opacity}")
if __name__ == "__main__":
    print(f"Press {start_shortcut} to capture text and {end_shortcut} to quit.")
    add_hotkey(start_shortcut, main)
    wait(end_shortcut)
    exit