@namespace
class SpriteKind:
    Arbol = SpriteKind.create()
    NPC = SpriteKind.create()

ESTADO_LIBRE = 0
ESTADO_INVENTARIO = 1
ESTADO_MENU_PRODUCTO = 2
ESTADO_MENU_CANTIDAD = 3

PRODUCTOS = ["Gallina", "Patatas", "Cabra", "Huevos", "Caballo"]
COSTE_LOTE = [6, 2, 5, 3, 12]
UNIDADES_LOTE = [1, 1.5, 1, 12, 1]
SUFIJOS = ["", "Kg", "", "", ""]
CANTIDADES = [1, 2, 3, 5, 10]

FILAS_ARBOLES = 14
ARBOLES_POR_FILA = 4
SEPARACION_X = 28
SEPARACION_Y = 20
ARBOL_X_PAR = 8
ARBOL_X_IMPAR = 22
ARBOL_Y_INICIAL = 10
INTERVALO_REGENERAR_MS = 60000

VELOCIDAD = 50
MS_POR_FRAME = 100
ANCHO_MENU = 130

IMG_ARBOL = img("""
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
""")

IMG_VENDEDOR = img("""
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
""")

ABAJO_1 = img("""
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
""")
ABAJO_2 = img("""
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
""")
ABAJO_3 = img("""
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
""")

DERECHA_1 = img("""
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
""")
DERECHA_2 = img("""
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
""")
DERECHA_3 = img("""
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
""")

IZQUIERDA_1 = img("""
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
""")
IZQUIERDA_2 = img("""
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
""")
IZQUIERDA_3 = img("""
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
""")

ARRIBA_1 = img("""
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
""")
ARRIBA_2 = img("""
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
""")
ARRIBA_3 = img("""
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
""")

ANIM_ABAJO = [ABAJO_1, ABAJO_2, ABAJO_1, ABAJO_3]
ANIM_DERECHA = [DERECHA_1, DERECHA_2, DERECHA_1, DERECHA_3]
ANIM_IZQUIERDA = [IZQUIERDA_1, IZQUIERDA_2, IZQUIERDA_1, IZQUIERDA_3]
ANIM_ARRIBA = [ARRIBA_1, ARRIBA_2, ARRIBA_1, ARRIBA_3]

jugador: Sprite = None
vendedor: Sprite = None
menuActual: Sprite = None
estado = ESTADO_LIBRE
productoElegido = 0
contadorArboles = 0
inventario = [0, 0, 0, 0, 0]
seMovia = False

def calcular_coste(producto: number, cantidad: number):
    return COSTE_LOTE[producto] * cantidad

def calcular_unidades(producto: number, cantidad: number):
    return UNIDADES_LOTE[producto] * cantidad

def comprar(producto: number, cantidad: number):
    global contadorArboles
    coste = calcular_coste(producto, cantidad)
    if contadorArboles >= coste:
        contadorArboles -= coste
        inventario[producto] += calcular_unidades(producto, cantidad)
        jugador.say_text("Cambio hecho! -" + str(coste) + " arboles", 1500, False)
    else:
        falta = coste - contadorArboles
        jugador.say_text("Te faltan " + str(falta) + " arboles", 1500, False)

def texto_inventario(producto: number):
    return PRODUCTOS[producto] + ": " + str(inventario[producto]) + SUFIJOS[producto]

def texto_oferta(producto: number, cantidad: number):
    return "x" + str(cantidad) + ": " + str(calcular_unidades(producto, cantidad)) + SUFIJOS[producto] + " por " + str(calcular_coste(producto, cantidad)) + " arb."

def mostrar_menu(titulo: str, items: List[any]):
    global menuActual
    menuActual = miniMenu.create_menu_from_array(items)
    miniMenu.set_title(menuActual, titulo)
    miniMenu.set_menu_style_property(menuActual, miniMenu.MenuStyleProperty.WIDTH, ANCHO_MENU)
    menuActual.set_position(scene.camera_property(CameraProperty.X), scene.camera_property(CameraProperty.Y))
    controller.move_sprite(jugador, 0, 0)

def cerrar_menu():
    miniMenu.close(menuActual)

def al_elegir_producto(seleccion: str, indice: number):
    global productoElegido
    productoElegido = indice
    cerrar_menu()
    abrir_submenu_cantidad()

def al_elegir_cantidad(seleccion: str, indice: number):
    comprar(productoElegido, CANTIDADES[indice])

