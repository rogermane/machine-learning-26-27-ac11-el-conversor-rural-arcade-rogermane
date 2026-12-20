@namespace
class SpriteKind:
    Arbol = SpriteKind.create()
    Casa = SpriteKind.create()
    NPC = SpriteKind.create()

def on_down_pressed():
    animation.run_image_animation(mySprite,
        [img("""
                . . . . . . f f f f . . . . . .
                . . . . f f f 2 2 f f f . . . .
                . . . f f f 2 2 2 2 f f f . . .
                . . f f f e e e e e e f f f . .
                . . f f e 2 2 2 2 2 2 e e f . .
                . . f e 2 f f f f f f 2 e f . .
                . . f f f f e e e e f f f f . .
                . f f e f b f 4 4 f b f e f f .
                . f e e 4 1 f d d f 1 4 e e f .
                . . f e e d d d d d d e e f . .
                . . . f e e 4 4 4 4 e e f . . .
                . . e 4 f 2 2 2 2 2 2 f 4 e . .
                . . 4 d f 2 2 2 2 2 2 f d 4 . .
                . . 4 4 f 4 4 5 5 4 4 f 4 4 . .
                . . . . . f f f f f f . . . . .
                . . . . . f f . . f f . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . . . f f f f . . . . . .
                . . . . f f f 2 2 f f f . . . .
                . . . f f f 2 2 2 2 f f f . . .
                . . f f f e e e e e e f f f . .
                . . f f e 2 2 2 2 2 2 e e f . .
                . f f e 2 f f f f f f 2 e f f .
                . f f f f f e e e e f f f f f .
                . . f e f b f 4 4 f b f e f . .
                . . f e 4 1 f d d f 1 4 e f . .
                . . . f e 4 d d d d 4 e f e . .
                . . f e f 2 2 2 2 e d d 4 e . .
                . . e 4 f 2 2 2 2 e d d e . . .
                . . . . f 4 4 5 5 f e e . . . .
                . . . . f f f f f f f . . . . .
                . . . . f f f . . . . . . . . .
                """),
            img("""
                . . . . . . f f f f . . . . . .
                . . . . f f f 2 2 f f f . . . .
                . . . f f f 2 2 2 2 f f f . . .
                . . f f f e e e e e e f f f . .
                . . f f e 2 2 2 2 2 2 e e f . .
                . . f e 2 f f f f f f 2 e f . .
                . . f f f f e e e e f f f f . .
                . f f e f b f 4 4 f b f e f f .
                . f e e 4 1 f d d f 1 4 e e f .
                . . f e e d d d d d d e e f . .
                . . . f e e 4 4 4 4 e e f . . .
                . . e 4 f 2 2 2 2 2 2 f 4 e . .
                . . 4 d f 2 2 2 2 2 2 f d 4 . .
                . . 4 4 f 4 4 5 5 4 4 f 4 4 . .
                . . . . . f f f f f f . . . . .
                . . . . . f f . . f f . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . . . f f f f . . . . . .
                . . . . f f f 2 2 f f f . . . .
                . . . f f f 2 2 2 2 f f f . . .
                . . f f f e e e e e e f f f . .
                . . f e e 2 2 2 2 2 2 e f f . .
                . f f e 2 f f f f f f 2 e f f .
                . f f f f f e e e e f f f f f .
                . . f e f b f 4 4 f b f e f . .
                . . f e 4 1 f d d f 1 4 e f . .
                . . e f e 4 d d d d 4 e f . . .
                . . e 4 d d e 2 2 2 2 f e f . .
                . . . e d d e 2 2 2 2 f 4 e . .
                . . . . e e f 5 5 4 4 f . . . .
                . . . . . f f f f f f f . . . .
                . . . . . . . . . f f f . . . .
                """)],
        100,
        True)
controller.down.on_event(ControllerButtonEvent.PRESSED, on_down_pressed)

