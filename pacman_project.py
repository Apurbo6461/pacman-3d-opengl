# from OpenGL.GL import *
# from OpenGL.GLU import *
# from OpenGL.GLUT import *
# from OpenGL.GLUT import GLUT_BITMAP_9_BY_15  # Added this line to fix the error
# import math
# import random
# import time


# # Function to check if a position (x, z) is within the maze and not a wall
# def can_move(x, z):      
#     if 0 <= int(x) < rows and 0 <= int(z) < cols:  # Check boundaries of the maze
#         return maze[int(x)][int(z)] != 1           # Return True if the cell is not a wall (1)
#     return False                                  # If out of bounds, movement is not allowed

# # Function to move all ghosts on the board
# def move_ghosts():
#     global game_end, points                         # Access global variables for game state
#     if game_end:                                   # If game is over, do nothing
#         return
#     for ghost in ghosts:                           # Loop through each ghost
#         directions = []                            # List to store possible move directions
#         if can_move(ghost["x"]-1, ghost["z"]):    # Check if ghost can move left
#             directions.append((-1, 0))            # Add left move to directions
#         if can_move(ghost["x"]+1, ghost["z"]):    # Check if ghost can move right
#             directions.append((1, 0))             # Add right move
#         if can_move(ghost["x"], ghost["z"]-1):    # Check if ghost can move backward
#             directions.append((0, -1))            # Add backward move
#         if can_move(ghost["x"], ghost["z"]+1):    # Check if ghost can move forward
#             directions.append((0, 1))             # Add forward move
        
#         if directions:                             # If there are possible moves
#             if not power_gain_mode and random.random() < 0.35:  # 35% chance to chase Pac-Man when not powered
#                 best = None
#                 best_dist = 1e9                     # Initialize best distance as very large
#                 for dx, dz in directions:           # Check all possible moves
#                     nx, nz = ghost["x"] + dx, ghost["z"] + dz
#                     dist = abs(nx - pac_x) + abs(nz - pac_z)  # Manhattan distance to Pac-Man
#                     if dist < best_dist:            # Choose move that minimizes distance
#                         best_dist = dist
#                         best = (dx, dz)
#                 if best:                            # If a best move is found
#                     ghost["x"] += best[0]           # Move ghost in x direction
#                     ghost["z"] += best[1]           # Move ghost in z direction
#             else:
#                 dx, dz = random.choice(directions)  # Otherwise, pick a random move
#                 ghost["x"] += dx
#                 ghost["z"] += dz
        
#         # Check collision with Pac-Man
#         if abs(ghost["x"] - pac_x) < 0.5 and abs(ghost["z"] - pac_z) < 0.5:
#             if power_gain_mode:                    # If Pac-Man has power, ghost is eaten
#                 ghost["x"], ghost["z"] = cols//2, rows//2  # Send ghost back to center
#                 points += 100                      # Add points for eating ghost
#             else:
#                 game_end = True                     # If not powered, game ends

# # Update game logic based on time
# def update_game():
#     global last_update_time, mouth_angle, mouth_direction, power_gain_mode
#     current = time.time()                           # Get current time
#     dt = current - last_update_time                 # Calculate time since last update
#     if dt >= ghost_speed:                           # If enough time passed for ghost movement
#         move_ghosts()                               # Move all ghosts
#         last_update_time = current                  # Update last update time
    
#     # Animate Pac-Man's mouth
#     mouth_angle += 6 * mouth_direction              # Increase or decrease angle
#     if mouth_angle > 45 or mouth_angle < 0:         # Reverse direction when reaching limits
#         mouth_direction *= -1
    
#     # Disable power mode after time expires
#     if power_gain_mode and time.time() > power_timer:
#         power_gain_mode = False

# # Display function for OpenGL
# def display():
#     glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)  # Clear screen and depth buffer
#     glLoadIdentity()                                     # Reset transformations
    
#     # Set camera position
#     gluLookAt(cols/2, 15, zoom, cols/2, 0, rows/2, 0, 1, 0)
    