def abrir_menu_producto():
    global estado
    items: List[miniMenu.MenuItem] = []
    for i in range(len(PRODUCTOS)):
        items.append(miniMenu.create_menu_item(PRODUCTOS[i] + " (" + str(COSTE_LOTE[i]) + " arb.)"))
    mostrar_menu("Vendedor", items)
    estado = ESTADO_MENU_PRODUCTO
    miniMenu.on_button_pressed(menuActual, miniMenu.Button.A, al_elegir_producto)

def abrir_submenu_cantidad():
    global estado
    items: List[miniMenu.MenuItem] = []
    for cantidad in CANTIDADES:
        items.append(miniMenu.create_menu_item(texto_oferta(productoElegido, cantidad)))
    mostrar_menu(PRODUCTOS[productoElegido], items)
    estado = ESTADO_MENU_CANTIDAD
    miniMenu.on_button_pressed(menuActual, miniMenu.Button.A, al_elegir_cantidad)

def abrir_inventario():
    global estado
    items: List[miniMenu.MenuItem] = [miniMenu.create_menu_item("Arboles: " + str(contadorArboles))]
    for i in range(len(PRODUCTOS)):
        items.append(miniMenu.create_menu_item(texto_inventario(i)))
    mostrar_menu("Inventario", items)
    estado = ESTADO_INVENTARIO

def cerrar_todo():
    global estado
    cerrar_menu()
    estado = ESTADO_LIBRE
    controller.move_sprite(jugador, VELOCIDAD, VELOCIDAD)

def crear_arbol(x: number, y: number):
    arbol = sprites.create(IMG_ARBOL, SpriteKind.Arbol)
    arbol.set_position(x, y)

def generar_arboles():
    sprites.destroy_all_sprites_of_kind(SpriteKind.Arbol)
    for fila in range(FILAS_ARBOLES):
        if fila % 2 == 0:
            x = ARBOL_X_PAR
        else:
            x = ARBOL_X_IMPAR
        y = ARBOL_Y_INICIAL + fila * SEPARACION_Y
        for columna in range(ARBOLES_POR_FILA):
            crear_arbol(x, y)
            x += SEPARACION_X

def animar(frames: List[any]):
    if estado == ESTADO_LIBRE:
        animation.run_image_animation(jugador, frames, MS_POR_FRAME, True)

def crear_jugador():
    global jugador
    jugador = sprites.create(ABAJO_1, SpriteKind.player)
    tiles.place_on_tile(jugador, tiles.get_tile_location(10, 8))
    scene.camera_follow_sprite(jugador)
    controller.move_sprite(jugador, VELOCIDAD, VELOCIDAD)

def crear_vendedor():
    global vendedor
    vendedor = sprites.create(IMG_VENDEDOR, SpriteKind.NPC)
    tiles.place_on_tile(vendedor, tiles.get_tile_location(26, 8))

def on_down_pressed():
    animar(ANIM_ABAJO)
controller.down.on_event(ControllerButtonEvent.PRESSED, on_down_pressed)

def on_up_pressed():
    animar(ANIM_ARRIBA)
controller.up.on_event(ControllerButtonEvent.PRESSED, on_up_pressed)

def on_left_pressed():
    animar(ANIM_IZQUIERDA)
controller.left.on_event(ControllerButtonEvent.PRESSED, on_left_pressed)

def on_right_pressed():
    animar(ANIM_DERECHA)
controller.right.on_event(ControllerButtonEvent.PRESSED, on_right_pressed)

def on_a_pressed():
    if estado == ESTADO_LIBRE and jugador.overlaps_with(vendedor):
        abrir_menu_producto()
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

def on_b_pressed():
    if estado == ESTADO_MENU_CANTIDAD:
        cerrar_menu()
        abrir_menu_producto()
    elif estado == ESTADO_MENU_PRODUCTO or estado == ESTADO_INVENTARIO:
        cerrar_todo()
    else:
        abrir_inventario()
controller.B.on_event(ControllerButtonEvent.PRESSED, on_b_pressed)

def on_overlap_arbol(sprite: Sprite, arbol: Sprite):
    global contadorArboles
    if estado == ESTADO_LIBRE and controller.A.is_pressed():
        sprites.destroy(arbol)
        contadorArboles += 1
sprites.on_overlap(SpriteKind.player, SpriteKind.Arbol, on_overlap_arbol)

def on_update():
    global seMovia
    moviendo = controller.up.is_pressed() or controller.down.is_pressed() or controller.left.is_pressed() or controller.right.is_pressed()
    if not moviendo and seMovia:
        animation.run_image_animation(jugador, [ABAJO_1], 500, False)
    seMovia = moviendo
game.on_update(on_update)

game.on_update_interval(INTERVALO_REGENERAR_MS, generar_arboles)

tiles.set_current_tilemap(tilemap("""
    nivel
"""))
crear_jugador()
crear_vendedor()
generar_arboles()