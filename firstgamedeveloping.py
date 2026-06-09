import pygame

# Initialize pygame
pygame.init()

# Create game window
screen = pygame.display.set_mode((500, 500))
pygame.display.set_caption("My first game screen")

# Background color (Grey)
bg_color = (58, 58, 58)

# Load and resize image
image = pygame.image.load("image.png")  # Replace with your image file name
image = pygame.transform.scale(image, (300, 300))

# Get image rectangle and place it at the center
image_rect = image.get_rect(center=(250, 250))

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Fill background
    screen.fill(bg_color)

    # Draw image at center
    screen.blit(image, image_rect)

    # Update display
    pygame.display.update()

pygame.quit() 