#     # Draw ground
#     glColor3f(0.12, 0.12, 0.12)                          # Dark gray color
#     glBegin(GL_QUADS)                                    # Draw a quad for ground
#     glVertex3f(0, -0.5, 0)
#     glVertex3f(cols, -0.5, 0)
#     glVertex3f(cols, -0.5, rows)
#     glVertex3f(0, -0.5, rows)
#     glEnd()
    
#     draw_maze()                                          # Draw maze walls and items
    
#     for ghost in ghosts:                                 # Draw all ghosts
#         draw_bear_ghost(ghost["x"], ghost["y"], ghost["z"])
    
#     draw_pacman()                                        # Draw Pac-Man
    
#     # Display score
#     draw_text_3d(1, 6, 1, f"Points: {points}")
    
#     # Display power mode timer
#     if power_gain_mode:
#         remaining = max(0, int(power_timer - time.time()))
#         draw_text_3d(1, 5.6, 1, f"Power: {remaining}s")
    
#     # Display controls info
#     draw_text_3d(1, 5.2, 1, "Z: Zoom In  O: Zoom Out  R: Restart")
    
#     # Display game over message
#     if game_end:
#         draw_text_3d(cols/2-2, 3, rows/2, "GAME OVER!")
#         draw_text_3d(cols/2-3, 2.6, rows/2, "Press R to restart")
    
#     update_game()                                        # Update game logic
    
#     glutSwapBuffers()                                    # Swap buffers for smooth animation
#     glutPostRedisplay()                                  # Continuously refresh display

# # Keyboard input handler
# def keyboard(key, x, y):
#     global pac_x, pac_z, points, game_end, power_gain_mode, power_timer, zoom, ghost_speed
#     k = key.decode() if isinstance(key, bytes) else key  # Decode key for Python 3
    
#     # Camera zoom controls
#     if k in ('z', 'Z'):
#         zoom += 2
#         zoom = min(zoom, -6) if zoom > -6 else zoom
#     elif k in ('o', 'O'):
#         zoom -= 2
#         zoom = max(zoom, -70) if zoom < -70 else zoom
    
#     # Ghost speed adjustment
#     elif k == '[':
#         ghost_speed += 0.1
#         ghost_speed = min(ghost_speed, 2)
#     elif k == ']':
#         ghost_speed -= 0.1
#         ghost_speed = max(ghost_speed, 0.05)
    
#     # Restart game if over
#     if game_end and k in ('r', 'R'):
#         restart()
#         return
#     if game_end:
#         return
    
#     # Pac-Man movement controls
#     if k in ('s', 'S') and can_move(pac_x, pac_z-1):  # Move backward
#         pac_z -= 1
#     elif k in ('w', 'W') and can_move(pac_x, pac_z+1):  # Move forward
#         pac_z += 1
#     elif k in ('d', 'D') and can_move(pac_x-1, pac_z):  # Move left
#         pac_x -= 1
#     elif k in ('a', 'A') and can_move(pac_x+1, pac_z):  # Move right
#         pac_x += 1
    
#     # Collect items at current position
#     cx, cz = int(pac_x), int(pac_z)
#     if maze[cx][cz] == 2:                              # Small dot
#         points += 10
#         maze[cx][cz] = 0
#     elif maze[cx][cz] == 3:                            # Large dot
#         points += 50
#         maze[cx][cz] = 0
#     elif maze[cx][cz] == 4:                            # Power fruit
#         points += 25
#         maze[cx][cz] = 0
#         power_gain_mode = True
#         power_timer = time.time() + 10

# # Restart the game to initial state
# def restart():
#     global pac_x, pac_y, pac_z, game_end, points, power_gain_mode, power_timer, ghosts
#     pac_x, pac_y, pac_z = 1, 0.3, 1                     # Reset Pac-Man position
#     game_end = False                                    # Game is active
#     points = 0                                          # Reset score
#     power_gain_mode = False                              # Reset power mode
#     power_timer = 0                                     # Reset power timer
#     ghosts = [                                         # Reset ghosts to starting positions
#         {"x": 7, "y": 0.3, "z": 7},
#         {"x": 9, "y": 0.3, "z": 9},
#         {"x": 5, "y": 0.3, "z": 5}
#     ]

