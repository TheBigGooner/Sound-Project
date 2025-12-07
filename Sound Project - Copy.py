import py5
import py5_tools
import random

py5_tools.processing.download_library("Sound")
from processing.sound import SoundFile, Amplitude

soundfile = None
amplitude = None

class falling_squares:
    def __init__(self):
        self.x = random.randrange(0, 500)
        self.y = random.randrange(-600, -50)
        self.rotation = 0
        self.hue = 0
    def render(self):
        py5.push_matrix()
        py5.translate(self.x, self.y)
        py5.rotate(self.rotation)
        py5.fill(self.hue, 200, 200)
        py5.rect(-12.5, -12.5, 25, 25)
        py5.pop_matrix()
    def mousedown(self):
        self.y += 3
        self.hue += 2
        self.rotation += 0.2
        if self.y >= 500:
            self.y = -100
            self.x = random.randrange(0, 500)
        if self.hue >= 255:
            self.hue = 0
        
    

back_cubes = []


def setup():
    global soundfile
    global amplitude
    global back_cubes
    py5.size(500, 500)

    for i in range(0, 15):
        ncube = falling_squares()
        back_cubes.append(ncube)

    
    soundfile = SoundFile(py5.get_current_sketch(), "The Rain Formerly Known as Purple.mp3")
    soundfile.play()
    amplitude = Amplitude(py5.get_current_sketch())
    amplitude.input(soundfile)

def draw():
    global hue
    global back_cubes
    py5.color_mode(py5.HSB)
    py5.fill(0)
    py5.background(0)
    if py5.is_mouse_pressed:
        hue +=1
    if hue >= 255:
        hue = 0
    for cube in back_cubes:
        cube.render()
        if py5.is_mouse_pressed:
            cube.mousedown()
    amp = amplitude.analyze()
    circlesize = py5.remap(amp, 0, .9, 100, 200)
    py5.fill(hue, 200, 200)
    py5.circle(250, 250, circlesize)





pressed = False
hue = 0


py5.run_sketch()
