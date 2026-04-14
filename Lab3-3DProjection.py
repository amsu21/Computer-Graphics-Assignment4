# Import a library of functions called 'pygame'
import pygame
import numpy as np
from math import pi, sin, cos, tan

class Point:
    def __init__(self,x,y):
        self.x = x
        self.y = y

class Point3D:
    def __init__(self,x,y,z):
        self.x = x
        self.y = y
        self.z = z
        
class Line3D():

    def __init__(self, start, end):
        self.start = start
        self.end = end

def loadOBJ(filename):
    
    vertices = []
    indices = []
    lines = []

    f = open(filename, "r")
    for line in f:
        t = str.split(line)
        if not t:
            continue
        if t[0] == "v":
            vertices.append(Point3D(float(t[1]),float(t[2]),float(t[3])))
            
        if t[0] == "f":
            for i in range(1,len(t) - 1):
                index1 = int(str.split(t[i],"/")[0])
                index2 = int(str.split(t[i+1],"/")[0])
                indices.append((index1,index2))
            
    f.close()

    #Add faces as lines
    for index_pair in indices:
        index1 = index_pair[0]
        index2 = index_pair[1]
        lines.append(Line3D(vertices[index1 - 1],vertices[index2 - 1]))
        
    #Find duplicates
    duplicates = []
    for i in range(len(lines)):
        for j in range(i+1, len(lines)):
            line1 = lines[i]
            line2 = lines[j]
            
            # Case 1 -> Starts match
            if line1.start.x == line2.start.x and line1.start.y == line2.start.y and line1.start.z == line2.start.z:
                if line1.end.x == line2.end.x and line1.end.y == line2.end.y and line1.end.z == line2.end.z:
                    duplicates.append(j)
            # Case 2 -> Start matches end
            if line1.start.x == line2.end.x and line1.start.y == line2.end.y and line1.start.z == line2.end.z:
                if line1.end.x == line2.start.x and line1.end.y == line2.start.y and line1.end.z == line2.start.z:
                    duplicates.append(j)
                    
    duplicates = list(set(duplicates))
    duplicates.sort()
    duplicates = duplicates[::-1]

    #Remove duplicates
    for j in range(len(duplicates)):
        del lines[duplicates[j]]

    return lines

def loadHouse():
    house = []
    #Floor
    house.append(Line3D(Point3D(-5, 0, -5), Point3D(5, 0, -5)))
    house.append(Line3D(Point3D(5, 0, -5), Point3D(5, 0, 5)))
    house.append(Line3D(Point3D(5, 0, 5), Point3D(-5, 0, 5)))
    house.append(Line3D(Point3D(-5, 0, 5), Point3D(-5, 0, -5)))
    #Ceiling
    house.append(Line3D(Point3D(-5, 5, -5), Point3D(5, 5, -5)))
    house.append(Line3D(Point3D(5, 5, -5), Point3D(5, 5, 5)))
    house.append(Line3D(Point3D(5, 5, 5), Point3D(-5, 5, 5)))
    house.append(Line3D(Point3D(-5, 5, 5), Point3D(-5, 5, -5)))
    #Walls
    house.append(Line3D(Point3D(-5, 0, -5), Point3D(-5, 5, -5)))
    house.append(Line3D(Point3D(5, 0, -5), Point3D(5, 5, -5)))
    house.append(Line3D(Point3D(5, 0, 5), Point3D(5, 5, 5)))
    house.append(Line3D(Point3D(-5, 0, 5), Point3D(-5, 5, 5)))
    #Door
    house.append(Line3D(Point3D(-1, 0, 5), Point3D(-1, 3, 5)))
    house.append(Line3D(Point3D(-1, 3, 5), Point3D(1, 3, 5)))
    house.append(Line3D(Point3D(1, 3, 5), Point3D(1, 0, 5)))
    #Roof
    house.append(Line3D(Point3D(-5, 5, -5), Point3D(0, 8, -5)))
    house.append(Line3D(Point3D(0, 8, -5), Point3D(5, 5, -5)))
    house.append(Line3D(Point3D(-5, 5, 5), Point3D(0, 8, 5)))
    house.append(Line3D(Point3D(0, 8, 5), Point3D(5, 5, 5)))
    house.append(Line3D(Point3D(0, 8, 5), Point3D(0, 8, -5)))
	
    return house