# # Initialize OpenGL settings
# def init():
#     glClearColor(0, 0, 0, 1)  # Black background

# # Handle window resize
# def reshape(w, h):
#     glViewport(0, 0, w, h)                          # Set viewport to window size
#     glMatrixMode(GL_PROJECTION)                     # Switch to projection matrix
#     glLoadIdentity()                                # Reset matrix
#     gluPerspective(60, w/h if h != 0 else 1, 0.1, 200.0)  # Set perspective projection
#     glMatrixMode(GL_MODELVIEW)                      # Switch back to modelview matrix

# # Main function to start OpenGL game loop
# def main():
#     glutInit(sys.argv)                              # Initialize GLUT
#     glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)  # Enable double buffering, RGB color, depth
#     glutInitWindowSize(1024, 768)                   # Set window size
#     glutCreateWindow(b"Pac-Man Human + Bear Ghosts + Fruits + Power")  # Create window with title
#     init()                                          # Call OpenGL init function
#     glutDisplayFunc(display)                        # Set display callback
#     glutReshapeFunc(reshape)                        # Set reshape callback
#     glutKeyboardFunc(keyboard)                      # Set keyboard callback
#     glutMainLoop()                                  # Enter main loop

# # Run the game if script is executed
# if __name__ == "__main__":
#     main()
    
    
    
import math
from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import sys
import random
import time
scene = 0
c_scene0={
    "c1": 0
}
# Animation variables for home screen
batman_x2d = 100  # Starting position
batman_y2d = 200
ghost_x2d = 50
ghost_y2d = 200
animation_speed2d = 2
batman_frame2d = 0
ghost_frame2d = 0
time1=time2=time3=0
#others
# -----------------------------
# Game settings / state
# -----------------------------
zoom = -50
pac_x, pac_y, pac_z = 1, 0.3, 1
game_end = False
points = 0
power_gain_mode = False
power_timer = 0
mouth_angle = 30
mouth_direction = 1
ghost_speed = 0.7  # seconds between ghost moves

last_update_time = time.time()

ghosts = [
    {"x": 7, "y": 0.3, "z": 7},
    {"x": 9, "y": 0.3, "z": 9},
    {"x": 5, "y": 0.3, "z": 5},
]

maze = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,2,2,2,1,2,3,2,2,3,1,2,2,2,1],
    [1,2,1,2,1,2,1,1,1,2,1,2,1,2,1],
    [1,2,2,2,2,3,2,2,3,2,2,2,2,2,1],
    [1,1,1,3,1,1,1,3,1,1,1,2,1,1,1],
    [1,2,2,2,2,2,3,2,2,4,2,2,2,3,1],
    [1,3,1,2,1,1,1,2,2,1,1,2,1,4,1],
    [1,3,2,2,2,2,2,2,4,2,2,2,2,3,1],
    [1,1,1,2,1,1,1,1,1,2,1,2,1,1,1],
    [1,4,2,2,1,2,2,3,2,2,1,2,2,2,1],
    [1,2,1,2,1,1,1,1,1,3,1,2,1,2,1],
    [1,2,2,2,3,2,2,4,2,2,2,2,3,2,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
]
rows, cols = len(maze), len(maze[0])

# -----------------------------
# Drawing helpers
# -----------------------------
#others

def draw_cube(x, y, z, shape=1, color=(0.5,0.5,0.5)):
    glColor3fv(color)
    glPushMatrix()
    glTranslatef(x, y, z)
    glutSolidCube(shape)
    glPopMatrix()

def draw_sphere(x, y, z, radius, color):
    glColor3fv(color)
    glPushMatrix()
    glTranslatef(x, y, z)
    glutSolidSphere(radius, 30, 30)
    glPopMatrix()

