import random

import pygame

from classes import Car



def calculate_path(city_map, pathfinder, startpoint, endpoint):
    if city_map is None or pathfinder is None or startpoint is None or endpoint is None:
        return []

    return pathfinder.pathfinding(
        city_map,
        (startpoint.x, startpoint.y),
        (endpoint.x, endpoint.y),
    )


def draw_city_map(screen, city_map):
    if city_map is None:
        return

    cube_size = 10
    colors = {
        ".": (150, 150, 150),
        "|": (0, 0, 0),
        "-": (0, 0, 0),
        "b": (0, 0, 0),
        "+": (0, 255, 0),
        "o": (0, 0, 0),
        "x": (255, 0, 0),
    }
    for y, row in enumerate(city_map):
        for x, road in enumerate(row):
            if road in colors:
                pygame.draw.rect(
                    screen,
                    colors[road],
                    (x * cube_size, y * cube_size, cube_size, cube_size),
                )



def draw_path(screen, screen2, path, alfa):
    screen2.fill((0, 0, 0, 0))
    
    cube_size = 10
    for x, y in path:
        pygame.draw.rect(
            screen2,
            (255, 255, 255, alfa),
            (x * cube_size, y * cube_size, cube_size, cube_size),
        )

    screen.blit(screen2, (0, 0))



def draw_objects(screen, startpoint, endpoint, cars):
    if startpoint is not None:    
        startpoint.draw(screen)
    
    if endpoint is not None:
        endpoint.draw(screen)

    if cars is not None:
        for car in cars:
            car.draw(screen)
            


def generateCar(city_map):

    road_cells = [
    (x, y)
    for y, row in enumerate(city_map)
    for x, tile in enumerate(row)
    if tile in ("|", "-", "+", "x", "o", "b")
    ]

    if len(road_cells) < 2:
        return None

    start, destination = random.sample(road_cells, 2)

    car = Car(start, (0, 0, 255), city_map)
    car.set_destination(destination)

    return car