def loadCar():
    car = []
    #Front Side
    car.append(Line3D(Point3D(-3, 2, 2), Point3D(-2, 3, 2)))
    car.append(Line3D(Point3D(-2, 3, 2), Point3D(2, 3, 2)))
    car.append(Line3D(Point3D(2, 3, 2), Point3D(3, 2, 2)))
    car.append(Line3D(Point3D(3, 2, 2), Point3D(3, 1, 2)))
    car.append(Line3D(Point3D(3, 1, 2), Point3D(-3, 1, 2)))
    car.append(Line3D(Point3D(-3, 1, 2), Point3D(-3, 2, 2)))

    #Back Side
    car.append(Line3D(Point3D(-3, 2, -2), Point3D(-2, 3, -2)))
    car.append(Line3D(Point3D(-2, 3, -2), Point3D(2, 3, -2)))
    car.append(Line3D(Point3D(2, 3, -2), Point3D(3, 2, -2)))
    car.append(Line3D(Point3D(3, 2, -2), Point3D(3, 1, -2)))
    car.append(Line3D(Point3D(3, 1, -2), Point3D(-3, 1, -2)))
    car.append(Line3D(Point3D(-3, 1, -2), Point3D(-3, 2, -2)))
    
    #Connectors
    car.append(Line3D(Point3D(-3, 2, 2), Point3D(-3, 2, -2)))
    car.append(Line3D(Point3D(-2, 3, 2), Point3D(-2, 3, -2)))
    car.append(Line3D(Point3D(2, 3, 2), Point3D(2, 3, -2)))
    car.append(Line3D(Point3D(3, 2, 2), Point3D(3, 2, -2)))
    car.append(Line3D(Point3D(3, 1, 2), Point3D(3, 1, -2)))
    car.append(Line3D(Point3D(-3, 1, 2), Point3D(-3, 1, -2)))

    return car

def loadTire():
    tire = []
    #Front Side
    tire.append(Line3D(Point3D(-1, .5, .5), Point3D(-.5, 1, .5)))
    tire.append(Line3D(Point3D(-.5, 1, .5), Point3D(.5, 1, .5)))
    tire.append(Line3D(Point3D(.5, 1, .5), Point3D(1, .5, .5)))
    tire.append(Line3D(Point3D(1, .5, .5), Point3D(1, -.5, .5)))
    tire.append(Line3D(Point3D(1, -.5, .5), Point3D(.5, -1, .5)))
    tire.append(Line3D(Point3D(.5, -1, .5), Point3D(-.5, -1, .5)))
    tire.append(Line3D(Point3D(-.5, -1, .5), Point3D(-1, -.5, .5)))
    tire.append(Line3D(Point3D(-1, -.5, .5), Point3D(-1, .5, .5)))

    #Back Side
    tire.append(Line3D(Point3D(-1, .5, -.5), Point3D(-.5, 1, -.5)))
    tire.append(Line3D(Point3D(-.5, 1, -.5), Point3D(.5, 1, -.5)))
    tire.append(Line3D(Point3D(.5, 1, -.5), Point3D(1, .5, -.5)))
    tire.append(Line3D(Point3D(1, .5, -.5), Point3D(1, -.5, -.5)))
    tire.append(Line3D(Point3D(1, -.5, -.5), Point3D(.5, -1, -.5)))
    tire.append(Line3D(Point3D(.5, -1, -.5), Point3D(-.5, -1, -.5)))
    tire.append(Line3D(Point3D(-.5, -1, -.5), Point3D(-1, -.5, -.5)))
    tire.append(Line3D(Point3D(-1, -.5, -.5), Point3D(-1, .5, -.5)))

    #Connectors
    tire.append(Line3D(Point3D(-1, .5, .5), Point3D(-1, .5, -.5)))
    tire.append(Line3D(Point3D(-.5, 1, .5), Point3D(-.5, 1, -.5)))
    tire.append(Line3D(Point3D(.5, 1, .5), Point3D(.5, 1, -.5)))
    tire.append(Line3D(Point3D(1, .5, .5), Point3D(1, .5, -.5)))
    tire.append(Line3D(Point3D(1, -.5, .5), Point3D(1, -.5, -.5)))
    tire.append(Line3D(Point3D(.5, -1, .5), Point3D(.5, -1, -.5)))
    tire.append(Line3D(Point3D(-.5, -1, .5), Point3D(-.5, -1, -.5)))
    tire.append(Line3D(Point3D(-1, -.5, .5), Point3D(-1, -.5, -.5)))
    
    return tire