def draw_torus(x, y, z, inside, outside, color):
    glColor3fv(color)
    glPushMatrix()
    glTranslatef(x, y, z)
    
    # Draw torus using triangles instead of glutSolidTorus
    num_segments = 18  # Number of segments around the major radius
    num_sides = 12     # Number of sides around the minor radius
    
    for i in range(num_segments):
        theta0 = 2.0 * math.pi * i / num_segments
        theta1 = 2.0 * math.pi * (i + 1) / num_segments
        
        for j in range(num_sides):
            phi0 = 2.0 * math.pi * j / num_sides
            phi1 = 2.0 * math.pi * (j + 1) / num_sides
            
            # Calculate vertices for this segment
            x0 = (outside + inside * math.cos(phi0)) * math.cos(theta0)
            y0 = (outside + inside * math.cos(phi0)) * math.sin(theta0)
            z0 = inside * math.sin(phi0)
            
            x1 = (outside + inside * math.cos(phi1)) * math.cos(theta0)
            y1 = (outside + inside * math.cos(phi1)) * math.sin(theta0)
            z1 = inside * math.sin(phi1)
            
            x2 = (outside + inside * math.cos(phi1)) * math.cos(theta1)
            y2 = (outside + inside * math.cos(phi1)) * math.sin(theta1)
            z2 = inside * math.sin(phi1)
            
            x3 = (outside + inside * math.cos(phi0)) * math.cos(theta1)
            y3 = (outside + inside * math.cos(phi0)) * math.sin(theta1)
            z3 = inside * math.sin(phi0)
            
            # Draw two triangles to form a quad
            glBegin(GL_TRIANGLES)
            glVertex3f(x0, y0, z0)
            glVertex3f(x1, y1, z1)
            glVertex3f(x2, y2, z2)
            
            glVertex3f(x0, y0, z0)
            glVertex3f(x2, y2, z2)
            glVertex3f(x3, y3, z3)
            glEnd()
    
    glPopMatrix()
# -----------------------------
# Human Pac-Man
# -----------------------------
def draw_pacman():
    glPushMatrix()
    glTranslatef(pac_x, pac_y, pac_z)
    cal = 0.05 * (1.0 if power_gain_mode else 0.0)
    glTranslatef(0, cal, 0)
    draw_sphere(0,0,0,0.28,(1,1,0))
    glPushMatrix()
    glTranslatef(0, -0.45, 0)
    glRotatef(-90,1,0,0)
    quad = gluNewQuadric()
    glColor3f(1.0,1.0,0.3)
    gluCylinder(quad,0.22,0.22,0.6,16,8)
    glPopMatrix()
    draw_sphere(-0.35,-0.15,0,0.12,(1,1,0))
    draw_sphere(0.35,-0.15,0,0.12,(1,1,0))
    draw_sphere(-0.14,-0.95,0,0.12,(1,1,0))
    draw_sphere(0.14,-0.95,0,0.12,(1,1,0))
    glPopMatrix()

# -----------------------------
# Bear Ghosts
# -----------------------------
def draw_bear_ghost(x,y,z):
    glPushMatrix()
    glTranslatef(x,y,z)
    draw_sphere(0,0,0,0.32,(0.55,0.33,0.15))
    glPushMatrix()
    glTranslatef(0,0.36,0)
    draw_sphere(0,0,0,0.18,(0.55,0.33,0.15))
    draw_sphere(-0.12,0.20,0,0.06,(0.55,0.33,0.15))
    draw_sphere(0.12,0.20,0,0.06,(0.55,0.33,0.15))
    draw_sphere(-0.06,0.05,0.12,0.04,(1,1,1))
    draw_sphere(0.06,0.05,0.12,0.04,(1,1,1))
    draw_sphere(-0.06,0.05,0.16,0.015,(0,0,0))
    draw_sphere(0.06,0.05,0.16,0.015,(0,0,0))
    glPopMatrix()
    glPopMatrix()

# -----------------------------
# Maze
# -----------------------------
def draw_maze():
    for i in range(rows):
        for j in range(cols):
            cell = maze[i][j]
            if cell==1:
                draw_cube(i,0,j,1.0,(0.85,0.85,0.85))
            elif cell==2:
                draw_sphere(i,0.18,j,0.08,(1,1,1))
            elif cell==3:
                if (i+j)%2==0:
                    draw_sphere(i,0.28,j,0.22,(1,0.55,0))
                else:
                    draw_torus(i,0.25,j,0.04,0.15,(1,1,0))
            elif cell==4:
                draw_sphere(i,0.28,j,0.16,(0,0.9,0))

