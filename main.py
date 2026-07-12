def on_a_pressed():
    global mySprite
    mySprite = sprites.create(img("""
            ..................
            ......ffffff......
            ....ffeeeef2f.....
            ...ffeeeef222f....
            ...feeeffeeeef....
            ...ffffee2222ef...
            ...fe222ffffe2f...
            ..fffffffeeefff...
            ..ffe44ebf44eef...
            ..fee4d41fddef....
            ...feeeeedddf.....
            .....f4dde4ef.....
            .....fedde22f.....
            ....fffeef55ff....
            ....ffffffffff....
            .....ff...fff.....
            ..................
            ..................
            """),
        SpriteKind.player)
controller.A.on_event(ControllerButtonEvent.PRESSED, on_a_pressed)

mySprite: Sprite = None
mySprite2 = sprites.create(img("""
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
    SpriteKind.player)
tiles.set_current_tilemap(tilemap("""
    level1
    """))
controller.move_sprite(mySprite)
scene.camera_follow_sprite(mySprite)








































































