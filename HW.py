import pygame

# Initialize Pygame
pygame.init()

# 1. Window size (500, 500)
screen_width = 500
screen_height = 500
screen = pygame.display.set_mode((screen_width, screen_height))

# 2. Set caption - My first game screen
pygame.display.set_caption("My first game screen")

# 4. Background colour - Grey (58, 58, 58)
grey_color = (58, 58, 58)

# 3. Load image and set size (300, 300)
# Replace 'your_image.png' with the actual path to your image file
image = pygame.image.load('football.png')
image = pygame.transform.scale(image, (300, 300))

# Calculate centre position
# Position = (Screen Width / 2 - Image Width / 2, Screen Height / 2 - Image Height / 2)
image_rect = image.get_rect(center=(screen_width // 2, screen_height // 2))

# Main game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill the background
    screen.fill(grey_color)

    # Draw the image at the centre
    screen.blit(image, image_rect)

    # Update the display
    pygame.display.flip()

pygame.quit()