# -----------------------------
# 3D Text helper
# -----------------------------
def draw_text_3d(x,y,z,text):
    modelview = glGetDoublev(GL_MODELVIEW_MATRIX)
    projection = glGetDoublev(GL_PROJECTION_MATRIX)
    viewport = glGetIntegerv(GL_VIEWPORT)
    winX, winY, winZ = gluProject(x, y, z, modelview, projection, viewport)
    glWindowPos2i(int(winX), int(winY))
    for ch in text:
        glutBitmapCharacter(GLUT_BITMAP_9_BY_15, ord(ch))

def can_move(x,z):
    if 0<=int(x)<rows and 0<=int(z)<cols:
        return maze[int(x)][int(z)]!=1
    return False

def move_ghosts():
    global game_end, points
    if game_end: 
        return
    for ghost in ghosts:
        directions=[]
        if can_move(ghost["x"]-1,ghost["z"]): 
            directions.append((-1,0))
        if can_move(ghost["x"]+1,ghost["z"]): 
            directions.append((1,0))
        if can_move(ghost["x"],ghost["z"]-1): 
            directions.append((0,-1))
        if can_move(ghost["x"],ghost["z"]+1): 
            directions.append((0,1))
        if directions:
            if not power_gain_mode and random.random()<0.35:
                best=None; best_dist=1e9
                for dx,dz in directions:
                    nx,nz=ghost["x"]+dx,ghost["z"]+dz
                    dist=abs(nx-pac_x)+abs(nz-pac_z)
                    if dist<best_dist:
                        best_dist=dist; best=(dx,dz)
                if best:
                    ghost["x"]+=best[0]; ghost["z"]+=best[1]
            else:
                dx,dz=random.choice(directions)
                ghost["x"]+=dx; ghost["z"]+=dz
        if abs(ghost["x"]-pac_x)<0.5 and abs(ghost["z"]-pac_z)<0.5:
            if power_gain_mode:
                ghost["x"],ghost["z"]=cols//2,rows//2
                points+=100
            else:
                game_end=True

# -----------------------------
# Update game state (time-based)
# -----------------------------
def update_game():
    global last_update_time, mouth_angle, mouth_direction, power_gain_mode
    current = time.time()
    dt = current - last_update_time
    if dt >= ghost_speed:
        move_ghosts()
        last_update_time = current
    # mouth animation
    mouth_angle += 6*mouth_direction
    if mouth_angle>45 or mouth_angle<0:
        mouth_direction*=-1
    if power_gain_mode and time.time()>power_timer:
        power_gain_mode=False


def draw_batman2d(x, y, frame):
    """Draw Batman with running animation"""
    glPushMatrix()
    glTranslatef(x, y, 0)
    
    # Body (black)
    glColor3f(0.1, 0.1, 0.1)
    glBegin(GL_QUADS)
    glVertex2f(-15, -20)
    glVertex2f(15, -20)
    glVertex2f(15, 20)
    glVertex2f(-15, 20)
    glEnd()
    
    # Cape (dark blue) - animated with frame
    glColor3f(0.0, 0.0, 0.3)
    glBegin(GL_TRIANGLES)
    if frame % 2 == 0:
        glVertex2f(-15, 0)
        glVertex2f(-30, -30)
        glVertex2f(-15, -20)
    else:
        glVertex2f(-15, 10)
        glVertex2f(-35, -20)
        glVertex2f(-15, -10)
    glEnd()
    
    # Head
    glColor3f(0.1, 0.1, 0.1)
    glutSolidSphere(10, 20, 20)
    
    # Batman logo (yellow)
    glColor3f(1.0, 0.8, 0.0)
    glBegin(GL_TRIANGLES)
    glVertex2f(0, 5)
    glVertex2f(-8, -5)
    glVertex2f(8, -5)
    glEnd()
    
    # Legs - animated running
    glColor3f(0.1, 0.1, 0.1)
    if frame % 2 == 0:
        # Right leg forward
        glBegin(GL_QUADS)
        glVertex2f(-8, -20)
        glVertex2f(-3, -20)
        glVertex2f(-3, -40)
        glVertex2f(-8, -40)
        # Left leg back
        glVertex2f(3, -20)
        glVertex2f(8, -20)
        glVertex2f(13, -35)
        glVertex2f(8, -35)
        glEnd()
    else:
        # Left leg forward
        glBegin(GL_QUADS)
        glVertex2f(3, -20)
        glVertex2f(8, -20)
        glVertex2f(8, -40)
        glVertex2f(3, -40)
        # Right leg back
        glVertex2f(-8, -20)
        glVertex2f(-3, -20)
        glVertex2f(-13, -35)
        glVertex2f(-8, -35)
        glEnd()
    
    glPopMatrix()

