# Picker.py
picker.py is relatively small but versatile open-sourced project. After my last one I had this in mind and figured it wouldn't be very difficult to make a program like this. I have left a small guide here. If you find any issues or wish to contact me for any particular reason, please feel free to e-mail me at lucas.santi.aguirre@gmail.com
## Important Before starting
- Replace the values (indicated by ##) to your liking.
## Values
start_shortcut = "`" # The shortcut to start the program every time it is pressed.

end_shortcut = "p" # The shortcut to end the program every time it is pressed.

cooldown = 3 # The cooldown between every use, higher increments will make the program slower but more stable.

max_colors = 100000 # The maximum amount of colors before teh program refuses to output anything. By default this cap effectively does not exist.
## Functions
#### get_image 
Activates the windows snipping tool and copies the image acquired from the clipboard after a set time.
#### get_color
Uses get_colors along with the max number of colors the user set to get a large list of colors. It then iterates through this list to make the output.slightly more readable. If the color cap is reached None is 'outputted' (onto itself) and "Too many colors" is printed.