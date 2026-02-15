bluetooth.onBluetoothConnected(function () {
    basic.showIcon(IconNames.Yes)
})
bluetooth.onBluetoothDisconnected(function () {
    basic.showIcon(IconNames.No)
})
bluetooth.onUartDataReceived(serial.delimiters(Delimiters.Hash), function () {
    DATA = bluetooth.uartReadUntil(serial.delimiters(Delimiters.Hash))
})
makerbit.onUltrasonicObjectDetected(5, DistanceUnit.CM, function () {
    music.play(music.stringPlayable("E B C5 A B G A F ", 120), music.PlaybackMode.UntilDone)
    bluetooth.uartWriteLine("Crash!")
})
let sensors = ""
let DATA = ""
bluetooth.startUartService()
basic.showLeds(`
    . . . . .
    . . . . .
    . . # . .
    . . . . .
    . . . . .
    `)
basic.showIcon(IconNames.SmallSquare)
basic.showIcon(IconNames.Square)
basic.showString("Hello!")
basic.forever(function () {
    basic.showIcon(IconNames.Happy)
    sensors = "" + input.temperature() + ":" + ("" + sonar.ping(
    DigitalPin.P0,
    DigitalPin.P1,
    PingUnit.Centimeters
    ))
    bluetooth.uartWriteString(sensors)
    if (DATA == "f") {
        basic.showArrow(ArrowNames.North)
        motor.servo(motor.Servos.S1, 0)
        motor.servo(motor.Servos.S2, 180)
    } else if (DATA == "b") {
        basic.showArrow(ArrowNames.South)
        motor.servo(motor.Servos.S1, 180)
        motor.servo(motor.Servos.S2, 0)
    } else if (DATA == "r") {
        basic.showArrow(ArrowNames.East)
        motor.servo(motor.Servos.S1, 0)
    } else if (DATA == "l") {
        basic.showArrow(ArrowNames.West)
        motor.servo(motor.Servos.S1, 180)
    } else if (DATA == "A") {
        motionbit.setServoPosition(MotionBitServoChannel.S1, 14)
    } else if (DATA == "B") {
        music.play(music.stringPlayable("E B C5 A B G A F ", 120), music.PlaybackMode.UntilDone)
    } else {
        motor.servo(motor.Servos.S2, 90)
        motor.servo(motor.Servos.S1, 90)
    }
})