def on_right_pressed():
    animation.run_image_animation(mySprite,
        [img("""
                . . . . . . f f f f f f . . . .
                . . . . f f e e e e f 2 f . . .
                . . . f f e e e e f 2 2 2 f . .
                . . . f e e e f f e e e e f . .
                . . . f f f f e e 2 2 2 2 e f .
                . . . f e 2 2 2 f f f f e 2 f .
                . . f f f f f f f e e e f f f .
                . . f f e 4 4 e b f 4 4 e e f .
                . . f e e 4 d 4 1 f d d e f . .
                . . . f e e e 4 d d d d f . . .
                . . . . f f e e 4 4 4 e f . . .
                . . . . . 4 d d e 2 2 2 f . . .
                . . . . . e d d e 2 2 2 f . . .
                . . . . . f e e f 4 5 5 f . . .
                . . . . . . f f f f f f . . . .
                . . . . . . . f f f . . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . . . f f f f f f . . . .
                . . . . f f e e e e f 2 f . . .
                . . . f f e e e e f 2 2 2 f . .
                . . . f e e e f f e e e e f . .
                . . . f f f f e e 2 2 2 2 e f .
                . . . f e 2 2 2 f f f f e 2 f .
                . . f f f f f f f e e e f f f .
                . . f f e 4 4 e b f 4 4 e e f .
                . . f e e 4 d 4 1 f d d e f . .
                . . . f e e e e e d d d f . . .
                . . . . . f 4 d d e 4 e f . . .
                . . . . . f e d d e 2 2 f . . .
                . . . . f f f e e f 5 5 f f . .
                . . . . f f f f f f f f f f . .
                . . . . . f f . . . f f f . . .
                """),
            img("""
                . . . . . . f f f f f f . . . .
                . . . . f f e e e e f 2 f . . .
                . . . f f e e e e f 2 2 2 f . .
                . . . f e e e f f e e e e f . .
                . . . f f f f e e 2 2 2 2 e f .
                . . . f e 2 2 2 f f f f e 2 f .
                . . f f f f f f f e e e f f f .
                . . f f e 4 4 e b f 4 4 e e f .
                . . f e e 4 d 4 1 f d d e f . .
                . . . f e e e 4 d d d d f . . .
                . . . . f f e e 4 4 4 e f . . .
                . . . . . 4 d d e 2 2 2 f . . .
                . . . . . e d d e 2 2 2 f . . .
                . . . . . f e e f 4 5 5 f . . .
                . . . . . . f f f f f f . . . .
                . . . . . . . f f f . . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . . . f f f f f f . . . .
                . . . . f f e e e e f 2 f . . .
                . . . f f e e e e f 2 2 2 f . .
                . . . f e e e f f e e e e f . .
                . . . f f f f e e 2 2 2 2 e f .
                . . . f e 2 2 2 f f f f e 2 f .
                . . f f f f f f f e e e f f f .
                . . f f e 4 4 e b f 4 4 e e f .
                . . f e e 4 d 4 1 f d d e f . .
                . . . f e e e 4 d d d d f . . .
                . . . . 4 d d e 4 4 4 e f . . .
                . . . . e d d e 2 2 2 2 f . . .
                . . . . f e e f 4 4 5 5 f f . .
                . . . . f f f f f f f f f f . .
                . . . . . f f . . . f f f . . .
                """)],
        100,
        True)
controller.right.on_event(ControllerButtonEvent.PRESSED, on_right_pressed)

