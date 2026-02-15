def on_bluetooth_connected():
    basic.show_icon(IconNames.YES)
bluetooth.on_bluetooth_connected(on_bluetooth_connected)

def on_bluetooth_disconnected():
    basic.show_icon(IconNames.NO)
bluetooth.on_bluetooth_disconnected(on_bluetooth_disconnected)

def on_uart_data_received():
    global DATA
    DATA = bluetooth.uart_read_until(serial.delimiters(Delimiters.HASH))
bluetooth.on_uart_data_received(serial.delimiters(Delimiters.HASH), on_uart_data_received)

def on_ultrasonic_object_detected_cm():
    music.play(music.string_playable("E B C5 A B G A F ", 120),
        music.PlaybackMode.UNTIL_DONE)
    bluetooth.uart_write_string("crash!")
    motor.servo(motor.Servos.S1, 90)
    motor.servo(motor.Servos.S2, 90)
makerbit.on_ultrasonic_object_detected(5, DistanceUnit.CM, on_ultrasonic_object_detected_cm)

sensors = ""
DATA = ""
bluetooth.start_uart_service()
basic.show_leds("""
    . . . . .
    . . . . .
    . . # . .
    . . . . .
    . . . . .
    """)
basic.show_icon(IconNames.SMALL_SQUARE)
basic.show_icon(IconNames.SQUARE)
basic.show_string("Hello!")

def on_forever():
    global sensors
    basic.show_icon(IconNames.HAPPY)
    sensors = "" + str(input.temperature()) + ":" + str(sonar.ping(DigitalPin.P0, DigitalPin.P1, PingUnit.CENTIMETERS)) + str(makerbit.get_ultrasonic_distance(DistanceUnit.CM))
    bluetooth.uart_write_string(sensors)
    if DATA == "f":
        basic.show_arrow(ArrowNames.NORTH)
        motor.servo(motor.Servos.S1, 0)
        motor.servo(motor.Servos.S2, 180)
    elif DATA == "b":
        basic.show_arrow(ArrowNames.SOUTH)
        motor.servo(motor.Servos.S1, 180)
        motor.servo(motor.Servos.S2, 0)
    elif DATA == "r":
        basic.show_arrow(ArrowNames.EAST)
        motor.servo(motor.Servos.S1, 0)
    elif DATA == "l":
        basic.show_arrow(ArrowNames.WEST)
        motor.servo(motor.Servos.S1, 180)
    elif DATA == "A":
        motor.servo(motor.Servos.S2, 90)
        motor.servo(motor.Servos.S1, 90)
    elif DATA == "B":
        basic.show_icon(IconNames.HEART)
    else:
        motor.servo(motor.Servos.S2, 90)
        motor.servo(motor.Servos.S1, 90)
basic.forever(on_forever)