DISPLAY_HEIGHT = 512
DISPLAY_WIDTH = 512

# Camera globals
HOME_CAMERA_X = 0.0
HOME_CAMERA_Y = 0.0
HOME_CAMERA_Z = 10.0
HOME_CAMERA_YAW = 180.0

CAMERA_X = HOME_CAMERA_X
CAMERA_Y = HOME_CAMERA_Y
CAMERA_Z = HOME_CAMERA_Z
CAMERA_YAW = HOME_CAMERA_YAW

NEAR_PLANE = 1.0
FAR_PLANE = 1000.0
FOV_X_DEG = 100.0
FOV_Y_DEG = 100.0
MOVE_STEP = 0.25
TURN_STEP = 2.0


def buildProjectionMatrix():

    # World-to-camera matrix
    yaw = CAMERA_YAW * pi / 180.0

    translate = np.matrix([
        [1.0, 0.0, 0.0, -CAMERA_X],
        [0.0, 1.0, 0.0, -CAMERA_Y],
        [0.0, 0.0, 1.0, -CAMERA_Z],
        [0.0, 0.0, 0.0, 1.0]
    ])

    rotate_y = np.matrix([
        [cos(-yaw), 0.0, sin(-yaw), 0.0],
        [0.0, 1.0, 0.0, 0.0],
        [-sin(-yaw), 0.0, cos(-yaw), 0.0],
        [0.0, 0.0, 0.0, 1.0]
    ])

    world_to_camera = rotate_y * translate

    # Perspective projection matrix (camera looks down +z in camera space)
    zoom_x = 1.0 / tan((FOV_X_DEG * pi / 180.0) / 2.0)
    zoom_y = 1.0 / tan((FOV_Y_DEG * pi / 180.0) / 2.0)
    q = FAR_PLANE / (FAR_PLANE - NEAR_PLANE)
    qn = (-FAR_PLANE * NEAR_PLANE) / (FAR_PLANE - NEAR_PLANE)

    projection = np.matrix([
        [zoom_x, 0.0, 0.0, 0.0],
        [0.0, zoom_y, 0.0, 0.0],
        [0.0, 0.0, q, qn],
        [0.0, 0.0, 1.0, 0.0]
    ])

    return projection * world_to_camera


def clipTest(pt1,pt2):

    def comp(pt, idx):
        return pt[idx, 0].item()

    x1, y1, z1, w1 = comp(pt1, 0), comp(pt1, 1), comp(pt1, 2), comp(pt1, 3)
    x2, y2, z2, w2 = comp(pt2, 0), comp(pt2, 1), comp(pt2, 2), comp(pt2, 3)

    # Reject if either endpoint is behind the near plane.
    if z1 < 0.0 or z2 < 0.0:
        return False

    # Reject if both endpoints fail the same frustum boundary test.
    if x1 < -w1 and x2 < -w2:
        return False
    if x1 > w1 and x2 > w2:
        return False
    if y1 < -w1 and y2 < -w2:
        return False
    if y1 > w1 and y2 > w2:
        return False
    if z1 > w1 and z2 > w2:
        return False

    return True