def on_left_pressed():
    animation.run_image_animation(mySprite,
        [img("""
                . . . . f f f f f f . . . . . .
                . . . f 2 f e e e e f f . . . .
                . . f 2 2 2 f e e e e f f . . .
                . . f e e e e f f e e e f . . .
                . f e 2 2 2 2 e e f f f f . . .
                . f 2 e f f f f 2 2 2 e f . . .
                . f f f e e e f f f f f f f . .
                . f e e 4 4 f b e 4 4 e f f . .
                . . f e d d f 1 4 d 4 e e f . .
                . . . f d d d d 4 e e e f . . .
                . . . f e 4 4 4 e e f f . . . .
                . . . f 2 2 2 e d d 4 . . . . .
                . . . f 2 2 2 e d d e . . . . .
                . . . f 5 5 4 f e e f . . . . .
                . . . . f f f f f f . . . . . .
                . . . . . . f f f . . . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . f f f f f f . . . . . .
                . . . f 2 f e e e e f f . . . .
                . . f 2 2 2 f e e e e f f . . .
                . . f e e e e f f e e e f . . .
                . f e 2 2 2 2 e e f f f f . . .
                . f 2 e f f f f 2 2 2 e f . . .
                . f f f e e e f f f f f f f . .
                . f e e 4 4 f b e 4 4 e f f . .
                . . f e d d f 1 4 d 4 e e f . .
                . . . f d d d e e e e e f . . .
                . . . f e 4 e d d 4 f . . . . .
                . . . f 2 2 e d d e f . . . . .
                . . f f 5 5 f e e f f f . . . .
                . . f f f f f f f f f f . . . .
                . . . f f f . . . f f . . . . .
                """),
            img("""
                . . . . f f f f f f . . . . . .
                . . . f 2 f e e e e f f . . . .
                . . f 2 2 2 f e e e e f f . . .
                . . f e e e e f f e e e f . . .
                . f e 2 2 2 2 e e f f f f . . .
                . f 2 e f f f f 2 2 2 e f . . .
                . f f f e e e f f f f f f f . .
                . f e e 4 4 f b e 4 4 e f f . .
                . . f e d d f 1 4 d 4 e e f . .
                . . . f d d d d 4 e e e f . . .
                . . . f e 4 4 4 e e f f . . . .
                . . . f 2 2 2 e d d 4 . . . . .
                . . . f 2 2 2 e d d e . . . . .
                . . . f 5 5 4 f e e f . . . . .
                . . . . f f f f f f . . . . . .
                . . . . . . f f f . . . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . f f f f f f . . . . . .
                . . . f 2 f e e e e f f . . . .
                . . f 2 2 2 f e e e e f f . . .
                . . f e e e e f f e e e f . . .
                . f e 2 2 2 2 e e f f f f . . .
                . f 2 e f f f f 2 2 2 e f . . .
                . f f f e e e f f f f f f f . .
                . f e e 4 4 f b e 4 4 e f f . .
                . . f e d d f 1 4 d 4 e e f . .
                . . . f d d d d 4 e e e f . . .
                . . . f e 4 4 4 e d d 4 . . . .
                . . . f 2 2 2 2 e d d e . . . .
                . . f f 5 5 4 4 f e e f . . . .
                . . f f f f f f f f f f . . . .
                . . . f f f . . . f f . . . . .
                """)],
        100,
        True)
controller.left.on_event(ControllerButtonEvent.PRESSED, on_left_pressed)

def on_a_pressed():
    global menuVendedor, vendedorAbierto
    if mySprite.overlaps_with(vandedor) and vendedorAbierto == 0:
        menuVendedor = miniMenu.create_menu(miniMenu.create_menu_item("6 Arboles " + "-> " + "1 Gallina"),
            miniMenu.create_menu_item("2 Arboles " + "-> " + "1.5Kg de Patatas"),
            miniMenu.create_menu_item("5 Arboles " + "-> " + "1 Cabra"),
            miniMenu.create_menu_item("3 Arboles " + "-> " + "12 Huevos"),
            miniMenu.create_menu_item("12 Arboles " + "-> " + "1 Caballo"))
        miniMenu.set_title(menuVendedor, "Vendedor")
        miniMenu.set_menu_style_property(menuVendedor, miniMenu.MenuStyleProperty.WIDTH, 120)
        vendedorAbierto = 1
        menuVendedor.set_position(scene.camera_property(CameraProperty.X),
            scene.camera_property(CameraProperty.Y))
        controller.move_sprite(mySprite, 0, 0)
        
        def on_button_pressed_a(selection, selectedIndex):
            global contadorArboles, contadorGallinas, contadorPatatas, contadorCabras, contadorHuevos, contadorCaballos
            if selectedIndex == 0:
                if contadorArboles >= 6:
                    contadorArboles = contadorArboles - 6
                    contadorGallinas = contadorGallinas + 1
            elif selectedIndex == 1:
                if contadorArboles >= 2:
                    contadorArboles = contadorArboles - 2
                    contadorPatatas = contadorPatatas + 1.5
            elif selectedIndex == 2:
                if contadorArboles >= 5:
                    contadorArboles = contadorArboles - 5
                    contadorCabras = contadorCabras + 1
            elif selectedIndex == 3:
                if contadorArboles >= 3:
                    contadorArboles = contadorArboles - 3
                    contadorHuevos = contadorHuevos + 12
            elif selectedIndex == 4:
                if contadorArboles >= 12:
                    contadorArboles = contadorArboles - 12
                    contadorCaballos = contadorCaballos + 1
            else:
                pass
        miniMenu.on_button_pressed(menuVendedor, miniMenu.Button.A, on_button_pressed_a)
        
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