def draw_chasing_ghost2d(x, y, frame):
    """Draw ghost with chasing animation using only triangles, lines and rectangles"""
    glPushMatrix()
    glTranslatef(x, y, 0)
    
    # Ghost body (white with transparency) - using triangles and rectangles
    glColor4f(1.0, 1.0, 1.0, 0.8)
    
    # Draw ghost body as multiple triangles and rectangles
    # Main body rectangle
    glBegin(GL_QUADS)
    glVertex2f(-20, 0)
    glVertex2f(20, 0)
    glVertex2f(20, 25)
    glVertex2f(-20, 25)
    glEnd()
    
    # Top curved part using triangles
    glBegin(GL_TRIANGLES)
    # Left side triangle
    glVertex2f(-20, 25)
    glVertex2f(0, 40)
    glVertex2f(-20, 30)
    # Right side triangle
    glVertex2f(20, 25)
    glVertex2f(20, 30)
    glVertex2f(0, 40)
    # Center triangle
    glVertex2f(-20, 30)
    glVertex2f(0, 40)
    glVertex2f(20, 30)
    glEnd()
    
    # Wavy bottom - animated using individual triangles
    for i in range(6):
        x_pos = -20 + i * 8
        next_x = x_pos + 8
        wave_height = 8 * math.sin((frame * 0.2) + i * 0.8)
        next_wave = 8 * math.sin((frame * 0.2) + (i + 1) * 0.8)
        
        glBegin(GL_TRIANGLES)
        glVertex2f(x_pos, 0)
        glVertex2f(next_x, 0)
        glVertex2f(x_pos + 4, wave_height - 12)
        glEnd()
    
    # Outline of ghost using lines
    glColor3f(0.5, 0.5, 0.5)
    glBegin(GL_LINES)
    # Bottom outline
    for i in range(6):
        x_pos = -20 + i * 8
        next_x = x_pos + 8
        wave_height = 8 * math.sin((frame * 0.2) + i * 0.8)
        next_wave = 8 * math.sin((frame * 0.2) + (i + 1) * 0.8)
        
        glVertex2f(x_pos, 0)
        glVertex2f(x_pos + 4, wave_height - 12)
        glVertex2f(x_pos + 4, wave_height - 12)
        glVertex2f(next_x, 0)
    
    # Body outline
    glVertex2f(-20, 0)
    glVertex2f(-20, 25)
    glVertex2f(-20, 25)
    glVertex2f(-20, 30)
    glVertex2f(-20, 30)
    glVertex2f(0, 40)
    glVertex2f(0, 40)
    glVertex2f(20, 30)
    glVertex2f(20, 30)
    glVertex2f(20, 25)
    glVertex2f(20, 25)
    glVertex2f(20, 0)
    glEnd()
    
    # Eyes (black) - drawn as triangles
    glColor3f(0.0, 0.0, 0.0)
    # Animated eye movement based on frame
    eye_offset = 2 * math.sin(frame * 0.1)
    
    # Left eye (triangle)
    glBegin(GL_TRIANGLES)
    glVertex2f(-12, 18)
    glVertex2f(-8, 22)
    glVertex2f(-4, 18)
    glEnd()
    
    # Right eye (triangle)
    glBegin(GL_TRIANGLES)
    glVertex2f(4 + eye_offset, 18)
    glVertex2f(8 + eye_offset, 22)
    glVertex2f(12 + eye_offset, 18)
    glEnd()
    
    glPopMatrix()