def toScreen(pt):

    # Homogeneous divide to canonical view space
    x_ndc = pt[0, 0].item() / pt[3, 0].item()
    y_ndc = pt[1, 0].item() / pt[3, 0].item()

    # Viewport transform
    viewport = np.matrix([
        [DISPLAY_WIDTH / 2.0, 0.0, DISPLAY_WIDTH / 2.0],
        [0.0, -DISPLAY_HEIGHT / 2.0, DISPLAY_HEIGHT / 2.0],
        [0.0, 0.0, 1.0]
    ])

    screen_pt = viewport * np.matrix([[x_ndc], [y_ndc], [1.0]])

    return Point(screen_pt[0, 0].item(), screen_pt[1, 0].item())


# Initialize the game engine
pygame.init()
 
# Define the colors we will use in RGB format
BLACK = (  0,   0,   0)
WHITE = (255, 255, 255)
BLUE =  (  0,   0, 255)
GREEN = (  0, 255,   0)
RED =   (255,   0,   0)

# Set the height and width of the screen
size = [DISPLAY_WIDTH, DISPLAY_HEIGHT]
screen = pygame.display.set_mode(size)

pygame.display.set_caption("Shape Drawing")
 
#Set needed variables
done = False
clock = pygame.time.Clock()
start = Point(0.0,0.0)
end = Point(0.0,0.0)
linelist = loadHouse()

#Loop until the user clicks the close button.
while not done:

 
    # This limits the while loop to a max of 100 times per second.
    # Leave this out and we will use all CPU we can.
    clock.tick(100)

    # Clear the screen and set the screen background
    screen.fill(BLACK)

    #Controller Code#
    #####################################################################

    for event in pygame.event.get():
        if event.type == pygame.QUIT: # If user clicked close
            done=True
            
    pressed = pygame.key.get_pressed()

    if pressed[pygame.K_h]:
        CAMERA_X = HOME_CAMERA_X
        CAMERA_Y = HOME_CAMERA_Y
        CAMERA_Z = HOME_CAMERA_Z
        CAMERA_YAW = HOME_CAMERA_YAW

    yaw = CAMERA_YAW * pi / 180.0
    forward_x = sin(yaw)
    forward_z = cos(yaw)
    right_x = cos(yaw)
    right_z = -sin(yaw)

    if pressed[pygame.K_a]:
        CAMERA_X -= right_x * MOVE_STEP
        CAMERA_Z -= right_z * MOVE_STEP
    if pressed[pygame.K_d]:
        CAMERA_X += right_x * MOVE_STEP
        CAMERA_Z += right_z * MOVE_STEP
    if pressed[pygame.K_w]:
        CAMERA_X += forward_x * MOVE_STEP
        CAMERA_Z += forward_z * MOVE_STEP
    if pressed[pygame.K_s]:
        CAMERA_X -= forward_x * MOVE_STEP
        CAMERA_Z -= forward_z * MOVE_STEP
    if pressed[pygame.K_q]:
        CAMERA_YAW += TURN_STEP
    if pressed[pygame.K_e]:
        CAMERA_YAW -= TURN_STEP
    if pressed[pygame.K_r]:
        CAMERA_Y += MOVE_STEP
    if pressed[pygame.K_f]:
        CAMERA_Y -= MOVE_STEP
        


    #Viewer Code#
    #####################################################################

    project = buildProjectionMatrix()

    for s in linelist:
        
        pt1_w = np.matrix([[s.start.x],[s.start.y],[s.start.z],[1]])
        pt2_w = np.matrix([[s.end.x],[s.end.y],[s.end.z],[1]])
        
        pt1_c = project*pt1_w
        pt2_c = project*pt2_w
        
        if clipTest(pt1_c,pt2_c):
            pt1_s = toScreen(pt1_c)
            pt2_s = toScreen(pt2_c)
            pygame.draw.line(screen, BLUE, (pt1_s.x, pt1_s.y), (pt2_s.x, pt2_s.y))

    # Go ahead and update the screen with what we've drawn.
    # This MUST happen after all the other drawing commands.
    pygame.display.flip()

# Be IDLE friendly
pygame.quit()