def on_b_pressed():
    global vendedorAbierto, inventario, menuAbierto
    if vendedorAbierto == 1:
        miniMenu.close(menuVendedor)
        vendedorAbierto = 0
        controller.move_sprite(mySprite, 50, 50)
    elif menuAbierto == 0:
        inventario = miniMenu.create_menu(miniMenu.create_menu_item("Arboles: " + str(contadorArboles)),
            miniMenu.create_menu_item("Gallinas: " + str(contadorGallinas)),
            miniMenu.create_menu_item("Patatas: " + str(contadorPatatas) + "Kg"),
            miniMenu.create_menu_item("Cabras: " + str(contadorCabras)),
            miniMenu.create_menu_item("Huevos: " + str(contadorHuevos)),
            miniMenu.create_menu_item("Caballos: " + str(contadorCaballos)))
        miniMenu.set_title(inventario, "Inventario")
        miniMenu.set_menu_style_property(inventario, miniMenu.MenuStyleProperty.WIDTH, 120)
        menuAbierto = 1
        inventario.set_position(scene.camera_property(CameraProperty.X),
            scene.camera_property(CameraProperty.Y))
        controller.move_sprite(mySprite, 0, 0)
    else:
        menuAbierto = 0
        controller.move_sprite(mySprite, 50, 50)
        miniMenu.close(inventario)
controller.B.on_event(ControllerButtonEvent.PRESSED, on_b_pressed)

def on_on_overlap(sprite, otherSprite):
    global contadorArboles, numArboles
    if controller.A.is_pressed():
        sprites.destroy(otherSprite)
        contadorArboles = contadorArboles + 1
        numArboles = numArboles - 1
sprites.on_overlap(SpriteKind.player, SpriteKind.Arbol, on_on_overlap)

def on_up_pressed():
    animation.run_image_animation(mySprite,
        [img("""
                . . . . . . f f f f . . . . . .
                . . . . f f e e e e f f . . . .
                . . . f e e e f f e e e f . . .
                . . f f f f f 2 2 f f f f f . .
                . . f f e 2 e 2 2 e 2 e f f . .
                . . f e 2 f 2 f f 2 f 2 e f . .
                . . f f f 2 2 e e 2 2 f f f . .
                . f f e f 2 f e e f 2 f e f f .
                . f e e f f e e e e f e e e f .
                . . f e e e e e e e e e e f . .
                . . . f e e e e e e e e f . . .
                . . e 4 f f f f f f f f 4 e . .
                . . 4 d f 2 2 2 2 2 2 f d 4 . .
                . . 4 4 f 4 4 4 4 4 4 f 4 4 . .
                . . . . . f f f f f f . . . . .
                . . . . . f f . . f f . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . . . f f f f . . . . . .
                . . . . f f e e e e f f . . . .
                . . . f e e e f f e e e f . . .
                . . . f f f f 2 2 f f f f . . .
                . . f f e 2 e 2 2 e 2 e f f . .
                . . f e 2 f 2 f f f 2 f e f . .
                . . f f f 2 f e e 2 2 f f f . .
                . . f e 2 f f e e 2 f e e f . .
                . f f e f f e e e f e e e f f .
                . f f e e e e e e e e e e f f .
                . . . f e e e e e e e e f . . .
                . . . e f f f f f f f f 4 e . .
                . . . 4 f 2 2 2 2 2 e d d 4 . .
                . . . e f f f f f f e e 4 . . .
                . . . . f f f . . . . . . . . .
                """),
            img("""
                . . . . . . f f f f . . . . . .
                . . . . f f e e e e f f . . . .
                . . . f e e e f f e e e f . . .
                . . f f f f f 2 2 f f f f f . .
                . . f f e 2 e 2 2 e 2 e f f . .
                . . f e 2 f 2 f f 2 f 2 e f . .
                . . f f f 2 2 e e 2 2 f f f . .
                . f f e f 2 f e e f 2 f e f f .
                . f e e f f e e e e f e e e f .
                . . f e e e e e e e e e e f . .
                . . . f e e e e e e e e f . . .
                . . e 4 f f f f f f f f 4 e . .
                . . 4 d f 2 2 2 2 2 2 f d 4 . .
                . . 4 4 f 4 4 4 4 4 4 f 4 4 . .
                . . . . . f f f f f f . . . . .
                . . . . . f f . . f f . . . . .
                """),
            img("""
                . . . . . . . . . . . . . . . .
                . . . . . . f f f f . . . . . .
                . . . . f f e e e e f f . . . .
                . . . f e e e f f e e e f . . .
                . . . f f f f 2 2 f f f f . . .
                . . f f e 2 e 2 2 e 2 e f f . .
                . . f e f 2 f f f 2 f 2 e f . .
                . . f f f 2 2 e e f 2 f f f . .
                . . f e e f 2 e e f f 2 e f . .
                . f f e e e f e e e f f e f f .
                . f f e e e e e e e e e e f f .
                . . . f e e e e e e e e f . . .
                . . e 4 f f f f f f f f e . . .
                . . 4 d d e 2 2 2 2 2 f 4 . . .
                . . . 4 e e f f f f f f e . . .
                . . . . . . . . . f f f . . . .
                """)],
        100,
        True)