#mains
def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    gluLookAt(cols/2,15,zoom,cols/2,0,rows/2,0,1,0)
    # Ground
    glColor3f(0.12,0.12,0.12)
    glBegin(GL_QUADS)
    glVertex3f(0,-0.5,0)
    glVertex3f(cols,-0.5,0)
    glVertex3f(cols,-0.5,rows)
    glVertex3f(0,-0.5,rows)
    glEnd()
    draw_maze()
    for ghost in ghosts:
        draw_bear_ghost(ghost["x"],ghost["y"],ghost["z"])
    draw_pacman()
    draw_text_3d(1,6,1,f"Points: {points}")
    if power_gain_mode:
        remaining = max(0,int(power_timer-time.time()))
        draw_text_3d(1,5.6,1,f"Power: {remaining}s")
    draw_text_3d(1,5.2,1,"Z: Zoom In  O: Zoom Out  R: Restart")
    if game_end:
        draw_text_3d(cols/2-2,3,rows/2,"GAME OVER!")
        draw_text_3d(cols/2-3,2.6,rows/2,"Press R to restart")
    update_game()
    glutSwapBuffers()
    glutPostRedisplay()  # continuous loop

def scene_main_menu2d():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    
    # Set up orthographic projection for 2D text rendering
    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, 1000, 0, 700)  # Match window size
    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()
    # DRAW ANIMATION HERE - Add this section
    draw_batman2d(batman_x2d, batman_y2d, batman_frame2d)
    draw_chasing_ghost2d(ghost_x2d, ghost_y2d, ghost_frame2d)

    global c_scene0
    # Set text color (white)
    glColor3f(1.0, 1.0, 1.0)
    
    # Draw menu title
    glRasterPos2f(400, 600)  # Position
    title = "MAIN MENU"
    for character in title:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(character))
    
    # Draw menu options
    if c_scene0["c1"]==0:
        glColor3f(0.2, 0.4, 0.5)
    else:
        glColor3f(1.0, 1.0, 1.0)
    glRasterPos2f(450, 500)
    
    option1 = "1: Start"
    for character in option1:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(character))
    if c_scene0["c1"]==1:
        glColor3f(0.2, 0.4, 0.5)
    else:
        glColor3f(1.0, 1.0, 1.0)
    glRasterPos2f(450, 450)
    option2 = "2: Settings"
    for character in option2:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(character))
    if c_scene0["c1"]==2:
        glColor3f(0.2, 0.4, 0.5)
    else:
        glColor3f(1.0, 1.0, 1.0)
    glRasterPos2f(450, 400)
    option3 = "3: Exit"
    for character in option3:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(character))
    
    # Restore previous projection and modelview matrices
    glPopMatrix()
    glMatrixMode(GL_PROJECTION)
    glPopMatrix()
    glMatrixMode(GL_MODELVIEW)
    
    glutSwapBuffers()
    
# keys
def keybord_keys(key, x, y):
    global scene
    if scene == 0:
        keybord_keys_0(key=key, x=x, y=y)

def keybord_keys_0(key, x, y):
    pass

def display_scene():
    global scene
    if scene == 0:
        scene_main_menu2d()
    if scene == 1:
        display()

# Mouse listener function
def mouseListener(button, state, x, y):
    global scene
    if scene == 0:
        mouseListener_0(button, state, x, y)

def mouseListener_0(button, state, x, y):
    pass

# Special key listener function
def specialKeyListener(key, x, y):
    global scene
    if scene == 0:
        specialKeyListener_0(key, x, y)

def specialKeyListener_0(key, x, y):
    global c_scene0, scene
    if key==GLUT_KEY_UP:
        c_scene0["c1"]-=1
    if key==GLUT_KEY_DOWN:
        c_scene0["c1"]+=1
    if c_scene0["c1"]>2:
        c_scene0["c1"]=2
    if c_scene0["c1"]<0:
        c_scene0["c1"]=0
    if key== GLUT_KEY_RIGHT:
        if c_scene0["c1"]==2:
            glutLeaveMainLoop()
        if c_scene0["c1"]==0:
            scene=1
            
    glutPostRedisplay()