controller.up.on_event(ControllerButtonEvent.PRESSED, on_up_pressed)

Arboles: Sprite = None
posYArbol = 0
posXArbol = 0
moving = False
numArboles = 0
inventario: Sprite = None
contadorCaballos = 0
contadorHuevos = 0
contadorCabras = 0
contadorPatatas = 0
contadorGallinas = 0
contadorArboles = 0
vandedor: Sprite = None
mySprite: Sprite = None
vendedorAbierto = 0
menuAbierto = 0
menuVendedor: Sprite = None
menuVendedor = miniMenu.create_menu(miniMenu.create_menu_item("abc"))
miniMenu.close(menuVendedor)
menuAbierto = 0
vendedorAbierto = 0
mySprite = sprites.create(img("""
        . . . . . . f f f f . . . . . .
        . . . . f f f 2 2 f f f . . . .
        . . . f f f 2 2 2 2 f f f . . .
        . . f f f e e e e e e f f f . .
        . . f f e 2 2 2 2 2 2 e e f . .
        . . f e 2 f f f f f f 2 e f . .
        . . f f f f e e e e f f f f . .
        . f f e f b f 4 4 f b f e f f .
        . f e e 4 1 f d d f 1 4 e e f .
        . . f e e d d d d d d e e f . .
        . . . f e e 4 4 4 4 e e f . . .
        . . e 4 f 2 2 2 2 2 2 f 4 e . .
        . . 4 d f 2 2 2 2 2 2 f d 4 . .
        . . 4 4 f 4 4 5 5 4 4 f 4 4 . .
        . . . . . f f f f f f . . . . .
        . . . . . f f . . f f . . . . .
        """),
    SpriteKind.player)
tiles.set_current_tilemap(tilemap("""
    nivel
    """))
tiles.place_on_tile(mySprite, tiles.get_tile_location(10, 8))
scene.camera_follow_sprite(mySprite)
controller.move_sprite(mySprite, 50, 50)
vandedor = sprites.create(img("""
        . . . . . f f 4 4 f f . . . . .
        . . . . f 5 4 5 5 4 5 f . . . .
        . . . f e 4 5 5 5 5 4 e f . . .
        . . f b 3 e 4 4 4 4 e 3 b f . .
        . . f 3 3 3 3 3 3 3 3 3 3 f . .
        . f 3 3 e b 3 e e 3 b e 3 3 f .
        . f 3 3 f f e e e e f f 3 3 f .
        . f b b f b f e e f b f b b f .
        . f b b e 1 f 4 4 f 1 e b b f .
        f f b b f 4 4 4 4 4 4 f b b f f
        f b b f f f e e e e f f f b b f
        . f e e f b d d d d b f e e f .
        . . e 4 c d d d d d d c 4 e . .
        . . e f b d b d b d b b f e . .
        . . . f f 1 d 1 d 1 d f f . . .
        . . . . . f f b b f f . . . . .
        """),
    SpriteKind.NPC)
tiles.place_on_tile(vandedor, tiles.get_tile_location(26, 8))

def on_on_update():
    global moving
    moving = controller.up.is_pressed() or (controller.down.is_pressed() or (controller.left.is_pressed() or controller.right.is_pressed()))
    if not (moving):
        animation.run_image_animation(mySprite,
            [img("""
                . . . . . . f f f f . . . . . .
                . . . . f f f 2 2 f f f . . . .
                . . . f f f 2 2 2 2 f f f . . .
                . . f f f e e e e e e f f f . .
                . . f f e 2 2 2 2 2 2 e e f . .
                . . f e 2 f f f f f f 2 e f . .
                . . f f f f e e e e f f f f . .
                . f f e f b f 4 4 f b f e f f .
                . f e e 4 1 f d d f 1 4 e e f .
                . . f e e d d d d d d e e f . .
                . . . f e e 4 4 4 4 e e f . . .
                . . e 4 f 2 2 2 2 2 2 f 4 e . .
                . . 4 d f 2 2 2 2 2 2 f d 4 . .
                . . 4 4 f 4 4 5 5 4 4 f 4 4 . .
                . . . . . f f f f f f . . . . .
                . . . . . f f . . f f . . . . .
                """)],
            500,
            False)
game.on_update(on_on_update)

def on_update_interval():
    global posXArbol, posYArbol, Arboles, numArboles
    sprites.destroy_all_sprites_of_kind(SpriteKind.Arbol)
    posXArbol = 8
    posYArbol = 10
    for index in range(4):
        Arboles = sprites.create(img("""
                ......cc66......
                .....c6576c.....
                ....c677576c....
                ....cc677666....
                ...cc6c6667cc...
                ..6c666777cc6c..
                ..c76666766776..
                ..c6777777776c..
                ..cc67777776cc..
                .c67cc76676676c.
                .c777666667777c.
                .c6777777777766.
                .cc7767776776666
                c676cc6766666776
                c777766666677776
                cc7777777777776c
                .c676777677767c.
                ..cc667666766c..
                ...ccc6c66ccc...
                .....cccccc.....
                .......ee.......
                ......eeee......
                .....eeeeee.....
                .......ee.......
                """),
            SpriteKind.Arbol)
        Arboles.set_position(posXArbol, posYArbol)
        numArboles = numArboles + 1
        posXArbol = posXArbol + 28
    posXArbol = 22
    posYArbol = posYArbol + 20
    for index2 in range(4):
        Arboles = sprites.create(img("""
                ......cc66......
                .....c6576c.....
                ....c677576c....
                ....cc677666....
                ...cc6c6667cc...
                ..6c666777cc6c..
                ..c76666766776..
                ..c6777777776c..
                ..cc67777776cc..
                .c67cc76676676c.
                .c777666667777c.
                .c6777777777766.
                .cc7767776776666
                c676cc6766666776
                c777766666677776
                cc7777777777776c
                .c676777677767c.
                ..cc667666766c..
                ...ccc6c66ccc...
                .....cccccc.....
                .......ee.......
                ......eeee......
                .....eeeeee.....
                .......ee.......
                """),
            SpriteKind.Arbol)
        Arboles.set_position(posXArbol, posYArbol)
        numArboles = numArboles + 1
        posXArbol = posXArbol + 28
    for index3 in range(6):
        posXArbol = 8
        posYArbol = posYArbol + 20
        for index4 in range(4):
            Arboles = sprites.create(img("""
                    ......cc66......
                    .....c6576c.....
                    ....c677576c....
                    ....cc677666....
                    ...cc6c6667cc...
                    ..6c666777cc6c..
                    ..c76666766776..
                    ..c6777777776c..
                    ..cc67777776cc..
                    .c67cc76676676c.
                    .c777666667777c.
                    .c6777777777766.
                    .cc7767776776666
                    c676cc6766666776
                    c777766666677776
                    cc7777777777776c
                    .c676777677767c.
                    ..cc667666766c..
                    ...ccc6c66ccc...
                    .....cccccc.....
                    .......ee.......
                    ......eeee......
                    .....eeeeee.....
                    .......ee.......
                    """),
                SpriteKind.Arbol)
            Arboles.set_position(posXArbol, posYArbol)
            numArboles = numArboles + 1
            posXArbol = posXArbol + 28
        posXArbol = 22
        posYArbol = posYArbol + 20
        for index5 in range(4):
            Arboles = sprites.create(img("""
                    ......cc66......
                    .....c6576c.....
                    ....c677576c....
                    ....cc677666....
                    ...cc6c6667cc...
                    ..6c666777cc6c..
                    ..c76666766776..
                    ..c6777777776c..
                    ..cc67777776cc..
                    .c67cc76676676c.
                    .c777666667777c.
                    .c6777777777766.
                    .cc7767776776666
                    c676cc6766666776
                    c777766666677776
                    cc7777777777776c
                    .c676777677767c.
                    ..cc667666766c..
                    ...ccc6c66ccc...
                    .....cccccc.....
                    .......ee.......
                    ......eeee......
                    .....eeeeee.....
                    .......ee.......
                    """),
                SpriteKind.Arbol)
            Arboles.set_position(posXArbol, posYArbol)
            numArboles = numArboles + 1
            posXArbol = posXArbol + 28
game.on_update_interval(60000, on_update_interval)