# Keyboard listener function
def keyboardListener(key, x, y):
    global scene
    if scene == 0:
        keyboardListener_0(key, x, y)
    if scene == 1:
        keyboard(key, x, y)

def keyboardListener_0(key, x, y):
    pass

# Idle function
def idle():
    global scene,time1,time2,time3
    time3+=1
    time3= time3 %10000

    if scene == 0:
        idle_0()

def idle_0():
    global time3
    if time3==2:
        global batman_x2d, ghost_x2d, batman_frame2d, ghost_frame2d, animation_speed2d
        
        # Update animation frames
        batman_frame2d += 1
        ghost_frame2d += 1
        
        # Move Batman and ghost
        batman_x2d += animation_speed2d
        ghost_x2d += animation_speed2d + 1  # Ghost is slightly faster
        
        # Reset positions when they go off screen
        if batman_x2d > 1100:
            batman_x2d = -100
            ghost_x2d = -150
        
        glutPostRedisplay()
    else:
        pass
    
def restart():
    global pac_x, pac_y, pac_z, game_end, points, power_gain_mode, power_timer, ghosts
    pac_x, pac_y, pac_z = 1, 0.3, 1                     # Reset Pac-Man position
    game_end = False                                    # Game is active
    points = 0                                          # Reset score
    power_gain_mode = False                              # Reset power mode
    power_timer = 0                                     # Reset power timer
    ghosts = [                                         # Reset ghosts to starting positions
        {"x": 7, "y": 0.3, "z": 7},
        {"x": 9, "y": 0.3, "z": 9},
        {"x": 5, "y": 0.3, "z": 5}]
def keyboard(key,x,y):
    global pac_x,pac_z,points,game_end,power_gain_mode,power_timer,zoom,ghost_speed
    k=key.decode() if isinstance(key,bytes) else key
    if k in ('z','Z'): zoom+=2; zoom=min(zoom,-6) if zoom>-6 else zoom
    elif k in ('o','O'): zoom-=2; zoom=max(zoom,-70) if zoom<-70 else zoom
    elif k=='[': ghost_speed+=0.1; ghost_speed=min(ghost_speed,2)
    elif k==']': ghost_speed-=0.1; ghost_speed=max(ghost_speed,0.05)
    if game_end and k in ('r','R'): 
        restart(); return
    if game_end: 
        return
    if k in ('s','S') and can_move(pac_x,pac_z-1): 
        pac_z-=1
    elif k in ('w','W') and can_move(pac_x,pac_z+1): 
        pac_z+=1
    elif k in ('d','D') and can_move(pac_x-1,pac_z): 
        pac_x-=1
    elif k in ('a','A') and can_move(pac_x+1,pac_z): 
        pac_x+=1
    cx,cz=int(pac_x),int(pac_z)
    if maze[cx][cz]==2: 
        points+=10; maze[cx][cz]=0
    elif maze[cx][cz]==3: 
        points+=50; maze[cx][cz]=0
    elif maze[cx][cz]==4: 
        points+=25; maze[cx][cz]=0; power_gain_mode=True; power_timer=time.time()+10

def reshape(w,h):
    glViewport(0,0,w,h)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(60, w/h if h!=0 else 1, 0.1, 200.0)
    glMatrixMode(GL_MODELVIEW)
def init():
    glClearColor(0,0,0,1)
def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)  # Double buffering, RGB color, depth test
    glutInitWindowSize(1000, 800)  # Window size
    glutInitWindowPosition(0, 0)  # Window position
    wind = glutCreateWindow(b"3D OpenGL Intro")  # Create the window
    init()
    glutDisplayFunc(display_scene)  # Register display function
    glutReshapeFunc(reshape)
    glutKeyboardFunc(keyboardListener)  # Register keyboard listener
    glutSpecialFunc(specialKeyListener)
    glutMouseFunc(mouseListener)
    glutIdleFunc(idle)

    glutMainLoop()  # Enter the GLUT main loop

if __name__ == "__main__":
    main()